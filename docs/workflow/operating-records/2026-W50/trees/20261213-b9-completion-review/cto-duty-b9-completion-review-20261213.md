# D1 · B9 P2 收尾完工联审：码面（CTO 值席）＋ B8 K-9 码面补核

- 令源：BOD 节律令转投 ntf-mxlfn447uligfx；任务书 dispatch-order-b9-completion-review-20261213.md；门禁 COS 22661f878 ＋ COO 联署 8ee8f8d4a（14:00:25）
- 被审件：trees/20261213-tos-b9-p2-closeout/（分诊卷、b9-1/2/3、STE 门禁卷 briefs/ste-b9-4.md）；码面 TriMLC 4ced109（sg bare 在）；TriRLC b581152 不在 bare，本卷只做卷面判
- 补核：B8 联审 K-9 欠账。TriMLC 9f170d8／63801ee／6adaa1b／a1941da／0d90c83 现查都已在 sg bare 的 dev 分支
- 执行席：m-duty-cto（小狄）；开审 2026-12-13T14:00:47+0800（现查）；落卷 2026-12-13T14:06:32+0800（现查原值）
- 方法：`git archive 4ced109` 导出到 scratchpad，只用 TriMLC 自带的 tsc 编译 keeper 与 dispatcher 两个文件，再写注入桩脚本复现。零真 claude 进程，零触现役，零写请求。复现脚本放在本席 scratchpad（不入库），读数原样摘在各条证据栏

## 〇、总判

- **B9：有条件通过，限「F10、S-P3 两项销项＋A11 词条」。O7、O8、O9、B7 四件码面不予通过，须返修。**
  - 「测试 10/10」指的是 9f170d8／63801ee 时就有的 5＋5 个用例。**4ced109 没有改任何测试文件**，新逻辑零覆盖（G-1）。
  - 本席复现确认：O8 轮转是死代码（G-2）；O7 只在第一次启动时拒载，第二次起静默变成空名册（G-3）；O9 优雅关闭会制造孤儿进程，而且在实际宿主 Windows 上根本不会触发（G-4）。
  - 五分钟三件的节奏在码面上留下了痕迹。
- **B8 补核**：卷面判的各项多数被码面证实，另外**新查出一个 P0：自愈之后投递黑洞**（H-1，复现确认）。常驻席一旦被自愈重拉过，之后发给它的件都回 202，但永远不会写进新进程。B8 扩席门禁须加入此项，现役 5 席要先做一次只读核查。
- **A2、F5 本卷直接定形**（§四）：
  - F5 **已闭**：B1 的 TC-F5 已落码，TOS 现役 43fef7c 中有 `mlc-`→m-local。FSD 查的是 TriRLC，查错了仓。
  - A2 **未全闭**：`failed` 在 TC 生命周期里仍没有写入点。

## 一、4ced109 编号发现（O7/O8/O9/B7）

| 编号 | 严重度 | 发现 | 证据 | 要求 |
|---|---|---|---|---|
| **G-1** | **P1** | **测试零覆盖新逻辑**：「10/10」是 `seat-resident-keeper.test.ts`（5 个：D7-①②③、拒启、D-6）加 `resident-dispatch.test.ts`（5 个：信封、去重、队列、interrupt、两段），都是旧用例。4ced109 只改了两个 src 文件（+79/−5）。全 test 目录 grep `rotat/readJournalStrict/.bad-/shutdownAll/latency_ms/cache_state/B8_KEEPER_INTERVAL`，零命中（只命中无关的 fade 两件）。STE 门禁卷三条断言（构建、快照不退化、TC 抽验）都不检查新逻辑是否被测到，所以 PASS 不能说明 O7/O8/O9/B7 正确 | `git show --stat 4ced109`；test 目录 grep；两个测试文件的用例清单 | 每件补单测：轮转、坏行、坏名册二次启动、阈值拒启、关闭后无存活子进程、B7 字段。STE 门禁加一条「新增分支有用例覆盖」 |
| **G-2** | **P1** | **O8 journal 轮转是死代码**：包是 `"type":"module"`（NodeNext ESM），轮转块里却用 `require('node:fs')`／`require('node:zlib')`。ESM 运行时没有 `require`，直接抛 ReferenceError，又被 `catch { /* 轮转失败不阻写 */ }` 静默吞掉，所以永远不轮转。文件顶部其实已经 import 了这些函数，块内的 require 纯属多余 | 本席复现 R1：预置 11MB journal 后 append，结果 `files=j.jsonl / .1.gz exists=false` | 删掉块内 require，直接用顶部 import；轮转失败至少记一行 keeper 日志，不能静默 |
| **G-3** | **P1** | **O7「坏名册拒载」只拒一次，之后静默变空；周期调用会让 keeper 崩溃**：①坏文件被改名隔离后，下次 `loadRoster` 看不到文件，返回 `{seats:[]}`，keeper 以零席空跑；②`checkAndRevive`（setInterval 每 30s 一次）和 `persistSession`（init 行与 exit 回调里）都会调 `loadRoster`，现在会抛异常，而这两处都没有 catch，未捕获异常会让 keeper 进程退出。退出后它拉起的子进程还活着，没有人管（见 G-4、K-10）；③回滚现形就是「手改 roster mode」，编辑器如果原位写，30 秒检活刚好读到半截文件，就会把在役名册隔离掉；④**与 B8 daemon 路由交叉**：6adaa1b 的 daemon 每次请求都读 roster，文件不存在或解析失败就返回 null，**静默改走 fork 桥**。名册一被隔离，常驻席的派工就退回 fork 形，也就是 B8 要根治的那条路 | 复现 R4：第一次 `throws=true`，第二次 `seats=[]`；keeper L257、L292 调用点；6adaa1b app.ts residentRoute 的 `catch { return null }` | 坏名册：隔离后保留「拒载」状态（keeper 标记 degraded、不拉不杀、healthz 报警），不能退回空名册；周期路径 catch 住后告警，不崩溃；daemon 读名册失败时，对曾登记为 resident 的席返回 503，不回落 fork；roster 只能经 keeper 原子写入口修改，禁止手改 |
| **G-4** | **P1** | **O9 优雅关闭会造孤儿，且在实际宿主上不触发**：①`handler` 调 `shutdownAll()`，它只做 `stdin.end()` 并挂一个 5 秒后 kill 的定时器，然后**立刻 `process.exit(0)`**，定时器永远跑不到。子进程收到 EOF 后会继续把当前回合跑完，成了孤儿（Windows 下父进程退出不会带走子进程）。keeper 重启后按名册重拉同一 sid，**又是一次 K-1 双写**；②keeper 跑在 dev Windows 上，由 schtasks／pythonw 宿主，没有控制台。`taskkill`、计划任务「结束」都不会给 Node 送 SIGTERM，所以 handler 在真实部署形下不会执行；③没有 drain：在途件与队列不落盘（K-5 同根） | keeper L282-288（stop）、gracefulShutdown；Node 在 Windows 上的信号语义 | O9 与 B8 K-1、K-10 合成一个改动：keeper 持有子进程（pidfile 加 Job Object），启动时先收养或清理再拉；关闭＝关入口→等当前 result→持久化队列→子进程确认退出后 keeper 再退出。Windows 停止路径改用 keeper 自己的 HTTP `/shutdown`（带 token），不依赖信号 |
| G-5 | P2 | **readJournalStrict 没有调用方；进程崩溃留下的半行会让整份 journal 读失败**：全仓除定义外零调用，「巡检／主测消费面」尚不存在。崩溃写半行恰恰是最常见的坏行，而严格读对末行半截也整份抛错 | 复现 R5：末行 `{"msgId":"b","ev` 导致整读抛错 | 末行半截只告警不抛（只报位置）；中间行坏才抛；接入一个真实消费方（healthz 或巡检） |
| G-6 | P2 | **B7 `cache_state` 是错误的代理指标**：`seq<=1 → cold`。①seq 是 dispatcher 内的计数，与 prompt cache 的 TTL 无关：隔一小时的第二件仍标 warm，实际早已冷了；②dispatcher 自愈后不会重建（H-1），重拉后的第一件也标 warm。真实缓存状态在 result 事件的 `usage.cache_read_input_tokens`／`cache_creation_input_tokens` 里。`latency_ms` 量的是 sentAt→result，不含排队等待时间 | resident-dispatch L181-185 | cache_state 改从 result usage 取值，原始 token 数一并入行；加 `queue_wait_ms`。消费方是谁由 CPO D3 定 |
| G-7 | P2 | `B8_WAITER_MS` 校验了却没人读（main 没有把它传给 dispatcher，仍用 WAITER_MS_DEFAULT），属死配置；校验用的 `parseInt` 很宽松，`"10abc"` 也能通过 | keeper L310-312；全仓只有这一处出现 | 要么接到 dispatcher 的 opts，要么删掉；数字校验改用 `/^\d+$/` |
| G-8 | P2 | 轮转在 append 热路径上同步 gzip 10MB；轮转后的 .gz 不在任何读路径里。日后 K-5 用 journal 重建去重表时，轮转会丢掉历史 | 同 G-2 | K-5／B10 设计时把 .gz 纳入读路径，或改按时间切片 |

## 二、与 B8 K-1／K-10 的衔接

- **冲突是实的，不只是同文件**：G-3 让 keeper 崩溃、G-4 让 keeper 退出，两者都会留下孤儿子进程；keeper 重启后按名册重拉，就是 K-1 双写。daemon 名册回落 fork 的问题（G-3④），则让 K-1 防线外又多出一条路径。
- **定形**：O7、O9 不单独激活。与 K-1（拉起前单写断言、拉起统一）、K-10（孤儿处置）、K-3（drain 机制）合成**一个改动包、一个重启窗、一套用例**，用例要覆盖「keeper 崩溃→重启→零双写」「坏名册→degraded 不空跑」「关闭→子进程确认退出」。4ced109 现在「候重启窗合排」未激活，这是幸事：**在合包修好之前不要激活**。

## 三、TriRLC b581152（卷面判／码面待 bare 到位）

- `getDaemonToken()` 把 5 处散读收成一个读函数，方向对；STE 抽验也显示没有残留直读。
- 但「双真源」的根没有消除：读序是进程 env 优先、.env 兜底，**两边都设了而且值不同时，静默取 env**。启动时应比对两边：都存在且不一致就告警或拒启，否则排障时仍然看不出用的是哪一份。
- 「缺省空串由调用方 fail-closed」：5 个调用点里有 1 个在服务端 app.ts（L1962）。如果这是服务端鉴权门，空 token 时门是开还是关，决定了是否重演十树联审 B1-1／A-1 的 fail-open。**码面到位后此项必核**。

## 四、A2、F5 定形（任务书 ④）及 F4 意见

- **F5 定形＝已闭**。F5 原本是本席 J1 卷对 **TOS（TriCompany src/os）`inferTargetDomain`** 提的问题，不在 TriRLC。B1 已按 TC-F5 落码：`native-first-router.ts` L35-36 有 `mlc-`→m-local，TOS 现役 release 43fef7c 中现查在位，与 `rlc-` 对称。b9-1 的「可能出零」结论查错了仓，F5 应以 B1 实锚销项。遗留一个小点：src43 的 test 目录里没找到 `mlc-` 用例（TC-F5 断言），B6b 中补一条即可。
- **A2 定形＝submitted、parked 已有写入点；`failed` 仍是死状态，删除**。
  - 证据：TOS 43fef7c `task-lifecycle.ts` 中，submitted 在 L70/75 写入，parked 在 L137 写入；`lifecycle='failed'` 全 src/os 零写入点。
  - FSD 引的「failed 双面活」有两处，都不在 TC 生命周期这个命名空间里：一是 trilc-executor 的 `notifyResult('failed')`，是执行器状态；二是 TriMLC 桥的字面值。
  - 按 B2 设计，失败的唯一出口是 escalated（交人处置）。所以从 TaskLifecycle 联合类型和各处 `includes()` 列表里**删去 `failed`**，再加一条静态契约测试：「每个生命周期值至少有一个写入点」。TriMLC 桥的 `'completed'/'failed'` 属桥任务状态，不并入 TC 枚举，在 A11 同类词条处注明区别即可。
  - 实施：TOS（B6b 批）。
- **F4 意见：不应销项**。F4 说的是「同 msg_id、内容不同，却不报冲突」。按 msg_id 去重、静默返回原回执，恰恰就是这个缺陷本身，去重不等于冲突检测。正形是：同 msg_id 时比对内容哈希，不一致返回 409 并写进 journal。而且 B8 daemon 路由每次请求都生成一个新 msgId（H-2），keeper 那一层的去重根本看不到 TOS 的 msg_id。F4 改回「本树余项」，归属 TOS＋TriMLC。

## 五、B8 K-9 码面补核（B8 卷标「码面待 bare」各项结论）

**新发现**

| 编号 | 严重度 | 发现 | 证据 | 要求 |
|---|---|---|---|---|
| **H-1** | **P0（现役核查＋扩席阻断）** | **自愈后投递黑洞**：dispatcher 在第一次投递时创建，闭包绑的是当时那个子进程（`stream.write` 写 `proc.child.stdin`，`alive()` 查 `proc.child`），而 `dispatchers` 从不删除，也不重建。子进程死后被自愈重拉，新进程不会接到 dispatcher 上：此后投递 `accepted=true`、HTTP 202，但 `pump()` 看到 `alive()=false` 就直接返回，**件永远留在队列里**。如果死亡时正有一件在途，它的 result 不会来；interrupt 写到死 stdin，也不会有 result；`current` 永不释放。**M-3「宽限内等不到 result 就重启」这一支码面确实不存在**。该席会一直卡住，直到 keeper 整体重启。四席波里 m-cso 曾有自愈链 14884→3256→19164，如果它的 dispatcher 在自愈之前已经创建，现在就处在黑洞里 | 复现 R2：重拉后 `msg-2 accepted=true queuedPosition=0`，`child2 stdin lines=0`、`child1 stdin lines=1` | **立即**：BOD 在 dev 只读核 keeper journal，看各席是否有 accepted 之后没有 sent 的行，并给 5 席各打一件探针。**修复**：dispatcher 按进程代次重建，或 stream 经 keeper 间接取当前进程；子进程 exit 时，在途件标 `interrupted(process-exit)` 释放并重新入队（同 msg_id）；interrupt 之后加宽限定时器，到点即重启 |
| **H-2** | **P1** | **daemon 路由不传上游 msg_id**：6adaa1b 每次请求都生成 `mlc-r-<时间>-<随机>`，TOS 或调用方的 msg_id 丢失。keeper 的 M-4 去重对上游重驱无效，TOS 重驱一次就执行一次。**M-4 端到端不成立** | 6adaa1b app.ts residentRoute | 透传上游 msg_id（缺失时拒收，或生成后回给调用方），去重键用上游 msg_id；F4 冲突检测同此处一并做 |
| **H-3** | P1 | **daemon 无条件回报 `delivered_resident:true`**：只要 keeper HTTP 返回 202 就这么报，而 keeper 在「无常驻进程」时返回的也是 202，只是 body 里 `delivered_resident:false`。所以这是一条假阳回执 | keeper `/deliver` 恒回 202；daemon 只看状态码 | keeper 拒收时回 409 或 503；daemon 解析 body，原样透传 |
| **H-4** | P1 | **keeper `/deliver` 无鉴权**：sourceSeat、priority 都由调用方自报，本机任何进程都能以「CEO 优先级」向 C-level 常驻席注入任务；priority 不校验，**非法值会插到队首，排在 CEO 件前面**；端口被占时 `srv.on('error')` 静默，keeper 照常运行，但没有入口 | 复现 R3：`bogus` 优先级 `queuedPosition=0`；keeper main 的 HTTP 段 | 加 token 鉴权（与 daemon 内部 token 同源，缺失即拒启，按 C-1）；priority 白名单校验，ceo 级只认鉴权身份；端口监听失败即拒启 |
| H-5 | P2 | daemon 读名册失败静默回落 fork 桥（见 G-3④）；代码注释写「回落 fork 形」，而 keeper 不可达那一支实际回的是 502，注释与代码不一致 | 6adaa1b | 并入 G-3 修复 |

**B8 卷面判各项的码面结论**

| B8 项 | 码面结论 |
|---|---|
| E-1／K-1 单写机械断言 | **证实缺失**：`start()` 只查本 keeper 的 `procs` map，不查 live 册中同 sid 的外部进程 |
| E-3／K-5 队列与去重 | **证实**：`queue`、`resultsByMsgId` 都是内存 Map，无上限，不落盘；另有 priority 不校验（H-4） |
| E-4／K-3 drain | **证实无机制**：`stop()`＝stdin.end 后 5 秒强杀，不看在途回合 |
| E-5／K-6 拉起与版本 | **证实**：`--model`、`--permission-mode` 只在名册显式写了才传，否则继承全局；`resolveClaudeBin` 的顺序是 env、`npm root -g`、PATH，钉的是路径不是版本；`clearEnvForSpawn` 不设自动更新开关 |
| E-6／K-10 自愈与孤儿 | **证实**：`restarts` 只计数，没有上限和退避；keeper 启动时不收养也不清理旧子进程 |
| M-3 宽限重启分支 | **证实缺失**（见 H-1） |
| M-2 结果回写 | **证实**：`B8_RESULT_CALLBACK_URL` 未设时结果只进 journal；设了也是不带鉴权头的 POST。TOS 一旦开启鉴权，就会被拒（K-2） |
| D-7 三处竞态修复 | **证实已做**：exit 按身份删除、stdin 与 child 挂 error 监听、tmp 加 rename 原子写，三处码面都在位 |
| E-8／K-7 m-rdt 是否 B 形双写 | **码面澄清，降级**：旧 fork 桥 `session-bridge.ts` L77 是 `-p --resume <sid> --fork-session`，即 C 形，**不会双写**。接线卷写的「B 形」是笔误。K-7 只剩「迁 v3 统一」，降为 P2 |
| E-10 实证 4 | 码面不涉，维持原判 |

## 六、实施归属

| 项 | 施工域 | 通道 |
|---|---|---|
| H-1（修复）、H-3、H-4、G-1..G-8 TriMLC 部分；O7、O9 与 K-1、K-3、K-10 合包 | **TriMLC** | BOD 派；**合包修好前 4ced109 不激活** |
| H-1 现役只读核查（keeper journal 与 5 席探针） | **dev 本机**（BOD 或 TriMLC 只读） | BOD 派，从速 |
| H-2 与 F4 冲突检测 | TriMLC（daemon）＋TOS | BOD 派，与 K-2、B7 同批 |
| A2 删 failed 加契约测试、TC-F5 补用例 | **TOS**（B6b 批） | BOD 派 |
| b581152 码面核（服务端空 token 门） | 本席，待 bare 到位 | COS 通知 |
| STE 门禁加「新分支有用例覆盖」 | STE | COS 转 |

sg 侧本卷零施工；复现只在 scratchpad 中用注入桩运行，零真进程。

—— 小狄（CTO·m-duty-cto）·落款 2026-12-13T14:06:32+0800（现查原值）
