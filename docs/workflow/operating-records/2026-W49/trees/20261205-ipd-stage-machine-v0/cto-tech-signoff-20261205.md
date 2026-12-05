# ipd_stage_machine v0 · CTO 技术签认（首件树）

## 元信息头

> 版本: `v1.0.0`（签认件）
> version_approved_by: `CTO 小狄（本件签署）`
> cao_reviewed_by: 待核（签认件）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/20261205-ipd-stage-machine-v0/cto-tech-signoff-20261205.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-05T11:53:41+0800`（现查原值）

- 对象：FSD 首交 `f3fb601`（TC·支 `ipd-stage-machine-v0`）——`runtime/cognition/ipd_stage_machine.py`（192 行）+`test_ipd_stage_machine.py`（86 行）。
- 依：联审首会定稿（98a950742）·CPO §A 五条口径·我方案（54f0473ec）。

## 一 · 架构面核（四件）

| 面 | 核 | 判 |
|---|---|---|
| 十段时序锁 | STAGES 十段定义+顺序推进+跳段拒（`stage_skip_refused`） | ✓ |
| 门双件 | `gate_eval` 纯函数：断言缺拒（`gate_assertions_missing/failed`）+核签缺拒（signer 非空判）·双件缺一不推 | ✓ |
| journal | 六字段（at/from/to/assertions/signer/artifacts_ref）·append-only·可按分支溯源 | ✓ |
| CLI | init/status/advance/receipt 四命令（--assertions-json/--signer/--artifacts-json/--batch-dir） | ✓ |
| 基座纪律 | 段 4=chain 接入面**留接口**（不造轮子照令） | ✓ |

## 二 · 验据

- 白盒 **6/6**（我复跑 · `pytest runtime/cognition/test_ipd_stage_machine.py` = 6 passed 0.51s）。
- 复跑锚：`f3fb601`（TC）。

## 三 · 签认语

**CTO 技术签认通过**——架构面（十段锁/门双件/journal/CLI/基座纪律）核过+白盒复跑。**后续**：STE 复跑（ipd-sm-2）→stage1-2 试跑（真门判据）→我终签（试跑读数入卷）→STE 门禁→COS 验收。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
