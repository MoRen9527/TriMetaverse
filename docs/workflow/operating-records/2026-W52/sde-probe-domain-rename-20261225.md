---
sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-probe-domain-rename-20261225.md
syncMode: 随卷快照
lastSyncedAt: 2026-12-25T13:00:38Z
executor: SDE（小布）
order: §1222 CEO 令①（2026-12-25 20:58 +08·COS 分诊·台账承录 7d423e624）探针 domain 字段正名
---

# §1222 探针 domain 字段正名施工卷

## 一、令面

- scripts/k8s-fleet-health-probe.sh 输出 JSON `domain` 字段值：机器名 sg/rhy/tcos → **域身份名 TriMMC/TriRMC/TCOS**；脚本字段值+注释面同步改。
- 定位注：脚本暂放 TriMLC（TABLET）过渡·TCOS 收编窗候排（DEM-055 增补二十八已录）——**本次只改字段不动位置**。

## 二、施工（+08 21:00）

- 脚本两处 Edit：①调用行首参 `tcos→TCOS`/`sg→TriMMC`/`rhy→TriRMC`（ssh 目标/端点/kubectl 命令不动）②契约注释面同步（正名注+原机器名废记）。

## 三、自跑复验（UTC 13:00:28Z/+08 21:00:28·判据不变）

```json
{"domain":"TCOS","ts":"2026-12-25T13:00:28Z","healthz":"ok","node_ready":true,"pods_running":8,"pods_total":8,"mem_avail_mb":5802,"probe_rc":0}
{"domain":"TriMMC","ts":"2026-12-25T13:00:28Z","healthz":"ok","node_ready":true,"pods_running":8,"pods_total":8,"mem_avail_mb":1940,"probe_rc":0}
{"domain":"TriRMC","ts":"2026-12-25T13:00:28Z","healthz":"ok","node_ready":true,"pods_running":8,"pods_total":8,"mem_avail_mb":6028,"probe_rc":0}
```

- 三域 8/8 全绿·healthz 三 ok·node ready 三 true；**sg 1940MB≥1650 门②不破（判据不变）**；输出仍 3 行 JSON 契约形。
- 消费面注：COS 巡检拍自此按新 domain 值判读（TCOS/TriMMC/TriRMC）。

## 四、收口

- 变更面=单脚本两处（零生产态触·零位置迁移）；毕报双腿（COO+COS 复验读数）；候 COS 消费面切换确认。
