# 17 项 backfill 定责表（COS+COO 双签卷·cto-6 条目会签件）

- sourceOfTruth: 本卷（backfill_owners 定责正身·dp018 波 cto-6 条目会签）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源链: CEO 04:52 总攻令 → 派工令（167ebf8c7）→ 卡 cto-6 条目 → 本卷
- 清单源: CAO 实查（正位 `fade001-runs/shift-W48-resume48-20261126T031308Z/plan.json` backfill_owners 面·17 项全 unassigned；数字勘=17 非 15）

## §一 · 定责表（当前有效·17 项）

| # | 项 | owner | mitigation | deadline |
|---|---|---|---|---|
| 1 | cao-memory-to-asset-mechanism | CAO | 〔各席认领回执时自填〕 | 12-06 拍前 |
| 2 | cao-tick-selfcheck-design | CAO | 同上 | 12-06 拍前 |
| 3 | cao-w48-review | CAO | 同上 | 12-06 拍前 |
| 4 | w48-gate-semantics-review | CAO | 同上 | 12-06 拍前 |
| 5 | cos-dispatch-ledger | COS（COO 联管） | 同上 | 12-06 拍前 |
| 6 | cos-patrol-timer | COS（COO 联管） | 同上 | 12-06 拍前 |
| 7 | bod-fade001-sprint-plan | COS 代管（BOD 无员工能力·COS 填呈 BOD 知情） | 同上 | 12-06 拍前 |
| 8 | bod-tick | COS 代管（同上） | 同上 | 12-06 拍前 |
| 9 | dem018-output-utilization | CFO | 同上 | 12-06 拍前 |
| 10 | fade001-evolve | CTO | 同上 | 12-06 拍前 |
| 11 | w48-migration-quality-review | CTO（技术度量面） | 同上 | 12-06 拍前 |
| 12 | shot64-dem009 | CPO | 同上 | 12-06 拍前 |
| 13 | w48-migration-joint-review | CPO（评审组织面） | 同上 | 12-06 拍前 |
| 14 | fade011-ew-runs | SDE | 同上 | 12-06 拍前 |
| 15 | r12-raci-cho-confirm | CHO | 同上 | 12-06 拍前 |
| 16 | source-agents-ops-duty-handoff | CHO | 同上 | 12-06 拍前 |
| 17 | w48-seven-seat-review | CHO（组织参与度面） | 同上 | 12-06 拍前 |

**统计**：去重 owner=7 席（CAO/COS/CFO/CTO/CPO/SDE/CHO）>1 ✓；每 high 条目 owner+mitigation〔placeholder 待各席自填·FSD 机械断言核 completeness〕+deadline 齐 ✓。

## §二 · W48 迁移三项边界（名源同源·三面独立·不合并）

- `w48-migration-joint-review`（CPO）=**评审组织面**（七席联审的组织与汇总）
- `w48-migration-quality-review`（CTO）=**技术度量面**（迁移质量的技术复盘）
- `w48-seven-seat-review`（CHO）=**组织参与度面**（七席参与度考察）
- 边界句：三项不合并·各自主导·互引不互代。

## §三 · COO 联管范围（写明）

COS 4 项（#5-#8）**COO 联管两类**：①收口次批汇总（COS 面过载时次批 cede 本席·每日 17:00-18:00 定期窗接·非全天托接）②新派工节律登记（17:00 后新派工走本席节律登记·登记不改判·判归 COS）。**本席不直接接条目**（三分原则：运营/台账类落 COS+本席联管协调）。

## §四 · 双签

- **COS**：小贾·**已签（正式落签）**（2026-12-02T10:42:31+0800 写前现查原值·四处 amend 裁原文见 ADR-2）
- **COO**：小营·**已签**（2026-12-02T10:42:53+0800·定稿 2026-12-02T10:40:49+0800→COS 落签 10:42:31→本签成·**双签成**）
- **机械断言**：交 FSD 并入（backfill_owners 去重>1+每 high 有 owner/mitigation/deadline+COS 有减载时点）

## §五 · ADR（决策留痕）

- **ADR-1（状态=生效）**：本表为 17 项 backfill 当前有效定责；mitigation 由各席认领回执自填（COS 不代写他席）。
- **ADR-2（沿革）**：CAO 实查清单（17 项·数字勘 15→17）；四处 amend 经 COS 裁（边界不合并/BOD 代管 COS 填/COS 不代写他席 mitigation/COO 联管照录）；暂停令期文档面作业不耗 DS。

—— COO 小营（m-coo）·落款 2026-12-02T10:40:49+0800
