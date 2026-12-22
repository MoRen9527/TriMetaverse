# CTO 面设计卷 · DEM-055 增补十九：per-seat 异构 wire 型模型 — 设计预留（技术面定形）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/cto-dem055-amend19-per-seat-heterogeneous-wire-design-20261222.md
- syncMode: 待审期设计卷（池条附件位·D-116·批前零动工·不开工）；CTO 技术面
- lastSyncedAt: 2026-12-22T13:05:36Z（+08=21:05·date 现查原值）
- 依据: CEO 2026-12-22 晚口谕 增补十九 412632663（BOD §1084 fd3574c0e·转 COS 0da28566）——裁 3 条「同意四席建议·进 055·不开工」+ 设计要求「别忘了我们最终要支持每席不同 wire 型模型的哈，设计上要考虑未来」
- 域界: 技术面设计预留（per-seat 异构 wire 形·全四件设计接点·不开工）
- 前置: 增补十六/十七（model-config 读面·温档）· 增补十八评估卷 373749fd0 · 中期协议路由显式化 1c261790b（wire-protocol.ts）· DEM-058（每席模型配置·待审）
- 增补二十 修订: CEO 定调（增补二十 07dd0e8c2·BOD §1087）——长期 THC 直发关闭（不立项）· 兜底线=1–2 条（Anthropic wire + OpenAI wire 各一）· 不触发兜底主路照走 TriModel（见 §七）
- 增补二十一 修订: CEO 注（增补二十一 d75534afc）——各席异构 wire+模型也可以由 TriModel 来做（承载方可选·真源不变·见 §八）

## 〇 · 一句话

per-seat 异构 wire = **席级 profile 叠加**：域级默认快照之上，每席可叠 `{model, wire, baseUrl, keyRef, fallback}` 一组字段；四件设计（model-config 读面 · 直连兜底 · 协议显式路由 · 未来网关服务）统一按「**wire 中立 + 席级解析**」预留接口——**试点只落 openai 型**（增补十八①），anthropic 型只留 adapter 位。

## 一 · 定义（「每席不同 wire 型模型」）

- wire 型 = `WireProtocol` 二值：`openai` | `anthropic`（TriModel src/wire-protocol.ts:15）。
- 例：席 A 用 deepseek OpenAI-wire；席 B 用 anthropic-wire 模型（GLM anthropic 兼容端点 / anthropic 官方）——同一域 15 进程并存，每条调用路径（请求组装·流解析·tool_calls 形·usage 映射）按席的 wire 分路。
- 现役基础已备：`Message/ToolDefinition/StreamEvent` 是 OpenAI 形（src/types.ts）；`wire-protocol.ts` 三优先级（显式 protocol > 地址推断 > provider 内置缺省·:111 resolveWireProtocol）；`createModelClient(partialConfig)` 支持 6 枚 provider 显式 protocol 键（config.ts envWireProtocol）与 endpoint 覆写。**缺的是「席级」这一层**。

## 二 · 数据形：席级 profile（预留 schema·非开工）

```
seatModelProfile = {
  seat: "<seat>",
  model: "<模型>",                 // 席级 model
  wire?: "openai" | "anthropic",   // 席级显式 wire（= 协议路由显式化的席级 protocol 字段）
  baseUrl?: "<endpoint>",
  keyRef?: "<key 引用名·值不入卷>",
  fallback?: { enabled, wire: "openai"|"anthropic", baseUrl, model, keyRef, timeoutMs }
}
```

- 载位：席位卡 `seats-rlocal.json` 席条目（DEM-058 提案载位·**待审·不预裁**）；无席级字段 = 用域级默认快照。
- 统一优先级：**席级显式 > 域级显式 > 地址推断 > provider 内置缺省**——在 wire-protocol.ts 现有三级上加「席级」一层（resolveWireProtocol 纯函数签名不变·输入加席级结果）。

## 三 · 四件设计的预留点（逐件）

### 3.1 model-config 读面（增补十六·已确认接口）

- 读面加 **seat 参数**：`GET /internal/v1/domain/model-config?seat=<seat>&since=<ver>` → 返该席 **effective 快照**（= 域级快照 + 席级 overlay 合并后）。
- configVersion = **effective 版本**（含 overlay 的哈希·非密字段）；同席版本变才换快照；席心跳 `configVersion` 即 effective 版本·drifted 探针照旧（domainVersion vs 各席 version）。
- 未传 seat → 返域级默认（向后兼容·试点 14 席同默认·行为零变）。
- 热/温/冷三档表不变：模型默认=温档（每席各自默认）；wire / 协议 / 端点 / key=热档。

### 3.2 直连兜底（增补十八 §1.2·已裁试点期即落）

- fallback 配置结构按 **两条 wire 兜底槽**定形（增补二十）：`fallback: { openai?: {enabled, baseUrl, model, keyRef, timeoutMs}, anthropic?: {enabled, baseUrl, model, keyRef, timeoutMs} }`——**wire 兜底各至多一条（1–2 条足矣）**；缺省 wire=openai（增补十八原话「OpenAI 型 + 模型 key」）；**长期 THC 直发选项关闭（不立项）**。
- `DirectWireAdapter = { wire, chatStream(request) → AsyncGenerator<StreamEvent> }`——**两条 wire 位**：`openai`（OpenAI 型直调）+ `anthropic`（anthropic Messages 形翻译 + anthropic SSE 解析→StreamEvent）·两者=兜底线（增补二十定调）。
- **席级 fallback**：fallback 块可放席级 profile（每席自己的兜底端点/模型/键）；无席级→域级默认；未配→不兜（fail-closed）。
- **允许异构 wire 兜底**（例：主路 anthropic-wire 挂 → 兜底走 openai-wire 直连）——这是「每席异构 wire」要顾的未来形。

### 3.3 协议路由显式化（1c261790b·wire-protocol.ts）

- 现有三级：显式 protocol 字段 > 地址推断 > provider 内置缺省。
- 预留：**席级显式 protocol 字段**进入同一 resolveWireProtocol 输入（最高优先）；现役 6 枚 `TRIMODEL_*_PROTOCOL` env 键=域级默认（不改）；席级字段沿席位卡 profile 走。
- `PROVIDER_BUILTIN_WIRE` 缺省表不变；席级 wire 只决定「走哪个 provider 的 wire 形」，不改 provider 名单。

### 3.4 （未来）TriModel 网关服务（Phase 2 候）

- 若起 gateway：请求体带 `seat` 标识 → 网关按该席 effective profile 解析 wire（adapter 路由）→ 席内无需预选 wire；
- CPO 案 A（配置面服务化先行）同样要求 model-config 读面支持 seat 参数——与 §3.1 一致。

## 四 · 试点范围（不开工·落码时只做这些）

- 兜底线=1–2 条（增补二十）：OpenAI wire 兜底 + Anthropic wire 兜底各至多一条；增补十八① 的 OpenAI 型线照旧为第一落点（≈0.5–1 人日）；anthropic-wire adapter 为第二条兜底线（+≈0.5–1 人日·落码窗候批后按树）；**长期 THC 直发不立项**。
- per-seat profile 仅预留 schema + `?seat=` 参数（域级默认下 14 席同值·不改行为）；DEM-058 每席字段校验/落位=待审（不预裁·只留位）。

## 五 · 风险（R32–R34）

- **R32 席级覆写与「单一真源」**：席级字段=消费者侧选择/引用（keyRef），不是第二真源——值仍出卡/配置面 → 不双写。
- **R33 异构 wire 的 usage/计量一致**（CFO 面）：usage 映射按 wire 不同（anthropic usage 的 cache 列现未解析）→ usage journal 记 `wire` 字段；cache 列补载与 R1 挂账同窗。
- **R34 温档边界**：席级 model 各不同 → 「下一轮生效」逐席按各自 effective version 判定。

## 六 · 同步点

- 本卷 = 增补十九 设计要求的技术面定形（设计预留·不开工）。
- 增补十八 评估卷 373749fd0 §1.2 的 fallback schema 加 `wire` 字段（照本卷 §3.2 为准）。
- 与 DEM-058 边界：DEM-058 每席字段落位/校验 = 待审（不预裁）——本卷仅预留接口形。

## 七 · CEO 定调记录（增补二十 07dd0e8c2·2026-12-22T13:17:39Z 现查落记）

- CEO 原话：「长期THC直发已经没必要了，有1-2两条（一个Anthropic+一个openai wire兜底）足矣，不触发兜底就用TriModel很方便。」（增补二十 07dd0e8c2·BOD §1087 ca2b759c9）
- 三点对表：① **长期 THC 直发选项关闭**（无必要·不立项）；② **兜底线=1–2 条**：Anthropic wire 兜底一条 + OpenAI wire 兜底一条（DirectWireAdapter 两条 wire 位·§3.2）；③ **不触发兜底时主路照走 TriModel**。
- 与增补十八① / 增补十九 对表：兜底直发线=anthropic + openai 两条（wire 兜底各一）；其余设计预留不变；**不开工（D-116 不变）**。

## 八 · TriModel 侧承载 per-seat 异构 wire+模型（增补二十一 d75534afc·2026-12-22T13:18:58Z 现查落记）

- CEO 注：「各席异构wire+模型也可以有TriModel来做，记入055」——per-seat 异构 wire+模型**也可以由 TriModel 承载/实现**（非只能 THC 侧）；真源=TriModel 配置层（增补十六 单一真源）照旧。
- 技术面预留（**承载方可选·真源单点不变**）：
  1. **TriModel 配置层（真源）·席级 profile 承载位**（两候选取一·候窗定）：a) 卡 v4 增新实体 `seat_profiles: { <seat>: { model?, wire?, base_url?, entry_id?, fallback? } }`（schema 增量）；b) 现成 `local_config.items`（Record<string,string>）约定键形（如 `seat.<seat>.model` / `seat.<seat>.wire`）——零 schema 变动。
  2. **TriModel 解析面**：`GET /v1/config/seat-profile?face=<face>&seat=<seat>`（或 cards pull 载荷加 `seat_profiles` 字段）→ 该席 effective profile（model·wire·baseUrl·entryId/keyRef）；解析优先级：**席级 profile > 域级卡策略（strategy/default_model）> env 缺省**。
  3. **TriModel 库按席 resolve**：`createModelClient({ seat })`（或 `createModelClientForSeat(seat)`）——库内把席级 profile 折进 partialConfig（含 protocol 显式键·wire-protocol resolveWireProtocol 的席级层）→ 席进程内零自造。
  4. **与域 daemon model-config 读面（增补十六）关系**：读面 `?seat=` 的 effective 快照 = 直读 TriModel 解析面结果（域 daemon 透传/缓存·**不自造席级语义**）——两家共用一份解析·**不双源**；configVersion 同源哈希。
  5. **网关服务（Phase 2 候）**：request 带 seat → TriModel 侧按 seat profile 解析 wire adapter 路由（与 §3.4 一致）。
- 边界：§二「席级 profile 叠加」数据形不变——承载位可变（THC 域 daemon 读面 / TriModel 侧）；统一优先级不变（席级显式 > 域级显式 > 地址推断 > provider 缺省）；DEM-058 待审不预裁；**不开工（D-116）**。

## 使用依据

- CEO 2026-12-22 晚口谕 增补二十一 d75534afc · 增补二十 07dd0e8c2（BOD §1087 ca2b759c9）· 增补十九 412632663（BOD §1084 fd3574c0e·转 COS 0da28566）
- 增补十八 dd68c9c8e／汇合卷 541149353／CTO 评估卷 373749fd0
- 增补十六 449b86132／汇合卷 7b7927feb／增补十七 708a8155f
- 代码实锚：TriModel src/wire-protocol.ts:15/28/111（WireProtocol / PROVIDER_BUILTIN_WIRE / resolveWireProtocol）· src/config.ts（envWireProtocol 6 枚显式 protocol env）· src/index.ts:42（createModelClient partial）· src/types.ts（Message OpenAI 形）· agent-core src/loop.ts:18/319
- DEM-058（每席模型配置·待审）· 中期协议路由显式化 1c261790b · 席位卡 seats-rlocal.json
