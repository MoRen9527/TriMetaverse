# CTO 面评估卷 · DEM-055 增补十八：①TriModel 坏掉兜底（OpenAI 型直调）②TriModel 库→服务（技术面）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/cto-dem055-amend18-trimodel-fallback-service-tech-eval-20261222.md
- syncMode: 待审期评估卷（池条附件位·D-116·批前零动工）；CTO 技术面
- lastSyncedAt: 2026-12-22T12:54:40Z（+08=20:54·date 现查原值）
- 依据: CEO 2026-12-22 晚口谕（增补十八 dd68c9c8e·BOD §1080 aa20e965a·转 COS bd8d5fda）；COS 流转征询
- 域界: 技术面（兜底设计可行性 / 库→服务架构评估 · 工作量）

## 〇 · 结论先行

1. **① TriModel 坏掉兜底：可行·建议做（试点期即落）**——在 agent-core 层加一条**直连 OpenAI 兼容端点**的兜底通道（**单次·零输出守卫·错误分类触发·配置化·可探证·D-46**）；新模块不依赖 trimodel 库（真坏也能跑）；新增 **≈0.5–1 人日**。
2. **② TriModel 库→服务：实测「省资源」有限·建议试点期不做**——dev 机 node v22.21.1 实测：每进程 import trimodel RSS 增量 **≈5–8MB**·createModelClient 后 +0.1–0.6MB → 15 进程合计 ≈75–120MB；单服务进程（node+库）≈40–44MB → **净省 ≈35–80MB/机**（占 7.5GB 机 ≈0.5–1%）。**试点期留库形态**（薄·每席 5–8MB）·服务化列 **Phase 2 观察候选**（门槛三：内存实测压力 / 集中管控需求显著 / ① 已落）。若 CEO 要求即做 → 按 §2.3 估 **≈2–4 人日**。
3. **两题耦合**：① 独立成立（库/服务皆需）；② 若将来服务化，① 是其安全网 → **先 ① 后 ②**。

## 一 · ① TriModel 坏掉兜底（可行性 · 设计提案）

### 1.1 问题与现状（as-is）

- 现役调用链：agent-core `src/loop.ts:18` 从 `trimodel` 导入 `createModelClient` → `agentLoop` 起手 `createModelClient()`（loop.ts:319）→ `streamChat` 用 `modelClient.stream(model, messages, opts)`。**Message / ToolDefinition / StreamEvent 皆 OpenAI 形**（TriModel src/types.ts：role/content/tool_calls/tool_call_id/function）→ 直发 OpenAI 兼容端点省翻译。
- TriModel 内部已有 relay 换棒（LG-006：多模型/账号链·冷却窗·noRelay）→ 兜的是 **provider 级失败**；本兜底兜的是 **TriModel 自身坏/不可达**（库异常·配置/键读不到·若服务化则服务挂）——**两类不同**。
- 现役降级梯（key-cache tier1 卡面 pull → tier2 config-cache.json → tier3 env；24h 过期 + stale 宽限）→ 3333 配置面挂**不等于**立刻不可用（tier2 还在）。真正缺口=**调用通道整体失败**（库缺陷/协议转换失败/依赖缺失/未来服务挂）。

### 1.2 设计（CTO 提案）

- **位置**：agent-core 新模块（拟名 `direct-openai-fallback.ts`）——导出与 `modelClient.stream` 同形的 async generator（yield `StreamEvent`）；`loop.ts` 的 streamChat 在 TriModel 路径失败时切换。**不 import trimodel**（独立实现·真坏也能跑）。
- **触发判据（fail-closed 三条）**：
  1. **零输出守卫**：TriModel 路径在 yield 任何 delta 之前抛错（或流未启即失败）才可切；已出过内容 → 不切（防重复输出）。
  2. **错误分类**：网络/超时/5xx/连接拒绝/鉴权（401/403）等**通道级**错 → 可兜；**400 参数错 / 上下文超长 / 工具 schema 错 → 不兜**（宁失败勿掩盖）。
  3. **单次**：每轮只兜一次·不循环·不递归。
- **配置（兜底三律：配置化·显式配置优先·可探）**：
  - 优先走增补十六 model-config 快照可选块 `fallback{enabled, wire, baseUrl, apiKey, model, timeoutMs}`（同源·域 daemon 读面）；env 作 tier3（键名候定·如 `TRILC_DIRECT_FALLBACK_*`）。**（增补十九 预留：`wire` 缺省 openai·席级 fallback 可异构 wire——见 amend19 卷 §3.2 为准）**
  - **未配 → 不兜**（fail-closed·不硬编码 key/URL）·**D-46**：key 只在快照/内存·零日志零卷。
  - fallback 的 model = **provider 原生名**（如 deepseek-chat 类·非内部目录别名）。
- **协议实现（薄）**：`POST {baseUrl}/chat/completions`，body `{model, messages, tools, stream:true, temperature, max_tokens}`；解析 SSE `data: {...}` → `delta.content`→`StreamEvent.delta`；`delta.tool_calls`→`tool_calls`；`finish_reason`；`usage{prompt_tokens,completion_tokens,total_tokens}`；AbortSignal 超时；非流式不需要（YAGNI）。
- **透明度**：兜底生效 → 一次性可见注记（照 TriModel relayNote 形·如「已切换直连兜底 <model>」）+ loop_end/usage journal 记 `directFallback:true`（模型名非密）；**不静默**。
- **可探**：`directFallbackStatus()` → `{enabled, configured, lastUsedAt, lastError}` 入 healthz / domain identity；冒烟探针可选（非默认·防耗 token）。

### 1.3 与增补十六 / 温档切模型的关系

- fallback 模型独立于默认模型（独立配置字段）；改默认模型后的历史兼容风险照 R27（跨协议切换走 COO 排程核在途）。兜底只管 OpenAI 形通道·**不做 Anthropic 协议翻译**（CEO：「讲本地化也有人听得懂」）。

### 1.4 工作量

- 模块 + SSE 解析 + 错误分类 + 测试（mock 端点：含 tool_calls/usage/error 分类）+ loop 挂钩 + status 探针 ≈ **0.5–1 人日**。

### 1.5 风险（R29–R31）

- **R29 兜底掩盖故障**：兜底成功后必须留痕（journal + 注记）+ 计入 usageSummary（CFO 成本对表看得见）；不静默。
- **R30 兜底配置散**：只从快照或 env 一处来·不硬编码（兜底三律）。
- **R31 双写/双跑**：零输出守卫必须严（已出 delta 绝不切）。

## 二 · ② TriModel 库→服务评估

### 2.1 现状（as-is）

- 每席进程 `import trimodel`（agent-core 的 dependency = `file:../../../TriModel`）；`readConfig()` 读 process.env（config.ts:65）；**dotenv 在 import 时读 TriModel/.env**（每进程一次）。
- 现役 TriModel 已有两块服务面：**3333 配置面**（/v1/models·/v1/config/keys·policy·cards pull）· **3334 Anthropic 改写代理**（给 Claude Code 用·仅 /v1/messages）——**无 OpenAI-wire 的 chat 网关**（业务流量现为席进程直连 provider）。

### 2.2 资源实测（2026-12-22 · dev 机 · node v22.21.1 · process.memoryUsage().rss）

| 测点 | 测次 1 | 测次 2 |
|---|---|---|
| node baseline | 35.2MB | 35.3MB |
| + import trimodel（dist） | 40.3MB（**+5.1MB**） | 43.3MB（**+8.0MB**） |
| + createModelClient() | 40.4MB（+0.1MB） | 43.9MB（+0.6MB） |

- 每席库增量 **≈5–8MB** → 15 进程 ≈ **75–120MB**；单服务进程（node+库）≈ **40–44MB** → **净省 ≈35–80MB/机**（7.5GB 机 ≈0.5–1%；对每席 100–190MB 的席位主体 ≈3–5%）。**「更省资源」收益有限。**

### 2.3 服务化方案（若做·设计提案）

- **形态**：本机 `trimodel-gateway`（127.0.0.1:3335 候选·或 3334 新开 OpenAI 路由·**双端口隔离铁律不改 3333**）：`POST /v1/chat/completions`（OpenAI wire·SSE 透传）或 `POST /internal/v1/model/stream`（StreamEvent SSE）。单进程持 config/key/policy/relay 状态；席只发 HTTP。
- **收益**：① 配置/键/策略一处持——**key 不进 14 席**（安全面加分）；② relay 冷却/换棒台账全局一份（现 per-process 分散 15 份）；③ 集中观测/限流；④ 内存净省 ≈35–80MB。
- **代价**：① **单点故障**（服务挂→15 席全断）→ 必须配 ① 直连兜底；② 流式透传复杂度（SSE 逐帧·取消/超时/背压/断线传播）；③ 新增进程/端口/部署监控（systemd/schtasks 看护）；④ 工作量 **≈2–4 人日**（OpenAI-wire 网关 + 鉴权 + 透传 + 测试）；⑤ 与增补十六衔接：席位 contract 不变·model-config 读面可留（或由服务一处持配置后域 daemon 退为 health/读面）。

### 2.4 裁定建议（分期）

- **试点期：不做库→服务**——理由：省资源有限（实测）·试点首验是统一 THC 形态（15 进程）·切忌加新 SPOF/透传面；库形态已薄。
- **先做 ① 直连兜底**（让「TriModel 挂」不再等于「席不可用」）——同时是将来服务化的前提。
- **Phase 2 候选项**（试点后·门槛三）：a) 15 进程内存实测（含 TriModel 占比）确认压力；b) 集中管控需求（限流/换棒/审计）显著；c) ① 已落。任一触发 → 按 §2.3 立项（≈2–4 人日）。

## 三 · 工作量汇总

- ① 直连兜底：**≈0.5–1 人日**（试点窗口可做·不阻现批）。
- ② 库→服务：**≈2–4 人日**（Phase 2 候选·本轮不建议）。

## 四 · 候确认 / 候裁（技术面提案）

1. ① 兜底触发判据与配置键名照 §1.2（落码前 FSD 按此·接口名/键名可四方对表）。
2. ② 库→服务：CTO 面意见=试点期不做·Phase 2 候观察窗按实测再评；若 CEO 要求即做 → 按 §2.3 估 2–4 人日。

## 使用依据

- CEO 2026-12-22 晚口谕 增补十八 dd68c9c8e（BOD §1080 aa20e965a·转 COS bd8d5fda）
- 实测：dev 机 node v22.21.1 RSS：node 35.2/35.3MB → +trimodel 40.3/43.3MB → +createModelClient 40.4/43.9MB（2026-12-22T12:53–12:54Z）
- 代码实锚：agent-core `src/loop.ts:18`（import trimodel）· `:319`（createModelClient()）· streamChat（modelClient.stream）· TriModel `src/types.ts`（Message/StreamEvent/ToolDefinition OpenAI 形）· `src/client.ts:419/563`（streamWithChain / stream·relay 换棒）· `src/relay.ts`（LG-006 换棒·冷却窗）· `src/config.ts:65`（readConfig）· `src/index.ts:42`（createModelClient）· `src/server.ts:21`（3333 配置面）· `src/proxy-server.ts`（3334 Anthropic 改写代理）· TriRLC `src/config/key-cache.ts`（tier1/2/3 降级梯·24h 过期 + stale 宽限）· TriModel `src/api/config-cards.ts`（view=pull 载荷）
- 关联：增补十六/十七（model-config 读面·温档）· 增补四 · 增补十二（15 进程）· 增补十三/十四/十五 · DEM-058（每席模型配置·待审）· 合流 v3 5f8e45e20
