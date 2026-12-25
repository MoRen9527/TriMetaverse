---
sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-probe-hostname-field-20261225.md
syncMode: 随卷快照
lastSyncedAt: 2026-12-25T13:04:44Z
executor: SDE（小布）
order: §1223 CEO 令①（21:03 +08·COS 分诊·台账承录 3fc6e60c4）探针增 hostname 字段
---

# §1223 探针 hostname 字段增补施工卷

## 一、令面

- scripts/k8s-fleet-health-probe.sh JSON 增 `hostname` 字段=机器名（tcos/sg/rhy）——**双字段并存**：domain=域身份名（§1222① 已正名）·hostname=机器名（「更准确的探机器活性」CEO 原义）。
- ssh 目标/端点/kubectl 零动·零位置迁移（TriMLC 过渡位不变）·照 §1222① 同款改毕自跑复验。

## 二、施工（+08 21:04）

- 脚本三处 Edit：①probe_one 签名增 hostname 形参（第二位）②printf JSON 增 `"hostname"` 字段（domain 后）③调用行三行各插机器名（TCOS/tcos·TriMMC/sg·TriRMC/rhy）④契约注释面同步（双字段并存语义）。

## 三、自跑复验（UTC 13:04:34Z/+08 21:04:34·判据不变）

```json
{"domain":"TCOS","hostname":"tcos","ts":"2026-12-25T13:04:34Z","healthz":"ok","node_ready":true,"pods_running":8,"pods_total":8,"mem_avail_mb":5807,"probe_rc":0}
{"domain":"TriMMC","hostname":"sg","ts":"2026-12-25T13:04:34Z","healthz":"ok","node_ready":true,"pods_running":8,"pods_total":8,"mem_avail_mb":1978,"probe_rc":0}
{"domain":"TriRMC","hostname":"rhy","ts":"2026-12-25T13:04:34Z","healthz":"ok","node_ready":true,"pods_running":8,"pods_total":8,"mem_avail_mb":6007,"probe_rc":0}
```

- 三行双字段新形全绿：三域 8/8+healthz 三 ok+node ready 三 true；**sg 1978MB≥1650 门②不破**；ssh 目标/端点零动（rhy 仍 -J sg 链）。

## 四、收口

- 变更面=单脚本四处（零生产态触·零位置迁移）；毕报双腿（COO+COS 复验读数）；候 COS 消费面双字段判读切换确认。
