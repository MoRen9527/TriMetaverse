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

## §四 · mock 沙盒隔离实现形（CPO 会同①·技术上落形）

1. **合成材料注入面**：mock run 的输入材料由 `mock-materials/` 注入（脚本侧·非真件）——plan/dce 面读 mock 面须经 `FADE_MOCK=1` 门控（面不通则拒）。
2. **真账物理隔离**：mock run 的 cost-log 写 `mock-cost.jsonl`（**非真 cost-log 面**）+journal `mock:true` 水印——CFO 记账面只见真 cost-log。
3. **mock:true 水印传导链**：run-id 前缀 `devmock-`（CFO 建议照）→journal/plan/score/close 全链 `mock:true` 字段传导（每段产物面核）+**晋级面断言**：mock run 产物遇晋级门=拒（`mock_not_promotable`·CPO 红线「mock 分不得作晋级依据」落码）。
4. **实读兜底（CFO 陷阱照）**：mock 判据**不靠名字靠有无真 provider 调用**——run 面 provider 请求记录（GLM/DS 端点）**任何真请求=入账**（即使标 mock·标记被骗以实读为准）。

## §五 · 真跑准入清单技术件（CPO 会同②）

1. **材料真件校验**：预发布 run 材料须真件（mock 水印零命中断言）。
2. **席位真额断言**：7 席真面（seat 清单齐+非 mock 面）。
3. **CFO 预授权接口**：预发布 run 须 CFO 预授权面（成本额度）·无授权=拒（`cost_preauth_missing`）。
4. **单次上限（CFO 建议照）**：预发布每 run **≤10 CNY**·超即停等批（cost_gate 前移**版本层闸**）。

## §六 · 两门判据落码（CPO 会同③）

- **门一（研发→预发布）四件**：稳定（零回退计数）+成本验（mock 零真账）+CEO 批+版本号面（`-dev.<n>`→`-rc.1`）——落 **stage machine 独立 gate**（`version_tier_gate`·advance 前断言）。
- **门二（预发布→生产）四件**：合格 run（真跑出分+进化意见书）+CEO 审阅+验证通过+版本号面（`-rc.<n>`→`1.0.0`）——同 gate 二段。
- 两门皆 `mock_not_promotable` 断言在内（CPO 红线）。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
