# CTO 面规划卷 · DEM-055「总调度编排」+「各域管理」技术细化（CEO 2026-12-22 晚令）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/cto-dem055-amend16-orchestration-domain-tech-plan-20261222.md
- syncMode: 待审期规划卷（池条附件位·D-116·批前零动工）；CTO 技术面
- lastSyncedAt: 2026-12-22T11:49:06Z（+08=19:49·date 现查原值）
- 依据: CEO 2026-12-22 晚口谕（BOD 转办·「不急，把总调度编排具体内容和流程还有各域的管理也细化出来，让四席给规划和意见」·v3 定稿 5f8e45e20 批暂缓）；COS 流转征询
- 域界: 技术面（总调度编排技术形/流程/接口 + 各域管理四件技术细化：内容·行为面·接口·边界）；制度流转面=COS 卷·经营编排面=COO 卷（amend16）·产品定义=CPO 卷
- 前置: 增补十三 9feb55882 · 增补十四 d8fcd9f8c · 增补十五 6eb67b989 · CTO v1（8210e964c）§三 §五 · v2（8f77a829f）§二 §三 · v3（0dde95d4e）· 口径卷（a5fd6a380 + r1 236a1475e / f3acb7748）

## 〇 · 结论先行

- **总编排 = TOS 8708 域内「启用态一层」**（不新增第六种 daemon）·三件套 = **流程注册表 flow registry + 任务账本 task ledger + 域路由与交接**；核心锚 **task_id ↔ step_id ↔ message_id**（全链可引用）。
- **各域管理四件**（本域识别·席位维护·工作维护·通信维护）在域 daemon 五域同形、引擎中立（seat contract 照 v1 §三）；**域 daemon 不依赖总编排**（关总编排的域照常工作·TOS 挂域内工作照常）。
- **不新建工作流引擎 / DAG scheduler / 消息 broker / DB**：flow=声明式步骤表（TOS 本地 JSON）·ledger=append-only JSONL·解释器=薄；IPD/FADE 未来只加 flow 表项（本轮只定 schema·零实现）。
- **增量工作量 ≈2–3 人日**（TOS 总编排层 1–1.5 + 域 daemon 四件接口面 1–1.5）；叠 v3 已估 6–11 人日 → 全试点 ≈8–14 人日（粗估·候实施包定）。
- **CTO 面三条意见**：①总编排试点只做 `direct-dispatch` 单步 flow + ledger（YAGNI）；②边界用「接口面禁止项」硬约束（总编排无席位起停端点·域 daemon 无 orchestration 端点）防漂移；③flow **内容**归制度/经营面（COS/COO）·**schema 与解释器**归 CTO 面；调度 journal 与 COS 台账按 message_id/task_id 双向对表。

## 一 · 总调度编排（技术细化）

### 1.1 管什么（职责与对象）

| 对象 | 内容 | 归口 | 存储 |
|---|---|---|---|
| 流程定义 flow | flow_id·version·steps[]（step_id·kind·target·gate·timeoutMs·next） | schema=CTO 面；流程内容/门禁业务定义=COS/COO 制度面 | TOS 本地 `flows/*.json`（版本化·谁改谁签） |
| 任务实例 task | task_id·from·intent·flow_id·payload refs·state·时间戳 | 总编排 | TOS 本地 task ledger |
| 步骤实例 step | step_id·kind·target（席/域）·state·message_id·attempt·result | 总编排 | task 文件内 |
| 调度事件 journal | ts·task_id·step_id·event·from·to·message_id·outcome（append-only） | 总编排 | `orchestration-journal.jsonl` |
| 域路由 | roster（seat→domain·source-agents 只读）+ 域→daemon base（TCO_DAEMON_ROUTES 照旧） | 总编排只读 | 启动载·变更重载 |

- **对象物**：一个 task = 「提交的一段活」；一个 step = task 在一个域/席上的一个调度步。
- **不管**：席生命周期/心跳（域 daemon）·制度文书（COS 记录/呈批/催办/台账）·节律与督办规则（COO）·业务/技术裁决（各专业面）。

### 1.2 内容模块（技术拆件·5 件）

- **M1 入口层**（薄）：新 `POST /internal/v1/orchestration/submit`（仅启用总编排的域=TOS 提供）。body `{from, intent, payload, refs?, idempotency_key?, deadline?}` → 202 `{task_id, state:"accepted", flow_id}`。fail-closed：缺 from/payload → 400；无匹配 flow → 422 `no-flow`（不猜）；同 `idempotency_key` 重投 → 返原 task_id（幂等·不重执行）。
  - 现役 `tasks/submit`（TriRLC app.ts:3766）· `/internal/v1/agent`（app.ts:3163-3260）· 8708 `/v1/dispatch`：**语义登记为总编排流程步骤入口**（试点期物理位置不动·D-116）；到达 TOS 的提交 = `intent=default` → flow `direct-dispatch` 别名。
  - 「/internal/v1/agent 先代转 TriMMC 再本地 fallback」绕法：选域职责归总编排（v2 §2.4 方向照旧·试点不动原路径）。
- **M2 流程注册表 flow registry**：`flows/<flow_id>.json`；`kind ∈ {dispatch, gate, wait, notify, end}`（**试点只实现 dispatch + end**·其余 schema 占位）。
- **M3 任务账本 task ledger**：append-only JSONL + 每 task 状态文件（或内存索引重放重建）；重启按 journal 回放恢复（幂等 replay）。查询 `GET /internal/v1/orchestration/tasks/{task_id}` → `{task, steps[], events[]}`；`GET /internal/v1/orchestration/tasks?state=&since=`（供 COS 巡检/催办腿只读）。
- **M4 域路由与选域**：target=席名 → roster（seat→domain·source-agents 只读·启动载入）→ 域 base= TCO_DAEMON_ROUTES（现役 tcos.env 照旧）；跨域一律经 TOS 总编排（域 daemon 不直跨域·v2 §2.2 照旧）；未知名席/未知域 → 422 拒（fail-closed·不猜）。
- **M5 交接与回执**：派发原语 = 现役 `POST /internal/v1/agents/{employeeId}/message`（TOS routes 照旧）· 试点后切 `/internal/v1/messages/send`（v1 §5.2·带 message_id）。**message_id 由总编排生成随派发携带** → 域 daemon message journal 记同 id → 对表。回执两形：同步 reply（现役 deliver 形）｜异步 result 帧（带 message_id/task_id/step_id）。`deadline`（COO 节律输入的 deadline 形）仅记入 task·**总编排不自定 deadline/时段门**。

### 1.3 执行流程（七步·技术时序）

1. **受理**：POST submit → 校 from/payload → 幂等键查重 → 生成 task_id → state=accepted → 202。
2. **定流程**：intent → flow_id（registry 查表·缺省 `direct-dispatch`）；无 → 422 + 拒绝事件留痕。
3. **选域**：target → seat → domain → base URL；未名 → 422（不猜）。
4. **派发**：生成 message_id → POST deliver → 记 step dispatched（message_id·ts）→ state=running。
5. **等回执**：同步 reply → step result；异步 → 等 result 帧（超时 `timeoutMs` 缺省 300000·照 seat-sessions 现役）→ 超时 state=timeout（挂账·可重试按 flow）。
6. **判门 / next**：缺省 gate = `ok:true` 即过 → 下一步；不过 → failed 或按 flow attempts 重试。**gate 判据的业务内容由验收主面给**（总编排只执行断言引用·不自造门）。
7. **收口**：state=closed → result 写 ledger → 可选通知提交方 → journal 留痕；**task_id 全链可引用**（COS 台账/COO 读数按 id 对表）。

### 1.4 状态机（最小集）

- task：`accepted → running → closed | failed | timeout`（取消=候·试点不实现）。
- step：`pending → dispatched → succeeded | failed | timeout`；`deferred`（席 busy 入 inbox 排队·属域 daemon 工作维护侧回报状态）。

### 1.5 与域 daemon 的边界与交接（契约表）

| 方向 | 报文 | 原语 | 判据 |
|---|---|---|---|
| 总编排 → 域 daemon | dispatch 帧 `{message_id, task_id, step_id, from, to, summary, message}` | 现役 `POST /internal/v1/agents/{id}/message`（→ 试点后 `/internal/v1/messages/send`） | 域 daemon 收；未注册席按其本域规则拒/挂 |
| 域 daemon → 总编排 | result 帧（message_id·ok·reply·session_id）｜read 面 `GET /internal/v1/metrics/domain`（只读拉取·非推送） | 结果回执 + 读面 | 同 message_id 对表 |
| 边界铁律 | 总编排**不直起停席**（席位生命周期=域 daemon）·**域 daemon 不跨域调度**（跨域=总编排）·域 daemon 无总编排亦可独立运行（TOS 挂→域内工作照常·队列积压可重放）·**「关总编排」的域不提供 `/orchestration/*` 面** | — | 接口面禁止项=防漂移硬约束 |

### 1.6 与 COS 流转的边界（技术面意见）

- 总编排**不替代** COS：记录/呈批/催办/台账/分诊仍归 COS 面；总编排调度 journal 只出**事实**（task_id/message_id/status/ts）→ COS 台账按 id 对表。
- 制度性事项（董事会令·呈批·跨域 COS 中转）仍走 COS 链（BOD↔该域 COS 中转）；总编排只承接「可派工的一段活」（tasks/submit 语义）。
- 对 COS 卷 2.2 流程七段：技术面实现落 ①受理 ④派发 ⑤执行 ⑥收口留痕；**②分诊 ③排程 属 COS/COO 制度面** → 总编排以「flow 参数 + deadline」读入，不代行。
- COS 巡检/催办腿可只读消费 `GET /internal/v1/orchestration/tasks?state=`（在途/卡住读数）。

### 1.7 试点最小落地（TOS·D-116 批前零动工）

- TOS 8708 侧新增：submit 薄端点 + flow `direct-dispatch` 静态表（1 条）+ task ledger/journal + task 查询 + dispatch 处 message_id 关联。**≈1–1.5 人日**。
- 不动：TCO_DAEMON_ROUTES · 8708 `/v1/dispatch` · `/internal/v1/agents/{id}/message` · TOS 席位面 dsh acp（DEM-054 现役零退化）。
- 验收锚（技术面）：一条 submit → task_id → dispatch → 席回执 → closed 的可审计链（**三件套同 message_id**：task 文件 + orchestration-journal + 域 daemon message journal）；幂等重放（同 idempotency_key 两次 submit → 同 task_id 一次执行）；未知 seat → 422。

### 1.8 IPD/FADE 未来接入形（只定 schema·零实现）

- 一个制度流程 = 一个 flow 文件；步骤 kind 扩集已留位（dispatch｜gate｜wait｜notify｜end）；`gate` 谓词引用由制度面/验收主面给。
- Flow schema 草案：

```json
{ "flow_id": "direct-dispatch", "version": 1,
  "steps": [ { "step_id": "s1", "kind": "dispatch",
               "target": "${payload.seat}", "timeoutMs": 300000, "next": [] } ] }
```

- 定义归口：流程「业务定义」（步骤/门禁/归属席）由 COS/COO 制度面出；schema 与解释器归 CTO 面；flow 文件版本化谁改谁签。

## 二 · 各域管理（四件·技术细化）

五域同形：TOS / TriRMC / TriMMC / TriMLC / TriRLC（同一 seat contract·引擎中立·v1 §三）；每件给 内容 / 行为面 / 接口 / 边界。

### 2.1 本域识别（Domain identity）

- **内容**：域正名（五枚举）·实例 id · host/version · 能力旗 `roles{orchestrator, thc, engine}`（orchestrator=总编排是否启用·thc=THC 席是否启用·engine ∈ thc|dsh-acp|dsh-headless|claude-code）· roster 对表（source-agents 只读：seat→domain 分域）。
- **行为面**：启动即自识（配置错 fail-closed 拒起：未知域名/缺 roster）；roster 变更重载（只读）；漂移 = 报（journal/告警）**不自动改名册**；域身份与 `thc <domain>` 启动态一致。
- **接口**（提案）：`GET /internal/v1/domain/identity` → `{domain, instanceId, host, version, roles:{orchestrator, thc, engine}, roster:{count, version, source}, startedAt, uptimeSec}`；现役 `/healthz` 不变。
- **边界**：域名/角色来自域配置（= thc <domain> 启动旗位·`--disable thc` 合法态）；名册真源 source-agents（CHO/CAO 链）·只读不改；不判「在岗」（CHO 面口径）。

### 2.2 席位维护（Seat maintenance）

- **内容**：seat registry（name → `{pid, sessionId, engine, launchMode(-n/-p/--daemon/-c), capabilities, lastHeartbeatAt, state}`）+ 席位态机 + 起停/重启/re-attach/懒拉起 + stale 判定 + 档位可观测。
- **行为面**：hello 注册帧（seat contract）→ registry；心跳 30s 级·缺 3 拍 → stale；席退出 → stopped；daemon 重启 → 读 registry 档 re-attach 或候 hello；`-p` 席按需懒拉起（首 deliver 时 spawn·同现 seat-sessions 单飞闸 + `--resume` 续档）；重启退避。
- **接口**：`POST /internal/v1/seats/hello`（`{seat, pid, sessionId, engine, capabilities}`）· `POST /internal/v1/seats/{seat}/heartbeat` · `GET /internal/v1/seats`（列表 + states + 档位）· `GET /internal/v1/seats/{seat}`。起停操作面 = `thc` CLI（`thc -n <seat>` 等）；**域 daemon 只维护 registry 与探活·不做子进程父**。
- **边界**：引擎内部（THC loop / dsh acp）不在维护面；会话内容归席；「在岗」定性归 CHO 面（daemon 只报心跳事实 ondutySecondsToday）；增席/改名走 source-agents（CHO/CAO 链）→ daemon 只读重载。

### 2.3 工作维护（Work maintenance）

- **内容**：本域工作实例（deliver → 席的一次执行）状态机 `received → dispatched → running → succeeded | failed | timeout | deferred`；单飞锁（per-session single-flight）；超时硬清（timeoutMs 缺省 300000·同现 seat-sessions B4/BN1）；**busy → DEFER 队列**（席 inbox 排队等窗）；`--resume` 续档；工作 journal（tasksToday / deliversToday）。
- **行为面**：deliver 前查席态 → idle：唤醒投递；busy：入席 inbox 排队（DEFER·不丢）；超时 → 记 timeout·强清；同 message_id 重投 → 幂等去重（不重复执行·返原结果）。
- **接口**：现役 `POST /internal/v1/agents/{employeeId}/message`（deliver·`{message, timeoutMs}` → `{ok, reply, task}`）· `POST /internal/v1/messages/send`（v1 §5.2·`{from, to, summary, message, message_id}` → `{ok, message_id, delivered: delivered|queued|deferred, queue_len}`）· `GET /internal/v1/work/status`（在途/队列读面·供 COO 在途链判据只读）· metrics/work 段。
- **边界**：工作来自总编排下达或本域自派·域内管执行与状态；**不跨域调度**（跨域经总编排）；不做制度流转（COS）；不做节律排程（COO）。

### 2.4 通信维护（Communication maintenance）

- **内容**：SendMessage 主通道（同域按名 deliver；跨域 → 转 TOS 总编排 routes）· message journal（append-only jsonl：ts/from/to/summary/message_id/outcome）· 每席 inbox 持久（JSONL·ack 位）· message_id 幂等去重 · **notify + seat-wake 域兜底**（触发判据：daemon 不可达 / deliver 返 ok:false / 席未注册超窗；同 message_id 幂等双投抑制）· from 认证（每席 seat token → seat·不符 403 fail-closed·试点 loopback-only + 单 token 起步并记录「from 弱认证」状态与升级时点）。
- **行为面**：send → 校 from → 查 registry → 同域 deliver（idle 即投·busy DEFER）→ outcome → journal；跨域 → 转总编排（routes 表·不直投他域）。
- **接口**：`POST /internal/v1/messages/send` · `GET /internal/v1/messages/{message_id}`（状态读）· `GET /internal/v1/messages/journal?since=`（COS 台账对表只读）· metrics/work.sendMessagesToday。
- **边界**：跨域制度往来照 COS 中转制度（BOD↔该域 COS 中转）；域 daemon 不跨域直投；不做「文书流转」（COS 面）；兜底只做机制不判业务。

## 三 · 边界总表（一页）

| 面 | 总调度编排（TOS·启用态） | 域 daemon（五域同形） | COS 流转（制度面） |
|---|---|---|---|
| 管什么 | 制度流程调度（流程/任务/步骤/门禁） | 本域四维护（识别·席位·工作·通信） | 记录/呈批/催办/台账/分诊 |
| 状态 | task / step 状态 | seat / message / work 状态 | 台账行 |
| 锚 id | task_id · step_id | message_id · seat | 台账号 |
| 物理 | TOS 8708 内模块（非第六种 daemon） | 五 daemon（8708/8710/8711/8712/8713） | COS 面 |
| 禁 | 不直管席生命周期·不自定节律/时段门 | 不跨域调度·不判在岗/计价·不改名册 | 不代裁专业、不代调度 |

- 数据流一句：**总编排定「做什么·给谁·走什么流程」→ 域 daemon 定「怎么认席·怎么养席·怎么记活·怎么送信」→ COS 定「怎么记·怎么呈·怎么催·怎么对账」**。

## 四 · 工作量与试点落地序（技术面）

- 公共件（v2/v3 已计·不重列）：seat contract · SendMessage 端点 · seat token · registry · metrics ≈2–3 人日。
- 本卷细化增量：
  - TOS 总编排层（submit + flow registry 1 条 + task ledger/journal + task 查询 + message_id 关联）≈1–1.5 人日
  - 域 daemon 四件接口面（identity / seats / work / messages 读面·TriRLC 先）≈1–1.5 人日
  - **增量合计 ≈2–3 人日** → 叠 v3 6–11 人日 → **全试点 ≈8–14 人日**（粗估）。
- 依赖序：①域 daemon 四件（TriRLC·与 seat contract 同根）→ ②TOS 总编排 submit+ledger → ③联调 message_id 对表 → ④验收锚。
- 不新建：工作流引擎 · DAG scheduler · 消息 broker · 数据库（JSONL + JSON 文件起步）。

## 五 · 风险（增量 R19–R24）

- **R19 总编排单点**：TOS 挂 → 总编排停。缓解：域 daemon 不依赖总编排（域内工作照常）；ledger 回放重建；试点期非关键路径。
- **R20 task_id/message_id 断链**：总编排 ledger 与域 daemon journal 对不上。缓解：message_id 由总编排生成随派发携带·双面落盘；验收锚含三件同 id 对表。
- **R21 抢先管席（越界）**：总编排碰席位起停 / 域 daemon 碰 orchestration。缓解：接口面禁止项（总编排无 seats/restart 端点·域 daemon 无 /orchestration/*）+ 边界表入卷 + 试点门审形。
- **R22 flow schema 过设计**：试点只做 direct-dispatch 单步·kind 扩集仅占位不实现（YAGNI）。
- **R23 from 弱认证**：试点 loopback-only + 单 token → 记录状态与升级时点（同 v1 §5.3）。
- **R24 双排程（COO 节律 vs 总编排）**：总编排不自定 deadline/时段门·只读入 deadline 形（技术面同意 COO 卷候裁点 B「一源」方向：总编排=唯一调度执行体·COO=规则+督办 owner·候 CEO 裁）。

## 六 · 对三方卷对齐点（技术面意见）

- **对 COS 卷 2.2 七段**：技术面实现落 ①④⑤⑥；②分诊 ③排程 属 COS/COO 制度面——总编排读入不代行；COS 4 节「调度 journal append-only·flow 版本化·读数只读」照接口落。
- **对 COO 卷 2.4**：节律规则归 COO；总编排不自定 deadline（技术面同意）；防双排程一源方向同意（候 CEO 裁）；COO 候裁点 A（D-27 v4 形态）技术面不持立场（制度语义归 COS/COO 面）·按最终裁落接口（dispatch 目标=席·带 message_id）。
- **对 CPO 面**：产品语义/体验面（THC 命令族 CLI 契约等已见 CTO v3 §二）不在本卷重复。
- **三句无歧义**：总编排不直管席 · 域 daemon 不跨域 · COS 不做调度。

## 七 · CTO 面候四方/CEO 确认点（技术面提案）

1. **总编排入口命名**：新薄入口 `POST /internal/v1/orchestration/submit`（TOS 侧）· 旧 `tasks/submit` / `/internal/v1/agent` / 8708 `/v1/dispatch` 语义登记、试点期物理不动——有异议可提。
2. **flow 定义归口**：schema 与解释器=CTO 面；流程内容/门禁/归属席=COS/COO 制度面出（flow 文件版本化谁改谁签）——请四方对表。
3. **域 daemon 四件接口面命名/字段**（identity · seats · work · messages · metrics）系技术面提案·四方可提修订。
4. **试点 flow 范围**：只接 `direct-dispatch` 单步（等价现役 dispatch）；IPD/FADE 只定 schema 零实现。

## 使用依据

- CEO 2026-12-22 晚口谕（BOD 转办·v3 定稿 5f8e45e20 批暂缓·「不急，把总调度编排具体内容和流程还有各域的管理也细化出来，让四席给规划和意见」）
- 增补十三 9feb55882 · 增补十四 d8fcd9f8c · 增补十五 6eb67b989
- CTO v1 8210e964c（§三 seat contract·§五 SendMessage）· v2 8f77a829f（§二 边界·§三 三域落法）· v3 0dde95d4e · 口径卷 a5fd6a380 + r1 236a1475e/f3acb7748
- COS 面规划卷 cos-dem055-refinement-orchestration-domain-mgmt-20261222.md · COO 面 coo-dem055-amend16-orchestration-management-plan-20261222.md
- 代码实锚：TriRLC app.ts:2609（`/internal/v1/agents/{employeeId}/message`）· app.ts:3163-3260（`/internal/v1/agent`）· app.ts:3766（`/internal/v1/tasks/submit`）· seat-sessions.ts（spawnSeat/`--resume`/单飞闸/超时）· send-message.ts（进程内桩）· agent-core loop.ts:179（usageSummary）· TriModel usage.ts
- TOS 实勘（SDE e73b1ef86）：8708 `/v1/dispatch` · DaemonDispatchExecutor · TCO_DAEMON_ROUTES（tcos.env）
