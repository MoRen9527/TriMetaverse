# 版本分层设计（技术面·CTO 出形·CEO 三分定谳·转 COS 汇 CPO 出正式）

## 元信息头

> 版本: `v0.1.0`（技术面出形·候 CPO 合体）
> version_approved_by: `CTO 小狄（本件签发·技术面）`
> cao_reviewed_by: 待核（设计件·按需）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/bigloop-interconnect-20261205/cto-version-tier-design-20261206.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-06T15:16:00+0800`（现查原值·同日）

## §一 · 版本号规则（三层·自有号）

| 层 | 号形 | 更新驱动 | 纪律 |
|---|---|---|---|
| **研发版** | `0.<minor>.<patch>-dev.<n>` | 基础设施快速修落盘 | **禁真跑大循环**·2/7 席 mock 联审 |
| **预发布版** | `0.<minor>.<patch>-rc.<n>` | **合格 run 产出**（真跑出分+进化意见书） | 真跑入账·bug 经进化意见书外包 IPD |
| **生产版** | `1.0.0`（首个） | 预发布验证通过 | 正式面 |

## §二 · mock 评审形（研发版）

1. **2/7 席联审 mock**：造数形 seat_means（固定 schema：`{seat, object: a|b, score}`）——2 席样面（其中 1 席=判卷席面）+**模拟数据**（不耗真席 LLM 调用·零 token 成本）。
2. **mock run 面**：`FADE_MOCK=1`（研发版专用 env·跑面注 mock 标识·journal 加 `mock:true` 字段）——拒用真 run 面 id 形（`-dev` 面）。
3. **门判**：mock 联审过（2 席 schema 齐+分数产出）即=研发版评审达标（不追真分·**不真跑**）。

## §三 · 切换门与判据

- **研发→预发布**：研发版稳定（连续 N 版基础设施修零回退·其 N=候定）+**成本纪律验**（mock 零真账）→CEO 批 → 预发布首发。
- **预发布→生产**：预发布合格 run（真跑出分+进化意见书产出+CEO 审阅）→验证通过 → 生产版 `1.0.0`。
- **成本判据（CEO 定照）**：研发版 mock=**不入真账/不耗真席**（journal mock 字段面核·CFO 记账排除）；预发布真跑=入账；**任何研发设计带成本意识**（mock 优先·真跑唯一面=预发布）。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
