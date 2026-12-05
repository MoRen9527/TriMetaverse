# ipd_stage_machine v0 · CTO 终签（首件树·终态）

## 元信息头

> 版本: `v1.0.0`（终签件）
> version_approved_by: `CTO 小狄（本件签署）`
> cao_reviewed_by: 待核（终签件）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/20261205-ipd-stage-machine-v0/cto-final-signoff-20261205.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-05T11:56:10+0800`（现查原值）

- 对象：树 sm-1/2/3 全落——`f3fb601`（v0）→`f454059`（精化十段断言器）→`f301567`（坏卷 v1 修·判 a 照落）。
- 依：技术签认 `0fbe4e490`／判 v1（a 修·`e74174ab4`）／STE ipd-sm-2（`e1a0422`·18/18）。

## 一 · 终态核（三锚）

| 锚 | 读数 |
|---|---|
| 架构面 | 十段锁+门双件+journal 六字段+CLI 四命令+STAGE_ASSERTERS（段 4 复用 build_assertions）/签认 `0fbe4e490` |
| 坏卷码面 | `StateCorrupt`→设计码 2+`state_corrupt`·异常 1 保留·成功 0（三态齐·`f301567`） |
| 白盒 | **12/12 复跑**（我面 pytest 0.73s）+STE 独立件（18/18 合并） |

## 二 · 独立试跑（CTO 面自跑·读数原样）

探针目录 `D:/Code/ai/TriCompany/.probe-ipd-final-20261205/`（验收件不进生产位）：

1. `init` → `{"status":"ok","current_stage":1,"current_stage_name":"DISCOVERY","stages_total":10}`
2. `advance --to 2`（断言两件+signer CTO）→ `{"status":"ok","current_stage":2,"current_stage_name":"INTELLIGENCE","history_n":1}`
3. `advance --to 5`（跳段试）→ `{"status":"fail","code":"stage_jump_rejected: current=2 to=5（只允许 3）"}`——**fail-closed 具名实测**
4. journal 链：`ipd_gate`→`ipd_stage_enter`→`ipd_receipt` 三事件·六字段全齐。

## 三 · 终签语

**CTO 终签通过**——stage 1-2 真门判据（status=2 推进/跳段拒/journal 三事件/白盒 12-12）全实证。**移 STE 门禁**（门禁用例集挂接）→COS 验收。首件树闭环后=stage 3-10 逐段扩（照联审定稿序）。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
