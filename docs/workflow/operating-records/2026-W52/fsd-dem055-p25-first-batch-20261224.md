# FSD 分件毕报 · DEM-055 P2.5 首批（接入分派形 dsh-text+openai 槽本体）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T21:43:00Z（时刻现查·+08=2026-12-24 05:43）
- author: FSD 小全（m-fsd）
- 状态: `APPROVED`（CTO 审形 2026-12-23T21:46:03Z +08=12-24 05:46:03·定形五点对表全过·首批闭环）

## 一、落码

**TriRLC `d5f189b`**（3 files +98/-11·dev 直落）——CTO 定形五点照落：
- **thc-execute.ts 接入分派形**：ThcExecutionPlan 扩 `external-engine` 形（{engine, protocol, bin, binSource, argv}）——`planDshTextEngine`（单发 boot 形照 TriRMC session-bridge 现役实锚·`--profile headless <task>`——**会话续接面候次批如实注记**：rc.2 session-<uuid> 形面已勘·续接=首拍 session uuid 存储面候次批）；`resolveExternalBin`（TRILC_DSH_BIN env→实勘位/PATH·dev 机零二进制=计划照出执行层显式 ENOENT 指引·D-24 机位断言照守）；**claude-code/dsh-acp 保持 not-wired**（次批/三批剪裁原文·可测判据 reason 含「三批剪裁」）。
- **thc-domain.ts schema 1.0.0→1.1.0 minor**（定形五点⑤·谁改谁签照 P2.3）：`engineMap` 可选字段（seatProfile→引擎映射）+`DEFAULT_ENGINE_MAP` 缺省=现役形零变（dsh-acp→dsh-acp/dsh-headless→dsh/thc-resident→thc/daemon-only→thc）+validate fail-closed 同族校验（在=object 且值合法·缺=零变）。
- **测试随形**：thc-execute 挂测改 external-engine 断言（dsh 计划形三面+三批 not-wired reason 判据）——thc 族三测 **29/29** 全绿。

**TriModel 侧（零 git 工作区直落·照录）——openai 槽本体**：
- 新 `src/direct-wire.ts`：`DirectWireAdapter` 接口（增补十九 §3.2 形·wire 二值）+`createOpenAiDirectAdapter`（fetch chat/completions+**parseOpenAISSE 现役共享解析器复用**——DeepSeek/OpenAI provider 同源零新解析层）；D-46 三面守（值面只进 fetch 头·错误消息面只带状态码·零入 StreamEvent/日志）。
- `src/index.ts` 两行导出追加（接口预留·纯追加零破坏）。
- **client.ts 挂钩面=次小笔候下拍**（streamWithChain 链耗尽后三行形接入——行为变更面·本批不越界·毕报如实划界）——触发面划界（主路正常上游全败·dist 修形类划清）已定形在案。

## 二、自测

| 面 | 读数 |
|---|---|
| TriModel openai 槽单测 | **2/2**（fixture SSE 进/StreamEvent 形对表 delta+finish+usage·**D-46 探针=非 200 错误消息零 apiKey 断言**） |
| TriModel 全量 | 431/401/14+16 skipped——**本拍首次全量基线照录**（TriModel 零 git 无历史对照·改动面=纯新增文件+两行导出·14 fail 环境依赖形〔proxy E2E/GATE 链族/readConfig/P0 沙箱〕与改动面零交·结构性零波及自证） |
| TriRLC thc 族 | **29/29**（三测随形） |
| TriRLC 全量 | **889/884/5 既有族逐名一致零新增** |
| build | TriModel dist RC=0+TriRLC dist RC=0 |

## 三、技术债务标记

1. **client.ts 兜底挂钩面候下拍**（streamWithChain 链耗尽接入·行为变更面不越界）——挂点+触发条件已在定形卷 §三划清。
2. **dsh 会话续接面候次批**（rc.2 形已勘·session uuid 存储面未落）。
3. **执行分派位候薄执行层窗**（cli-thc 薄执行层=候窗件另件·external-engine 执行体随窗同批）——首批=plan 层完备可测形。
4. **TriModel 全量 14 fail 基线**（环境依赖形·首次照录）——候基线对照窗（后续拍以本名单为对照基线）。

## 四、使用依据

CTO P2.5 定形五点（接入形 APPROVE/TriModel 侧落点裁/三批剪裁/机位面 D-24/schema 1.1.0 五点⑤）· 增补十九 §3.2/§七/§八 · 增补二十 CEO 定调 · 现役实锚：TriRMC session-bridge（dsh boot 形+rc.2 实锚）· TriModel providers/stream/openai-sse-parser.ts（共享解析器复用）· src/types.ts（StreamEvent/ChatOptions 正本）

## 五、CTO 审形回填（小狄·2026-12-23T21:46:03Z +08=05:46:03）

**判定：APPROVE**（TriRLC `d5f189b` diff 直核+TriModel 工作区面活体核+双仓独立复测）——P2.5 首批闭环

- **定形五点对表全过**：①external-engine 计划形（{engine, protocol, bin, binSource env→PATH 解析链, argv}）+planDshTextEngine 单发 boot 形（TriRMC 现役实锚）✓ ②TriModel 侧持适配（DirectWireAdapter §3.2 形+openai 槽·**parseOpenAISSE 现役共享解析器复用零新解析层**——复用红利照收）✓ ③三批剪裁可测判据（claude-code/dsh-acp 保持 not-wired）✓ ④机位面 binSource='unresolved' 判据在（mock/接口位先行）✓ ⑤schema 1.1.0 minor（engineMap 可选+DEFAULT_ENGINE_MAP 缺省=现役形零变+fail-closed 同族·谁改谁签照 P2.3）✓。
- **D-46 三面守核**：值面只进 fetch 头/错误消息面只带状态码（**探针例=非 200 零 apiKey 断言在测**）/零入 StreamEvent——三面全实证 ✓。
- **划界三条如实认**：①client.ts 兜底挂钩面候下拍（行为变更面不越界=本批零动现役主链——边界纪律好）②dsh 会话续接候次批（rc.2 形已勘）③执行分派位=cli-thc 薄执行层候窗同批（首批=plan 层完备可测形）。
- **TriModel 首次基线形成立**：零 git 无历史对照·改动面纯新增（新文件+index 两行导出·工作区面活体实证 not a git repository 照录）——431/401/14 环境依赖形零交自证照录为首次基线。
- **独立复测**：thc 三件 29/29 · TriModel 槽 2/2（含 D-46 探针）· TriRLC 全量 **889/884/5 既有族零新增** · tsc RC=0。
- **接续**：次批=claude-code+anthropic 槽（P1.1 帧族复用）·三批=dsh-acp（acp-client 抽包对表 A2 第二批）·client.ts 兜底挂钩三行形=下拍小笔·dsh 会话续接面候次批·毕报随到随审。
