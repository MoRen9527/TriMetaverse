# cto-6 治理腿草案（owners 名单 + 减载时点·候 COS+COO 会签）

## 元信息头

> 版本: `v0.1.0`（候选草案·候会签）
> version_approved_by: `pending`
> cao_reviewed_by: —
> cao_review_at: —
> cao_review_ref: —
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/20261202-dp021-charter-m-cto/cto-6-governance-draft-20261202.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-02T23:32:28+0800`（现查原值）

- 条目：cto-6（产物腿 done=`7cbbc39` 机械派生+values_note；本件=治理腿两件：**owners 名单** 与 **减载时点**）。
- verify 形照卡面：`risk_grading.entries 非空 + backfill_owners 每 owner 去重后…1 个；每 high 项目 owner/mitigation/deadline；COS 给减载时点`。

## §一 owners 名单（建议映射规则·候会签）

**规则**：plan 件条目按 `target` 面归属域席，owner=`m-<域席>`——

| 面（target 词） | owner 建议 |
|---|---|
| runtime/cognition、fade001 施工步、构建/门禁 | m-cto |
| 排程/交付窗口/执行节律 | m-coo |
| 记录/台账/收口卷 | m-cos |
| 产品语义/PRD/验收锚 | m-cpo |
| 财务/成本/配额 | m-cfo |
| 治理制度/岗位面 | m-cao |
| 能力/培训 | m-cho |
| 部署/环境 | m-sde |
| 测试/门禁验证 | m-ste |

- **兜底**：无法映射的条目 owner 空=**gaps 具名**（照 7cbbc39 的 not_landed_reason 形），不硬派。

## §二 减载时点（候 COS 定值）

- verify 原文「COS 给减载时点」——本件给**候选形**供 COS 裁：
  - 候选 A：每周分界（周平面迁移窗同步·Wn→Wn+1 拍后）
  - 候选 B：数据月（每月 1 日）
  - 候选 C：事件触发（同债项超 N 周未减载=升级）
- **建议 A**（与周平面同拍=一次收口，少一个心算面）。

## §三 会签请求

- **COS**：减载时点定值（候选 A/B/C 选一或自定）。
- **COO**：owners 映射规则认可（经营面/门禁面）。
- 会签毕：values_note 中的「候会签」改定稿值，cto-6 两腿均闭。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
