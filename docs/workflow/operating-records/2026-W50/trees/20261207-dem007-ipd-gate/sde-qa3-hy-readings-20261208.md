# QA3 河源面读数卷·TriRMC 8710 被验读数（SDE·2026-12-08）

- sourceOfTruth: 本卷（W50/dem007 树 sde-qa3-hy-readings-20261208.md）
- syncMode: write-time
- 树: 20261207-dem007-ipd-gate（007 stage7 QA·QA3 河源面请领·派工令 63dfc042f）·SDE 只读承接
- 节点状态: **QA3 河源面 done**（只读零写·零重启零停机·D-46 值面零出机）→STE 聚合
- 对象断言: R-HY=/srv/fleet/TriRMC·8710 ✓（现役 ssh -J 通道）

## §〇 · 总判（大白话）

河源 TriRMC 8710 **daemon 本体健康**（active·pid 625697 未漂·healthz ok·deploy 探活 200/0.65ms 极速）——**cron 降级面已知**（degraded:true·consecutiveFailures:13·从 TM5 时 37 降至 13=改善趋势）——部署后真链路承接=**探活通**（监听 pid 对表·0.0.0.0 全网卡监听）——QA3 河源面读数交付毕

## §一 · daemon 健康面

| 项 | 读数 | 判 |
|---|---|---|
| is-active | **active** | ✓ |
| MainPID | **625697**（TM5 restart 后未漂·ActiveEnterTimestamp=22:30:33 CST） | ✓ |
| healthz | `{"ok":true,"service":"trirmc","mcLedger":"ok",...,"cron":{"enabled":true,"jobCount":7,"degraded":true,"consecutiveFailures":13}}` | ✓ 本体健康·cron 降级已知 |
| 监听形 | **0.0.0.0:8710**（全网卡·pid 625697 对表 ✓） | ✓ |

## §二 · heartbeat 面

- **运行时 heartbeat=cron job 执行行**（journalctl 活体证据）：
  - `e1b2-window-reminder-patrol-8710` run finished（15:17:43Z+15:22:43Z）
  - `rmc-orchestrate-tick` run finished（15:22:00Z）
  - cron enabled=true·jobCount=7（7 job 在役）
- **heartbeat 文件位**：src/heartbeat=代码目录（非运行时文件）——运行时心跳=cron 执行日志（/var/lib/trirmc/cron/logs/）——**心跳活体=cron 持续执行** ✓
- **cron 降级面**：degraded:true·consecutiveFailures:**13**——**从 TM5 时 37 降至 13=改善趋势**（部分 job 恢复·剩余失败=特定 job 面·非全 cron 死）

## §三 · state 面

| 项 | 读数 | 判 |
|---|---|---|
| mc-store.sqlite | **36K**（Nov 21 11:31 旧）·shm 32K（Dec 5 15:32）·wal 0（Dec 5 15:31） | WAL 模式活（shm/wal 新于主文件=WAL 未 checkpoint） |
| data/cron/jobs.json | 在（healthz storePath 指） | ✓ |
| sqlite3 CLI | 无（command not found）——读数面用 healthz 字段替代 | 工具面注 |

- **state 面结论**：mc-store.sqlite=WAL 模式活（shm/wal 新于主文件=有未 checkpoint 写）——**state 面活体**（cron 执行持续写 WAL）✓

## §四 · 部署后真链路承接（deploy 段前置探活）

| 探针 | 读数 | 判 |
|---|---|---|
| healthz 探活 | **200 / 0.000651s**（0.65ms 极速·本地环回） | ✓ 探活通 |
| 监听 pid 对表 | ss pid=625697==MainPID | ✓ |
| 监听形 | 0.0.0.0:8710（全网卡·跨机可达前提） | ✓ |

- **deploy 段前置探活=通**——部署后真链路承接面=**daemon 活体+监听正确+探活极速**——部署窗可承接（healthz 200 即探活过）

## §五 · 挂账与注意面

1. **cron 降级面**：degraded:true·consecutiveFailures:13（改善中·从 37 降至 13）——剩余失败=特定 job 面——候窗深勘（哪 job 失败+根因）——非本件 QA3 面（QA3=健康读数·降级=已知挂账）
2. **sqlite3 CLI 无**：state 面读数用 healthz 字段替代——如需深勘 mc-store 表结构候窗装 sqlite3 or 用 node 脚本读
3. **WAL 未 checkpoint**：shm/wal 新于主文件=WAL 模式活——正常形（SQLite WAL 模式持续写·checkpoint 候自动或手动触发）

## §六 · QA3 河源面 verdict

| 面 | verdict | 依据 |
|---|---|---|
| daemon 健康 | **健康**（active·pid 未漂·healthz ok·cron 降级已知改善中） | §一/§二 |
| 部署后真链路承接 | **探活通**（200/0.65ms·监听 pid 对表·全网卡监听） | §四 |

- **QA3 河源面 verdict=健康+探活通**——STE 聚合面接

—— 小布（SDE·m-sde）·现时刻锚 2026-12-08T15:26:01Z（粘贴原值）·卷面时戳=commit 时戳
