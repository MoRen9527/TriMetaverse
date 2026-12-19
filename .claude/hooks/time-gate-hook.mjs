#!/usr/bin/env node
// 写时刻机械闸 · PreToolUse 挂载 hook（Write|Edit|SendMessage）
// 令源：CEO 2026-12-01 23:44「直接上」（经 COS 逐字转）+ CAO 出形 3e8a265（三层形）
//       + CTO 23:41 三误伤面裁定（施工单 TMV 23624cfee §二）
// 结构仿现役 d47-gate-hook.mjs（envelope 读→判→退出码 2=拒/1=WARN/0=放行）。
// 规则五条（施工单 §二）：
//  1 代码域豁免：目标路径 src/**、**\/scripts/**、*.ts/.py/.sh → 直接放行（最优先·否则首日瘫）
//  2 三可疑形态（仅 SendMessage message + *.md 写盘）：
//    模糊段 /\d{1,2}:\d{2}:xx/ ／未来时点（HH:MM:SS 或 ISO·晚于现钟·容差 5s·D-47 v1.2 同源逻辑）
//    ／命令串 /\$\([^)]*date[^)]*\)/ 或 /`[^`]*date[^`]*`/
//  3 ⟦TS⟧ 代填：含 ⟦TS⟧ → updatedInput 改为现查原值（ISO8601+时区 YYYY-MM-DDTHH:MM:SS+0800）
//  4 拒写=含可疑形态 ∧ 无 ⟦TS⟧；仅含已过合法旧时刻重写不拦
//  5 豁免表=常量数组（代码后缀+豁免前缀）
// 失效姿态：纯本地判定零外部依赖——无 fail-open 需求。
// —— FSD 小全 2026-12-01（施工单 §三 六用例自测）

import { readFileSync } from 'node:fs';

// ── §二.5 常量表 ─────────────────────────────────────────────
const CODE_SUFFIXES = ['.ts', '.py', '.sh'];
const CODE_PREFIXES = ['src/', 'scripts/'];
const SKIP_EDIT_TOOLS = new Set(['Write', 'Edit']); // 路径豁免适用面
const FUTURE_TOLERANCE_MS = 5000; // D-47 v1.2 容差

const RE_FUZZY = /\d{1,2}:\d{2}:xx/; // 模糊段（xx 字面·区分大小写）
const RE_CMD_DATE = /\$\([^)]*(?<![A-Za-z])date(?![A-Za-z])[^)]*\)|`[^`]*(?<![A-Za-z])date(?![A-Za-z])[^`]*`/; // 命令串时点（v1.0.1 词边界修：date 须独立成词——防英文单词含子串误伤·CEO 04:51 批）
// HH:MM:SS（可带日期前缀）与 ISO8601（可带时区）
const RE_HMS = /\b(\d{1,2}):(\d{2}):(\d{2})\b/g;
const RE_ISO = /\b(\d{4})-(\d{2})-(\d{2})[T ](\d{2}):(\d{2}):(\d{2})(?:([+-])(\d{2}):?(\d{2})|Z)?/g;

function pad(n) { return String(n).padStart(2, '0'); }

/** 现查原值（本地时区 +0800 形·供 ⟦TS⟧ 代填）。 */
export function nowLocalIso() {
  const d = new Date();
  const off = -d.getTimezoneOffset();
  const sign = off >= 0 ? '+' : '-';
  const oh = pad(Math.floor(Math.abs(off) / 60));
  const om = pad(Math.abs(off) % 60);
  return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}T${pad(d.getHours())}:${pad(d.getMinutes())}:${pad(d.getSeconds())}${sign}${oh}${om}`;
}

/** 提取内容中的时刻候选（HH:MM:SS 裸形 + ISO 形）。返回 [{kind, text, ms}]。 */
export function extractTimes(text) {
  const out = [];
  const now = Date.now();
  let m;
  RE_ISO.lastIndex = 0;
  while ((m = RE_ISO.exec(text)) !== null) {
    const [, y, mo, d, hh, mm, ss, sgn, oh, om] = m;
    let ts;
    if (sgn && oh !== undefined) {
      const sign = sgn === '+' ? 1 : -1;
      const offMin = sign * (Number(oh) * 60 + Number(om === undefined ? 0 : om));
      ts = Date.UTC(+y, +mo - 1, +d, +hh, +mm, +ss) - offMin * 60000;
    } else if (m[7] === undefined && /Z$/.test(m[0])) {
      ts = Date.UTC(+y, +mo - 1, +d, +hh, +mm, +ss);
    } else {
      // 无时区=按本地时区解读
      const dd = new Date(+y, +mo - 1, +d, +hh, +mm, +ss);
      ts = dd.getTime();
    }
    out.push({ kind: 'iso', text: m[0], ms: ts, isFuture: ts - now > FUTURE_TOLERANCE_MS });
  }
  RE_HMS.lastIndex = 0;
  while ((m = RE_HMS.exec(text)) !== null) {
    const [full, hh, mm, ss] = m;
    // 已被 ISO 覆盖的段跳过（简单形：ISO 含 HH:MM:SS 时同段也会被 RE_HMS 命中——按位置去重）
    const idx = m.index;
    if (out.some((o) => o.kind === 'iso' && text.indexOf(o.text) <= idx && text.indexOf(o.text) + o.text.length >= idx + full.length)) {
      continue;
    }
    const d = new Date();
    // 历史日期锚（CPO 族三案实锚 2026-12-19 勘修）: 裸 HH:MM:SS 所在行含完整日期且早于今日=历史时点描述——跳过未来判。
    // 真拦面=无日期限定的裸时分秒未来推算（D-47 v1.2 同源）——无日期行保持保守拦不漏。
    const lineStart = text.lastIndexOf('\n', idx) + 1;
    const lineEnd = text.indexOf('\n', idx) === -1 ? text.length : text.indexOf('\n', idx);
    const lineDate = text.slice(lineStart, lineEnd).match(/\d{4}-\d{2}-\d{2}/);
    if (lineDate) {
      const today = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
      if (lineDate[0] < today) continue; // 历史日期行·裸时分秒=历史时点——不判未来
    }
    const candidate = new Date(d.getFullYear(), d.getMonth(), d.getDate(), +hh, +mm, +ss).getTime();
    out.push({ kind: 'hms', text: full, ms: candidate, isFuture: candidate - now > FUTURE_TOLERANCE_MS });
  }
  return out;
}

function isCodeDomainPath(p) {
  if (typeof p !== 'string' || !p) return false;
  const norm = p.replace(/\\/g, '/');
  if (CODE_SUFFIXES.some((s) => norm.endsWith(s))) return true;
  if (CODE_PREFIXES.some((pre) => norm.includes(pre))) return true;
  return false;
}

/**
 * 判定一个 envelope（解析后对象）。返回：
 *  { action: 'pass' } | { action: 'block', reason } | { action: 'replace', text, updatedInput }
 */
export function evaluate(obj) {
  const tool = (obj && obj.tool_name) || '';
  const ti = (obj && obj.tool_input) || {};
  // a) 代码域豁免（Write/Edit 目标路径命中→直放行）
  if (SKIP_EDIT_TOOLS.has(tool) && isCodeDomainPath(ti.file_path || ti.path || '')) {
    return { action: 'pass' };
  }
  // 判面内容：SendMessage.message / *.md 写盘内容
  let text = null;
  if (tool === 'SendMessage' && typeof ti.message === 'string') text = ti.message;
  else if ((tool === 'Write' || tool === 'Edit') && typeof (ti.file_path || '') === 'string' && String(ti.file_path || '').endsWith('.md')) {
    text = typeof ti.content === 'string' ? ti.content : (typeof ti.new_string === 'string' ? ti.new_string : '');
  }
  if (text === null) return { action: 'pass' }; // 非判面（其它 tool/非 md 写）→ 放行

  const hasPlaceholder = text.includes('⟦TS⟧'); // c) 正向面
  if (hasPlaceholder) {
    const filled = text.split('⟦TS⟧').join(nowLocalIso());
    const updatedInput = { ...ti };
    if (typeof ti.message === 'string') updatedInput.message = filled;
    else if (typeof ti.content === 'string') updatedInput.content = filled;
    else if (typeof ti.new_string === 'string') updatedInput.new_string = filled;
    return { action: 'replace', text: filled, updatedInput };
  }

  // b) 三可疑形态
  if (RE_FUZZY.test(text)) {
    return { action: 'block', reason: '模糊段（HH:MM:xx 形）——写前跑 date 现查原值整串粘贴，或使用 ⟦TS⟧ 占位符由闸代填' };
  }
  if (RE_CMD_DATE.test(text)) {
    return { action: 'block', reason: '命令串时点（$(...date...) 或反引号 date）——写前直接跑 date 粘贴原值，禁嵌命令' };
  }
  const times = extractTimes(text);
  if (times.some((t) => t.isFuture)) {
    const bad = times.find((t) => t.isFuture);
    return { action: 'block', reason: `未来时点（${bad.text} 晚于现钟 >${FUTURE_TOLERANCE_MS / 1000}s 容差）——写前现查粘贴，禁推算未来` };
  }
  return { action: 'pass' }; // 旧文合法时刻重写不拦（e）
}

// ---------- 自测（施工单 §三 六用例·动态构造） ----------
function selftest() {
  const pad2 = (n) => String(n).padStart(2, '0');
  const future = new Date(Date.now() + 10 * 60 * 1000); // +10min
  const futureIso = `${future.getFullYear()}-${pad2(future.getMonth() + 1)}-${pad2(future.getDate())}T${pad2(future.getHours())}:${pad2(future.getMinutes())}:${pad2(future.getSeconds())}+0800`;
  const cases = [
    ['1 未来时点 SendMessage', { tool_name: 'SendMessage', tool_input: { message: `落款 ${futureIso}` } }, 'block'],
    ['2 模糊段 md 写', { tool_name: 'Write', tool_input: { file_path: 'x.md', content: '时刻 23:27:xx' } }, 'block'],
    ['3 命令串 md 写', { tool_name: 'Write', tool_input: { file_path: 'x.md', content: '跑 `date` 得值' } }, 'block'],
    ['4 ⟦TS⟧ 代填', { tool_name: 'SendMessage', tool_input: { message: '落款 ⟦TS⟧' } }, 'replace'],
    ['5 code 豁免（ts 含 $( ）', { tool_name: 'Write', tool_input: { file_path: 'a/xxx.ts', content: 'const t = $(date);' } }, 'pass'],
    ['6 旧文合法时刻', { tool_name: 'SendMessage', tool_input: { message: '落款 2026-12-01T09:00:00+0800（旧）' } }, 'pass'],
    ['7 误伤面（英文词含工具名子串·v1.0.1 词边界修）', { tool_name: 'Write', tool_input: { file_path: 'x.md', content: '字段 update validate 候选 说明' } }, 'pass'],
    ['8 历史日期行裸时分秒（CPO 族三案勘修·历史日期锚）', { tool_name: 'SendMessage', tool_input: { message: '研究令时戳 2026-12-18 23:49:30 转达完毕' } }, 'pass'],
    ['9 裸时分秒无日期未来（保守拦保持·勘修不漏面）', { tool_name: 'SendMessage', tool_input: { message: `落款 ${pad2(future.getHours())}:${pad2(future.getMinutes())}:${pad2(future.getSeconds())}` } }, 'block'],
  ];
  let fail = 0;
  for (const [name, env, want] of cases) {
    const r = evaluate(env);
    const ok = r.action === want;
    if (!ok) fail += 1;
    console.log(`${ok ? 'ok ' : 'FAIL'} [${name}] want=${want} got=${r.action}${r.action === 'block' ? ` (${r.reason.slice(0, 40)})` : ''}${r.action === 'replace' ? ` (=${r.text})` : ''}`);
  }
  console.log(fail ? `SELFTEST FAIL (${fail})` : 'SELFTEST ALL PASS');
  process.exit(fail ? 2 : 0);
}

if (process.argv.includes('--selftest')) selftest();

// ---------- hook 主路径 ----------
let envelope = '';
try { envelope = readFileSync(0, 'utf8'); } catch { /* stdin 空 */ }

let obj = null;
try { obj = JSON.parse(envelope); } catch { /* 非 JSON → 放行 */ }
if (!obj || typeof obj !== 'object') process.exit(0);

const r = evaluate(obj);
if (r.action === 'block') {
  console.error(`[time-gate] 拒写：${r.reason}`);
  process.exit(2);
}
if (r.action === 'replace') {
  // PreToolUse updatedInput 协议（CC 2.1.332 实测·DP-052 同构）
  const out = { hookSpecificOutput: { hookEventName: 'PreToolUse', permissionDecision: 'allow', updatedInput: r.updatedInput } };
  process.stdout.write(JSON.stringify(out));
  process.exit(0);
}
process.exit(0);
