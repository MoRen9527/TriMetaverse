# 拒因名对照表（设计名↔码名·以码面为准）·2026-12-05

## 元信息头

> 版本: `v1.0.0`（对照件·CTO 裁②照落）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（对照件）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/20261205-ipd-stage-machine-v0/refusal-name-mapping-20261205.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-05T11:59:31+0800`（现查原值）

- 令：STE 发现（12-05 11:59）联审卷（1155ca915）§门判据规划名与实现码面名不一致——**CTO 裁②：卷面对照·以码面为准**（码名三类细分信息量大）。
- 铁则：**后续 3-10 段一切用例集/白盒断言/门禁用例以「码面名」为准**；设计件新增名一律标「规划名」。

## 对照表

| 设计名（联审卷/方案·规划名） | 码面名（f301567 实测·**准**） | 语义 |
|---|---|---|
| `stage_skip_refused` | **`stage_jump_rejected`** | 跳段拒（只许下一段） |
| `gate_blocked` | **`gate_assertions_missing`** | 门断言缺（空断言件） |
| （同上） | **`gate_assertions_failed`** | 门断言失败（含失败项列表） |
| （同上） | **`gate_signoff_missing`** | 核签缺（signer 空） |
| （新增·坏卷） | **`state_corrupt`** | 坏卷（设计码 2·判 a） |

- 码面三态：成功=0／校验失败/业务拒=2（具名）／未捕获异常=1（=bug 信号）。

## 纪律增补

1. **设计件拒因名=接口契约面**——FSD 落码前与设计件对表拒因名（锁名）。
2. 规划名与码名不一致时，**码名优先**（细分更优者胜）；卷面更新对照。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
