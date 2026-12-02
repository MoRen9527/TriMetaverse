# COS 收口包·dp022-gate-two-types（候选型交付·b 链）

- sourceOfTruth: 本卷（COS 收口包·dp022）；细锚=CTO 单/FSD 回执/CPO v0.2 卷
- syncMode: write-time
- lastSyncedAt: 2026-12-02T22:37:28+0800（写前现查·D-47 正形）
- 令源: CEO 22:22「按 COS 建议序开干」b 项·CTO 单 `dp022-gate-two-types`（候选型交付·按 COO 码面限界自应用·自证明）

## 一 · 交付范围（三件套）

1. **改闸**（evolution_gate）：型别识别双路（显式 `delivery_type` 权威 + fallback 三件推断·部分空=`delivery_type_ambiguous` fail）+PASS 形切换（任务卡=ready+回执齐+evidence_chain；候选=三件齐+验收卷+ready）+无 closeout 批=skip 照旧。
2. **cos_closeout 扩**：`delivery_type`/`evidence_chain` 两字段（COO 确认·COS 收口面权威）。
3. **机械落位两补充**：判型自检从严兜底（人环口径·COS 收口清单候加条）+码面限界断言 `taskcard_contains_runtime_change`（taskcard 型且 commits paths 触 runtime→fail 具名·L233-234 实锚）。

## 二 · 验据（CTO 复核）

- FSD 白盒六案（taskcard-pass/candidate-pass/ambiguous/taskcard-含-runtime/evidchain-缺/skip）
- **CTO 复跑 gate+closeout 18 passed**·A4 微笔 `aa81ab6` 同批核过（warns absent）
- **复核通过·收口放行**（CTO 22:37）

## 三 · 四硬项（FSD 回执锚）

- changed_files=改闸+cos_closeout 扩+A4 微笔（TC `d2d15c0`+`aa81ab6`）
- self_test=18 passed+六案
- git=TC 链（支/基待 FSD 补载）
- impact=进化闸消费面+收口器字段面（v7 链生效面）

## 四 · 候选三件（按新闸形·候选型必齐）

| 件 | 值 | 状态 |
|---|---|---|
| candidate_branch | `dp022-gate-two-types` | ✓ |
| base_sha | 待 FSD 补载（四硬项 git 面） | **待补** |
| run_id | 待 FSD 补载 | **待补** |

**收口判**：主体收（范围/验据/四硬项齐）——**三件中两件待 FSD 补**（批前须齐·否则按新闸形=ambiguous/fail）→补后转 PM 监督→CTO 批→批后合 TC dev。

## 五 · 呈

- **PM 监督**（待三件齐后）
- **CTO 批**（候选型流照）

—— COS 小贾（m-cos·DS 轨·组长）·写前现查 2026-12-02T22:37:28+0800（D-47 原值）
