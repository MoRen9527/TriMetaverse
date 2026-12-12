# J2 · COO 审核卷：BOD→TOS→四域调度架构 · ②可靠性 + ⑤运维面（已实施质量）

- 落卷时刻：2026-12-12T15:55:00+0800（date 现查原值）
- 席位：m-duty-coo（sg 值席·联审 J2）
- 令源：BOD 派工 ntf-mxk3wl5znmga57 + 补充令 ntf-mxk42hvoxjlywd；授权件 tree-auth/v1（COS 签 + COO 联署 24cc1d5f4）
- 边界：只读审核 + 快照内静态复现 + sg 本地只读探针。零改码、零推现役仓、零动路由/token/隧道、零 daemon 重启。token 值零显示（D-46）
- 材料：
  - 设计卷五件：`/srv/fleet/_audit/tos-20261212/TriCompany/docs/engineering/tcos-*.md`（快照 bare dev 8171a71）
  - TOS 代码：快照 `src/os/{task-supervisor,task-lifecycle,native-first-router,dispatch-journal,trilc-executor,board-store,server}.ts`
  - TriRLC 代码：`git show 3d796c7:src/orchestration/seat-sessions.ts`、`origin/dev:src/server/app.ts`（9de5169 顶）
  - sg 探针：18711 / 18713 / 8710 / 8712 / 8708 的 healthz，加 `ss -ltnp` 和 `ps`
- 引用约定：`sup` = task-supervisor.ts，`life` = task-lifecycle.ts，`rtr` = native-first-router.ts，`jrn` = dispatch-journal.ts，`exe` = trilc-executor.ts，`bs` = board-store.ts，`srv` = server.ts，`seat` = TriRLC seat-sessions.ts@3d796c7，`app` = TriRLC app.ts@origin/dev

---

## 结论速览

**结论：已实施链路在正常路径上可以跑通（M4 四域验收全部 closed）。但它的故障路径没有被验证过：崩溃、超时、跨域不可达、重启和数据损坏这五类场景下，有多处会导致失忆、串号、误路由或任务卡死。**

- 已证实缺陷 9 项，其中 6 项已在快照内复现，读数见 §四
- 风险 9 项；通过项 6 项
- 分级：P0 共 1 项，P1 共 14 项，P2 共 5 项

---

## 一、审核结论

### ②可靠性

| # | 判定 | 结论 | 实证 |
|---|---|---|---|
| R1 | **已证实缺陷**（复现✓） | **「崩溃后用 --resume 重连」实际上不生效。** 子进程退出时，exit 回调会把它从 Map 中删掉；下次 deliver 时 `procs.get()` 取到的是 undefined，于是 `spawnSeat(def, undefined)` 起了一个全新会话，原会话的上下文全部丢失，`restarts` 计数也归零。另外 sessionId 只存在内存 Map 里，TriRLC daemon 一重启，14 席会同时失忆。 | seat:171-177（exit 时 `procs.delete`）、seat:186-188（resume 分支取不到）、seat:133（restarts 归零）；对照设计声明 seat:5-6、m45 卷 §2 第 23 行；复现读数 §四-④ |
| R2 | **已证实缺陷**（复现✓） | **同一席并发投递时回执串号。** 代码头注释声明「busy 拒绝」，但 deliver 没有实现这一点：第二个请求的信封照样写进 stdin；第一条 result 到达时 `waiters.splice(0)` 会把**所有**等待者一起 resolve，B 拿到的是 A 的回复，而 B 自己那一轮的 result 没有等待者，直接丢失。 | seat:9（声明）、seat:156-159、seat:196-206；复现读数 §四-⑤ |
| R3 | **已证实缺陷** | **一轮超时会把所有等待者都判失败，而且不中断子进程。** 超时回调同样 `splice(0)` 全部 resolve；子进程仍在跑那一轮，它后面吐出的旧 result 会被下一次 deliver 的等待者收走（跨轮串号）。 | seat:197-202；seat 中没有任何 interrupt 或 kill 调用 |
| R4 | **已证实缺陷**（复现✓） | **监督器缺少 r-local 的 COS 映射（两张表已漂移）。** 路由表有 `r-local→r-cos`，监督器自己那张表没有。r-local 任务的 accept_timeout、verify_overdue 和 escalated 通知，目标会是 `undefined`；执行器路由匹配不到，就静默回落到 daemonBaseUrl（缺省是 R-HY 8710），请求变成 `/internal/v1/agents/undefined/message`，于是跨域打错、返回 404，催办失败。 | rtr:21-26 对照 sup:27-31；sup:99-101；exe:35-42（回落 daemonBaseUrl）；复现读数 §四-① |
| R5 | **已证实缺陷**（复现✓） | **escalated 是吸收态，没有出口。** heartbeat、submit 都拒绝 escalated 状态，close 要求 verifying 状态，server 也没有任何解除、重新排队或 park 的端点。另外，目标就是域 COS 的任务只发一次、没有兜底，一次临时故障就会直接 escalated。结果是：一次隧道抖动，任务就再也无法经 TOS 关单。 | life:46-48、66-68、85；rtr:64-74（直达 COS 一失即 escalated）、152-155；srv 路由表 85-280 行中没有解除端点；复现读数 §四-② |
| R6 | **已证实缺陷**（复现✓） | **监督扫描窗上限 1000 条，并且按 updated_at 倒序截断，偏偏挤掉最该被盯的停滞件。** 任务总数超过 1000 后，最久没有更新的在途任务会掉出扫描窗，accept、heartbeat 两类 watcher 对它都失明。 | jrn:125-129；sup:52；复现读数 §四-③（1001 件中 stale-0 不在窗内） |
| R7 | **已证实缺陷** | **三层超时等长，都是 300s，会出现中止竞态，可能导致重复投递。** TOS 执行器 300s → TriRLC deliver 取请求体里的 timeoutMs，即 300s → 子 CLI `--timeout-ms 300000`。外层与内层同时到点，中间还有隧道时延，所以外层往往先中止，TOS 记为 `daemon unreachable: aborted`，接着走 `COS_UNREACHABLE` 兜底，桥再投一次。此时原轮可能已经完成或仍在跑，于是重复投递，并和 R2 的串号叠加。 | exe:15、43、64；app:2550-2553；seat:123；rtr:84-86 |
| R8 | 风险 | **崩溃时在途的投递不会被重新驱动，而且 accept 催办不携带任务正文。** routeDispatch 先落账再执行；如果 TOS 在执行期间崩溃，重启后只会恢复状态，不会重发。15 分钟后 accept 催办发给域 COS，内容只有 msg_id 等元数据，不含 `task.message`，COS 无从执行。「已落账、未送达」的任务就此僵住。 | rtr:50-57、80；sup:102-108（描述中没有正文） |
| R9 | 风险 | **watcher 是单飞串行，并且逐个 await 催办投递。** 慢域（M4 的 m-sg 时延 59s，超时 300s）会拖住整轮扫描，其余任务的阈值随之实际漂移。TOS 长时间停机后重启，按绝对时间戳计算，到期任务会同时触发，形成催办潮，因为去重只按单任务。 | sup:47-77、110-113；m4 卷 §3 时延表 |
| R10 | 风险 | **懒拉起实际上变成了「拉起后永久常驻」。** 没有空闲回收，席位一旦拉起就一直活着，内存上限只受 14 席约束，没有封顶策略。首派要冷启动，加上 R1，每次崩溃都是一次「冷启动且失忆」。 | seat 全文没有 idle reaper；m45 卷 §1 首派 21.8s 对比 r-cto 1.8s |
| R11 | 通过（附注） | 关单三门实现与设计一致：必须 verifying、证据非空、verifier≠target；rejected 回到 in_progress 并计返工次数。附注：三门本身没有问题，但三门对 escalated 不可达，见 R5。 | life:79-105 |
| R12 | 通过 | msg_id 幂等：重复 create 返回原任务，不会再投；重启后从 JSONL 重建任务表。 | jrn:58-73、81-84 |
| R13 | 通过 | 兜底恰好一次：已兜底或已送达的任务再兜底会被拒绝并记账。 | rtr fallback：130-133 |
| R14 | 通过 | 单飞锁防重入，催办有 30 分钟去重窗，四种终态不再催办。 | sup:48-49、55、82 |

### ⑤运维面

| # | 判定 | 结论 | 实证 |
|---|---|---|---|
| **P0-1** | **已证实缺陷（拓扑面）** | **执行席所在的三个域结构性地够不到 M3 的 heartbeat、submit、close 端点。** TOS 只监听本机回环 `127.0.0.1:8708`，不对外开放；sg 探针 8708 返回 000（连接被拒）。监督器发出的催办文本却要求席位「通过 TOS heartbeat/submit/close 端点更新进展」。所以 m-sg、m-local、r-local 三个域里，任何超过 30 分钟的任务都必然经历 stall → 两轮催办 → escalated，而 escalated 又是吸收态（R5），任务再也关不了单。M4 验收能全部 closed，是因为 verifier=bod 在 TOS 本机代为关单，并不能证明执行席自己能闭环。**保留意见：** sg 侧已实证不可达；dev 侧与 R-HY 侧是否存在中继或反向转发，sg 不可见，列为候件 C-1。 | m1 卷第 22 行；sup:107（催办文本）；sg 探针 `8708 → 000`；`ss` 中 sg 没有 8708 转发；m4 卷 §1「verifier=bod」 |
| O1 | **已证实缺陷** | **TOS 单点故障会被放大：成员面的一个坏文件能拖垮派发面。** `board-members.json` 只要损坏，`JSON.parse` 未捕获就会抛出，createOsServer 跟着抛出，TOS 整体起不来，派发和监督同时停摆。另外，journal 和 board 的默认路径都相对 `process.cwd()`；systemd 的 WorkingDirectory 一旦漂移，TOS 会带着空账启动：历史任务不可见，msg_id 去重失效，重放就会重投。 | bs:62（无 try）；srv:93；jrn:136-138、bs:208-213（相对 cwd）；同类 cwd 脆弱性的现场旁证见 O6 |
| O2 | **已证实缺陷** | **TOS 和四域 daemon 的 healthz 都只报存活，可诊断性不足。** TOS healthz 固定返回 `ok:true`，不报监督器是否在跑、上次扫描时间、journal 体量、跳过的坏行数和路由条数。四域 daemon 的 healthz 都不报构建身份（commit/版本），没法发现「dist 和 src 不一致」——而这正是 M4.5 卷记录的「本窗最大坑」。 | srv:117-123（实为 L33-39）；sg 探针原文：18711 / 18713 / 8710 / 8712 的 healthz 中都没有 commit 或 version 字段；m45 卷 §3-1 |
| O3 | **已证实缺陷** | **派发审计是虚接的。** createOsServer 里真正负责派发的执行器没有注入 onAudit；main 分支另建了第二个带 onAudit 的执行器，但从来没有被调用，所以 `task_dispatched` 审计事件实际上不会落账。代码注释声称「executor 记 task_dispatched」，与实现不符。 | srv:88-91（真执行器无 onAudit）对照 srv:111-116（第二实例只构造、不使用）；注释在 srv:101-102 |
| O4 | **已证实缺陷** | **路由配置出错时会静默误路由。** `TCOS_DAEMON_ROUTES` 的 JSON 解析一旦失败，会被静默吞成 `{}`；之后所有匹配不到路由的 employeeId 都回落到 daemonBaseUrl（缺省是 R-HY 8710），不打日志，healthz 也看不出来。 | srv:87、107-110；exe:35-41 |
| O5 | 风险 | **隧道织物（keeper 和 tunnel unit）不在版本控制里，链路活性也只有间接读数。** 在 sg 可见的 TriMLC、TriRLC、TriCompany 三个仓的 origin/dev 上 grep `wake-tunnel`、`ServerAliveInterval`、`ExitOnForwardFailure`，除文档外零命中；`tcos-tunnel-*.service` 同样零命中，配置无法评审、无法重建。现场读数：sg 上 18711、18713 由 sshd 反向转发监听（backlog=128）；18711 的 healthz 显示 `mc.totalFailures=8`、`lastFailureClass="timeout (5000ms)"`、`lastFailureAt=07:28:19Z`、`alarmSent=false`，说明 R 面链路有间歇超时，但没有告警。 | 三仓 git grep 零命中；sg 探针原文 |
| O6 | 风险（现场） | **sg 本机 8710 上有一个影子 TriRMC 进程。** pid 1110066，已运行 707184s（约 8.2 天），**cwd 是 `/srv/fleet/TriRMC (deleted)`**，运行的是已被替换目录的旧代码。它 `jobCount=0`，healthz 却仍报 `ok:true`，属于假绿。它不是四域编排对象（r-duty→8710 指的是 R-HY 侧），但占着「8710=trirmc」这个名位，排障时容易误读。只记录，未处置。 | `ss -ltnp` / `ps` / `readlink /proc/1110066/cwd` 读数 §四-⑥ |
| O7 | 风险 | **席位层排障面会把崩溃证据抹掉。** 子进程崩溃时 `procs.delete` 把 lastError 和 restarts 一起删了，`GET agents?scope=seat` 显示的是干净的 stopped，只有席位日志里还留着 stderr。`lastReplyAt` 永远是 undefined。另外 `seat-<seat>.log` 无限追加、不轮转；名册 JSON 解析失败时会静默改写回 14 席缺省，覆盖运维手工改过的名册。 | seat:176、110、163-169、82-84 |
| O8 | 风险 | **journal 每个事件都追加完整任务快照（含不断增长的 route_history），没有压缩也没有轮转。** 启动时整文件读入内存，所以重启耗时和内存会随运行时长持续上升；中段坏行会被静默跳过（注释说只针对尾行），也没有计数。 | jrn:112-118、58-73 |
| O9 | 风险 | **监督阈值配置在非法输入时不会安全失败。** 用 `Number(env ?? fallback)` 读取：非数字得到 NaN，watcher 永远不触发（静默）；空串得到 0，每轮都触发。另外 TOS 没有 SIGTERM/SIGINT 处理，重启时在途催办可能被腰斩，而计数已经 +1，导致漏发一次。 | sup:16-23；srv 全文没有 `process.on` |

---

## 二、分级建议（优化方案输入）

| 级 | 项 | 建议 |
|---|---|---|
| **P0** | P0-1 + R5 | ①为执行席提供可达的进展上报通道：各域 daemon 增加 `/internal/v1/tasks/{msg_id}/heartbeat\|submit` 代理并转发到 TOS，或由 TOS 反向轮询域侧进展，两种做法二选一，**需 CTO 裁定**；②给 escalated 增加出口：`POST /v1/tasks/{msg_id}/resume`（要求 COS 或 board 鉴权，回到 in_progress，并记录人工介入）和 `/park`；③目标是域 COS 的任务增加与普通目标同形的「一次兜底」，不要一失即 escalated |
| P1 | R1 | 把 seat→sessionId 落盘到 `<dataDir>/seat-state.json`，原子写；exit 时保留 sessionId，只清除进程句柄；deliver 时从持久态取 resumeId |
| P1 | R2 / R3 | 每席加单飞闸，busy 时立即返回 `seat_busy`（与头注释一致）；waiter 绑定本轮 id，result 只 resolve 本轮；超时向子进程发 `control_request interrupt`（CLI 已支持该子集），拿不到确认就 kill，再走 R1 续档 |
| P1 | R4 / O4 | COS_HANDLE 合并为单一来源，由 router 导出、supervisor 引用；执行器路由匹配不到时显式报错（`NO_ROUTE`），**禁止回落到缺省 base**；路由 JSON 解析失败时拒绝启动，或在 healthz 暴露 `routes_loaded=false` |
| P1 | R6 | 监督扫描改为全量非终态集合，按 lifecycle 建索引，与展示用的 `list()` 解耦 |
| P1 | R7 | 超时梯严格递减：子 CLI < seat deliver < daemon < TOS 执行器（例如 240 / 270 / 285 / 300s）；TOS 判定超时后先查询域侧这轮是否已完成，再决定是否兜底 |
| P1 | R8 / R9 | accept 催办带上原任务正文；对未送达的任务做重新驱动（在 dispatched_cos 状态下超过阈值就重新执行，靠 msg_id 幂等保护）；催办投递改为有界并发、不阻塞扫描；重启后催办加抖动并限速 |
| P1 | O1 | board 加载失败时降级（成员面只读告警），不阻断派发面；状态路径强制使用绝对路径 env（缺失就拒绝启动），并在启动日志打印实际路径 |
| P1 | O2 / O3 | TOS healthz 增加 `supervisor{running,last_sweep_at,last_sweep_ms}`、`journal{tasks,bytes,skipped_lines}`、`routes_loaded`；四域 healthz 增加 `build{commit,dist_built_at}`；真执行器注入 onAudit，删掉第二实例 |
| P1 | O5 | keeper 脚本和 tunnel unit 纳入版本控制（宿主资产仓），统一 `ServerAliveInterval` / `ExitOnForwardFailure=yes` / 自动重连三项；18711 的 mc 链路失败加告警门（alarmSent 现为 false） |
| P1 | O6 | 勘定 sg 8710 影子 TriRMC 的归属（是残留还是在役），确认后按 restart discipline 处置；**sg 不处置**，候 BOD 派单 |
| P2 | R10 | 懒拉起保留为缺省（理由见下）；增加空闲回收（例如 30 分钟无回合就优雅停止并续档）；r-cos 可选预热 |
| P2 | O7 | 崩溃后状态面保留 `lastError`、`restarts`、`lastExitAt`；补上 `lastReplyAt`；席位日志按大小轮转；名册解析失败时拒绝启动并告警，禁止覆盖 |
| P2 | O8 | journal 定期压缩（每个 msg_id 只保留终态快照），按体量轮转；坏行计数暴露到 healthz |
| P2 | O9 | 阈值解析失败或数值不合理（NaN、≤0）时拒绝启动，或回落缺省并告警；加 SIGTERM 优雅关闭，等在途催办完成后再落账 |

**懒拉起与常驻的权衡结论：** 保留懒拉起，再加空闲回收和持久化续档。依据有三点：14 席满载常驻的内存成本没有对应收益；首派的冷启动代价（m45 卷首派 21.8s）对异步任务来说可以接受；**真正的问题不在懒拉起，而在续档失效（R1）**——修好之后，懒拉起加续档在语义上等价于常驻，资源占用却更省。

---

## 三、测试案建议（每项附机械判据，含负路径）

| 案 | 对应 | 步骤 | 机械判据 |
|---|---|---|---|
| T-01 | R1 | 拉起席位 → kill 子进程 → 再次 deliver | 第二次 spawn 的 argv 中含 `--resume <首轮 sessionId>`，且回执 sessionId 与首轮相同 |
| T-02 | R1 | TriRLC daemon 重启后对同一席 deliver | sessionId 与重启前相同（读 seat-state.json） |
| T-03 | R2（负） | 同一席并发两次 deliver | 第二个请求立即返回 `seat_busy`，第一个的 reply 只给第一个调用方 |
| T-04 | R3（负） | 让子进程卡住，超过超时时间 | 超时后子进程收到 interrupt 或被 kill；下一轮的 reply 不含上一轮的内容 |
| T-05 | R4 | r-local 任务越过 accept 阈值 | 催办 employeeId 是 `r-cos`，URL 指向 8711 路由，journal 记 `nudge_sent` |
| T-06 | O4（负） | 设置非法 `TCOS_DAEMON_ROUTES` | 拒绝启动，或 healthz `routes_loaded=false`；对未知前缀派发返回 `NO_ROUTE`，零请求打到 8710 |
| T-07 | R5 | 直达 COS 的任务第一次执行失败 | 先进入一次兜底，不直接 escalated；escalated 之后调 `/resume`（带鉴权）回到 in_progress，并能走完 submit → close |
| T-08 | R5（负） | 无鉴权调用 `/resume` | 401，lifecycle 不变 |
| T-09 | R6 | 1001 件任务，其中最旧的一件处于 dispatched 状态并且超过阈值 | 该件被催办（journal 中有 nudge 事件） |
| T-10 | R7 | 让内层在 299s 时完成 | 外层没有中止，没有触发兜底，桥调用次数为 0 |
| T-11 | R8 | TOS 在执行期间被 kill，然后重启 | 超过阈值后自动重发一次（同一 msg_id），目标只收到一份正文；accept 催办正文包含原任务 |
| T-12 | R9 | 一个域的执行器人为加 60s 延迟，同时有 10 个其他任务到期 | 其他任务的催办时间偏差 ≤ intervalMs |
| T-13 | P0-1 | m-sg 执行席经域侧代理调 heartbeat 和 submit | 返回 200，lifecycle 依次变为 in_progress → verifying；30 分钟内不出现 stall |
| T-14 | P0-1（负） | 执行席不调 heartbeat，超过 30 分钟 | 被标 stalled 并收到催办，且该任务仍然可以被恢复和关单 |
| T-15 | O1（负） | board-members.json 写入非法 JSON 后启动 TOS | TOS 照常启动，`/v1/dispatch` 可用，healthz 报 `board:degraded` |
| T-16 | O1（负） | 从另一个 cwd 启动 TOS，且不设置路径 env | 拒绝启动，或在启动日志打印绝对路径并告警；不会静默带空账运行 |
| T-17 | O2 / O3 | 派发一件任务 | `/v1/audit` 中出现一条 `task_dispatched`；healthz 的 `supervisor.last_sweep_at` 在 2×intervalMs 以内 |
| T-18 | O5 | 断开 dev→sg 反向隧道 60 秒后恢复 | keeper 在 N 秒内自动重建；18711 的 healthz 恢复 200；期间 mc 告警触发一次 |
| T-19 | O7（负） | 损坏 seats-rlocal.json 后启动 | 拒绝加载并告警，原文件不被覆盖 |

---

## 四、简单验证读数（只读快照复现 + sg 只读探针，零现役触面）

复现方法：把快照源码拷到 scratchpad（只把 import 路径从 `.js` 改为 `.ts`），用 `/opt/node22/bin/node --experimental-transform-types` 运行；数据目录用 `mkdtemp` 建的临时目录。seat 复现用一个伪 CLI 记录 argv，替代 `dist/cli.js`。读数时刻 2026-12-12T07:54:27Z。

```
① T1 r-local accept nudge employeeId = undefined (expected "r-cos")
② C1 after one transient failure lifecycle = escalated
   C1 heartbeat refused: invalid_lifecycle_for_heartbeat:escalated
   C1 submit refused: invalid_lifecycle_for_submit:escalated
③ J-c journal count = 1001 ; stale-0 in supervisor scan window = false
④ D1 turn1 ok= true session= S-2526386
   D1 turn2 session= S-2526413 (continuity expected = S-2526386)
   D1 2nd spawn has --resume: false
⑤ D2 concurrent: A.reply= R-S-2526420  B.reply= R-S-2526420  (both resolved by first result= true )
```

sg 探针（2026-12-12T07:50:07Z）：

```
18711 → 200 0.166s  service=trilc  mc_link=connected  mc.totalFailures=8  lastFailureClass="timeout (5000ms)"  lastFailureAt=07:28:19.544Z  alarmSent=false
18713 → 200 0.357s  service=trimlc mc_link=connected  uptime=49170
8710  → 200 0.001s  service=trirmc cron.jobCount=0
8712  → 200 0.001s  service=trimc  cron.jobCount=16  consecutiveFailures=1
8708  → 000         （TOS 在 sg 侧不可直达，与任务书一致）
⑥ 8710 pid=1110066 etimes=707184s  cmd="/opt/node22/bin/node dist/src/index.js"  cwd="/srv/fleet/TriRMC (deleted)"
   8712 pid=3733661 etimes=65590s  cwd=/srv/fleet/TriMMC
   18711/18713 监听 backlog=128（sshd 反向转发形）
```

---

## 五、实施归属（sg=设计审核面，不施工；施工经 BOD 派到对应域）

| 项 | 施工域 |
|---|---|
| P0-1（执行席进展上报通道） | **TOS 面**（TriCompany src/os，TOS 宿主）+ **TriRMC / TriMLC / TriRLC** 三个 daemon 各加代理端点。路线二选一，先呈 CTO 裁定；属重大架构变更，按 §〇-5 先呈 BOD 转 CEO |
| R5、R4、R6、R8、R9、O1、O2（TOS 部分）、O3、O4、O8、O9 | **TOS 面**（TriCompany src/os）→ 经 BOD 派施工域（候 BOD 指派） |
| R1、R2、R3、R10、O7 | **TriRLC**（seat-sessions.ts / app.ts） |
| R7（超时梯） | **TOS 面** + **TriRLC**（与 TriMLC、TriRMC 同形对齐） |
| O2（四域 healthz 构建身份） | **TriRLC / TriMLC / TriRMC / TriMMC** 各自 daemon（TriMMC 也经 BOD 派，sg 不自施工） |
| O5（keeper 与 tunnel unit 入库、告警门） | **TriMLC / TriRLC**（dev keeper）+ **TOS 面**（tcos-tunnel-*.service） |
| O6（sg 8710 影子进程勘定与处置） | **TriRMC**（运维面），经 BOD 派；sg 只做本卷记录 |

---

## 六、候件（sg 不可见，如实标记，不推断补值）

- **C-1**：dev 侧与 R-HY 侧是否存在把 8708 中继给执行席的路径（决定 P0-1 的覆盖面）
- **C-2**：TOS 生产环境是否设置了 `TCOS_DISPATCH_JOURNAL` 和 `TCOS_BOARD_DATA_DIR` 的绝对路径，以及 systemd 的 WorkingDirectory 和 Restart 策略（决定 O1 的现实暴露度）
- **C-3**：TOS 现役 journal 的体量、任务数、坏行数（决定 R6、O8 的紧迫度）
- **C-4**：keeper 和 tunnel unit 的实际配置文件（O5）
- **C-5**：TOS 现役的 `TCOS_WATCH_*` 取值（O9）

以上经 COS 转 BOD 取读数。

—— m-duty-coo（J2·COO），2026-12-12T15:55:00+0800
