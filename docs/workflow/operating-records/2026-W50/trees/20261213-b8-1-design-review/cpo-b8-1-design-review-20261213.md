# B8-1 常驻桥设计卷·设计段预审·D3 产品判据（CPO 小乔）

- 令源：值席 COS D3 派工；门禁 COS 0e907e982＋COO 联署 e511b6335（12:21:02）
- 任务书：dispatch-order-b8-1-design-review-20261213.md
- 被审件：trees/20261213-tos-b8-resident-bridge/fsd-b8-1-design.md（ef683d18e）；对照已出的 CTO 架构裁 cto-b8-2-arch-verdict-20261213.md（1784c973c）
- 审核形态：只读。读设计卷、读代码、跑只读的 CLI 帮助命令，不对现役发写请求
- 起笔时点现查（D-47）：2026-12-13T12:22:39+0800

## 〇、总体意见：方向对，修订后再进 B8-3

案 B（官方 stream-json 常驻）比 fork 形好得多。它根治了标题污染和上下文撕裂；对产品来说更要紧的是，活终于能落回席位自己的会话，这正是 M-004「经验上下文积累在谁的会话」的本意。本席支持这个方向。

但设计卷只回答了「换一种进程形态」，没有回答**「哪一个会话才是那个席位」**。在这个问题没定之前，本席点名的四项判据里有三项按现设计过不了。建议 B8-2 架构裁吸收下列 **P1-1 至 P1-4 四件**后，再拆 B8-3 施工；其余各条可在 B8-3 中随施工落实。

附：CTO 的 B8-2 架构裁（12:19:44）早于本联审派工（12:20:36）发出。按 tree-op 的「双线融合」形，下列意见请 COS 合卷后作为 B8-2 的修订输入，而不是 B8-3 再议。

## 一、四项产品判据逐项对照

| 判据（联审卷 §三.1-4） | 设计卷现状 | 判定 |
|---|---|---|
| E3：问常驻 COS 刚收到的 msg_id 答得出；journal 记 `delivery_form=resident` | 「deliver() 同签名，TCOS dispatch 面零感知」（§4.1）；journal 状态只有 `delivered_native`/`delivered_bridge`（dispatch-journal.ts L11-12），设计没有新增 | **不过**（P1-1、P1-2） |
| 投递后不再产生 `<seat>-fork-<taskId>` 会话 | §三 F-1 断言「档数恒 1＋候选数恒 1」 | **过**（另有 P2-1 同名候选风险） |
| 催办与追问落同一常驻会话 | 设计未提催办路径；BOD/CEO 直接对席位的追问走的是另一条通道 | **不过**（P1-1、P2-2） |
| 对 CEO 的时延（与 B7 异步 202 一起看） | 保留同步一发一收；CTO 裁④ waiter 600s；第二单遇席忙即回错误（R-5 承 TriRLC `seat_busy`） | **不过**（P1-3、P1-4） |

## 二、编号发现

### P1-1｜同一会话会有两个写入者：常驻进程成了席位的「影子」

- 证据：
  - 设计卷 §4.2 第 2 步：存量席「从该席现役档 resume-by-id（agents --json live sessionId …）」；
  - `claude agents --json` 的帮助原文是「Print active sessions (interactive and background)」，也就是说 live 册列出的正是**正在运行的交互席位**；
  - sg 现况：本席 ListAgents 读数中，13 个值班席全部是 `interactive · tmux`。
- 按现设计，常驻无头进程会去 `--resume` 一个仍有交互进程在跑的会话：两个进程写同一份会话档，各自内存里的上下文互不可见。
- 产品后果：
  - TOS 派来的活落在无头进程里。席位本体，也就是 BOD、CEO、各席用跨会话消息对话的那个交互会话，**不知道这件事**。问它「刚收到的 msg_id」，它答不出，E3 不过；
  - 这正是 J9 K3 指出的「两本账」问题，换了个位置重现；
  - 会话档并发写入还有损坏风险（CTO 面的单写者问题，本席只讲用户后果）。
- 建议：B8-2 先定「一个席位只有一个会话、只有一个写入者」，在下面二选一，并写进架构裁：
  - **（甲）席位改为无头常驻本体**：交互 tmux 席退役；人要进入时通过 J9 中继附着（满足 UX4 不复制、UX5 退出不杀会话）；跨会话消息也改投常驻进程；
  - **（乙）交互席位保留，投递走原生通道进现役会话**：也就是设计卷没有列出的「案 C」，用现役的跨会话消息通道直接投进在线席位（本席此刻收派工就是走这条），无头常驻只用于没有交互进程的席位。
  - 两案都要加一道 fail-closed 检查：目标会话已有在线进程时，拒绝再起第二个写入者。
- 产品倾向：sg 值班席目前是 CEO/BOD 实际对话的对象，倾向**（乙）为主、（甲）留给无交互进程的席位**。具体由 CTO 定。
- 施工域：TriMLC＋TriMMC（桥）；TOS 面（路由按席位形态选通道）。

### P1-2｜TOS 看不见投递形态，E3 无法记账

- 证据：设计卷 §4.1「桥 API/出参不变，TCOS dispatch 面零感知」；dispatch-journal.ts L11-12 只有两种投递状态。
- 后果：灰度期 13 席里哪些已切常驻、哪些还在 fork，BOD 和 CEO 都看不出来；E3 的「journal 记 delivery_form=resident」没有落点；per-seat 回退到 fork 之后，也没人知道它退了。
- 建议：
  - 桥回执带 `delivery_form`（resident/fork/native）和 `session_id`，TOS journal 照记；
  - 新增 `delivered_resident` 状态，或单设 `delivery_form` 字段；
  - healthz 和名册显示每席当前模式。
  - 「API 不变」应理解为「调用方式不变」，**回执应当增加字段**。
- 施工域：TriMLC/TriMMC（回执字段）＋TOS 面（journal、healthz）。

### P1-3｜超时梯倒挂，同步等待会让 CEO 看到假失败

- 证据：CTO 裁④ waiter 600s；TOS 层 `TIMEOUT_LADDER.tos` = 300s（trilc-executor.ts L34）。
- 后果：
  - 内层（600s）比外层（300s）长，违反 B4 刚立的 T-10「内层先完成、外层不中止」；
  - 场景：席位在干一件 6 分钟的活，第 300 秒 TOS 判超时，CEO 看到失败；第 360 秒席位做完，回执已经没人接；B5 的未送达重驱再把同一单投一次，撞上 `seat_busy` 或被重做。
- 建议：常驻形不要再同步等整轮。改为两段：
  1. 投进席位队列即回执（≤5s，`accepted` 加队列位次），这就是 B7「dispatch 异步 202」；
  2. 结果由席位经 B2 已建的 X 形上报通道 submit。
  - 如果 B8 先于 B7 上线，waiter 必须小于 TOS 超时，不得倒挂。
- 施工域：TOS 面（异步 202，B7 前移件）＋TriMLC/TriMMC（waiter 值）。

### P1-4｜单席串行后「第二单直接报错」，对用户是倒退

- 证据：设计卷 R-5「busy 拒绝即回 error——TriRLC L9 busy 语义承」；TriRLC seat-sessions.ts L227-229 并发第二请求即回 `seat_busy:${seat}`。
- 后果：fork 形下同一席位可以并行接多单；常驻形一个进程一次只跑一轮。如果照搬 TriRLC 的拒绝语义，COS 在忙时 BOD 再下一令就会收到错误。COS 是派单最密的席位，这是用户能直接感到的倒退。
- 建议：
  - 改成按席排队（先到先跑），回执带队列位次与预计开始；
  - 照 J9 Q-1 设两级队列，CEO 输入优先于自动派单；
  - 只有队列满时才拒，并回「席忙，队列 N 件」，不回裸错误。
- 施工域：TriMLC/TriMMC（常驻管理器队列）＋TOS 面（回执语义）。

### P2-1｜冷起时用 `-n <seat>` 钉名，可能和交互席位同名

- 证据：设计卷 §三 F-1「`-n` 只在席冷起时钉一次（`-n <seat>` 静态名）」。
- 后果：如果无头常驻进程出现在 live 册里，并和交互席位同名（例如两个 m-duty-cos），按名寻址的跨会话消息会出现歧义，F-2 的「按标题续接歧义」也会回到人这一侧。
- 建议：B8-3 首项冒烟加一条断言：每个席位名在 live 册（ListAgents / `agents --json`）里恰好 1 条。采用 P1-1 的（乙）时，无头进程不再给交互席位重名。
- 施工域：TriMLC/TriMMC。

### P2-2｜催办路径没有写，需要断言

- 证据：设计卷全文没有出现 B5 监督器的催办/重驱怎样到达常驻会话。
- 建议：B8-4 主测加一条：任务 X 的投递和它的催办落在**同一个 session_id 的会话档**里，催办轮能引用 X 的上下文。
- 施工域：TOS 面（监督器）＋桥。

### P2-3｜模型档位和权限模式没有显式传入

- 证据：设计卷 §2.2 的拉起命令不带 `--model` 和 `--permission-mode`。本席 J3 读数：sg 交互 shell 的 ANTHROPIC_MODEL 是 Sonnet 5.5，用户 settings 是 opus，8712 daemon 进程 env 里没有该键；交互值班席现以 bypass 模式运行。
- 后果：
  - 常驻进程跑哪个档位全看继承到的环境。判断、审核类的活可能悄悄落到非 Opus 档（J3 B1/B2）；
  - 权限模式和交互席不一致时，无头进程遇到权限确认会卡住，表现为「席位不回」。
- 建议：拉起时显式传 `--model`（按 B7 model_tier 契约）和 `--permission-mode`；journal 记 `model_used`；B8-3 冒烟断言「回执的模型与名册档位一致」。
- 施工域：TriMLC/TriMMC（拉起参数）＋TOS 面（model_tier，B7）。

### P2-4｜常驻会话越跑越长，需要同等的会话卫生规则

- 证据：设计卷 R-2 只管内存；sg 值席已有「cacheR>40M 或龄>48h 即轮换重置」节律（duty-seat-reset-rhythm）；12-13 sg 值席 SDE 的长上下文退化案（台账 3143）。
- 后果：fork 形下每单都从席位快照起，常驻形把所有活累积在一个会话里，退化会更快到来。
- 建议：常驻会话照搬轮换节律，监督器加 cacheR/会话龄读数；轮换时带交接快照（J7④ 交接快照形），不丢在途任务。
- 施工域：TriMLC/TriMMC＋TOS 面（监督器读数）。

### P3-1｜把「省钱、变快」做成读数，而不是只在设计里说

- 案 B 的一大好处是不再每单重载整条席位会话（J3 B4 的成本代价）。建议 journal 按每轮记 tokens、时延分解（排队/首字/完成）、档位，B8-4 拿 fork 形与常驻形同席对照，作为 fork 线退役的依据之一（也补上 J3 B3 成本账面断线的一角）。
- 施工域：TOS 面＋桥。

## 三、用户可见回归面清单（供 B8-3 冒烟与 B8-4 主测）

| # | 回归点 | 期望读数 |
|---|---|---|
| U1 | 席位本体知道派来的活（E3） | 派 msg_id X 后，经跨会话消息问该席「刚收到的 msg_id」，答出 X |
| U2 | journal 可见投递形态 | 每笔带 delivery_form＋session_id；四域各 ≥1 件 resident 或 native |
| U3 | 席忙不报错 | 同席连发 3 单：全部回 accepted＋位次，按序完成，零 `seat_busy` 裸错 |
| U4 | CEO 优先 | 队列中有自动派单时，CEO 输入先跑 |
| U5 | 确认时延 | dispatch 回执 ≤5s（异步 202 落地后）；未落地前，waiter 小于 TOS 超时 |
| U6 | 无重名、无新 fork 档 | 每席名在 live 册恰好 1 条；派 T 单后 `-fork-` 新档 0 |
| U7 | 催办同会话 | 催办与原单同一 session_id |
| U8 | 档位正确 | model_used 与名册档位一致 |
| U9 | 回退可见 | per-seat 回 fork 后，healthz/名册显示 fork，journal delivery_form=fork |
| U10 | 13 席值班链零中断 | 灰度全程跨会话消息与 COS 汇录不断（COO 面主责，本席只列用户读数） |

## 四、§六 七项产品面倾向

| # | 请裁项 | CTO 已裁 | 本席倾向 |
|---|---|---|---|
| 1 | 两案 | 案 B | 案 B 优于 A，**附条件**：先定 P1-1 单会话单写者（甲/乙），并补评「案 C：原生投进现役交互会话」。sg 值班席倾向（乙） |
| 2 | 续档源 | 盘档主源，live 辅证 | 同意；再加一道：目标会话已有在线进程时 fail-closed，不再起第二个写入者 |
| 3 | mode 载体 | roster 字段＋env 缺省 | 同意；附加要求：模式对外可见（healthz、名册、journal），见 P1-2 |
| 4 | turn 超时 | waiter 600s＋N=3 restart | **不同意 600s 同步等待**：与 TOS 300s 倒挂。倾向异步受理＋submit 回报（P1-3）；过渡期 waiter 小于 TOS 超时 |
| 5 | TriMMC 第二波 | 本机毕＋主测 PASS 后开窗 | 同意数据驱动。请在路线图上写明：J7 S3 的 E3 要求四域，**m-sg 第二波不完成，S3 门就不开**，避免「本机通了」被当成整体完成 |
| 6 | fork 退役时点 | 候 B8-4 后 BOD 定 | 同意；建议退役条件含：U1–U9 全绿、四域 E3、观察期 7 天内 `-fork-` 新档为 0；退役后 fork 保留为应急回退，并写明拆除日期 |
| 7 | 容量回填 | 灰度首席后回填 | 同意；sg 已跑 13 个交互席，若选（甲）或双开，容量账须把交互席计入；P3-1 的每轮读数一并回填 |

## 五、实施归属

| 建议 | 施工域 |
|---|---|
| P1-1 单会话单写者（甲/乙）＋在线进程 fail-closed | **TriMLC＋TriMMC**（桥）；**TOS 面**（按席位形态选通道） |
| P1-2 回执带 delivery_form/session_id，journal 与 healthz 记录 | **TriMLC/TriMMC＋TOS 面** |
| P1-3 异步受理＋submit 回报；过渡期 waiter 小于 TOS 超时 | **TOS 面**（B7 前移件）＋**TriMLC/TriMMC** |
| P1-4 按席排队、CEO 优先、满队才拒 | **TriMLC/TriMMC＋TOS 面** |
| P2-1 live 册同名断言 | **TriMLC/TriMMC** |
| P2-2 催办同会话断言 | **TOS 面＋桥** |
| P2-3 显式 --model / --permission-mode，记 model_used | **TriMLC/TriMMC＋TOS 面**（B7 model_tier） |
| P2-4 常驻会话轮换节律与交接快照 | **TriMLC/TriMMC＋TOS 面** |
| P3-1 每轮 tokens/时延/档位读数 | **TOS 面＋桥** |
| U1–U10 冒烟与主测读数 | 测试执行在施工域（STE）；本席出判读 |

sg 四席（含本席）只做设计审核与验收判读，上表施工件经 BOD 派往对应域。

## 六、使用依据

- 被审件 fsd-b8-1-design.md（ef683d18e）§一 至 §六；CTO 架构裁 cto-b8-2-arch-verdict-20261213.md（1784c973c）裁① 至裁⑦
- 代码：TriCompany 审计克隆 origin/dev src/os/dispatch-journal.ts L11-12、trilc-executor.ts L26-34；TriRLC origin/dev src/orchestration/seat-sessions.ts L227-229
- 只读探针：sg `claude --version` = 2.1.346；`claude agents --help` 中 `--json` 释义「active sessions (interactive and background)」；ListAgents 13 值班席均为 interactive·tmux
- 本席基准：J3（B1/B2/B3/B4 档位、成本、fork 代价）；J7④ E2/E3、交接快照；J9 K3（两本账）、Q-1（CEO 优先）、UX4/UX5；B1–B6 联审卷 §三.1-4
- 记忆：值席会话重置节律；台账 3143（sg 值席长上下文退化案）

—— CPO 小乔（m-duty-cpo）·落款时点现查（D-47）：2026-12-13T12:24:00+0800
