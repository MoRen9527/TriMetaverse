# R1 · B1–B6 十树完工联审：架构与代码质量（CTO）

- 令源：BOD 联审令 ntf-mxlb8ujct8rlc2（CEO 11:54 直令）；任务书 dispatch-order-b1b6-joint-review-20261213.md（a73678dc5）；门禁两签齐 40dc42249
- 执行席：m-duty-cto（小狄）；开审 2026-12-13T11:58（现查）；落卷 2026-12-13T12:12:11+0800（现查原值）
- 守面：只读。审计克隆 fetch 到 origin/dev 后在 scratchpad 导出构建、本地单测与本地复现；零现役写请求、零改码、零触 TOS；凭据值零显示（D-46）
- 基准：总判 cos-tos-arch-joint-report-20261212.md（P0-1..3、P1-1..18、测试计划）；本席 J1 卷 cto-tos-arch-review-20261212.md（F1–F11）
- **利益冲突声明**：ghost A 向修复树与 chat 清除改名树里有多份 cto-* 裁定卷是本席先前写的，T-16 拒启形也是本席定形。这几处本卷只看代码与读数，不把那些裁定当结论引用。

## 〇、结论总表

| # | 树 | 结论 | 要点 |
|---|---|---|---|
| 1 | B1 写入面统一鉴权 | **有条件通过** | 关单身份、COS_HANDLE 单源、禁回落都落实了。但鉴权是「配了才开」，缺配置就全开放；daemon 身份、调用方身份都没和对象绑定；F2 的修复不带 msg_id 就能绕过 |
| 2 | B2 上报通道 | **有条件通过** | resume 之后一轮扫描（30 秒）内又被升级回 escalated，P0-2 的出口实际不通；任何调用方都能 park；sg 上隧道公钥没加限制 |
| 3 | B3 board 规则 | **通过** | 四条规则和负路径齐全，测试独立复跑全绿；bod 成员在现役数据里缺项（已挂账） |
| 4 | ghost A 向修复 | **通过** | 有 2 条 P2 |
| 5 | B4 会话可靠性＋超时梯 | **有条件通过** | 旧进程退出会把替换进程从表里删掉；stdin 没挂错误监听；超时梯 CLI 层没落地（写死 300s） |
| 6 | TriMLC 隧道 keeper | **不予判定（候补审）** | 两笔 keeper 提交在 sg 两个 bare 里都找不到；T-18 三判据没按原意验 |
| 7 | B5 监督运维 | **有条件通过** | 按缺省配置，未送达重驱永远不会触发；重驱绕开了 native-first 信封；构建身份恒为 unknown |
| 8 | chat 清除改名 | **不通过（门禁读数与代码不符）** | TriRLC 有三条测试断言旧名，全量测试会红；数据路径改名没有旧路径回落。修两条 P1 后可转通过 |
| 9 | B6 fabric 安全 | **有条件通过** | admin 门 fail-closed 落实；但 `/v1/tasks` 不鉴权、回的是同一份任务表，等于绕过了刚闭合的 journal 读面；「投给 BOD」只写文件，回包却写 routed_to:bod |
| 10 | B6a sg 8710 影子退役 | **通过（closed_partial 定性准确）** | 影子已清零；但 F9 的根因代码（TriRMC 未设 token 即放行）没有任何一批修 |

**放行意见**：P0 级新缺陷没有发现。共 17 条 P1，其中 9 条直接影响 B8（常驻桥要依赖调度身份、resume 语义和 seat 进程管理）。建议在 B8 施工前插一个小修补批（第五节）。

## 一、审法与读数

1. **代码基线**：
   - TriCompany：`8171a71..43fef7c`，22 文件 +2065/−67，其中 src/os 9 个文件。
   - TriRLC：`01a38ad`、`201666c`、`53fdcac`（审计克隆，已 fetch）。
   - TriMLC：`006ffa7`、`db3dd26`（`/srv/git/TriMLC.git` 只读）。
2. **单测复跑**：把 `43fef7c` 的 `src/os` 和 `test/os` 导出到 scratchpad，用 node 22 + tsc 编译后逐文件跑。16 个文件 **81 过、1 败**。失败的是 `g1-ghost-seat-guard` #5，原因是它依赖仓内 desired 配置文件，只导出 src 时找不到，属于环境耦合，不是代码缺陷（见 G-2）。TriRLC 审计克隆没有 node_modules，**测试未跑**。
3. **本地复现**：写在 scratchpad 的 `r1/r1.mts`、`r1/r2.mts`，只在本机临时端口起服务，与现役完全隔离。读数原样如下：

| 编号 | 场景 | 读数 |
|---|---|---|
| R-a | COS 回包里的 marker 不带 msg_id | `state => delivered_native` |
| R-b | trimmc 的 daemon token 给 r-hy 任务发心跳／submit | `200` / `200` |
| R-c | 非 COS 调用方（dev）park 一件 escalated 任务 | `200` |
| R-d | `TCOS_CALLER_TOKENS` 未设、为 `[]`、为 `"x"` 三种情况 | `healthz.auth={"caller":false,"daemon":false}`，匿名 dispatch 均 `200` |
| R-e | 缺省配置（accept 15 分、redrive 30 分），在 16/31/46 分钟各扫一次 | 生命周期停在 `nudged`，`redrive_used=false`，三次都是发给 r-duty-cos 的催办 |
| R-f | redrive 实际投递形 | 直接投给 `r-worker`（目标席本身，不经 COS），正文不带 msg_id |
| R-g | 调用方表里有一项 token 为空串，请求不带 token 头 | dispatch `200` |
| R-h | `/v1/bod/notify` 回包 | `{"ok":true,…,"routed_to":"bod"}` |
| R2 | 停滞→升级→resume→下一轮扫描 | `31m:stalled → 62m:stalled → 93m:escalated → resume:in_progress → +30s:escalated` |

4. **分工**：TriRLC/TriMLC 侧由本席分支并行审。分支报告里的关键结论，本席逐条重新核过：seat-sessions 的 exit 删表竞态、stdin 无错误监听、非原子写；三条测试断言旧名；f7e603a/5727671 在 sg 不可见；TriRMC 门形。
5. **sg 不可见、未核的面**：TOS 现役 env 实值（只采信 BOD 读数）、dev 侧 Windows 部署位和回滚件、keeper 新版活体。

## 二、逐树意见

### 1 · B1 TOS 写入面统一鉴权 —— 有条件通过

已落实：
- close 的 verifier 取 board 鉴权身份，body 里的字段被覆盖（TC-F1b，server.ts 关单分支）。
- COS_HANDLE 收成单源（cos-handles.ts，含 r-local，F6/P1-1）。
- 无路由报 `NO_ROUTE`，缺 token 报 `TOKEN_ENV_MISSING`（trilc-executor.ts，F7 主路径）。
- 补了 `mlc-` 前缀（F5）。
- 路由 JSON 解析失败拒绝启动（T-06）。
- 单测全过。

| 编号 | 严重度 | 发现 | 证据 | 建议 |
|---|---|---|---|---|
| B1-1 | **P1** | **鉴权是「配了才开」**：`TCOS_CALLER_TOKENS`／`TCOS_DAEMON_TOKENS` 没设，或者不是 JSON 对象（数组、字符串），鉴权就整面关闭，写入面回到 F1 的状态，服务照常启动，只有 healthz 显示 false。现役能有鉴权，全靠部署时 env 没漏 | server.ts（43fef7c）`callerAuthOn = Object.keys(callerTokens).length > 0`、`parseJsonEnv` 非对象返回 null；复现 R-d | 与 T-16 同一哲学：任一表缺失或不是对象→**拒启**；开发态要开放，须显式设 `TCOS_AUTH_MODE=open`，并在 healthz 标红 |
| B1-2 | **P1** | **daemon 身份没和任务所属域绑定**：心跳和 submit 只验「是某个已知 daemon」，`daemonId` 鉴权后就丢了，没传给 lifecycle。所以 trimmc 的 token 能给 r-hy 的任务报进展、交证据。总判 B1 原文是「执行席**所属域** daemon 身份」 | server.ts 心跳/submit 分支（`authDaemon` 之后没有用到 daemonId）；复现 R-b | 维护 daemon_id→域表，校验 `task.target_domain`，不符返回 403；journal 记录实际上报的 daemon |
| B1-3 | **P1** | **dispatch 的来源席没和调用方绑定**：`source_seat` 直接取请求体，缺省填 `bod`。任何持调用方 token 的进程都能冒充 bod 或 ceo 派单，journal 记的就是冒充的来源 | native-first-router.ts `journal.create({ source_seat: request.source_seat })`，server.ts 透传 body | `source_seat` 由鉴权身份决定（caller→席映射）；body 里的字段只在映射允许时采纳，否则 403 |
| B1-4 | **P1** | **F2（P1-3）的修复可以绕过**：只在 marker **带了** msg_id 且不相等时才拒，不带 msg_id 照常采纳为 `delivered_native`。J1 原复现正是不带 msg_id 的形。测试只覆盖了「错配」，没覆盖「缺失」 | native-first-router.ts `marker.msg_id !== undefined && …`；b1-writeauth.test.mjs L164-174；复现 R-a | 改成 `marker.msg_id === task.msg_id` 才采纳，缺失按错配处理；按 J1 建议加信封 nonce；补「缺失」负例 |
| B1-5 | P2 | 调用方和 daemon 的 token 用明文存在 env，用 `===` 比较（board 面用的是 sha256＋timingSafeEqual）；表里如果有空串 token，不带 token 头就能通过 | server.ts `authCaller`/`authDaemon`；复现 R-g | 加载时拒绝空 token；改成存哈希＋恒时比较，和 board 同形 |
| B1-6 | P2 | F7 残留：routes 整表为空时，仍回落 `daemonBaseUrl`（8710）加 `TRIRMC_INTERNAL_TOKEN`；路由项没配 tokenEnv 时也带 RMC token | trilc-executor.ts 「routes 空表=保原回退」注释段 | 并入 B1-1 的拒启：routes 为空即拒启；tokenEnv 改为必填 |
| B1-7 | P2 | F4（同一 msg_id 不同内容静默返回旧任务）不在 J10 任何一个批次里，成了孤儿项 | dispatch-journal.ts `create` 无变化 | 归入 B7 或修补批：存 message 哈希，不同则返回 409 |

### 2 · B2 上报通道（X1/X2/X3） —— 有条件通过

已落实：
- X1：TOS→sg 反向隧道、daemon 门、token 三证俱全。
- X3：直达 COS 失败后兜底一次。
- park/resume 无鉴权时返回 401。

| 编号 | 严重度 | 发现 | 证据 | 建议 |
|---|---|---|---|---|
| B2-1 | **P1** | **resume 后半分钟内又被升级回 escalated**：`resumeTask` 只改了 lifecycle，没有重置 `nudges.stall.count`，也没有刷新 `last_heartbeat_at`。下一轮监督扫描看到心跳过期，而且计数已经到了上限，立即再次升级。除非执行席在 30 秒内恰好发来心跳，否则 P0-2 的出口等于没开。BOD 主测只验了「resume 非 escalated 返回 400」这个负例，正例「回 in_progress 并能闭环」（T-07/T9）没有和监督器一起验过 | task-lifecycle.ts `resumeTask`；task-supervisor.ts `nudge`（`entry.count >= escalateRounds` 即升级）；复现 R2 | resume 时清空 nudges，`last_heartbeat_at=now`；补一条测试：缺省配置下 resume 之后连跑两轮扫描仍是 in_progress |
| B2-2 | **P1** | **park/resume 对调用方表里的任何身份放行**：代码注释写「caller 表命中（COS 条目）」，实际没有角色校验。调用方表里有 dev 这类非 COS 条目，它们都能把 escalated 件挂起，让升级「消失」。总判 X2 原文是「须 COS/board 鉴权」 | server.ts 出口分支 `actor = authCaller(req)`；复现 R-c | 调用方路径只认 COS_HANDLE 值集里的身份，其他走 board 成员头 |
| B2-3 | **P1** | **sg 上 TOS 隧道公钥没有任何限制选项**：反向隧道只需要 `-R 127.0.0.1:18708`，但这把钥现在能以 fleet 身份在 sg 上开完整 shell。TOS 一旦失陷，可以横向进 sg。部署卷自己也写了「零 options（自由转发）」 | sde-b2-deploy-exec-20261212.md L11；本席只读核 sg authorized_keys：tcos-tunnel-39-to-sg 一行 `NO_OPTIONS` | 加 `restrict,port-forwarding,permitlisten="127.0.0.1:18708"` 并禁 pty/命令；改后由 BOD 现查隧道仍通 |
| B2-4 | P2 | `parkTask` 的注释说 escalated 是终态、不重复 park，代码却允许（这本是预期用法），注释和代码不一致；另外，dispatched、accepted 这些活跃态任务也能被 park | task-lifecycle.ts `parkTask` | 改注释；活跃态 park 是否放开，由 COS 定口径 |
| B2-5 | P2 | T-14 的 TriRLC handler 接线仍挂账未闭 | 树收口 closeout | 随 B7 |

### 3 · B3 board 规则 —— 通过

reject 计入、禁自提自决、`d39_class` 必填、三类须 CEO 票，四条在 board-store.ts 都有机械闸，测试里正负全谱都有。STE 的独立驱动件和 BOD 主测读数一致，本席复跑 13/13 过。

| 编号 | 严重度 | 发现 | 建议 |
|---|---|---|---|
| B3-1 | P2 | 现役 members 没有 bod 项，relay 功能在现役不可用（已挂账「bod 成员引导」） | 随引导窗补；补完后 relay 做一次活体验证 |
| B3-2 | P2 | board 档损坏降级后成员表为空，所有 close 都会 403。这是可接受的 fail-closed，但目前只靠 healthz 显示，没有告警 | 降级时发一次告警（并入 B6 告警门） |

### 4 · ghost A 向修复 —— 通过

席存在性校验加 refresh-then-recheck 的形是对的：未知席拒、新席首投放行，两条都有端点级测试；STE 驱动件复跑 3/3 过。

| 编号 | 严重度 | 发现 | 建议 |
|---|---|---|---|
| G-1 | P2 | 每遇到一个未知席，就从磁盘全量重建一次 desired 投影。持 token 的调用方可以用随机席名放大磁盘 I/O | 对未知席做短时负缓存，或给 refresh 限频 |
| G-2 | P2 | `g1-ghost-seat-guard` #5 读的是仓内真实 desired 配置，换个目录布局就失败。测试和环境耦合 | 改成注入 fixture 根目录；或标为集成测试，单列运行 |

### 5 · B4 TriRLC 会话可靠性＋TOS 超时梯 —— 有条件通过

T-02、T-03、T-04 是真断言了行为（用的是假进程）；TOS 侧超时梯单源加 T-10 断言成立。BOD 主测确认重启后 resume 真跑，是 BN1 最有分量的证据。

| 编号 | 严重度 | 发现 | 证据 | 建议 |
|---|---|---|---|---|
| B4-1 | **P1** | **旧进程退出时把替换进程从表里删掉**：exit 回调无条件 `procs.delete(seat)`。超时宽限后先 kill A，busy 立刻释放；新请求进来看到 killed，就用同一个 sessionId 拉起 B；A 的 exit 事件随后才到，把 B 删掉。B 成了孤儿进程，下次请求再拉起 C，同一会话出现两个写入者。dsh 单写者约束下，这会直接表现为会话被占用 | TriRLC seat-sessions.ts（01a38ad）exit 回调、`deliver` 判活、`onTurnTimeout` 宽限 kill（本席亲读） | 改成 `if (this.procs.get(seat) === proc) this.procs.delete(seat)`；补竞态用例。**B8 常驻桥的前置** |
| B4-2 | **P1**（代码推断，候 STE 复现） | 子进程 stdin 没挂 error 监听：判活之后、写入之前子进程恰好退出，会产生 EPIPE 异步错误，可能一路冒到 daemon 的崩溃处理，导致 8711 整体退出 | seat-sessions.ts 全文没有 `stdin.on('error')`；`deliver` 里直接 `proc.child.stdin.write` | 给 stdin 和 child 都挂 error 监听，转成 settleTurn 收尾；STE 补复现。**B8 前置** |
| B4-3 | P2 | T-01 落盘不是原子写；文件坏了就静默返回 `{}`，14 席全部丢续档，而且不留日志 | `persistSessionId` 直接 writeFileSync；`loadSessionStore` catch 返回 `{}` | 先写临时文件再 rename；坏档时告警 |
| B4-4 | P2 | T-01 的测试是同义反复：测试里自己重写了一遍续档逻辑，没有经过 deliver/spawnSeat | 分支报告 test L79-82（本席未逐行复核，采信分支读数） | 改成经 `deliver` 驱动的用例 |
| B4-5 | P2 | **超时梯的 CLI 层没落地**：管理器拉起 CLI 时写死 `--timeout-ms 300000`，比 daemon 层 270s 还长。CLI 自己的超时永远不会先到，每次超时实际都走「daemon 中断→5 秒宽限→kill 进程」，每次都要重拉会话 | seat-sessions.ts L163；app.ts L2550-2552 用 body.timeoutMs（TOS 给 270s） | 见第六节本席定形 |
| B4-6 | P2 | 调用方表里 dev 键是 RLC token 的复制件；换了 RLC 键，调用方表没跟着换（B4 收口已记）。这是「同键多副本」家族 | 树收口 closeout | 见跨批 X6 |

### 6 · TriMLC 隧道 keeper 入库（TN1）＋B6-1 keeper 三件 —— 不予判定（候补审）

| 编号 | 严重度 | 发现 | 证据 | 建议 |
|---|---|---|---|---|
| K-1 | **P1** | TriRLC `f7e603a` 和 TriMLC `5727671` 在 sg 两个 bare 里都找不到（本席现查：`malformed object name` / `Not a valid object name`），说明没推上 bare 或 GitHub。STE 卷写的「三仓锚全在 HEAD」是在 dev 本机检出上核的 | 本席 git 现查 | 推上 dev 后本席补审；J8「只从 bare 取」对 Windows 侧同样适用 |
| K-2 | **P1** | T-18 三判据都没有按原意验证：「告警一次」只验了源码里 ALERT 字样计数，现役跑的还是旧版 keeper；告警只写日志，没有接收方；「8710 无 token 401」被换成了验 healthz 200 | 分支报告；b6 树卷 | 告警去重并接入通知通道；install 窗完成后做活体复验；8710 那条按 F9 原意验 `/internal/*` |
| K-3 | P2 | keeper 树的 tree-op 里 TN1/TN2 仍是 pending，整棵树却已关闭 | tree-op-trimlc-tunnel-keeper.json | 转 COO（R2 面） |

### 7 · B5 监督运维 —— 有条件通过

已落实：全量扫描、催办带正文、有界并发、board 坏档降级、绝对路径拒启（T-16）、healthz 三段、onAudit 接线。

| 编号 | 严重度 | 发现 | 证据 | 建议 |
|---|---|---|---|---|
| B5-1 | **P1** | **按缺省配置，未送达重驱永远不会触发**：accept 催办在 15 分钟时把 lifecycle 改成 nudged，而重驱只认 dispatched、要等 30 分钟，到那时早已不是 dispatched。T-11 的测试把配置反过来设（accept 500 秒、redrive 30 毫秒），所以绿了 | task-supervisor.ts 缺省值 accept 15 分、redrive 30 分，重驱条件只认 `['dispatched']`；b5-supervision-ops.test.mjs L52；复现 R-e | 重驱条件改为「dispatched 或 nudged，且未送达」，或者调整阈值顺序；测试必须用缺省配置跑时间线 |
| B5-2 | **P1** | **重驱绕开了 native-first**：直接把原文投给目标席本身，不经域 COS、不带 TCOS 信封和 msg_id，接收方没法去重。投递路径也和首投不一致（首投是投给 COS 由它转） | `redrive()` 用 `employeeId: task.target_seat`、正文为 `task.message`；复现 R-f | 重驱复用 routeDispatch 的投递形（COS 信封加 msg_id），只是跳过 journal.create |
| B5-3 | P2 | 构建身份恒为 unknown：服务读 `TCOS_BUILD_COMMIT`，部署脚本从没设过，P1-11 的构建身份实际是空的 | server.ts healthz.build；BOD 读数 `build.git_commit=unknown` | 部署时由 RELEASE.json 写入 drop-in `Environment=`，或者服务启动时从 cwd 读 RELEASE.json |

### 8 · TriMLC chat 清除改名 —— 不通过（门禁读数与代码不符）

TriMLC 的 TUI 清除干净（006ffa7、db3dd26）。问题都在 TriRLC 的 CR-3。

| 编号 | 严重度 | 发现 | 证据 | 建议 |
|---|---|---|---|---|
| C-1 | **P1** | 53fdcac 改了源码，三条测试仍断言旧名，全量测试会新增失败。提交说明只写「build 零错」，CR-2 的「门禁 PASS」不覆盖这一笔 | 本席现查：test/server/auth-gate-rejection.test.ts:339 断言 `'trilc'`，而 src/server/app.ts:1889 是 `'trirlc'`；test/env-fallback.test.ts:44、test/project-registry.test.ts:156 同类 | 改测试并跑全量；门禁读数要带全量测试计数 |
| C-2 | **P1** | 正则替换把路径类标识也改了，而且没有旧路径回落：缺省数据目录 `%LOCALAPPDATA%/trilc→trirlc`、.env 回落路径、project-registry 固定路径、项目本地 `.trilc/mcp.json`、launchd 标签、git 提交身份。没设 `TRILC_DATA_DIR` 的安装，旧配置会静默失效 | 分支报告（env.ts:60/159、project-registry.ts:81 等）；本席核过 env.ts 的 LOCALAPPDATA 段 | 路径类改动全部加「新路径不存在则读旧路径」，并给出一次性迁移；dev 侧现查现役是否设了 `TRILC_DATA_DIR` |
| C-3 | P2 | TriMLC 残留三个 TUI 专用依赖（react-reconciler 等），src 和 test 里都没有引用 | 分支报告 package.json:34/40/50 | 清掉 |
| C-4 | P2 | TriCade 安装位仍是旧名（已挂账，CEO admin 窗） | 树收口 carryover | 照挂账 |

### 9 · B6 fabric 安全 —— 有条件通过

admin 门 fail-closed（TC-F11）落实，未设 token 即全拒，构造时告警；journal 读面加了调用方门。

| 编号 | 严重度 | 发现 | 证据 | 建议 |
|---|---|---|---|---|
| B6-1 | **P1** | **`/v1/tasks` 不鉴权，回的是和 `/v1/dispatch/journal` 完全相同的数据（list(200)，含任务正文）**，等于绕过了 B6-2 刚闭合的 journal 读面（TC-F10）。`/v1/board/state`、`/v1/seats` 也仍开放（F10 余项） | server.ts（43fef7c）L321-323 与 journal 读面分支对照 | 三个读面同门；或者由 BOD 定口径，正文脱敏 |
| B6-2 | P2 | `/v1/bod/notify` 只往 journal 文件追加一行，没有读接口，也没有转发；回包却写 `routed_to:"bod"`，读起来像已经送达。正文最多 2000 字落盘，和审计「零正文」的精神不一致 | server.ts bod/notify 分支、dispatch-journal.ts `recordBodEvent`；复现 R-h；B6 收口自记「BOD 查询形未命中」 | 回包改为 `recorded`；补一个受 bod/admin 门保护的读接口（S6 后半） |
| B6-3 | — | keeper 三件见第 6 树（不予判定） | | |

### 10 · B6a sg 8710 影子退役 —— 通过（closed_partial 定性准确）

S1–S5 证据完整：影子清零、无残留监听、催办改指 8712 后送达双证、备份件在。S6 如实标 blocked。

| 编号 | 严重度 | 发现 | 证据 | 建议 |
|---|---|---|---|---|
| A-1 | **P1** | F9 的根因代码没有任何一批修：TriRMC 是「没设 token 就放行 /internal/*」，代码注释自己写着「未认证 RCE 面」。影子停了只是去掉了 sg 上的一个实例；河源现役能不能挡住，取决于 env 有没有漏配 | /srv/fleet/TriRMC/src/server/app.ts L186-190 `if (internalToken && …)` | TriRMC 改 fail-closed（未设即拒或拒启），走灰度窗；T-18 按这条原意复验 |

## 三、总判 P0/P1 修复对表（本批覆盖面）

| 总判编号 | 本席判定 | 依据 |
|---|---|---|
| P0-1 鉴权（F1） | **部分修复**：关单身份已修；鉴权缺省开放（B1-1），身份没和对象绑定（B1-2、B1-3） | 第二节 1 |
| P0-1 可达 | 修复（X1 三证） | B2 |
| P0-2 escalated 出口 | **形式上有出口，实际不通**（B2-1） | 复现 R2 |
| P0-3 board 规则 | 修复 | B3 |
| P1-1 COS_HANDLE | 修复 | cos-handles.ts |
| P1-2 禁回落 | 主路径修复，routes 为空时仍回落（B1-6） | trilc-executor.ts |
| P1-3 marker msg_id | **可绕过**（B1-4） | 复现 R-a |
| P1-5/6 会话续档与串号 | 修复，带竞态缺陷（B4-1、B4-2） | B4 |
| P1-7 超时梯 | TOS 侧修复；CLI 层未落地（B4-5） | B4 |
| P1-8 扫描截断 | 修复 | task-supervisor.ts |
| P1-9 重驱/正文/并发 | 正文、并发修复；**重驱按缺省不触发且投递形错**（B5-1、B5-2） | 复现 R-e、R-f |
| P1-10 坏档与相对路径 | 修复（T-15 降级、T-16 拒启） | server.ts |
| P1-11 可诊断性 | healthz 与 onAudit 修复；构建身份空（B5-3） | BOD 读数 |
| P1-12 keeper 入库 | **sg 不可见，未审**（K-1） | git 现查 |
| P1-13 影子 8710 | 实例清除；根因代码未修（A-1） | TriRMC app.ts |
| P1-14 admin 门 | 修复 | server.ts |
| F4 / F10 | F4 孤儿（B1-7）；F10 部分修复（B6-1） | |
| P1-4、P1-15..18 | 归 B7/B8，不在本批 | J10 批次表 |

## 四、跨批共性问题

| 编号 | 问题 | 出现处 | 共性根因与对策 |
|---|---|---|---|
| X1 | **缺安全配置＝静默开放** | B1-1（调用方/daemon 表）、B1-6（routes 空表）、A-1（TriRMC internal token）；admin 门和 T-16 已经改对 | 「安全配置缺失＝拒启」定为全公司 daemon 标准（本席技术标准裁定，写入第五节门禁），四域 daemon 统一 |
| X2 | **身份验了，但没和操作对象绑定** | B1-2（daemon↔任务域）、B1-3（调用方↔来源席）、B2-2（调用方↔出口角色） | 每个写端点都要回答两个问题：「你是谁」和「你能对这个对象做什么」。门禁里加跨域、越权的负例 |
| X3 | **测试只测孤立功能，配置避开了组件之间的相互作用** | B5-1（T-11 配置反设）、B2-1（resume 没和监督器一起测）、B1-4（只测错配不测缺失）、B4-4（同义反复）、C-1（只验 build） | 每批至少一条「缺省配置＋时间线模拟」的端到端用例；BOD 主测补正例闭环，不只看负例 |
| X4 | **门禁读数没锚在 bare** | K-1（keeper 提交 sg 不可见）、C-1（本地检出滞后，CR-5 首轮假 FAIL 是同一个家族）、B5-3（构建身份 unknown） | 门禁读数必须带 bare 上的 SHA；healthz 构建身份必须是真 SHA |
| X5 | **部署依赖不可复现** | tri-deploy 定稿：B1 弃了 lockfile 改用 install，之后各批「毕面复用」，把上一 release 的 node_modules 整个拷过来。依赖的来源是某次未锁版本的安装，不是 bare，违反 J8 §2.1「只从 bare 取材料」 | 回到 J8 §三 M-2 方案甲：staging 按兄弟布局 git archive 各依赖仓，按 lockfile 安装并用 `--install-links`；RELEASE.json 记录各依赖仓 SHA。可以分步：先记录、后重建 |
| X6 | **同一把 token 多处副本、不同步** | B4-6（调用方表 dev＝RLC 复制）、S-P3（HKCU 与 env 文件双真源） | 一把 token 只有一个真源，其他位置用引用或哈希比对；轮换时有清单 |

## 五、对 B8 以后节奏的建议

1. **先插「B6b 修补批」，再开 B8 施工**。B8 常驻桥正好建立在调度身份、resume 语义和 seat 进程管理之上，这些缺陷不修，B8 会把它们放大。
   - **TOS 面（一次 release）**：B1-1、B1-2、B1-3、B1-4、B2-1、B2-2、B5-1、B5-2、B6-1，外加 P2 的 B1-5、B1-6、B5-3。
   - **TriRLC**：B4-1、B4-2、C-1、C-2。
   - **sg 宿主面**：B2-3（隧道钥加限制，改动小，可以先做）。
   - **TriRMC**：A-1，走灰度窗，可以和 B8 并行。
   - 规模估计：TOS 面约 1.5 人日（改码加测试），TriRLC 约 1 人日。
2. **每批门禁加六项检查**（B8 起常态化）：
   - ① 安全配置缺失时的启动测试，期望拒启；
   - ② 每个写端点的跨域、越权负例；
   - ③ 至少一条「缺省配置＋时间线」端到端用例；
   - ④ 门禁读数带 bare SHA，healthz 构建身份必须是真 SHA；
   - ⑤ 改名、路径类改动要跑全量测试，并做旧路径兼容审查；
   - ⑥ 验收判据和总判原文逐字对照，判据对象不得替换（T-18 先例）。
3. **B8-1 设计段送审时**，本席重点看四件：
   - 常驻会话的单写者与进程替换语义（B4-1 同族）；
   - 投递身份怎么从 TOS 一路传到席位（X2）；
   - 中继的鉴权缺省是否 fail-closed（X1）；
   - 回滚到 fork 桥的路径。
4. **部署面**：
   - keeper 等 Windows 侧提交，部署前必须先推上 bare；
   - tri-deploy 在下一次依赖变更时切回按 lockfile 安装（X5），在那之前 RELEASE.json 先补记依赖来源 release。

## 六、本席自留件：超时梯值面定形（B4 遗留「候 CTO 定形」）

BN2 的梯值一直标着「示例形·候 CTO 定形」，现在定形如下（CTO 域内技术裁定）：

- **值**：cli 240s < daemon 270s < executor 285s < tos 300s，**照示例形确认**。层间隔 15 秒，不小于竞态边防线 10 秒。
- **传递规则（补全 L1）**：TriRLC 管理器拉起 CLI 时，不再写死 `--timeout-ms 300000`，改为由 daemon 层的生效超时减 30 秒得出（270s 对应 240s）。这样 CLI 自己的超时先到，能优雅收尾，不必每次都 kill 进程重拉会话。
- **env 覆盖口**：保留，但启动时校验四层严格递增、相邻间隔不小于 10 秒，违反即拒启（同 X1 哲学）。
- 施工域：TriRLC（seat-sessions.ts 传参）、TOS 面（启动校验），并入第五节修补批。

## 七、实施归属

| 建议 | 施工域 | 通道 |
|---|---|---|
| B1-1..7、B2-1/2/4、B3-2、B5-1/2/3、B6-1/2、G-1、超时梯启动校验 | **TOS 面**（TriCompany src/os） | BOD 派（本地域施工位），J8 九步部署 |
| B4-1..5、C-1、C-2、超时梯 CLI 传参 | **TriRLC** | BOD 派 |
| C-3、K-1（TriMLC 侧推 bare） | **TriMLC** | BOD 派 |
| K-1（TriRLC 侧推 bare）、K-2 告警去重与通知接入 | **TriRLC / TriMLC** | BOD 派 |
| A-1 internal 门 fail-closed、T-18 按原意复验 | **TriRMC** | BOD 派，灰度窗 |
| B2-3 隧道钥加限制 | **sg 宿主面** | BOD 派（sg 值席不施工） |
| X5 tri-deploy 依赖可复现 | **TriMLC**（J8 §五 脚本定稿席） | BOD 派 |
| G-2、B4-4 测试改形；第五节门禁六项入 STE 门禁模板 | STE（随各施工域） | COS 转 |
| K-3、门禁读数锚 bare 的流程面 | COO（R2 面） | COS 合卷 |

sg 侧本卷零施工。复现脚本只在 scratchpad，不入库。

—— 小狄（CTO·m-duty-cto）·落款 2026-12-13T12:12:11+0800（现查原值）
