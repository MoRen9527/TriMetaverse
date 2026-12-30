# SDE 部署卷十五·影子拍一期双机挂载毕（冷起断点重排·§1541 断点闭环）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W53/sde-0916-shadow-patrol-mount-20261230.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-30T06:21:07Z（14:21:07+08·date 现查）
- **执行席**: m-sde（小布）
- **令源**: COO §2126 施工令+CTO §1452② 两段定谳（commit c28db8133 在案）·COS 催办 14:16（半天窗超带·接续 trigger）
- **构件**: shadow-patrol-tcos.sh md5 `0ee691ce600fe3e0db9f890af547ec48`·shadow-patrol-rhy.sh md5 `3f279592c7643aed12a3c0a35263801c`（源侧 10:50 卷位勘定定形版·scripts/ops-local/·与 c28db8133/3680491a8 两 commit 同源）

## 一·冷起断点定谳（现势探针链）

1. **三态定谳**（14:16-14:19 活体探针）：源侧双脚本新版在位 ✓；tcos=半挂态（旧版 10:46 已挂 crontab+crond active·但 PATROL_DIR 仍指旧卷位 backups/shadow-patrol·新版未重推）；河源=零部署（脚本/crontab/卷位三零）。
2. **旧版「零执行」根因翻案**：tcos 旧版挂载后 4 个整点零卷零踪——初判零执行；probe 定谳后改判＝**crond 一直在拍·脚本写 root 属主 backups 卷失败静默退出**（3680491a8「backups=root 属主 fleet 零写实锚」勘定动机完全自洽·旧会话修了源侧没来得及重推部署位）。
3. **crond 拾取面清雷**（tcos·每分钟 probe）：14:19:28 设条目→14:20:01 执行成（CST 时区 ✓·/tmp fleet 可写隔离验证）→条目回滚·终态 crontab 仅存影子拍条目——**crond 拾取 fleet spool 无雷实锚**。

## 二·施工读数（双机）

| 腿 | 动作 | 验收 |
|---|---|---|
| tcos（39.108.232.105·fleet） | scp 重推新版→覆盖旧版 | md5 对表全等 ✓·PATROL_DIR=新卷位 ✓·crontab 既有条目不动（`0 * * * *`）·手动冒烟 RC=0 ✓·卷位 /srv/fleet/shadow-patrol/ 生成（fleet 属主·2026-12-30.log）✓ |
| 河源（8.155.54.79·root 入→fleet 落位） | scp /tmp 中转→install -o fleet -g fleet -m 755→crontab -u fleet 挂载（防重复） | INSTALL_OK·md5 对表全等 ✓·crontab 条目 `0 * * * * /srv/fleet/shadow-patrol-rhy.sh` ✓·fleet 身份冒烟 RC=0 ✓·卷位生成（fleet 属主 rw-rw）✓ |

- 部署位两机同形=/srv/fleet/shadow-patrol-{tcos,rhy}.sh（零 /tmp 散落·河源 /tmp 中转件用毕即清）·卷位两机同形=/srv/fleet/shadow-patrol/ 日卷 append 形。
- 时区：tcos=+0800（probe CST 实锚）·河源日志时戳同窗——整点拍=北京整点两机一致。

## 三·首拍读数（手动冒烟即首拍·观测位零动作）

- **tcos 段**：TCOS 8708 healthz ok=true·routes_loaded=true·auth caller/daemon 双 true·uptime_s=13937——读数行活 ✓。
- **河源段**：TriRMC 8710 healthz ok=true·mcLedger ok·jobCount=7——**degraded=true·consecutiveFailures=16**（脚本 TRI_FLAG 红标注功能正确工作·零动作如实）——**观测信号转呈 CTO 排程面**（TriRMC 河源 cron 连续失败 16 次·非本席动作域）。

## 四·验收三判据（sde-0914 卷§四定形·全过）

①脚本在位（两机·md5 全等）✓ ②crond 挂载（tcos 既有+河源新挂·拾取面 probe 验 ✓）✓ ③卷位生成+读数行（两机·fleet 属主）✓

## 五·全域状态行（§1485 形·机位断言随行）

| 域面 | 终态 |
|---|---|
| tcos 影子拍 | **挂载毕** ✓（39.108.232.105·fleet crontab 每小时·新版 md5 0ee691ce·冒烟绿） |
| 河源影子拍 | **挂载毕** ✓（R-HY 8.155.54.79·fleet crontab 每小时·新版 md5 3f279592·冒烟绿） |
| 自然拍 | **15:00 双机候验证**（拾取面已验·置信高；候补读数即全链闭环） |
| TriMLC 8713 / TABLET | 零触 ✓ |

## 六·候办与转呈

1. **15:00 自然拍双机补读数**（候验项·非阻塞——拾取面 probe 已定谳清雷）。
2. **TriRMC 河源 cron degraded=true（连续失败 16）**→ 转 CTO 排程面（观测转呈·本席零动作）。
3. 0.9.15 三件挂账：TriRLC 顶=0.9.14 零 bump=构件未成·发版令未达我面·我面零动作（清单归 CTO/FSD 面·COS 催办信已如实回）。

## 七·自然拍补验读数（15:01 补笔·候办①销）

- **15:00 自然拍双机全绿**：tcos 拍头=`shadow-patrol-tcos 2026-12-30T15:00:01+0800`（healthz ok:true·uptime_s=16419 演进值·活读数）；河源拍落卷（healthz ok:true·degraded=true consecutiveFailures=16 持续如实未恶化）——**影子拍全链闭环**（挂载毕+自然拍验·crond 自然触发实锚）。

## 使用依据

COS 催办信（14:16）·commit c28db8133/3680491a8（源侧铸+卷位勘定）·sde-0914 卷§四（验收三判据定形）·两机活体探针读数（本卷§一§二§三）·D-30 先源后部（源侧在先·部署随后）·D-24 机位断言（hostname/ssh 目标行随行照守）。
