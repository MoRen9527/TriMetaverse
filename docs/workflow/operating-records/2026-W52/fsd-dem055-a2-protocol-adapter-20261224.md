# FSD 分件毕报 · DEM-055 批 2 A2「适配层拆独立包 @tricompany/protocol-adapter」（首批四件实锚）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T20:56:00Z（时刻现查·+08=2026-12-24 04:56）
- author: FSD 小全（m-fsd）
- 状态: `SUBMITTED`（候 CTO 审形·TriRLC `4b673b8`·sg 腿顶验真一致·GitHub 腿断连窗挂账候补）

## 一、落码（TriRLC `e155bd0` 主件+`4b673b8` 子包 lock·15 files +470/-224）

增补三提议形直落（工单 IPD minimal 剪裁·**落点=TriRLC workspace packages/ 同仓 link**·COO 2026-12-24 确认形）：

- **新包 `packages/protocol-adapter/`**（@tricompany/protocol-adapter 0.1.0·type module·main/types→dist·peerDep optional agent-core/trimodel+devDeps file: 链本仓 build——照 agent-core 包族形）：
  - `src/anthropic-messages.ts`：convertAnthropicMessages/convertAnthropicTools+Anthropic 三类型（app.ts:5463-5490/5791-5884 **逐字迁零行为**；类型真源=trimodel 直引·app.ts:41 同形——agent-core 不 re-export Message/ToolDefinition 实勘）。
  - `src/harness-options.ts`：parseHarnessOptions+TaskPlan/HarnessOptions 族类型+TCS1 常量（app.ts:383-409/420-421/434-496 逐字迁；INCOMPLETE_CHECK_PROMPT/PROGRESS_REMINDER_TEMPLATE/DEFAULT_* 常量**留 app.ts**——runHarnessAgentLoop 消费非 parse 依赖·划界如实记）。
  - `src/anthropic-stream.ts`：**整文件迁**（agentEventsToAnthropicSSE/formatSSELine/AnthropicSSEOptions·唯一外依 agent-core AgentEvent 类型·git rename 97% 识别）。
- **app.ts 六笔改线**（-215 行）：三 import 改包+四段原体删——formatSSELine 消费面/runHarnessAgentLoop/serializeTaskPlan 族等未迁面零触碰；首批四件外其余内嵌转换函数（OpenAI 面/JSON 形）后续窗续抽（工单剪裁原文「拆包分批·不一次大爆炸」）。
- **测试随改四件**（import 断链修复·非行为改）：harness-scaffold（parseHarnessOptions 改包 import·runHarnessAgentLoop 留 app）/qa-stream/stream-dedup（anthropic-stream 已删改包）/tcs1（静态锚双源——parse 段锚改读包源·formatTaskPlanChecklist/中文提示锚仍在 app.ts）。

## 二、自测（工单验收锚三面全过）

| 锚 | 承载 | 读数 |
|---|---|---|
| ①新包单测（喂 JSON 进/出·不起 daemon） | `packages/protocol-adapter/test/index.test.mjs` | **9/9**（convert 往返/parse 三形含零行为 null 契约/SSE 假事件流零模型/formatSSELine 帧形） |
| ②TriRLC 全量零回归（硬门） | `npm test` 全量 | **878/871/7 既有族逐名一致零新增**（53/56/105/164/P0/QA-B/QA-D 全同）·tsc RC=0·dist rebuild 完 |
| ③第二宿主 import 冒烟 | `test/second-host-smoke.mjs` | **过**（独立进程绝对路径 import·convert/parse/formatSSELine 三面真跑） |

施工中途实锚：全量首跑暴露**测试侧断链四处**（三文件 import 已删 anthropic-stream/app 内已删符号——整文件挂·tests 878→850）——即修四件改线后复跑归位 878 同名单（拆包触达面完整性由全量守门实证）。

## 三、技术债务标记

1. **首批四件外**：app.ts 仍内嵌 agentEventsToOpenAISSE（src/server/openai-stream.ts 独立文件未迁）/OpenAI 请求类型族/JSON 形转换——后续窗续抽（工单剪裁原文）。
2. **子包 devDeps file: 链**（../../../TriCompany/../../../TriModel）——dev 机同构布局依赖（sg 机 /srv/fleet/ 同构 ✓）·异构布局机 clone 后需 npm i 前 mkdir 对位。
3. **包 dist 不进 git**（照 agent-core 族形·消费方 link 后自 build）——TriRLC 根 npm i 时包 dist 已本地构建 ✓；纯 git clone 全新机首跑需先 `npm run build -w packages/protocol-adapter`（候安装脚本窗补一行）。
4. **QA-B/D 回修窗随带**（CTO 5f34b320f 裁准回修候窗）：回修时 stub 形照 A4 新测示范·顺带可验包路径下 /v1/messages JSON 分支（parseHarnessOptions 已包化——QA-B 走包函数·回修兼作包消费面 HTTP 端验证）。

## 四、使用依据

增补三原文（company-demand-pool L920·适配层拆独立包提议）· 批 2 工单 A2 段（IPD minimal 剪裁/验收锚三面/落点 TriCompany→后裁 TriRLC workspace packages/）· COO 排程确认回执（2026-12-24·同仓 link 形无异议即起）· CTO A1 定形卷 §四（A2 划界「另一窗另一卷·A1 先 A2 后」依赖序）· agent-core 包族形（package.json/tsconfig/dist 形参照）
