# 版本分层·落码定形（CTO 面·CEO 整卷批准后开工）

## 元信息头

> 版本: `v1.0.0`（落码定形·门一/二正式门）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（定形件·按需）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/bigloop-interconnect-20261205/cto-version-tier-codeform-20261206.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-06T15:32:00+0800`（现查原值·同日）

## §一 · version_tier_gate（正式门落码）

- **落点**：`ipd_stage_machine.py` STAGE_ASSERTERS 扩展（新增 `version_tier` 断言面·gate 独立段）+version manifest 件（`version-manifest.json`：`{tier, version, mock, dirs}`）。
- **门一（dev→rc）四断**：`stable_count_ok`（零回退计数≥N）／`mock_zero_real_cost`（mock-cost 无真账条目）／`ceo_approval`（批面 ref）／`version_form_ok`（`-dev.<n>`→`-rc.1` 号形对）。
- **门二（rc→prod）四断**：`qualified_run`（真跑出分+进化意见书 artifact_ref）／`ceo_review`（审阅 ref）／`verify_pass`（验证读数）／`version_form_ok`（`-rc.<n>`→`1.0.0`）。
- **mock_not_promotable**：两门内共用断言——run 面 `mock:true`（or run-id `devmock-` 前缀）遇任一晋级门=**拒**（`mock_not_promotable`）。

## §二 · cost_preauth（成本门落码）

- **落点**：`cost-controller`（TC 面）+ run 启动面（ignite main/round_runner 入口）。
- **断言**：`cost_preauth_missing`（预发布 run 无 CFO 预授权面=拒）；**单次 ≤10 CNY 版本层闸**（run 累计 cost >10→**即停等批**·`cost_cap_exceeded`）。
- **两账隔离**：mock run 的 cost log→`mock-cost.jsonl`（非真 cost-log 面）；真 cost-log 仅真 run 写（物理文件隔离·CFO 记账读真面）。

## §三 · 实施序（FSD→CTO 核→STE 测→COS 验）

1. FSD：version_tier_gate（stage machine 面）+cost_preauth（cost-controller 面）+两账隔离+mock 水印断言——~数处+白盒（门一/二四断各案+mock 拒案+上限案）。
2. CTO 核（形面）→ STE 测（门判两态实证）→ COS 验收。
3. 生效后：**门一/门二=正式门**（今后 dev→rc→prod 一律过）。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
