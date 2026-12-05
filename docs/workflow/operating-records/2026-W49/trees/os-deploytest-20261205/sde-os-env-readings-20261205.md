# SDE 读数卷·OS（DEM-028 单域版）部署态测试·环境侧（a–h 逐条）

- sourceOfTruth: 本卷（trees/os-deploytest-20261205/sde-os-env-readings-20261205.md·环境侧证据面）
- syncMode: write-time
- lastSyncedAt: 卷面时点锚=git commit 时戳（零手打·D-47 增补款正形）
- 执行席: SDE 小布（m-sde）·令源=BOD 派单（CEO 令·OS 落 TriRMC 部署态测试·环境侧）+CTO 审核判据 a–h（h 补件）
- 联合面: STE 判据侧五条探针+证据卷另件；本卷=环境侧（起停/零扰/端口/一致性）读数

## 起停两轮（河源·dev@30a98aa13·影子运行）

- 起形：`sudo -u fleet env TRIRMC_OS_AUDIT_PATH=/tmp/os-audit-deploytest.jsonl TRIRMC_OS_ADMIN_TOKEN=deploytest-tok-1 nohup node dist/src/os/server.js > /tmp/os-deploytest.log 2>&1 &`（端口缺省 8714·未设 TRIRMC_OS_PORT）
- 起证据：pid=**229431**（node·父 sudo 229429）／端口=127.0.0.1:**8714 LISTEN**／日志头=`[trirmc-os] listening on http://127.0.0.1:8714（影子运行·daemon 8710 零触）`／healthz=`{"ok":true,"service":"trirmc-os","port":8714,"version":1,"uptime_s":2}`
- 停：kill 229431（父随退）→ 进程余=0／8714 无监听+curl HTTP=000（连接拒）
- 清理：审计卷+起日志已删（/tmp 两件 0）·无残留

## a–h 逐条（环境侧）

| # | 判据 | 读数 |
|---|---|---|
| a | 起停（进程/端口/日志） | ✓ pid 229431→停后零／8714 LISTEN→无监听／日志行在（见上） |
| b | 审计链（操作留痕） | ✓ 审计卷两事件：`config_published`（sink_version=2+snapshot_sha256 面）+`executor_registered`（executor_id=ste-probe）——STE 探针真链路写入·测毕清理 |
| c | daemon 零扰（8710 在役+真根零触+只读纪律） | ✓ 8710 起前/后 healthz 逐字同（jobCount=7·degraded 既有面不变）／真根 `shift-W48-20261130T125008Z/.ceo-ruling-consumed.json`=**零未动**／全程未跑真根 preflight 三命令 |
| d | 端口矩阵（8710/8714 隔离） | ✓ 起时 8710 在役+8714 并行 LISTEN（独立绑定）／停后 8714 无监听·8710 不受影响 |
| e | dsh 如实注 | 不涉本环境侧（OS 起停面未起 dsh）——照 STE 判据卷 |
| f | OS↔daemon 接口面 | healthz 端点活（`service:"trirmc-os"`）／根路径 404=三端点在专路径（STE 真链路探针在其卷） |
| g | 对象存在性先验 | ✓ 30a98aa：src/os 11 TS+dist/src/os 11 JS+`start:os`=`node dist/src/os/server.js` 在——「起在位的 OS」成功 |
| h | src↔dist 双面一致性（CTO 补） | ✓ 11 对 mtime **全 OK**（src 13:21→dist 13:25·含关键件 config-snapshot）／git status=**tracked clean**（M=0/A=0·??=历史 dist-bak 残留非业务改动）／HEAD=30a98aa |

## 使用依据

- BOD 派单（a–g 预给+h 补件）·CTO 方案件面（判据源）·STE 分工对表（起停招呼协）
- 源码读：`src/os/server.ts`（OS_DEFAULT_PORT=8714·env 三键 TRIRMC_OS_PORT/AUDIT_PATH/ADMIN_TOKEN）
- 守面：真根零触（周拍只读纪律在）·8710/DATA_DIR 零触·测毕清理
