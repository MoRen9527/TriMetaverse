# FSD 落码+自测卷 · TriModel 协议路由显式化（中期形）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·结论回 COS 台账
- lastSyncedAt: 2026-12-21T11:13:47Z（date 现查原值整串粘贴·+08=19:13:47）
- author: FSD 小全（m-fsd）
- 令源: COS 派工（CEO 口裁 19:00「选中期，走协议路由显式化」→ CTO 承修裁 609ffa9df「**FSD 主执 + CTO 审形**」·四约束照录）
- 状态: `READY_FOR_REVIEW`（修毕呈 CTO 审形·diff + 测试读数随）
- 代码面: `D:/Code/ai/TriModel`（**零 .git 仓面**·同 ①件如实注——交付锚=文件面+dist+本卷·无 git diff 可呈）

## 一、实现方案（四约束落位）

| 约束 | 落位 |
| --- | --- |
| ① 协议判定函数化 + 显式 protocol 字段覆写 | `src/wire-protocol.ts`（新建）：`inferWireProtocol(endpointUrl)` / `resolveWireProtocol({protocol, endpointUrl, providerDefault})`（**显式字段 > 地址推断 > provider 缺省**·双形并存）+ `src/config.ts` 增 6 个可选 protocol 字段（env 面） |
| ② 注册期断言 | `src/client.ts` ModelClient 构造（provider 注册后·buildRegistry 前）调 `this.auditWireProtocols()` → 已注册 provider 逐个求值；与 `PROVIDER_BUILTIN_WIRE` 不一致 → `console.warn('[trimodel] wire-protocol mismatch (observe-only·不改路由): ...')`。**零副作用·不改现役路由** |
| ③ 接口预留 | `src/index.ts` 导出 `inferWireProtocol` / `resolveWireProtocol` / `parseWireProtocol` / `auditWireProtocol` / `formatEndpointForLog` / `PROVIDER_BUILTIN_WIRE` + 类型（供长期消费·不搬层） |
| ④ 测试 + dist | `test/wire-protocol.test.ts` 21 用例 5 suite 全过；`npm run build` 重建 dist（dist 19:09:47 > src 19:08:20）·dist 面导入冒烟三形全过 |

### 1.1 `inferWireProtocol(endpointUrl)` 判定规则（纯函数）

- path 含 `/anthropic` → `'anthropic'`（优先于 `/v1`——复合路径 `…/anthropic/v1` 取 anthropic）
- host 含 `anthropic`（如 `api.anthropic.com`）→ `'anthropic'`（见 TD-2 呈审形注）
- host/path 含 `openai` 或 path 含 `/chat/completions` → `'openai'`（「openai 形」）
- path 含 `/v1` 段（`/v1` 结尾或 `/v1/…`）→ `'openai'`（`/v1beta` 不命中·**仅非 loopback 主机**——见下条）
- **loopback guard（CTO 审形裁 2026-12-21·TD-1 回炉）**：host 为 `localhost` / `127.0.0.0/8` / `::1` 时 `/v1`→openai heuristic 不触发（回落 provider 缺省）；`/anthropic` 具体路径信号照推断
- 无地址信号 → `undefined`（调用方回落 provider 内置缺省）

### 1.2 三级优先级（`resolveWireProtocol`）

`显式 protocol 字段 > endpoint 地址推断 > provider 内置缺省`

返回 `{ protocol, source }`，`source ∈ 'explicit' | 'inferred' | 'provider-default'`。

### 1.3 显式 protocol 字段（config 面·双形并存）

`TriModelConfig` 增 6 个可选字段（`readConfig` 从 env 读；非法值忽略 + warn 留痕）：

| config 字段 | env 键 |
| --- | --- |
| `deepseekProtocol` | `TRIMODEL_DEEPSEEK_PROTOCOL` |
| `deepseekAnthropicProtocol` | `TRIMODEL_DEEPSEEK_ANTHROPIC_PROTOCOL` |
| `anthropicProtocol` | `TRIMODEL_ANTHROPIC_PROTOCOL` |
| `glmAnthropicProtocol` | `TRIMODEL_GLM_ANTHROPIC_PROTOCOL` |
| `openaiProtocol` | `TRIMODEL_OPENAI_PROTOCOL` |
| `trimetaverseProtocol` | `TRIMODEL_TRIMETAVERSE_PROTOCOL` |

（字段名/落形照 CEO 令 HTML「字段名/落形以 FSD 呈审形为准」条——呈 CTO 审形定夺）

### 1.4 provider 内置 wire（`PROVIDER_BUILTIN_WIRE`·对照实现类实锚）

| provider 名 | 内置 wire | 实锚（各 provider 实现类 fetch 路径） |
| --- | --- | --- |
| deepseek | openai | DeepSeekProvider → `/chat/completions` |
| deepseek-anthropic | anthropic | DeepSeekAnthropicProvider → `/messages` |
| anthropic | anthropic | AnthropicProvider → `/v1/messages` |
| glm-anthropic | anthropic | AnthropicProvider（GLM 端点）→ `/v1/messages` |
| openai | openai | OpenAIProvider → `/v1/chat/completions` |
| trimetaverse | anthropic | TriMetaverseProvider → `/messages`（Anthropic Messages API） |

## 二、代码变更（文件清单）

TriModel 零 .git → 以文件面呈（改动 3 源文件 + 1 导出 + 新 2 文件 + dist 重建）：

| 文件 | 类型 | 行数 | 摘要 |
| --- | --- | --- | --- |
| `src/wire-protocol.ts` | 新建 | 151 | 判定函数族 + `PROVIDER_BUILTIN_WIRE` + `formatEndpointForLog` |
| `src/config.ts` | 改 | 68→98（+30） | `TriModelConfig` 6 optional protocol 字段 + `envWireProtocol()` + readConfig 6 env |
| `src/client.ts` | 改 | 595→627（+32） | import + ctor `this.auditWireProtocols()` + private `auditWireProtocols()` |
| `src/index.ts` | 改 | 30→46（+16） | 导出新函数/类型（③接口预留） |
| `test/wire-protocol.test.ts` | 新建 | 271 | 21 用例 5 suite（三形断言 + 注册期 warn + 路由不变 + readConfig env） |
| `dist/src/*` | 重建 | — | `npm run build`（tsc + copy-ui）·新产物 `wire-protocol.{js,d.ts}` |

**未触面**：`src/providers/deepseek-anthropic.ts`（①件文件）等 providers 面零改 = 与 ①件并行零撞面照约。

### 2.1 关键代码节（wire protocol 核心）

```ts
// src/wire-protocol.ts（节）
export function inferWireProtocol(endpointUrl: string | null | undefined): WireProtocol | undefined {
  const raw = typeof endpointUrl === 'string' ? endpointUrl.trim() : '';
  if (!raw) return undefined;
  const { path, host } = endpointParts(raw);
  if (path.includes('/anthropic')) return 'anthropic';
  if (host.includes('anthropic')) return 'anthropic';
  if (host.includes('openai') || path.includes('openai') || path.includes('/chat/completions')) return 'openai';
  if (!isLoopbackHost(host) && /(?:^|\/)v1(?:\/|$)/.test(path)) return 'openai';   // TD-1 回炉：loopback guard
  return undefined;
}

export function resolveWireProtocol(input: ResolveWireProtocolInput): WireProtocolResolution {
  const explicit = parseWireProtocol(input.protocol);
  if (explicit) return { protocol: explicit, source: 'explicit' };
  const inferred = inferWireProtocol(input.endpointUrl);
  if (inferred) return { protocol: inferred, source: 'inferred' };
  return { protocol: input.providerDefault, source: 'provider-default' };
}
```

```ts
// src/client.ts（节·注册期断言·warn 观察形·零路由变更）
this.auditWireProtocols();   // provider 注册后·buildRegistry 前

private auditWireProtocols(): void {
  const probes = { deepseek: {...}, 'deepseek-anthropic': {...}, ... };  // provider → endpointUrl + 显式 protocol 字段
  for (const name of this.providers.keys()) {
    const audit = auditWireProtocol(name, probe.endpointUrl, probe.protocol);
    if (!audit || !audit.mismatch) continue;
    console.warn(`[trimodel] wire-protocol mismatch (observe-only·不改路由): provider=${audit.provider} ` +
      `resolved=${audit.protocol} source=${audit.source} builtin=${audit.builtin} endpoint=${formatEndpointForLog(audit.endpointUrl)}`);
  }
}
```

## 三、自测结果

- `npm run check`（tsc --noEmit）→ **RC=0**
- 新测：`node --import tsx --test --test-concurrency=1 test/wire-protocol.test.ts` → **tests 21 · suites 5 · pass 21 · fail 0**（~0.79s）
- **三形断言读数**：
  - 地址推断：`/anthropic`→anthropic（含复合 `…/anthropic/v1`）· `/v1` 段→openai · host anthropic/openai 形→对应形 · 无信号→undefined（`/v1beta` 不命中）
  - 显式覆写：explicit > inferred > provider-default 三向断言全过（非法显式值忽略回落 inferred）
  - 注册期：mismatch→warn（报文含 provider/resolved/source/builtin）；一致→零 warn；显式字段对齐→消音；显式冲突→warn 且 source=explicit；**路由不变实锚**——地址推断 openai 时 `deepseek-flash` 仍打 deepseek-anthropic → fetch URL `…/v1/messages`（非 `/chat/completions`）
  - readConfig env 面：6 个 `TRIMODEL_<PROVIDER>_PROTOCOL` 读入断言过；非法值忽略+warn
- **全量回归**：改前基线 405 tests / 375 pass / 14 fail / 16 skip → 改后 **426 / 396 / 14 / 16**（Δpass=+21 恰=新增用例全过·fail 数与基线同）。fail 14 逐条（皆既有族·与 wire-protocol 零涉）：
  - `anthropic-proxy.test.ts` 4 条：期望旧默认模型 deepseek-v4-pro ≠ 现 deepseek-flash（no policy fallback / CC placeholder / non-streaming rewrite / CC real request shapes）
  - `client.test.ts` 1 条：`readConfig` · `should return defaults when no env vars set`（期望旧默认 tmv-deepseek-v4-pro·同族陈旧期望）
  - `policy.gate.e2e.test.ts` 4 条：anchor③-a / T1 keys face auth / P7 empty schedules / anchor③-c
  - `policy.gate.evaluation.test.ts` 1 条：U11 no/null policy evaluates to null
  - `stream-fallback-guard.test.ts` 3 条：g1 / g2 / g7（PE-T 沙箱流回退）
  - `build.chain.gate.test.ts` 1 条：OBSERVATION ci.yml Verify-dist（GATE P2 suite 随覆）
- **dist 重建 + 冒烟**（陈旧陷阱族照役）：
  - `npm run build` RC=0 → `dist/src/wire-protocol.{js,d.ts}` 在；`dist/src/{index,client,config}.js` grep 命中新符号（index 1·wire-protocol 2·client 2·config 1）
  - dist 导入冒烟：`inferWireProtocol('https://api.deepseek.com/anthropic')='anthropic'`·`inferWireProtocol('https://api.deepseek.com/v1')='openai'`·`inferWireProtocol('https://example.com')=undefined`；resolve 三形 JSON：`{"protocol":"anthropic","source":"explicit"}` / `{"protocol":"anthropic","source":"inferred"}` / `{"protocol":"anthropic","source":"provider-default"}`
  - dist ModelClient 构造冒烟（不一致配置）→ 打出 `[trimodel] wire-protocol mismatch (observe-only·不改路由): provider=deepseek-anthropic resolved=openai source=inferred builtin=anthropic endpoint=https://api.deepseek.com/v1`
  - 默认 readConfig 冒烟（dist）→ 1 条 warn：`provider=trimetaverse resolved=openai source=inferred builtin=anthropic endpoint=http://127.0.0.1:8008/v1`（见 TD-1）
  - **对齐面**：运行真身=`dist/src`（package.json main）；`TriRLC/node_modules/trimodel` 与 `TriCompany/node_modules/trimodel` 皆 symlink → 同一 `D:/Code/ai/TriModel` 目录 → dist 重建即全消费面生效（无第二副本）；**未重启任何 daemon**（本件纯 log 观察新增·零路由变更·下次进程启动自然生效）
- 文件时间戳证据：src 19:08:20/19:08:30 → dist 19:09:47（dist 新于 src）

## 四、技术债务标记

- **TD-1（已按 CTO 审形裁回炉——见 §六）**：默认 `readConfig` 的 trimetaverse 端点 `http://127.0.0.1:8008/v1`（`/v1` 尾）曾推断 `openai` ≠ 内置 `anthropic` → 启动 1 条误报 warn。CTO 裁=回炉 loopback guard（inferWireProtocol 对 loopback host 的 `/v1` 不推断 → 回落 provider 缺省）——回炉后默认 readConfig 零 mismatch warn。
- **TD-2（呈审形注）**：`inferWireProtocol` 增 host 命中（`api.anthropic.com`→anthropic、`api.openai.com`→openai）——与 CEO 令 HTML 表「api.anthropic.com / api.openai.com 推不出→provider 缺省」的 `source` 标注差（**终值同**：anthropic/openai）；若 CTO 严格按字面 `/anthropic` 路径规则，可删 host 两行（无行为影响·仅 source 标注 inferred vs provider-default）。
- **TD-3**：显式 protocol 字段当前只进判定/告警·**不驱动路由**（约束②明文「不改现役路由」）；长期消费接口已导出（index.ts）。
- **TD-4**：`npm run lint` 在 TriModel 无 `eslint.config.*`（ESLint v9 报 could not find config）——预存环境缺口·本件未以 lint 为门（以 `tsc --noEmit` 为类型门）。
- **TD-5**：TriModel 零 .git 仓面（同 ①件如实注）——无 git diff；改动以本卷 §二 文件表+代码节呈审形。

## 五、使用依据

- COS 派工（转述 CTO 承修裁 609ffa9df·四约束照录）
- CTO 评估卷 c7e27bd46（`docs/workflow/operating-records/2026-W51/trees/20261219-tos-dispatch-latency/cto-trimodel-wire-format-eval-20261221.md`）
- CEO 口裁承录 d3472ab23 / 中期承修裁承录 609ffa9df
- ①件毕承录 c15ea9b35（并行零撞面：未触 `providers/deepseek-anthropic.ts`）
- CEO 令 HTML 6d677c50f（`docs/workflow/operating-records/2026-W52/trees/20261221-trimodel-wire-routing-after/trimodel-wire-routing-after.html`）
- TriModel 实读：`src/config.ts` / `src/client.ts` / `src/index.ts` / `src/providers/*.ts`

## 六、审形回炉记录（CTO 审形裁 2026-12-21·TD-1）

- CTO 审形裁（COS 转办 720bd07da）：**过（TD-1 一笔回炉后放行）**；TD-2 裁=host 命中保留（地址一部分·无行为影响）。
- **TD-1 回炉落码**（`src/wire-protocol.ts`）：`isLoopbackHost(host)`（localhost / 127.0.0.0/8 / ::1·URL.hostname IPv6 去方括号）为真时 `/v1`→openai heuristic 不触发 → 回落 provider 缺省（`/anthropic` 具体路径信号照推断）。trimetaverse 默认 `http://127.0.0.1:8008/v1` → infer undefined → resolve provider-default anthropic → 无 mismatch warn（误报消）。
- 测试更新：`test/wire-protocol.test.ts` 21 → **24 用例**（+loopback infer/resolve/audit 三向断言；trimetaverse 误报案改「loopback 零 warn + 非 loopback /v1 仍 warn」双向断言）。
- 回炉后读数（落笔时刻现查 2026-12-21T11:19:59Z / 19:19:59+08）：
  - `npm run check` RC=0
  - 新测：tests 24 · suites 5 · pass 24 · fail 0
  - 全量：**429 tests / 399 pass / 14 fail / 16 skip**（回炉前 426/396/14/16 → Δpass=+3 恰=新增 loopback 断言全过；fail 14 同数既有族）
  - dist rebuild：`npm run build` RC=0；src/wire-protocol.ts 19:15:14 → dist/src/wire-protocol.js 19:16:46（dist>src）；dist 冒烟：loopback 127/localhost/::1 → `undefined`·非 loopback `/v1` → openai·loopback `/anthropic` → anthropic·resolve loopback → `{"protocol":"anthropic","source":"provider-default"}`；dist 默认 readConfig 冒烟 **零 wire-protocol mismatch warn**
- **CTO 放行定谳（2026-12-21）**：回炉码面抽查过 + 读数认 → **审形闭环=放行定谳**——中期协议路由显式化（四约束）毕；卷 3ebbbdbe4 回填认。
