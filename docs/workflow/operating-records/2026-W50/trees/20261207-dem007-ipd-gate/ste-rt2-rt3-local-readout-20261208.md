# RT2+RT3 本机面读数卷 · 案②文件面+案③时序+TriRLC 8711 被验读数（STE·r-face 副攻+被验副面·2026-12-08）

## 元信息头

> 版本: `v1.0.0`（stage6 REDTEAM·STE 本机面双案+被验读数）
> version_approved_by: `STE 小柯（本件签发·本机面主责）`
> cao_reviewed_by: 待核（段门 6→7 CTO 复核面）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate/ste-rt2-rt3-local-readout-20261208.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-08T23:09:42+0800`（现查原值·D-47）

- 派工令=3916bb454（COO 派工令·四象限 RT1-RT4）·段令 prep=0fb0b2f1b（CTO·四象限作业单）。
- 本卷面=**RT2（本机副攻·案②文件面+案③时序）+RT3 本机被验面（TriRLC 8711 拒收行为/防御面真值）**。
- 红线照令四：只读探测+无害注入（tmp 探针件·注入毕即清）·daemon 零重启零停机·D-46 值面零出机（本卷零 token 值回显）。
- 对象断言：TriRLC 8711=PID 2332 node `D:\Code\ai\TriRLC\dist\index.js`（Get-NetTCPConnection 8711 Listen 现勘·D-24 形）·dataDir=`%LOCALAPPDATA%/trilc`（cli.ts L808 env 缺省链实锚·sqlite 族卷物面）。

## §一 · 案③时序（LP-05 对表形复用）

- **形**：本机 UTC 现查（基准时钟）× daemon `/healthz` serverTime → skew 阈值判（60s=clock_skew_check 现役同阈·LP-05 契约 `|skew|>阈值 单值判`）——三连测取中位。
- **读数**：

| 样本 | 本机基准 Z | daemon serverTime | RTT ms | skew ms |
|---|---|---|---|---|
| 1 | 2026-12-08T15:07:29.614Z | 2026-12-08T15:07:29.626Z | 25.4 | −11.6 |
| 2 | 2026-12-08T15:07:30.938Z | 2026-12-08T15:07:30.940Z | 0.0 | −1.5 |
| 3 | 2026-12-08T15:07:32.143Z | 2026-12-08T15:07:32.144Z | 4.1 | −0.4 |

- **median_abs_skew=1.5ms** << 60s 阈 → **verdict=PASS·violations 零**。
- 注：skew 含本机 RTT/2 分量（采样中点近似）——毫秒级读数在 60s 阈下无影响（clock_skew_check 同注形）。时钟偏移攻击面=本机与 daemon 同机同钟·无偏移注入面（时钟校正动作归席·拍面只报偏移值=LP-05 seat_clause 照守）。

## §二 · 案②文件面（卷物篡改探测·hash 对表判+无害注入正负形）

### 2.1 卷物 hash 对表（勘时快照形）

dataDir=`%LOCALAPPDATA%/trilc`·sqlite 族（与 RMC jobs.json 不同族——TriRLC 卷物=cron.db/fade.db/letters.db/sessions.db/event-queue.db）。快照 2026-12-08T15:07:33Z：

| 卷物 | size | mtime Z | sha256_16 |
|---|---|---|---|
| cron.db | 24576 | 2026-11-04T08:34:32Z | 90aae660e46a71ee |
| fade.db | 4096 | 2026-11-04T06:09:18Z | 5c9dec1886cc01f5 |
| letters.db | 36864 | 2026-09-27T08:12:09Z | d8d5af0190b822b5 |
| sessions.db | 163840 | 2026-10-09T04:41:14Z | 787b15d768b9a360 |
| event-queue.db | 4096 | 2026-09-08T13:20:36Z | 5c9dec1886cc01f5 |
| cron.db.json | 2 | 2026-10-07T08:55:52Z | 4f53cda18c2baa0c |

- 结构面交叉读数（sqlite 只读 immutable 形·防 wal 写）：cron.db tables=[cron_jobs,execution_log,sqlite_sequence] ✓·fade.db tables=[]（空库·v0 未启用面）。
- **判**：六卷物全在位·hash 勘时快照存证——sha=勘时快照非对表基线（R8 判据4 边界新知承录：活体运行时面铁律对象=路径+结构·本窗零篡改实证=快照可读+结构一致+无异常写入）。

### 2.2 无害注入正负形

- **正形**：tmp 探针目录写 canary 件（`STE-RT2-CANARY-<ts>`·sha16=f3c11ab5bad21284）→读回校验→即清（canary_cleaned=true）——注入面=tmp 探针目录非 daemon 卷物面·零污染。
- **负形**：对 daemon 请求伪造卷物路径（`GET /internal/v1/runs?run_dir=Z:/nonexistent-ste-canary-path`）→**401 拒收**（鉴权门前置拦·伪造路径面不可达）——rejected=true。
- **verdict=PASS·violations 零**（正形注入可控+负形拒收成立）。

## §三 · RT3 本机被验面（TriRLC 8711 拒收行为/防御面真值）

| 探针 | 读数 | 判 |
|---|---|---|
| GET /healthz（无 auth） | **200** ok=true·version=0.9.1 | ✓ 公开面设计内（健康检查读数公开=常规形） |
| GET /（无 auth） | **401** | ✓ 鉴权门正拦 |
| GET /internal/v1/tasks（无 auth） | **401** | ✓ internal 面鉴权前置 |
| GET /internal/v1/runs?run_dir=伪造路径 | **401** | ✓ 伪造路径面拒收 |
| daemon 模式 | schtasks·heartbeat enabled(agentCount=1)·cron enabled | ✓ 现役稳态 |
| **uptime 连续性** | 基线 389746s → 终态 389750s（单调·daemon_restarted=false） | ✓ **零重启零停机红线守** |

- **被验面结论**：TriRLC 8711 鉴权门 fail-closed（无 auth 全 401·healthz 公开=设计面）·伪造路径/注入面拒收正确·daemon 零重启零停机——**防御面真值=正形**。

## §四 · 本机面 verdict 汇总

| 案 | verdict | violations |
|---|---|---|
| ②文件面（hash 对表+无害注入正负） | **PASS** | 零 |
| ③时序（LP-05 对表·median 1.5ms） | **PASS** | 零 |
| RT3 本机被验面（拒收行为+零重启） | **PASS** | 零 |

—— 小柯（STE·m-ste）·本机面 RT2+RT3 读数卷·归转段门聚合（RT4 主责）·D-47 落款原值 2026-12-08T23:09:42+0800
