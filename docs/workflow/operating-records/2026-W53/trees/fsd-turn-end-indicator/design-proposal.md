# 回合终态指示设计候选卷（§1771 件②·CEO 实窗 UX 痛点·FSD 呈 CTO/CPO 联裁）

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W53/trees/fsd-turn-end-indicator/design-proposal.md
> syncMode: 设计候选（未落码·候 CTO 技术面 + CPO 产品面裁形后立窗）
> lastSyncedAt: 2027-01-02T20:01:56+08:00（date 现查原样粘贴）

## 一、问题实锚与 CEO 痛点（§1771）

0.9.41 实窗验收：activity 真实思考摘要与连续工具命令（`● c-duty-cos Bash(...)`）已全出、无 `❯` 前缀、D-46 脱敏生效。
但 activity 流刷屏几十行后，**缺少「进行中 / 本轮完成 / 失败（含静默无回复）」的回合终态收束指示**——CEO 批：「整个过程完没完成完全看不出来」。

## 二、Claude Code / r-ink-tui 对标实读与语义辨析（D-127 纪律照守）

实读 `TriCode/src/r-ink-tui/` 三件真源：
1. **`AgentPanel.tsx:10,38-39`**（明确四态符号与色分）：
   - `running`：`⟳`（yellow）
   - `done`：`✓`（green）
   - `error`：`✗`（red）
   - `idle`：`○`（grey）
2. **`ToolCallLine.tsx:6-9,89-93`**（单工具三态）：
   - `pending`：`●` blinking（yellow dim）
   - `done`：`●` solid green
   - `error`：`●` solid red
3. **`app.tsx:655,702` + `StatusLine.tsx:81-85`**（单会话回合态）：
   - `hasStreaming` 控制流式渲染态、`requestState === 'waitingForFirstToken'` 显 `"Thinking..."`、底部常驻 `StatusLine` 显示全局态。

### 关键语义差（不盲目照抄形式）
- **CC / r-ink-tui 是单 agent 单会话**：用户发一句 → 单 agent 执行 → `stopReason` 到即整屏收束，状态机是一维的。
- **最高会议 TUI 是多席位并发聊天室**：CEO 发一句到 `room` → `c-duty-cos`、`c-duty-coo`（甚至跨面席）**并行响应**，多席 activity 交叉滚动几十行；且当前 readline 直出环境若做「原地刷新底部状态条」会与 `❯ ` 输入行和用户键入抢光标（P0-1 虚拟滚动前风险高）。
- 因此，回合终态指示必须满足三条工程约束：
  1. **per-seat 独立追踪**：每席各自记录本轮是否仍在进行、执行了几步工具、耗时多久、有无工具失败；
  2. **append-only 流内收束（零光标争抢）**：不破坏 `❯ ` 输入行，完全兼容未来 P0-1 虚拟滚动；
  3. **严守 D-127 符号语义**：`⟳`（进行中）/`✓`（完成）/`⚠`（含失败但完成或静默告警）/`✗`（失败/超时未回复），零滥用 `●`。

## 三、现役协议可用信号盘点（零猜·以代码真源为准）

TUI 当前通过 ws **已经能拿到**以下信号（**单仓 `TriRLC` 零改协议即可感知三态**）：
- `council_activity`（`seat`, `phase`, `summary`）：标志某席进入本轮活跃态；累计 `activityCount`、若 `summary` 含 `失败:` 累计 `failCount`、记录 `startedAt` 与 `lastActivityAt`。
- `council_chunk`（`seat`, `ref_msg_id`, `delta`, `done`）：标志该席进入正文输出阶段；`done===true` 时若 `acc.trim()===''` 代表空应答收口。
- `council_message`（`from_seat`, `msg_id`, `refs_json`）：该席正式回复落史——标志本轮正常收束。

单仓 TUI 拿不到（需跨仓才精确）的信号：
- `stopReason` 精确枚举（`end_turn` vs `max_tokens` vs `aborted`）与 `council-acp` 侧静默拒答/超时的显式终态事件。

## 四、三套设计候选（呈 CTO / CPO 联裁）

### 候选 A（推荐·一期单仓 `TriRLC` 零改协议）：per-seat 回合状态机 + 流内收束行 + 静默看门狗
- **状态机（纯函数/可白盒模块 `thc-turn-state.ts` 或并入 `thc-meeting.ts`）**：
  - 每席追踪 `SeatTurnState = { seat, startedAt, lastActivityAt, activityCount, failCount, chunkStarted, timer? }`。
- **用户面表现（三态全覆盖，零改 wire，零光标争抢）**：
  1. **进行中态**：
     - 某席本轮首条 activity 到达时，保持现役 `∴`/`●` activity 行（可选在该席首条前或每 N 步不刷屏，仅靠 activity 本身体现活跃——或者用 **候选 A2：状态提示仅在收束/静默时出，避免与 activity 重复增行**）；
     - **静默看门狗（进行中可见性关键）**：若某席处于活跃态且距最后一条 activity/chunk 超过阈值（建议 **30s**，可 env `THC_TURN_STALL_MS` 配置），自动追加一行暗黄提示：
       `  ⚠ c-duty-cos 仍在处理中（已 12 步 · 34s · 未出正文）`
       （每 30s 最多提醒 1 次、收到新活动/回复即取消定时器——彻底消除「到底是还在想还是卡死了」的盲区！）。
  2. **本轮完成态（流内收束行）**：
     - 当活跃席收到正式信 `council_message`（或 `chunk done` 落定稿行后无新活动），**仅当该席本轮有过 ≥1 条 activity**（纯短聊天无工具调用的快回复不加噪！）时，在回复卡下方输出一行收束态：
       - 全成功：`  ✓ c-duty-cos 本轮完成（5 步 · 18.2s）`（green/dim）
       - 含工具失败但已回复：`  ⚠ c-duty-cos 本轮完成（5 步 · 1 失败 · 21.4s）`（yellow）
       - 空应答收口（`chunk done` 空正文且无正式信）：`  ○ c-duty-cos 本轮结束（3 步 · 无回复 · 14.0s）`（dim，对应 §1611/§1622 静默止链场景！）
  3. **超时/断链未完成态**：
     - 若某席活跃后长时间（如 >120s 无任何 chunk/activity/message，对应 `acp-client` 120s RPC 超时！）且期间有失败或直接静默，看门狗输出：`  ✗ c-duty-cos 疑似超时/中断（已 5 步 · 120s 无响应）`（red）。
- **工期与风险**：单仓 `TriRLC`（~120 行 + 完整状态机白盒），零改 server/acp 协议，零推装 TCOS，可独立快速交付。

### 候选 B（最克制版·单仓 `TriRLC` 零额外行）：收束标并入回复卡 meta 行
- 不新增独立收束行，仅在回复卡尾注 `#CV-id·pending·19:46` 上追加统计：`#CV-id·pending·19:46 · ✓ 5步·18.2s`。
- **优点**：零新增行、信息密度最高。
- **局限**：①无法表达「空应答静默结束（无回复卡可挂）」②无法表达「仍在处理中 / 120s 超时卡死（根本没回复卡）」——恰恰覆盖不了 CEO 最困惑的「刷屏几十行后到底完没完」。

### 候选 C（完备协议版·跨机三端协同）：`council-acp` + `TriCompany/server.ts` 显式发回合终态事件
- `council-acp/daemon.ts` 在 `feedAndCollect()` 收口处（`stopReason` / 空应答 / RPC 超时 catch）上报带 `stopReason` + 精确 `elapsedMs` + `toolCount` + `failCount` 的终态事件（复用 `council_activity` 扩展可选 `phase:'done'|'error'` 或新增 `council_turn_end`），`TriCompany/server.ts` 广播给 TUI。
- **优点**：100% 精确识别 `max_tokens` 截断、RPC 超时、工具失败计数与真实执行耗时，零启发式定时器。
- **代价**：涉 TCOS `council-acp-tos` + TCOS `TriCompany/server.ts` + TABLET `TriRLC` 三端跨机改协议与推装窗。

### 推荐：分两步走（先 A 后 C）
- **一期（推荐立裁候选 A·单仓 `TriRLC` 零改协议）**：先用单仓最小闭环彻底解决 CEO 实窗痛点（`✓ 本轮完成` / `○ 本轮无回复` / `⚠ 仍在处理中` / `✗ 疑似超时` 全齐，不增无谓之行，纯短回复零噪）。
- **二期（按需升候选 C）**：后续有跨仓协议窗时，再把 `council-acp` 精确 `stopReason`/`elapsedMs` 接入替换启发式计时器（前端渲染形零变，纯数据源升级）。

## 五、候裁清单（呈 CTO + CPO）

1. **方向裁（CTO+CPO）**：采 **候选 A**（单仓一期，含 `✓`/`⚠`/`○`/`✗` 流内收束行 + 30s/120s 静默看门狗）、**候选 B**（极简并入 meta 行），还是直走 **候选 C**（跨仓三端显式终态事件）？
2. **阈值与展示裁（CPO）**：
   - 纯聊天无工具调用的快回复是否**不显示**收束行（仅 activity≥1 时显示，防刷屏）？
   - 看门狗阈值：`30s` 提醒「仍在处理中」+ `120s` 标「疑似超时」是否合宜？
   - 空应答静默止链（§1611/§1622）显 `○ <seat> 本轮结束（N步·无回复·Xs）` 是否符合会议室产品语境？
3. **排程裁（CTO）**：一期落单仓 `TriRLC` 时，与 IPD 骨架窗（`0.9.43` 候选）及工⑥ `seat-halt` 的先后排序。
