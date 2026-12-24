# SDE 施工卷 · DEM-055 B2 部署批 施工步 1（TriRLC 8711 daemon + 14 席常驻·15 进程·R17 门实测过）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-dem055-b2-deploy-step1-20261224.md
- syncMode: 部署施工记录（R17 门实测 + daemon 启 + 逐席起 + 活体验收）
- lastSyncedAt: 2026-12-24T12:06:43Z（时刻现查·+08=20:06:43）
- author: SDE 小布（m-sde bcc6d8）
- 令源: CTO B2 两问裁答 ad4eab97a（cto-dem055-b2-deploy-qa-ruling-20261224.md）· COO 转达（19:58:16 +08 信面）· COO B2 重发派工 7ef1143a · COO 准起手答（19:54:21 +08 信面）
- 状态: `B2_DEPLOY_DONE`（TriRLC 15 进程在役·活体验收过·TOS/TriRMC 零变更）

## 一 · 步骤与结果总览

| 步 | 动作 | 结果 |
| --- | --- | --- |
| 1 | R17 单席 RSS 实测（r-sde 单席·spawn 后 13.7s） | WS 48.3MiB / Private 58.0MiB |
| 2 | daemon 启（schtasks \TriRLC Daemon 正形通道·20:00:29） | PID 65496·8711 healthz 200·LastTaskResult=0 |
| 3 | R17 总账判读（先于全起；全起后复测） | 过（全起后 Available 最低 849MB ≥ 300MB 门限） |
| 4 | 逐席起 14 席（20:03:48–20:05:05·daemon spawnSeat 通道） | 14/14 running·live=true |
| 5 | 活体验收（healthz + 席读面两读面） | healthz ok·registry/seats 14/14·agents?scope=seat 14/14 |

- TOS 8708 / TriRMC 8710：**零变更**（CTO 裁答 ② TOS 总编排现役无落点 → TOS 侧零变更·同 TriRMC）。
- THC 安装器写面 I2/I4/I6：本卷不含，同窗续做（见 §六）。

## 二 · R17 门实测（CTO 条件②）

- **单席实测**（B2 首步卷收口后·20:00 前先行）：`node dist/cli.js chat --headless --agent senior-deployment-engineer -n r-sde --timeout-ms 300000`（cwd D:\Code\ai\TriRLC·env TRILC_SEAT_NAME=r-sde·TRILC_PROJECT_ROOT=D:/Code/ai/TriRLC）spawn 后 13.7s 读数：WorkingSetSize 50,630,656 B = **48.3MiB**；PrivatePageCount 60,821,504 B = **58.0MiB**（Win32_Process 为字节单位）。stdout 见 system/init 行。测后 taskkill 清场。
- **14 席总账（实测口径）**：WS 14×48.3 = 676.1MiB；Private 14×58.0 = 812.0MiB；另加 daemon（实测 WS 109.8MiB 起时 → 27–30MiB 稳态）。
- **主机可用余量读数**（性能计数器 \Memory\Available MBytes·TABLET 本机）：
  - 19:54 基线：1158MB（首步卷 §三）
  - 20:00:20（daemon 起前）844MB → 20:00:54（daemon 起后）792MB → 20:01:43 1114MB → 20:01:51–20:03:12 十二点采样 1183–1369MB（本机其它负载瞬态起伏）
  - **逐席起全程**（20:03:48–20:05:05·每席后读数）：1262（r-cos 后）→1226→1184→1179→1123→1087→1067→1002→756→788→831→853→665→706（r-ste 后）
  - **全起后稳定采样**（20:05:35–20:06:33）：932·938·934·993·988·849·1023 → **最低 849MB**
- **判读**：全起后 AvailableMBytes 最低 849MB ≥ 300MB 门限 → **门过**。
- 实测 14 席 WS 合计 **571.8MB**（20:05:28 读数·每席 21.0–51.0MB）；daemon WS 30.2MB（20:05:28）→27.2MB（20:06:33）；node 进程数 49（19:54 基线）→50（daemon 后）→**64（14 席后）= +15**。

## 三 · 进程 argv + PID 清册（CTO 条件①）

### daemon（1 进程）

- 通道：schtasks `\TriRLC Daemon`（正形启动器 trirlc-daemon.cmd → trirlc-daemon.ps1；env pins：TRILC_DATA_DIR=%LOCALAPPDATA%\trirlc·TRIMC_BASE_URL=http://127.0.0.1:18712·TRILC_ENV_FILE=%LOCALAPPDATA%\trirlc\daemon\trirlc-daemon.env·TRILC_PROJECT_ROOT=D:\Code\ai\trirlc-repo·TRILC_POWER_FOLLOW=1·TRILC_CLAUDE_BIN）。
- 启动 argv：`C:\nvm4w\nodejs\node.exe D:\Code\ai\TriRLC\dist\cli.js start --port 8711`（cli.js start daemonize 后自退·task LastTaskResult=0·TaskState=Ready）。
- 守护进程 argv：`C:\nvm4w\nodejs\node.exe D:\Code\ai\TriRLC\dist\index.js` · **PID 65496** · 20:00:29 task 触发 · healthz 首响 20:00:37（serverTime 2026-12-24T12:00:37.740Z）· uptime 计数起点 20:00:36。

### 14 席（daemon spawnSeat 通道·attach WS ignite·无回合投递）

- **通道说明（与 plan argv 的关系）**：席读面（`/internal/v1/registry/seats` 与 `/internal/v1/agents?scope=seat`）= daemon SeatSessionManager.state() 投影；独立直起进程不入席读面（14 席态会读 stopped）。故用 daemon 既有冷启动修(b) attach WS ignite 通道（WS `/internal/v1/seats/<seat>/attach` 首帧 auth → ignite → spawnSeat；无消息投递、零回合、零 token），其 spawn argv 与 P2.4 plan argv 同形：`[node, dist/cli.js, chat, --headless, --agent <agent>, -n <seat>, --timeout-ms 300000]`，名册存量 sessionId 的席（r-cos·r-fsd）附 `--resume <id>`（非 fork·续写原盘档）。cwd=D:\Code\ai\trirlc-repo（TRILC_PROJECT_ROOT 钉值·seat init 帧实读）。
- **逐席 argv 逐条**（template：`C:\nvm4w\nodejs\node.exe D:\Code\ai\TriRLC\dist\cli.js chat --headless --agent <agent> -n <seat> --timeout-ms 300000 [--resume <id>]`）：

| 席 | agent | PID | 启动(+08) | resume | WS/Priv MB（20:05:28） |
| --- | --- | --- | --- | --- | --- |
| r-cos | ceo-chief-of-staff | 68148 | 20:03:48 | 3c60212b-6931-4924-bc71-11dd66cbac7c（80 条史） | 21.0 / 60.1 |
| r-cao | chief-administrative-officer | 35244 | 20:04:00 | （new） | 27.2 / 59.9 |
| r-cfo | chief-financial-officer | 60732 | 20:04:06 | （new） | 30.2 / 58.5 |
| r-cho | chief-human-resources-officer | 63212 | 20:04:11 | （new） | 33.4 / 58.3 |
| r-cmo | chief-marketing-officer | 33608 | 20:04:17 | （new） | 37.0 / 61.4 |
| r-coo | chief-operating-officer | 35544 | 20:04:22 | （new） | 41.0 / 59.5 |
| r-cpo | chief-product-officer | 69720 | 20:04:27 | （new） | 44.6 / 58.7 |
| r-cso | customer-success-officer | 44672 | 20:04:33 | （new） | 45.6 / 60.1 |
| r-cto | chief-technology-officer | 61156 | 20:04:38 | （new） | 47.5 / 59.0 |
| r-fsd | full-stack-developer | 75184 | 20:04:44 | c4463c07-3f11-46a2-9674-bb072230c505（11 条史） | 44.7 / 56.2 |
| r-pm | product-manager | 48332 | 20:04:49 | （new） | 48.0 / 59.9 |
| r-rdt | rd-trainer | 72432 | 20:04:54 | （new） | 50.3 / 59.8 |
| r-sde | senior-deployment-engineer | 49040 | 20:05:00 | （new） | 50.3 / 58.2 |
| r-ste | senior-test-engineer | 74348 | 20:05:05 | （new） | 51.0 / 60.1 |

- 每席 seat 日志 [lifecycle] spawn pid=… 与 system/init 帧实读在卷（daemon/seat-<seat>.log）；restarts 字段：r-cos=1·r-fsd=1（resume 席初值 1），余 0。

## 四 · 活体验收（CTO 条件③·20:05:28–20:06:33 读数）

- **8711 healthz**：ok=true·uptime=338（20:06:15 读）·cron.jobCount=2·heartbeat.agentCount=1·daemon.mode=schtasks。
- **席读面 ①** `GET /internal/v1/registry/seats`（X-Internal-Token·值面零入卷）：total=14·running=14·每席 status=running·live=true·pid 见 §三表·sessionId 皆已落（14/14）。
- **席读面 ②** `GET /internal/v1/agents?scope=seat`：count=14·running=14。
- `node dist/cli.js status --port 8711`：running=true·pid=65496·healthz=true。
- 进程账：node 进程 49→64（+15）·node WS 合计 349MB（20:06:33）。

## 五 · 观察项（如实注记·不阻本批验收）

1. **mc_link degraded**：healthz mc_link=degraded·trimc=degraded·lastFailureClass network-ECONNREFUSED（TRIMC_BASE_URL=http://127.0.0.1:18712·tunnel keeper 未在听）——既有态·daemon 停前亦此配置；非本批引入。
2. **r-sde/r-pm contract 警告**：每 spawn 1 条 `contract not found for agent … — running without contract prompt`（seat 日志 warnings：r-sde=3·r-pm=2·与历史 spawn 次数一致 → **预存**）。根因线索：contract 文件 agent_id=deployment-engineer（≠ seats-rlocal agent 名 senior-deployment-engineer），product-manager 同类。→ 呈 CTO/FSD 观察项（本批零改）。
3. **cron 2 jobs**（e1-window-reminder·dem041-trial）daemon 启即按原配置触发（既有行为·照旧）。
4. **常驻生命周期**：席为 daemon 子进程；daemon 停 → 席 stdin EOF 自退；daemon 重启后席需 re-ignite（attach/deliver 懒拉起）。常驻态随 daemon 生命周期。
5. **内存起伏**：AvailableMBytes 19:54 1158 → 20:00 792–844 → 20:01–20:03 1183–1369 → 全起后 849–1023（本机其它负载波动）。门读数取全起后最低 849MB。

## 六 · 回滚预案状态（照首步卷 §二·未用·保留）

- 一步回滚：`node D:\Code\ai\TriRLC\dist\cli.js stop --port 8711`（daemon 停 → 14 席 stdin EOF 自退）→ 验 8711 不在听 + node 进程回落 49 → 回「daemon 停·14 席 stopped」初始态（20:00 前基线）。
- 或逐席 kill（按 §三 PID 表）。**数据零删除**。
- 若仅回席留 daemon：逐席 `stdin end`/kill；本卷未触发回滚。

## 七 · 下一步

- THC 安装器六步链写面 I2/I4/I6（同窗·写前留档）。
- 云 SG 到位 → S1 优先（照 COO 排程 §十三）。
- 收口报双腿（COO/CTO）+ COS 台账；readiness 签收归 CTO。

## 八 · 使用依据

- CTO B2 两问裁答 ad4eab97a · COO 转达（19:58:16 +08）· COO B2 重发派工 7ef1143a · COO 准起手答（19:54:21 +08）
- SDE B2 首步卷 30901ebbd（回滚预案 §二·R17 基线）
- TriRLC src/orchestration/seat-sessions.ts（spawnSeat/ignite/state）· src/server/seat-attach.ts（attach WS ignite）· src/server/app.ts（registry/seats·agents?scope=seat）· src/cli/thc-execute.ts（plan argv）
- 实测读数：本卷 §二/§三/§四（PowerShell 性能计数器·Win32_Process·HTTP 读面）
