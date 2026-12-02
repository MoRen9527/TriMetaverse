# m-cto 树验证台账 v0（20261202-dp021-charter-m-cto·47 items）

## 元信息头

> 版本: `v0.1.0`（树执行·验证复核段首版）
> version_approved_by: `pending`
> cao_reviewed_by: —（未审）
> cao_review_at: —（未审）
> cao_review_ref: —（未审）
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/20261202-dp021-charter-m-cto/verification-ledger-20261202.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-02T22:33:36+0800`（现查原值）

> 树令源：CEO 2026-12-02T22:28 纠偏令（BOD 22:29 转）·authorization 段在 tree-op（cos_by COS/coo_countersign COO 候签/authorized_at 22:32:20/order_ref）。
> 验证形：**代码已落（commit）+ 测试链读数 + CTO 独立复核**三锚对表——不重复施工（dp020 已交付 15 条）。

## §一 A 段·已修验证（15 条·dp020 交付锚）

| item | 交付 commit | 测试/复核锚 | 状态 |
|---|---|---|---|
| cto-8/cto-4/cto-2 | acc5abb（TC） | close_cli 11/11·smoke 三证·CTO 复核 | **verified** |
| cto-9/cto-10 | 3cd722f（TC） | 同上批复跑 | **verified** |
| cto-0 | 7cbbc39（TC） | plan_enricher 16/16·三案 smoke·CTO 复核 | **verified** |
| cto-6（产物腿） | 7cbbc39 + 8279d1c（TC） | structure_ok/mitigation_complete 两布尔案 | **verified** |
| cto-6（治理腿） | —（owners 名单/减载时点） | **会签齐**：COS 定值双锚（周拍+事件触发）+COO 认可两补（三子面/独立判据）——`781589a58`（v0.2）·governance-draft | **verified（会签齐）** |
| cto-1/cto-11/cto-3/cto-14 | fadf1fe（TriRMC） | parity 1/1（布局内复跑）·126/126 | **verified** |
| cto-12/cto-13/cto-5 | 5393778（TC） | close_cli 11/11·缺件 rc=2 实证 | **verified** |
| cto-7 | 32f5295（TriRMC）+337e778（TC） | 95/95·drill 落卷+门拒 | **verified** |

## §二 B 段·能力面（32 条·cap-31+exp-1）

- 状态=**pending**（能力改进长期项·核销台账 v0=`cto-cap-ledger-v0-20261202.md`·逐席对接候推进）——验证形=月度能力分复读（score_skill 产出为准）。

## §三 C 段·真新代码条目

- 初核 **无**（15 条意见已全落）——如实。

## §四 S4 断言工具引用（验证工具面）

- build_assertions 六族（A1-A6）·dp021 支 140b9a3·白盒 10/10+全量 104/104（CTO 复跑）——本树验证段引用其归因码面（后续「A/B 迁移树 dest/零项验收/wrong_order」类缺陷样本可对其跑断言：应拦=工具有效性；修复面应过）。

## §五 汇总

- 47 items：**verified 15**（A 段 15 条全闭·含 cto-6 治理腿会签齐）／**pending 32**（cap/exp 追踪面·各席自改进）／**真新代码 1**（树内首条=runner·1c25375+26181de）。

## §六 首条新代码（CEO 22:41 催办·即刻落）

- **条目**：r48 缺陷样本 × S4 断言实跑验证器（`scripts/cto-verify-samples.ts`·124 行·TriRMC 树支）。
- **三锚**：代码 commit=`1c25375`（树支 `20261202-dp021-charter-m-cto`·基=dp021-s4 支 aa81ab6·S4 未合 dev 故树支叠 S4）／测试读数=**8/8 样本行为符合预期**（缺陷 5 应拦=拦具名 A1/A3/A4/A5/A6·修复 3 应过=过·RC=0）／复核=本条即首版（自产自测·候后续复核窗）。
- **下一步**：树支推 sg→32 条追踪面推进（cto-6 会签/cap 对接）+树内后续条目。
- **第二眼（23:51·树支第二版 `26181de`）**：加两边界样本（A4 空串=不判+warns `A4_toWeek_absent`／A6 部分 hint 不整体 fail）——**10/10 全符合预期**（RC=0）。
- **类型注**：本树按 COO 码面限界=runtime 改一律候选型——树支=候选载体（提审面），施工面=树支直改（COS 口径补正同形）。

---
小狄（CTO）·落款=%cI 代引（本件 commit 时戳）
