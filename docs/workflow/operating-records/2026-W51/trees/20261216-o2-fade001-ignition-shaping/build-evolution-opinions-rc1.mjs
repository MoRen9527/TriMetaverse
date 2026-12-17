#!/usr/bin/env node
// ── O2 件② rc.1 七席 75 条成束脚本（CTO 定形 bf5f57d82 §件②·追认承录 2e1704d17） ──
// 用法: node build-evolution-opinions-rc1.mjs <joint-review.json> <outDir>
// 只读源卷→字节级 sha256→new_discoveries 逐条原样投影→双形落位（json+md）·禁改写禁裁剪。
// seat 归属两形（CTO 追认细化）：条目自带 R<N>-<席> 前缀（W47 七席卷格式·席∈七席表）照文本
// 取 id/seat 投影·纯无标条目 seat='joint' 缺省——不发明席归属哲学·两形如实注束尾 schema 注。
// 退出码: 0=成束毕（含 75 数断言绿）·非 0=断言红。

import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { createHash } from 'node:crypto';
import path from 'node:path';

const SRC_HOST_PATH = '/srv/fleet/TriRMC/fade001-runs-fe2b/rc.1-ignite-20261206T095359Z/joint-review.json';
const SEVEN_SEATS = ['cos', 'coo', 'cao', 'cpo', 'cto', 'cho', 'cfo'];
const PREFIX_RE = /^R(\d+)-([a-z]{2,4})-(\d+)?/;   // R<N>-<席>-<序?>·席段=小写词（席表校验在后）

const [src, outDir] = process.argv.slice(2);
if (!src || !outDir) {
  console.error('用法: node build-evolution-opinions-rc1.mjs <joint-review.json> <outDir>');
  process.exit(2);
}

const bytes = readFileSync(src);
const sha256 = createHash('sha256').update(bytes).digest('hex');
const d = JSON.parse(bytes.toString('utf8'));

const nd = d.new_discoveries ?? [];
const ip = d.inherited_pending ?? [];
const seatSource = d.seat_source ?? {};
const runId = d.run_id ?? 'unknown';

// ── 逐条原样投影（seat 两形·text=原样全串禁改写） ──────────────────────
const seatSeq = Object.fromEntries(SEVEN_SEATS.map((s) => [s, 0]));
const jointCount = { n: 0 };
const opinions = nd.map((raw, i) => {
  const text = String(raw);                       // 原样全串·禁改写禁裁剪
  const m = PREFIX_RE.exec(text);
  if (m && SEVEN_SEATS.includes(m[2])) {
    const seat = m[2];
    const seq = m[3] ? Number(m[3]) : (seatSeq[seat] += 1);
    return { id: `R${m[1]}-${seat}-${seq}`, seat, text };   // 前缀照文本取 id/seat（CTO 追认细化）
  }
  jointCount.n += 1;
  return { id: `R${i + 1}-joint-${i + 1}`, seat: 'joint', text };   // 纯无标缺省形
});

// ── 断言面（机械·红=退出非零） ─────────────────────────────────────────
const assertMsgs = [];
if (nd.length !== 75) assertMsgs.push(`new_discoveries 数=${nd.length} ≠75`);
if (opinions.length !== nd.length) assertMsgs.push('投影条数与源不等长');
if (opinions.some((o) => !o.text)) assertMsgs.push('存在空 text（原样投影失真）');
const anchor = d.new_discoveries_anchor;
if (anchor && anchor.count !== 75) assertMsgs.push(`new_discoveries_anchor.count=${anchor.count} ≠75`);
if (ip.length !== 24) assertMsgs.push(`inherited_pending 数=${ip.length} ≠24`);
if (assertMsgs.length) {
  console.error('断言红:\n' + assertMsgs.map((m) => `- ${m}`).join('\n'));
  process.exit(1);
}

// ── 双形落位 ──────────────────────────────────────────────────────────
mkdirSync(outDir, { recursive: true });
const collectionRef = ['collection/collection-A.json', 'collection/collection-F.json', 'collection/collection-H.json'];

const bundle = {
  schema_version: '1.0',
  object_type: 'FADE001_EVOLUTION_OPINIONS_BUNDLE',
  run_id: runId,
  source: { host: 'R-HY', path: SRC_HOST_PATH, sha256 },
  opinions_total: opinions.length,
  seats: SEVEN_SEATS,
  seat_source: { table: seatSource.table ?? SEVEN_SEATS, single_source: seatSource.single_source ?? 'table', aligned: seatSource.aligned ?? true },
  collection_ref: collectionRef,
  opinions,
  inherited_pending_note: `${ip.length} 条另族参考面不入正束（inherited_pending·如实附注）`,
  schema_note: 'seat 归属两形（CTO 追认承录 2e1704d17）：条目自带 R<N>-<席> 前缀照文本取 id/seat 投影·纯无标条目 seat=joint 缺省（不发明席归属哲学）——text=源条目原样全串禁改写禁裁剪',
};
writeFileSync(path.join(outDir, 'evolution-opinions-rc1.json'), JSON.stringify(bundle, null, 2) + '\n', 'utf8');

const mdLines = [];
mdLines.push('# rc.1 进化意见书束（七席 75 条·人读形）');
mdLines.push('');
mdLines.push(`- run_id: ${runId}`);
mdLines.push(`- source: ${SRC_HOST_PATH}`);
mdLines.push(`- source.sha256: \`${sha256}\``);
mdLines.push(`- opinions_total: ${opinions.length}（seats: ${SEVEN_SEATS.join('/')}·joint 缺省形=${jointCount.n} 条·前缀照取形=${opinions.length - jointCount.n} 条）`);
mdLines.push(`- collection 旁注: ${collectionRef.join(' · ')}`);
mdLines.push('- schema 注: ' + bundle.schema_note);
mdLines.push('');
const bySeat = new Map();
for (const o of opinions) {
  if (!bySeat.has(o.seat)) bySeat.set(o.seat, []);
  bySeat.get(o.seat).push(o);
}
for (const [seat, items] of bySeat) {
  mdLines.push(`## 席别: ${seat}（${items.length} 条）`);
  mdLines.push('');
  for (const o of items) {
    mdLines.push(`- **${o.id}** ${o.text}`);
  }
  mdLines.push('');
}
mdLines.push('## 另族附注');
mdLines.push('');
mdLines.push(`inherited_pending=${ip.length} 条（样本形: ${JSON.stringify(ip[0] ?? null)}…）——参考面不入正束（BOD/CTO 令如实注）。`);
mdLines.push('');
mdLines.push('—— 成束锚=本束 source.sha256 对表河源 joint-review.json 字节级（防漂移锚·rc.3 feed 校验消费面）');
writeFileSync(path.join(outDir, 'evolution-opinions-rc1.md'), mdLines.join('\n') + '\n', 'utf8');

console.log(`OK sha256=${sha256}`);
console.log(`OK opinions=${opinions.length} joint=${jointCount.n} prefixed=${opinions.length - jointCount.n} inherited_pending=${ip.length}`);
console.log(`OK 落位=${outDir}/evolution-opinions-rc1.{json,md}`);
