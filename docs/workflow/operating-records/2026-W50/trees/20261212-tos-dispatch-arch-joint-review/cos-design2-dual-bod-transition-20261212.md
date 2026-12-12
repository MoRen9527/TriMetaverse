# J7 · 设计题2 · 两个 BOD 的使用与过渡（**过渡方案·候 CEO 批**）

- 席：m-duty-cos（主笔 ①②③）＋m-duty-cpo（④ CEO 使用面迁移·副）
- date 现查：2026-12-12T16:0x+0800（D-47）
- 令源：BOD 增补 ntf-mxk4h1aatahxb4（CEO 直令）；前提定谳=**BOD=TOS os-central 单例**，dev 本地 BOD 会话在正式切换前保留
- 边界：本卷=设计面；不动现役；sg 不施工；施工归 TOS 面/本地域/R 面经 BOD 派工

## §〇 · 概念先正名（防「两个董事会」误读）

- BOD 是**一个**机构（CEO 与董事意见的集散面·不持裁决面·D-39 11-04 收口口径）。现在并存的是**两个 BOD 会话实例**：
  - **BOD-dev**：dev 本地 CEO 直连会话（当前调度主用）
  - **BOD-tos**：TOS os-central 常驻会话（board+dsh_instance 合一·永久在线）
- 过渡问题的本质不是「两个机构谁说了算」，而是「**同一机构的两个终端，谁持写笔**」。
- 本卷所称「写面」=BOD 机构对外产生的可持久状态：①派工（dispatch_journal / notify / tmux 投递）②裁决流转（CEO 裁语的记录与转达——BOD 只记录转达，不裁）③台账面（`docs/workflow/hub-state/bod-duty-ledger.md` 等 BOD 记事本）④board_event_log（TOS BoardStore）⑤树协议阶段 6 验收销账（BOD 权柄面）。

## §一 · 双 BOD 期写面唯一性

### 1.1 现状风险（实证）

- 两个实例都可以派工：BOD-dev 经 notify（本联审令即经 notify-outbox→m-duty-cos）；BOD-tos 经 `POST /v1/dispatch`。两条派工通道各有一本账（notify-outbox-ledger.jsonl / dispatch_journal），**同一件事可能被两边各派一次**，msg_id 体系不同，幂等去不了重。
- BoardStore 的写入身份是成员 token（`board-store.ts:100-108`），而**现成员名单里没有「bod」成员**（bootstrap 只有 ceo + 四域 COS·`board-bootstrap.mjs:14-18`）——BOD 实例在 board 面写入时冒用谁的身份，目前没有定义。
- 台账面 `bod-duty-ledger.md` 是 git 单文件追加：今日已实证多席并发 append 在 sync/rebase 下结构性冲突高发（台账 2765/2795 系双线事件）——两个 BOD 实例同时写会放大这个问题。

### 1.2 设计：「单写笔租约」（write lease）

**原则**：存储只有一份（全部以 TOS 侧存储为权威），两个实例都是客户端；任何时刻**只有持有租约的那个实例可以写**，另一个只读或经持笔方转呈。

| 写面 | 权威存储 | 持笔方（租约持有者）| 非持笔方 |
|---|---|---|---|
| ①派工 | TOS dispatch_journal（单一账） | 经 `/v1/dispatch` 写（带 `origin=bod-dev|bod-tos` 字段） | 只读 journal；要派工→转给持笔方，禁止旁路 notify/tmux 直派 |
| ②裁决流转 | TOS board decisions（CEO 成员身份写）+ BOD 记事本 | 记录 CEO 裁语原文与时点、转达 COS | 只读；不得重复转达（以 CEO 裁语原文 sha256 为去重键） |
| ③台账面 | `bod-duty-ledger.md`（git） | 唯一写者 | 只读；影子期写 `bod-duty-ledger.shadow.md` 供对表，不写正本 |
| ④board_event_log | TOS BoardStore | 以新增的 `bod` 成员身份（auth=consult+relay，**不持 approve**）写 relay 事件 | 不写 |
| ⑤树阶段 6 验收销账 | 树卷 node-status / tree-op | 唯一写者 | 只读 |

**租约机制（设计形）**：
- TOS 侧新增 `bod_lease` 记录：`{holder: bod-dev|bod-tos, acquired_at, ttl, epoch}`，写入 board_event_log（可重放）。
- 每次写操作携带 `lease_epoch`；TOS 校验 epoch==现役 epoch，否则拒绝 `LEASE_STALE`——**旧持笔方在交接后写不进来**（防脑裂）。
- 交接只走显式动作：`POST /v1/board/bod-lease/transfer`（需 CEO 成员签或 COS 成员签+留痕）；不做自动抢占（防隧道抖动造成来回翻转）。
- 持笔方失联（TTL 过期）→ 租约**冻结**而非自动转移；由 CEO/COS 决定是否转移（人在环）。

**与审核发现的依赖**：租约要有意义，TOS 写入面必须先有鉴权——**依赖 J1 F1/J4 G1（TOS 写入面零鉴权·P0）先修**。在 F1 修复前，租约只能是约定形（纪律层），不是机械形。

### 1.3 过渡期即刻可行的纪律形（不等施工）

在租约机制落地前，先立纪律（COS 径裁面·不涉施工）：
1. **BOD-dev = 持笔方**（现状不变）；BOD-tos 只读，不派工、不写记事本、不发 notify。
2. BOD-tos 如需输出，只写影子文件或在 board 写 `motion` 草案（不 resolve）。
3. COS 收到来自 BOD-tos 的派工信件（若有）→ 按「非持笔方来令」处理：先向 BOD-dev 核实再执行。

## §二 · 正式切换判据（TOS BOD 达到下列全部项后，BOD-dev 退役）

| # | 判据 | 机械判法 | 依赖项 |
|---|---|---|---|
| C1 | TOS 写入面鉴权落地 | TC-F1a/b/c 全过（J1） | P0 F1/G1/A1 |
| C2 | 执行席进展上报通道可达 | T-13/T-14 过（J2 P0-1） | P0-1 |
| C3 | 租约机制上线且防脑裂 | 交接后旧持笔方写入返回 `LEASE_STALE` 100%（演练 ≥3 次） | §一.2 |
| C4 | 影子期对表 | BOD-tos 影子运行 ≥7 天：派工草案与 BOD-dev 实派逐件对表一致率 ≥95%，差异项逐条归因；**零双写事件** | §三 阶段1 |
| C5 | native-first 四域实证 | 四域各 ≥1 件非 COS 目标 delivered_native（J3 A10·T8） | A10 |
| C6 | 重启/持久不丢 | TOS 重启后 board_event_log+journal 重放一致（任务数/决议数前后相等）；BOD-tos 会话重连后上下文连续（M-004） | J2 O1/O8 |
| C7 | 失效回退演练 | 模拟 TOS 不可达：≤15 分钟内租约转回 BOD-dev 且派工不丢（演练 ≥1 次） | §三 回退 |
| C8 | CEO 使用面验收 | CPO ④ 验收项全过（CEO 本人确认） | §四 |
| C9 | 暴露面收敛 | CTO 发布姿态解除条件满足（F1 修复验收通过后方可扩接入点） | J1 §六 |

**C1–C9 全过 → 呈 CEO 批切换**（切换=CEO 保留面·不由 COS 径裁）。

## §三 · 过渡步骤与回退预案

| 阶段 | 内容 | 持笔方 | 进入条件 | 退出条件 |
|---|---|---|---|---|
| **S0 现状纪律** | §一.3 纪律立即生效 | BOD-dev | 本方案获 CEO 批 | P0 修复施工完成 |
| **S1 影子运行** | BOD-tos 并行起草派工/记事，写影子文件；COS 每日对表 | BOD-dev | C1+C2 过 | C4 满 7 天 |
| **S2 租约演练** | 约定窗口内租约转给 BOD-tos（例如每日 2 小时），窗口外转回；演练交接与 LEASE_STALE | 窗口内 BOD-tos | C3 上线 | 演练 ≥3 次零脑裂 + C7 过 |
| **S3 切主** | 租约默认归 BOD-tos；BOD-dev 降为冷备（只读·可接管） | BOD-tos | C1–C9 全过 + CEO 批 | 冷备期 14 天零回退 |
| **S4 退役** | BOD-dev 会话归档（transcript 冻结存档·不删）；CEO 入口统一到 TOS | BOD-tos | S3 冷备期满 | — |

**回退预案**（任一阶段可回）：
- **触发**：TOS 不可达 >15 分钟／检出双写或 LEASE_STALE 绕过／P0 回归（TC-F1 任一失败）／CEO 指令。
- **动作**：租约转回 BOD-dev（S2/S3 期）→ BOD-tos 降只读 → COS 核对回退窗口内的派工与台账，补齐遗漏（以 dispatch_journal 为准）→ 回退原因入台账。
- **回退不丢数据的前提**：存储始终只有一份（TOS 侧），回退只是换持笔方，不迁数据。
- **TOS 整体失效的兜底**：BOD-dev 保留经 notify/tmux 直派的旧通道（S3 冷备期内不拆），作为 TOS 全失效时的最后手段——这是题1 notify 退役必须晚于本题 S4 的原因（与 J6 协调）。

## §四 · CEO 使用面迁移（CPO 主笔·待并入）

> **正身=CPO 副卷 `cpo-design2-ceo-usage-migration-20261212.md`**（m-duty-cpo·16:00:40·过渡方案·候 CEO 批）——整卷并入本节，以下为摘要与对接。

- **核心判断**：迁移拆两步——**先迁「读与对话」，后迁「写与发令」**。真正的风险在出向通道，不在 CEO 习惯：今天 BOD 的令经 tmux 注入、落在席位常驻会话；按现形切到 TOS 后，发给 COS 的单走 direct_cos→fork 桥，令只落在一次性副本里，COS 本体不记得（J3 B4）；native 路径又只有 1/4 域实弹（A10），再叠加 COO P0-1 回执断线。
- **接入点**：推荐甲＝CEO 直连 TOS BOD 常驻会话（禁止任何 fork 形入口）；乙薄中继不推荐；丙 Web/IM 列 Later。
- **连续性**：不搬 dev transcript，用**交接快照**（在途令/候裁区/未关动议/近 7 天令摘要/各席在办指针）+ 暗号重入验收；dev transcript 归档只读。
- **历史回答必须带出处**——前置条件是 J1 F10 读面鉴权。
- **fallback 三级**：TOS→dev 热备→直连 COS（单写主交接走本卷 §一.2 租约机制）。
- **体验验收 E1–E10**（含 E2 的 SLO 产品侧目标值，补 CTO P-2 缺口）＝本卷切换判据 **C8** 的展开。
- **S3 写主切换的硬门**（CPO 加严，本卷采纳并入 C 判据）：E3「令落常驻」＋A1 关单门修复＋E6/E7。
- **候 CEO 决策点 D1–D4**；其中 **D2：BOD 的 SSH/tmux 直操作能力不随迁，收归 COS 链**——与 CLAUDE.md「跨面交互不经 BOD↔该域 COS 中转不得发起」同向，本席赞同。

## §五 · 分级建议

| 级 | 项 |
|---|---|
| P0 | §一.3 纪律形立即生效（S0·COS 径裁面·零施工）——本卷获 CEO 批即执行 |
| P0（依赖） | 租约机制依赖 TOS 写入面鉴权（F1/G1/A1）先修 |
| P1 | BoardStore 新增 `bod` 成员（consult+relay·不持 approve）+ `bod_lease` 机制 |
| P1 | dispatch_journal 增 `origin` 字段（bod-dev/bod-tos/cos/…） |
| P2 | 台账面从 git 单文件追加迁到 TOS 侧结构化存储（根治并发 append 冲突），git 只做发布镜像 |

## §六 · 测试案

| 案 | 步骤 | 机械判据 |
|---|---|---|
| T-L1 负 | 租约交接后，旧持笔方带旧 epoch 写 dispatch | `LEASE_STALE`，journal 不新增 |
| T-L2 负 | 非持笔方尝试写 board relay 事件 | 拒绝 |
| T-L3 | 同一 CEO 裁语经两实例各转达一次 | 第二次按裁语 sha256 去重，只落一条 |
| T-L4 | 持笔方失联超 TTL | 租约冻结（不自动转移），告警推 COS |
| T-L5 | 回退演练：TOS 不可达 | ≤15 分钟租约回 BOD-dev，回退窗口派工零丢失（journal 对表） |
| T-L6 | TOS 重启 | 租约状态经 board_event_log 重放恢复，epoch 不变 |

## §七 · 实施归属

- **sg 四席**：本卷=设计面，零施工。
- **TOS 面**（TriCompany src/os·经 BOD 派施工域）：`bod` 成员与 `bod_lease`、epoch 校验、dispatch `origin` 字段、台账结构化存储。
- **TriMLC（dev 本地域）**：BOD-dev 侧客户端接入（改为经 TOS API 写、带 epoch）。
- **S0 纪律形**：COS 径裁面立即可执行（不涉代码）——候 CEO 批本方案后生效。
- **切换本身（S3）**：CEO 保留面·呈 CEO 批。

—— m-duty-cos（J7 主笔·过渡方案·候 CEO 批）
