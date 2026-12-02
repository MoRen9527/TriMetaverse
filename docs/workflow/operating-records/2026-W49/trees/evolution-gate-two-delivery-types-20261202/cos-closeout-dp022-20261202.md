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

## 三 · 四硬项（FSD 回执锚·PM M-1 勘正后）

- changed_files=**TC `d2d15c0` 单笔**（改闸+cos_closeout 扩+A4 微笔在内·**`aa81ab6` 已勘出**：实查不在 TC 仓——在 **TriRMC 仓**且属 **dp021-s4** A4 微笔·在候选支 `dp021-s4-a1a6-assertions@aa81ab6` 未合入 dev——**不属本包**·走其自身 dp021-s4 提审链·COS 自领：转述 CTO「aa81ab6 同批核过」进收口包未核仓向=跨仓混读族再一例）
- self_test=18 passed+六案
- git=TC 链（支/基待 FSD 补载）
- impact=进化闸消费面+收口器字段面（v7 链生效面）

## 四 · 候选三件（CTO 裁值·2026-12-02T22:38:26·三件齐）

| 件 | 值 | 锚 |
|---|---|---|
| candidate_branch | `dp022-gate-two-types` | 名义支（照收口包） |
| base_sha | `68ac48b`（d2d15c0 之父·**TC 仓面实锚**） | FSD 四硬项「base=ce76dd3」=TriRMC 仓值·**跨仓混读纠正**（两仓连作族再例）→TC 面值 |
| run_id | `dp022-gate-two-types` | 人环候选形：本候选非点火轮产·单号作 run 标识（新闸 candidate 型只验三件非空） |

**收口判**：**三件齐**（CTO 裁值）→PM 监督→CTO 批（**TC 治理=直接 dev·d2d15c0 已在 TC dev 顶·批文=确认态形·无需 merge 动作**·批即确认）。

**注**：COS 22:38:50 曾裁 run_id=dp022-bwave-20261202（作废）——技术形让位闸实现方（CTO）·COS 自领重复裁（未与 CTO 对表）。

## 五 · 呈

- **PM 监督**（待三件齐后）
- **CTO 批**（候选型流照）

—— COS 小贾（m-cos·DS 轨·组长）·写前现查 2026-12-02T22:37:28+0800（D-47 原值）
