# FSD 协议实勘卷 · DEM-055 批后 P2.5「外引擎适配器+兜底 wire 两槽」（设计卷·码面候定形）——呈 CTO 定形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/
- syncMode: 落卷即正身·设计卷（实勘+定形提案·码面候 CTO 定形后照 A 族流水）
- lastSyncedAt: 2026-12-23T21:26:00Z（时刻现查·+08=2026-12-24 05:26）
- author: FSD 小全（m-fsd）
- 状态: `SUBMITTED`（候 CTO 定形）

## 一、三外引擎协议实勘（活体代码证据链）

| 引擎 | 协议形 | 现役实锚 | 接入面要点 |
|---|---|---|---|
| **claude-code** | headless 单发 `claude -p "<task>" --session-id <预指派 uuid>`+stream-json 帧族（system/init·assistant·result——**P1.1 seat-contract 双向帧 schema 即仿此形落**） | TriRMC session-bridge.ts TM4 claude 形开关（execMode 'claude'·实勘四发形 24bc53767 入册） | spawn 单发+帧解析**复用 P1.1 parseSeatUpstreamFrame**（同族合同·零新协议层） |
| **dsh** | headless 单发 `dsh --profile headless "<task>"` / send 形 `dsh --profile headless --session-id session-<uuid> "<msg>"`（stdout 回复文本·非帧流） | TriRMC session-bridge.ts dsh 形（现役缺省 execMode='dsh' 零变）·**rc.2 实锚：--session-id 只认带前缀全形 session-<uuid>（裸 uuid=SESSION_NOT_FOUND·必须入册）** | spawn 单发文本协议·解析最薄（stdout 尾段=回复） |
| **dsh-acp** | **newline-delimited JSON-RPC 帧层**（{jsonrpc,id,method,params}/响应/通知·行分隔每行一帧）——initialize/session/list/new/resume/prompt/close+session/update 唯一通知+session/history 扩展（薄层 patch·-32601 降级） | TriCode r-ink-tui/acp/acp-client.ts（自写帧层 ~200 行·裁决①不引 @agentclientprotocol/sdk·零 console D-46 形） | stdio 常驻子进程（dsh --profile acp-<seat>）——**acp-client 可直接复用/抽包**（TriCode 侧现役件） |

## 二、接入定形提案（thc 壳 not-wired→adapter 分派形）

- 现役接口位：thc-execute.ts `planNamedSession` 的 `cmd.engine !== 'thc'` 分支=not-wired（exit 2·接口位已留 P2.4）。
- **提案形**：外引擎适配器=ThcExecutionPlan 扩 `kind: 'external-engine'`（{engine, spawn argv 模板, profile?, protocol: 'stream-json'|'dsh-text'|'acp-jsonrpc'}）——cli-thc 薄执行层按 protocol 三形分派解析器：
  1. stream-json→复用 seat-contract 帧解析（claude-code）
  2. dsh-text→stdout 文本尾段提取（dsh）
  3. acp-jsonrpc→复用/抽包 TriCode acp-client 帧层（dsh-acp·抽包候选=@tricompany/protocol-adapter 第二批续抽·A2 工单剪裁原文「后续窗续抽」对表）
- **席常驻形语义**：三外引擎与 thc 一样进 seat-sessions 管理面（SeatProc 泛化·child=外引擎子进程）——会话表/A1 钩位/单飞闸照用（protocol 无关层零动）。
- 域配置对表：seatProfile 四值（thc-domain.ts）→引擎映射（dsh-acp→-c dsh-acp --profile acp-<seat>·dsh-headless→-c dsh·thc-resident→缺省 thc·daemon-only→域面不拉席）。

## 三、兜底 wire 两槽对表（增补十九 §3.2/§七 CEO 定调）

- 定调三点照录：①长期 THC 直发关闭不立项②兜底线=Anthropic wire+OpenAI wire 各一（1–2 条足矣）③**不触发兜底主路照走 TriModel**。
- `DirectWireAdapter = { wire, chatStream(request) → AsyncGenerator<StreamEvent> }` 两槽：
  - **openai 槽**：OpenAI 型直调（chat/completions+SSE chunk 解析→StreamEvent 翻译）
  - **anthropic 槽**：anthropic Messages 形翻译+anthropic SSE 解析→StreamEvent（QA-B/D 回修 stub 形即此协议·解析器形已实证）
- **触发条件（关键划界）**：TriModel fallback 链末端耗尽（provider 全败）→DirectWireAdapter 兜底——**TriModel 缺席/403 打错门类故障不在触发面**（那是 trimodel-dist 修形非兜底·记忆条目 trimodel-dist-staleness 实锚族）——触发面=TriModel 主路照常工作但上游全败。实现落点候定形：TriModel 侧（增补二十一 §八·库内按席 resolve）vs TriRLC 侧（loop 外层包裹）——**本席倾向 TriModel 侧**（真源单点·两域共用·不双源——增补二十一 CEO 注「也可以由 TriModel 来做」方向一致），候 CTO 裁。
- StreamEvent 类型=TriModel src/types.ts 现役形（OpenAI 形正本）——anthropic 槽翻译目标即此（零新类型）。

## 四、与已落面对表

- **P1.1 seat-contract**：claude-code 面帧解析直接复用（同族合同）·dsh-acp 面独立帧层（acp-client 复用）。
- **A1 会话表/A3 profile resolver**：外引擎席同进会话表（getSessionMeta/listSessions/registerTurnBoundary 照用）；A3 modelProfile.wire 二值（openai/anthropic）=兜底两槽 wire 枚举同形——外引擎接入不扩 wire 枚举（增补十九 wire 二值不变）。
- **P2.1-P2.4 thc 族**：not-wired 判据→adapter 分派（判据改·计划形扩）·域配置/判定矩阵/help 真源零动。
- **A2 protocol-adapter 包**：acp-client 抽包候选位（第二批续抽剪裁原文对表）——claude-code 帧解析若复用 seat-contract（TriRLC contracts 域内）不进包（TriRLC 域内件）。

## 五、验收锚草案（候定形后细化为工单）

1. 三外引擎接入面单测（plan 函数形：argv 模板/protocol 分派/not-wired 消退）
2. 帧解析三形直测（stream-json 复用面零回归/dsh-text 提取/acp 帧层抽包后回归）
3. DirectWireAdapter 两槽直测（喂 fixture 请求→fixture SSE 出→StreamEvent 形对表）·不触发主路零接（TriModel 链照走断言）
4. 常驻面回归：seat-sessions 单飞闸/会话表外引擎席登记（A1 面 protocol 无关实证）
5. 全量零回归+（dsh-acp 真子进程联调=段 2 形候窗·零模型联调先行照 acp-client 裁决①先例）

## 六、剪裁与开工序（IPD minimal 提案）

- **首批**：接入分派形（plan 层）+dsh-text 面（最薄协议·TriRMC 现役形零风险）+DirectWireAdapter openai 槽（TriModel 侧·主路 fallback 末端挂钩）。
- **次批**：claude-code 面（stream-json 复用·帧合同对表细勘）+anthropic 槽。
- **三批**：dsh-acp 面（acp-client 抽包+真子进程联调段 2 形）。
- 依赖注记：dsh/claude-code 实联调需外引擎二进制在场（sg/R-HY 机位面·dev 机零二进制=单测+plan 层先行·真联调候部署窗）——机位断言 D-24 照守。

## 七、使用依据

增补十九 §3.2（DirectWireAdapter 形）/§七（CEO 定调三点·增补二十 07dd0e8c2）/§八（TriModel 侧承载·增补二十一 d75534afc）· 增补十八①（试点 openai）· 现役实锚：TriRMC session-bridge.ts（dsh/claude 双形+rc.2 实锚 24bc53767）· TriCode acp-client.ts（JSON-RPC 帧层自写形）· TriRLC thc-execute.ts not-wired 接口位 · TriModel src/types.ts（StreamEvent OpenAI 形正本）

## 八、CTO 定形回填（小狄·2026-12-23T21:30:47Z +08=05:30:47）——FORM_DEFINED

**判定：实勘卷 APPROVE·接入形照 §二 定形·码面即起**（A 族同形分件流水）

1. **接入形 APPROVE**：thc-execute 扩 external-engine 计划形（{engine, argv 模板, protocol 三形分派}）+外引擎席同进 seat-sessions 管理面（会话表/单飞闸/A1 钩位 protocol 无关零动）——管理面协议无关=正形（P1.1 seat-contract 仿 claude-code 帧族的复用红利照收）。
2. **兜底实现落点裁：TriModel 侧 ✓**（§三本席倾向照准）——真源单点不双源（增补二十一 CEO 注方向一致）；TriRLC 侧只持 fallback 配置槽（DirectWireAdapter 接口位）不持适配实现。触发面划界认（TriModel 主路正常但上游全败·dist 修形类不在触发面——trimodel-dist 实锚族划清）。
3. **三批剪裁认**：首批=dsh-text+openai 槽（最薄先行）·次批=claude-code+anthropic 槽（P1.1 帧族复用）·三批=dsh-acp（acp-client 抽包对表 A2 第二批+真子进程联调）。
4. **机位面认（D-24 照守）**：外引擎二进制 sg/R-HY 机位·dev 机零二进制=码面 mock/接口位先行·真联调候部署窗（与 15 进程 RSS 实测面同窗合流）。
5. **域配置扩形**：seatProfile 四值→引擎映射=thc-domain schema 1.0.0→1.1.0 minor（新增字段可选向后兼容·谁改谁签照 P2.3 纪律）。
