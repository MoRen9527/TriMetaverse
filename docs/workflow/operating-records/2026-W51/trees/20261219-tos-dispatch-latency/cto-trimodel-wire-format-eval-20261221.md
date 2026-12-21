# CTO 评估卷 · TriModel 配置决定 wire 格式→THC 直发 Anthropic 形（CEO 令·18:00 后评估）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/
- syncMode: 落卷即正身·结论回 COS 台账
- lastSyncedAt: 2026-12-21T10:04:56Z（date 现查原值整串粘贴）

## CEO 令四要点（照录）

① TriModel 是配置——配了模型请求地址（例 https://api.deepseek.com/anthropic）就决定该模型消息必须是 Anthropic 格式；
② 该配置在 THC 也应生效——THC 有两种发消息的格式，配 Anthropic 就直发 Anthropic 格式请求；
③ TriModel 层转换可干掉（本来也不需要 TriModel 做中转）；
④ 18 点后交 CTO 评估。

## 勘定面（活体直读实锚）

- **TriModel 现状**：config.ts 的每个 provider 有独立 baseUrl（deepseekAnthropicBaseUrl=api.deepseek.com/anthropic·glmAnthropicBaseUrl=open.bigmodel.cn/api/anthropic·deepseekBaseUrl=api.deepseek.com/v1 等）——**provider 名决定走哪个实现**（deepseek-anthropic class=内部 Message[]→Anthropic blocks 转换在 class 内部：systemMessages 提取/assistant tool_calls→tool_use blocks/tool role→user tool_result blocks）；client.ts buildRegistry 按 provider 名注册路由。
- **THC 现状**：agent-core loop.ts 消费 trimodel ModelClient.stream()（内部统一 Message 形 OpenAI-ish：role/content/tool_calls）——THC 现役不直接构造 wire 请求（转换/SSE 全在 TriModel 层：providers/stream/anthropic-sse-parser.ts + openai-sse-parser.ts 已存在）。
- **r-cos ①件关联**：DS 422 missing field content 真凶=转换层内 tool_calls→blocks serde 缺面（r-cos 三件①·FSD 修形在途=在 deepseek-anthropic.js 内补投影）——**即转换层的 bug 面实例**。
- **TriModel 还承担**：fallback 链/额度接力（TRIMODEL_FALLBACK_CHAIN·模型@账号粒度）、relay 冷却、token stats、key-source——「干掉 TriModel」≠「删库」而是「转换层 simplify」。

## 评估结论（三问答）

### ① 方向判断：**CEO 构想方向正确·可行**——「配置（endpoint）决定 wire 格式」=协议路由原则（endpoint 是 Anthropic-compatible 就必须 Anthropic 形·这是 endpoint 的事实约束非偏好）。现状「provider 名决定」与「地址决定」本质同源（provider 名=地址绑定）。把「地址→协议形」显式化为配置驱动=正形演进。

### ② 「转换层可干掉」的准确表述：**转换责任上移（TriModel→THC）·非消失**——THC 直发 Anthropic 形就必须自己构造 Anthropic 请求体（messages blocks 形/tool_use/tool_result）+ SSE 解析（anthropic-sse-parser 可搬/可共享）——**同一段 serde 逻辑换主人**。真正的收益=「一层不两处各持一套转换」而非「零转换」。**且交叉面风险**：TriModel 的 fallback 链（跨 provider：anthropic↔openai 形切换）若转换上移→THC 需按每次 fallback 节点切形（形切换复杂度上移）——**转换集中在一层（现状）= fallback 跨形天然处理；转换上移=每席自持多形处理**。

### ③ 建议形（分阶段·不推翻现状）：
- **短期（现在）**：现状维持 + r-cos ①件在 TriModel 转换层内修完即通（FSD 修形在途）——转换层 bug 修在转换层=正确归属。
- **中期（候窗）**：**协议路由显式化**=config 增「按 endpoint 推断 wire 形」逻辑（地址含 /anthropic→anthropic 形）或显式 protocol 字段——TriModel 内 provider 名择形→协议择形的配置面精化（不搬层·低成本收 CEO 原则）。
- **长期（评估价值）**：若 THC 确需直发 Anthropic 形（如去 TriModel 中间依赖·per-seat 轻量化）→ THC 侧 protocol 分支（anthropic 请求体构造+SSE 解析）+ fallback 跨形策略设计——**中件级工时·候 CEO 裁后立项**。
- **反面提醒（技术诚实）**：立刻「干掉 TriModel 转换层」不推荐——①r-cos ①件修形在途（立刻改形打架）②fallback 链跨形复杂度上移 ③TriModel 还担 key-source/relay/token stats（不是纯转换层）——「不需要 TriModel 做中转」的诉求若=「去中间层降依赖」=长期方向可立项，若=「转换 bug 烦」=①件修完即止。

## 结论行（回 COS 台账用）

CEO 构想方向正确（配置决定 wire 格式=协议路由原则）·可行；「转换层可干掉」准确形=转换责任上移非消失（THC 要自持 anthropic 请求构造+SSE 解析+fallback 跨形）——建议短期现状维持+①件在转换层修完即通·中期协议路由显式化（config 地址推断/显式 protocol 字段·低成本）·长期 THC 直发立项候 CEO 裁（中件级）. 立刻干掉转换层不推荐（三点理由在卷）。

## 使用依据

- CEO 令（COS 转办 c232d5865·18:00 后评估·BOD §843）
- TriModel src/config.ts 全读+client.ts buildRegistry+providers/deepseek-anthropic.ts 头段（serde 转换实锚）+agent-core/loop.ts（ModelClient.stream 消费面）
- r-cos 三件①DS 兼容面适配（FSD 修形在途·75046a091 分工裁）
