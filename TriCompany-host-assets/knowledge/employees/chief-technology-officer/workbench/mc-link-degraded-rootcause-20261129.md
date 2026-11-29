# CTO 技术记录·本机 8713 对 sg 主控链路降级的根因（2026-11-29）

- sourceOfTruth: 本件（chief-technology-officer/workbench/mc-link-degraded-rootcause-20261129.md·技术面）
- syncMode: write-time
- lastSyncedAt: 2026-11-29T02:33:11Z
- 承接: 11-29 值守巡检见 healthz `mc_link=degraded` 连续两拍，转只读诊断。修复归 SDE（候 COS 交单→COO 派工）。通报已发：SDE msg ca846c73、BOD msg 1a000a62；SDE 回执认领在域。
- 值面纪律: 全文只出现 sha256 前八位，无任何令牌值。

## §一 结论

本机 TriMLC（8713）发往 sg TriMMC（8712）的凭据，与 sg 现役进程所认的不一致——**漂移由 sg 侧 11-21 的变更引入，本机启动器这个持有位没有同步**。隧道与上游本身健康。现行 8713 进程自 11-21 09:33:24 启动起从未连上，至今八天；healthz 总开关 `ok:true` 不反映这条链路，所以一直没被看见。

## §二 证据表（均为 11-29 上午只读现查）

| # | 事实 | 读数 | 来源 |
|---|---|---|---|
| 1 | healthz 字段语义 | `mc_link` 与 `trimc` 同值＝`ConnectionManager.currentState==='connected'`；连败 3 次转 degraded，连成 2 次才回 connected | TriMLC `src/server/app.ts` L985-1028、L1871-1895 |
| 2 | 心跳失败静默 | `postHeartbeat` 只认响应体 `ok===true`，其余（含 401）静默返回 false，不写日志 | TriMLC `src/server/app.ts` L1197-1249 |
| 3 | 上游指向 | 启动器 `TRIMC_BASE_URL=http://127.0.0.1:18710`（本地 SSH 隧道→sg 127.0.0.1:8712） | `%LOCALAPPDATA%\trimlc-daemon-channel.cmd` L10 |
| 4 | 隧道与上游健康 | 经隧道 `GET /healthz` 回 200、`ok:true`；隧道进程 11-29 09:13:42 由 keeper 重拉；keeper 日志每分钟一行 `tunnel alive` | 现探＋`sg-trimc-tunnel\tunnel.log` |
| 5 | 只读鉴权探针 | 经隧道 `GET /internal/v1/status`：无凭据 401；带本机 `TRIMC_INTERNAL_TOKEN` 401；带本机 `TRILC_INTERNAL_TOKEN` 401 | 现探（与 keeper 同款端点·零副作用） |
| 6 | sg 现役所认 | 8712 进程（fleet·11-21 03:13:15 +0800 起）运行环境内 `TRIMC_INTERNAL_TOKEN` sha8＝**e6578035**；`/srv/fleet/TriMMC/.env` 同值，mtime 11-21 03:13:00（服务器本机时钟＝CST） | sg 现探 |
| 7 | 本机所持 | 启动器 `TRIMC_INTERNAL_TOKEN`、`TRIMC_NOTIFY_SG_TOKEN` sha8 均为 **42b0ad62**；`TRILC_INTERNAL_TOKEN`（本机自身门）sha8 b6f72424，与注册表 HKCU 同值 | 现探 |
| 8 | 本机凭据未变过 | 启动器历史备份三份（内容截至 11-05、11-17、11-21 切窗前）`TRIMC_INTERNAL_TOKEN` 均为 42b0ad62 | `%LOCALAPPDATA%\trimlc-daemon-channel.cmd.bak-*` |
| 9 | 现行进程从未连上 | 进程 pid 23612 起于 11-21 09:33:24；其启动标记在 channel.log L190978，位于日志最后一次降级行（L186937）之后；此后连接态日志零行 | CIM＋channel.log |
| 10 | 通知出向同因 | power-monitor 的 notify failure 行自 11-28 17:45 +0800 起连续 HTTP 401（目标席 m-cos、m-coo、bod）；healthz `notifyFailures=96` | channel.log 末八条匹配行 |

## §三 时间线（+0800）

- 11-05 前后：本机启动器上游凭据定格为 42b0ad62，此后未变。
- 11-20 上午：本机 daemon 重启后 `recovered → connected`（日志中最后一次成功连接；其在 09:08 之后的时刻带 Z 戳锚定）。当日转降级的直接原因**未核**（sg 当时是否在线、隧道是否断），不影响结论。
- 11-21 03:13:00／03:13:15：sg `.env` 变更、TriMMC 重启，此后只认 e6578035。
- 11-21 09:33:06／09:33:24：本机启动器改写（令牌行未动）、daemon 重启为现行进程——初始态即 degraded，从未连上。
- 11-29 09:13：宿主休眠醒，旧隧道进程死、keeper 重拉隧道（属正常）；链路态仍 degraded，由此进入诊断。

## §四 影响面

- 心跳与事件回放的上向断开；待发队列 `queueSize=0`，无积压。任务结果回传（`postTaskResultToTriMC`）在非 connected 态静默不发；8713 现为通道态，实际受影响面小。
- 电源告警出向（LG-069 电量闸、LG-088 唤醒补报）投递失败，告警面只剩本地日志。按同一道门推定自 11-21 起同理——日志只抽看了末八条，未逐日核。
- 八天未被发现的三重原因：healthz `ok:true` 不反映链路态；心跳失败静默不落日志；L1 活性探针与巡检清单没看这两个字段（keeper 脚本头注里「活性断言挂 patrol」未落）。

## §五 修复约束（技术面已交 SDE·施工归 SDE）

1. 启动器两键对齐 sg 现役值；取值从 sg `.env` 读、不走聊天；对表 sha8=e6578035。`TRILC_INTERNAL_TOKEN` 是本机自身门，不动。
2. 施工序＝先停 daemon、确认 wrapper cmd.exe 退出、port FREE，再改启动器（「修改运行中 .cmd」偏移错位族；11-04 的 resync pad 是兜底不是正形）。
3. 重启窗避开周平面迁移窗与 fade011 日常窗。
4. 完工判据用值面探针：冷起后 healthz `mc_link=connected`；channel.log 出现 `recovered → connected`；此后 power 通知不再 401。

## §六 今晚执行点读数（河源 R-HY 8710·只读）

- healthz `cron.degraded:true, consecutiveFailures:8`。源码语义＝取各作业 `consecutiveErrors` 的最大值过阈值（TriRMC `src/cron/service.ts` L252-261）。这个 8 全部来自 `weekly-plane-shift` 一个作业，末次错误为 exit 4「awaiting-ruling 挂起（设计内态·静默）」——设计内的非零退出被引擎计成失败，不是引擎故障；其余六个作业 ok。
- 作业本体：`enabled=true`；`nextRunAtMs=1795967400000`，机械换算＝11-29 23:50:00 +0800；pre-gate 23:40；post-gate 00:10。
- 上周 `lastRunAt`＝11-23 02:20:29 +0800（周一凌晨，非周日定时形态）；SDE 回执称与其 11-23 只读核实的 exit 4 时窗吻合，是否手动重跑未核。
- 河源进程内无 `TRIMC_INTERNAL_TOKEN`，配置读自 `/var/lib/trirmc`，与本机这条漂移无关；正式拍在河源本地执行，不经本机链路。
- 拍后机器判据：本轮若 exit 0，healthz `cron.degraded` 应翻 false、`consecutiveFailures` 归 0、作业 `lastRunStatus=ok`。

## §七 债记（CTO 收·候 COO 排期出设计）

1. healthz `cron.degraded` 把设计内态计入＝常驻假红，会淹掉真故障。TriRMC 侧应排除 awaiting-ruling 形，或作业以 0 退出加状态字段表达。
2. 8713 的 `mc_link`、河源的 `cron.degraded` 应进 L1 活性探针与巡检清单。
3. 跨机令牌持有人清单：部署启动器里的字面量是一个持有位，11-21 sg 侧变更漏了它（D-54 凭证轮换施工纪律的现役实锚）。
4. `ConnectionManager` 的降级慢心跳写了 `healthCheckIntervalMs` 但未重建定时器，实际间隔不变（无害，但名实不符）。

## §八 诊断方法（可复用）

- 分「隧道死／上游死／凭据拒」三态：keeper 日志看隧道、经隧道 `GET /healthz` 看上游、带凭据打只读鉴权端点看凭据——只输出状态码。
- 定「哪一侧变的」：拿部署位的历史备份按时间排哈希前八位，不变的一侧即被漏的一侧。
- 时间锚不要用日志里邻近的带时戳行：其中会有未来值（密钥缓存的 expires）与事件锚时间（电源行）。用进程启动时刻（CIM）与作业 `nextRunAtMs` 做锚并机械换算。
- Git Bash 里 `TZ=Asia/Shanghai` 不生效（缺 tzdata），输出仍是 UTC；服务器（sg、河源）本机时钟是 CST。
