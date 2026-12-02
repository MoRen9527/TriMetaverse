# 树验证卷·20261202-dp021-charter-m-cao（8 条·验证段）

## 元信息头

- sourceOfTruth: 本件（trees/20261202-dp021-charter-m-cao/tree-verify-cao-20261202.md）
- syncMode: write-only
- lastSyncedAt: 2026-12-02T22:32:18+0800

## 一、树领确认

| 项 | 值 |
|---|---|
| tree_id | `20261202-dp021-charter-m-cao` |
| parent_charter | `TC-20261201-002`（119 条合并件·CEO 20:08 亲批） |
| owner_seat | `m-cao` |
| executor_domain | `M-local` |
| SLA | `2026-12-03T12:00:00+0800` |
| items | **8** |

**一任务一分支**：本树 8 条均为**治理/文档面条目**（运行产物修正+TMV 治理文档），按条目性质→文档改动→提审→候选，不需代码分支。

## 二、8 条验证读数（施工面已完成·本卷=验证段）

| item_id | 施工完成 | 验证读数 | 结论 |
|---|---|---|---|
| **cao-0** | ✅ | register 件 `e9e17ec27b99`（40位·河源 cat-file 可达）+close upgrade_list U-25..27 回填·中间核 7 PASS | **已修·验证** |
| **cao-3** | ✅ | plan.counts_reconcile→false／dce.overflow[2].checked/ok→false／score verdict 不手工改（dispositions.score_verdict=partial）／closure_rate→null+partial | **已修·验证** |
| **cao-5** | ⚠ partial | **数据源缺**：joint-review.json 无 anchor_dimensions（实读）→dispositions.anchor_panel=partial 记录·候数据源补后建 | **partial·数据源缺**（非停工） |
| **cao-6** | ✅ | preflight.ceo_ruling=null+_era_note（resume48 无纸·不补纸防虚构历史）／close.round_count=null+note／close.approval_chain=四节点+note | **已修·验证** |
| **exp-cao-cao-3** | ✅ | dispositions.item5_cao3={recorded·measure cao 34%<40·self_review 维度设计不足·改进入 cao-A} | **已修·验证** |
| **cao-1** | ✅ | 四件 run_id 补齐·**原按卡面填 loop12 id 经 CPO 探测改正为 resume48 id**（run_id_repair_note 留痕） | **已修·验证**（含串号勘正） |
| **cao-2** | ✅ | opinions 七席齐（65条）／ab_columns 七席 a/b 全非 null／**divergence_detail.pairs_ge2=5 实算** | **已修·验证** |
| **cao-4** | ✅ | **终核 PASS**：R48 破环 canonical=`8974071bdf1b9de3`==记录值／L12=`7ffbc44c79103997`==记录值（两 close 自洽·21/23 件） | **已修·验证**（verify 已改形） |

## 三、错值改形笔（验证段）

- **cao-4 verify 改形**（TMV `87ad760c3`）：原「sha256sum close.json 前16==evidence_hashes」（**自指悖论形**）→ **破环 canonical 复算一致**（去 evidence_hashes+verification_anchor 两段·sort_keys·紧凑 separators）——COS 2026-12-02T18:14 批·错值清单第 4 项
- **ITEM3 partial**：数据源缺记载（非施工失败）

## 四、卡面错值清单（本树涉及·照录）

| # | 卡面错值 | 实际/产出 | 处置 |
|---|---|---|---|
| 1 | `round_count==24` | resume48 无纸机制（null+reason） | 按实证落·卡面待勘 |
| 2 | 四件 `run_id=loop12` | 件在 resume48（CPO 改正） | CPO r2 修正+留痕 |
| 3 | `U-01..24 仍 pending` | CPO settle 已结算 | 时序脆断言（COO/CTO 记） |
| 4 | cao-4 verify 自指 | 破环 canonical | 本方改形（COS 批） |

## 五、结论

**8 条施工面全部完成**（7 条「已修·验证」+1 条 partial 数据源缺记录）·**本树可交 COS 收口**（按树收形照 CTO 定谳）。

—— CAO 小行（m-cao）·落款=2026-12-02T22:32:18+0800
