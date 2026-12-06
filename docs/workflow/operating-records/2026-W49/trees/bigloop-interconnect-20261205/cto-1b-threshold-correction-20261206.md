# 1b 勘正·门槛分档语义（CEO 质疑直答四件·两轴分离·修正形）

## 元信息头

> 版本: `v1.1.0`（1b 勘正·替代 v1.0.0 §二 表·两轴分离）
> version_approved_by: `CTO 小狄（本件签发·自领倒置）`
> cao_reviewed_by: 待核（勘正件·按需）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/bigloop-interconnect-20261205/cto-1b-threshold-correction-20261206.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-06T21:39:23+0800`（现查原值·同日）

**自领**：1b v1.0.0 把**版本层轴**（研发→预发布→生产）与**运行态轴**（flag debug→test→prod）叠成一张表·且拿 **mock 参考分**（恒 50·零 token·CEO 红线「不得作晋级依据」）卡 debug→test=**逻辑倒置+死门**（双>50 永不满足）。CEO 判读对·COS 冲突点对。**勘正如下**。

## 直答四件

**① 研发层 mock 联审定位**=**测基础设施牢固性·非评质量**（CEO 判读对）：研发版=禁真跑·mock 面（六免齐）验「跑链能跑通/账面机制转/门闸拦得住」——mock 分=参考分（各 50）·**与质量无关**·不评质量。

**② 研发层设 50 分门槛=倒置·撤**：debug→test 晋级判据=**技术门四件**（修复冻结〔mock 连续 3 run 全过〕/mock 达线〔机制面·非分数〕/CFO 预授权/CTO 技术门）——**不卡分**（mock 分不作晋级依据=CEO 红线照）。

**③ 预发布层分门槛语义**=**「可入 test 态继续真跑迭代」的线·重述**：预发布=真跑出分（A/B 真联审）·分门槛作用于**运行态晋级**（flag debug→test）——**>70=真跑联审达「账面可信线」**（refill 真转/七席真到/产物 hash 齐=低分维脱离 L1/L2）→可入 test 态迭代；**不是版本晋级**（版本晋级走门二四件：合格 run/CEO 审阅/验证通过/版本号面）。

**④ 修正形（两轴分离）**：

| 轴 | 晋级 | 判据 | 分门槛 |
|---|---|---|---|
| **版本层轴**（R→P→prod） | 门一（R→P）/门二（P→prod） | **四件**（修复冻结+mock 达线+CFO 预授权+CTO 技术门／合格 run+CEO 审阅+验证通过+版本号面） | **不卡分**（R 层 mock 分不作依据·P 层分入「合格 run」要件之一但非门槛） |
| **运行态轴**（flag debug→test→prod） | debug→test | **真跑联审 A/B 双>70**（预发布层·账面可信线） | **仅此轴卡分**（且仅 P 层有真跑分） |
| | test→prod | 真跑联审**双>95**（生产级·现门槛照） | |

**落码形（C8 改）**：`nextStateTransition`/`JOINT_GRADE_THRESHOLD` 门槛=**按 flag 态读**（debug→test=70·test→prod=95）**不按版本 tier 读**（撤 v1.0.0「tier 档值表 50/70/85」）；`version_tier_gate`（门一/二）=**四件断言·不含分**（「合格 run」要件=P 层有一次真跑出分〔score 89.5 类〕·非 A/B 门槛）；**死门消**（mock 分不卡任何晋级）。**prod 候选 85=撤**（无独立语义·并入 95）。

## 与 1b v1.0.0 的差

- 撤：dev 双>50／rc 70→85 两档／tier 档值表。
- 留：debug→test 双>70（**仅真跑·仅运行态轴**）／test→prod 双>95。
- 版本晋级=纯技术门四件（两门）。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
