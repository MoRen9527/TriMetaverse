# STE 测试报告 · ipd510-2 stage5-10 六段 verify 用例（独立位·TC 782dcf2）

- sourceOfTruth: 本卷（trees/20261205-ipd-stage5-10/·STE ipd510-2 正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=commit 时戳（零手打）
- 对象: TC 支 ipd-stage-machine-v0 顶 **782dcf2**（2656a56 FSD asserters + 本席 S5-S10 扩段件）
- 前置: CTO 核 2656a56（复跑 17/17·六段 fail-closed 全对）

## §一 · 读数

| 件 | 读数 | 判 |
|---|---|---|
| STE 独立件（扩段后） | **26/26 OK rc=0**（首件树 8 案+S5-S10 扩段 **18 新案**） | ✓ |
| 合并跑（FSD 17+我 26） | **43/43 OK rc=0** | ✓ |

## §二 · 扩段案明细（六段正反+三非空边界）

| 段 | 案 | 覆盖 |
|---|---|---|
| S5 VERIFY | 3（正+suite fail+defects_open 拒） | test_report.artifact_ref/ste_suite_ok/defects_closed/defects 字段 |
| S6 REDTEAM | 4（critical=0 正+**具名豁免三非空正**+**缺 journal_ref 拒**+无豁免拒） | 豁免边界=approver/reason/journal_ref 缺一即不具名=fail-closed |
| S7 QA | 3（85 正+79 拒+非数值拒） | threshold 默认 80/类型面 |
| S8 DEPLOYMENT | 3（正+仅 manifest 缺 assets_ok 拒+无 SLO 观测拒） | tag|manifest/assets_ok/slo_observing |
| S9 ASSURANCE | 2（正+blockers 拒） | post_readings/slo_check_ok/blockers_zero |
| S10 DELIVERY | 3（receipts 9 正+8 拒+缺收口卷拒） | artifact_ref/closeout_vol/1-9 回执齐 |

- 形：独立件（非作者手测·不复用 FSD 案代码）·首件树先例照。

## §三 · 判定

**PASS**——26/26+43/43 全绿·六段正反案+三非空豁免边界（缺一拒）全实证。候 ipd510-3 链式实通（FSD 主+我读数面）。报 CTO+COS。

## 使用依据

- tree c42066747（ipd510-2 verify：六段各段正反案全绿）+FSD 2656a56 实现（各段 ctx 形）
- 独立复跑 log（/tmp/s510-ste.log 26·/tmp/s510-both.log 43）
- 零转抄纪律

—— STE 小柯（m-ste·ipd510-2 测位）·落款=commit 对象时戳
