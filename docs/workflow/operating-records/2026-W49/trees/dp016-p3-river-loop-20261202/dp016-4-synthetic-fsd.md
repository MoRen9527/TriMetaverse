# DP-016-4 synthetic 兜底三限定·读数卷（FSD 小全）

- sourceOfTruth: 本件（trees/dp016-p3-river-loop-20261202/dp016-4-synthetic-fsd.md）
- syncMode: write-time
- lastSyncedAt: 2026-12-01T05:39:35Z（写前现查·本地 2026-12-01T13:39:35+0800）
- 令源: CEO 2026-12-01 13:36 批（COS 派工）·派工单 dispatch-order-cos-20261202.md §④「synthetic 兜底」
- 席: FSD 小全

## 三限定（纯新增拒因·九案不破）

| # | 限定 | 实现 |
|---|---|---|
| ① | grade.source 标记 | `GradeSourceMark`（source?: 'joint'\|'synthetic'\|string） |
| ② | 双前置门对 synthetic 拒 | `adoptScoreGate`：grade_absent（缺分/双维不齐）／**grade_synthetic_not_adoptable**（核心拒因）／真分 ok |
| ③ | synthetic-* 文件名前缀 | `syntheticFileName(kind, ts)` → `synthetic-<kind>-<ts>.json` |

## 落点与消费面（COS 13:39 纠正后更正）

- 落点=round_runner 导出面（TriRMC 侧）。
- **charter_adopt 本体=DP-013 已验收销账（交付 5f84d1b90·在 `dp013-adopt` 分支）**——本地/河源主检出（dp009）不可见=分支隔离非缺失；河源 loop 时 SDE 切 `dp013-adopt@5f84d1b90` 后 import 消费本导出面（零返工）。
- 自领：我毕报曾写「adopt 本体施工中」——错（脑补未先核分支）·COS 纠正领记。

## 读数

- 案 L 五断言（grade 缺/双维不齐/synthetic 拒/真分过/文件名前缀）——11/11 接线套
- 九案回归不破：C4-b 11/11 照绿；三套 132/132 全绿
- commit TriRMC **4cb8d1f**（sg 顶对表 ✓·13:39:00+08）

## 使用依据

- 派工单 dp016（§④ synthetic 兜底·§⑤ 边界「纯新增不破既有九案」）
- P2 卷 §五之二（双前置门=评分在位+COS 验收卷落树）
