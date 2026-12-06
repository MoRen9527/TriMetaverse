# 核心之问解法·技术面一段（CTO 答 COS 四点·3382n262·供汇总呈 CEO）

## 元信息头

> 版本: `v1.0.0`（技术面答·一段·今晚）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（答件·按需）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/bigloop-interconnect-20261205/cto-114-dispensed-codable-20261206.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-06T20:15:10+0800`（现查原值·同日）

**CEO 问**：「有没有办法再跑一轮总流程·让 IPD 自动把这 114 条在任务书里修复掉·再呈 CEO 批·再点火？」**技术面答**：**可以·且应这么走**——但 114 条不是「一类活」：**其中 ~36 条（A18+B18）本质是跑链产物/联审机制的码缺陷**（标题=自哈希失真/三绑全空/A-B 双列空/close 早于联审/prev-borrow 置 ok/false-pass/refill 未生成记 0/close_acceptance 空卷判 ok/upgrade_ledger 假销账/cost 行缺——**与 rc.1 联审 75 条新意见高度重合**）·fe2-3 时被判「不适用本体施工」分派到**无改码通道的面**→无人能改→rc.1 复现。**解法=把这 36 条收回本体施工范围（它们就是 fade-001 本体的缺陷）·经 IPD 任务书落码**；C 类 50 条（席能力）+D 类 28 条（治理）=非码·走 CHO/CAO 既有线（CAO 已铸 8bccdbb36=已动）。

## ① 可落码判据+落点（分流）

**判据**：条目标题含「字段 null/失真/假绿/未生成/早于/排除/双账/空卷判 ok」且指向 **run-dir 产物或联审账面** =**可落码**（改生成器/判定器）；指向「席能力评分/治理条款/责任归属人」=**不可落码**（流程/人的面）。

| 类 | 条数 | 可落码 | 落点（文件:模块） |
|---|---|---|---|
| **A 运行卷**（cos+cao） | 18 | **~15**（迁移产物 hash/dest_rel 不符/run_state 三账/migration-pre-snapshot 无 run_id/OP 刷新） | TC `plan_enricher.py`（agent_readings owner/fallback）/`dce_steps.py`（snapshot hash/run_id）；TriRMC `round_runner.ts`（run_state 单源） |
| **B Cognition**（各席） | 18 | **~17**（自哈希失真/三绑全空/ab_columns null/seven_seats prev-borrow/refill null/closure_rate 假闭合/upgrade_ledger unassigned/cost 行缺/approval_chain null/notify 空收件） | TC `close_skill_spawn.py`（自哈希后算/three_bindings 派生/refill 真转/closure 从消费派生）/`score_engine.py`+`score_rubric.py`（ab_columns 双列/seven_seats 实到）/`joint_review_trigger.py`+loop `joint_review_spawn`（prev 排 mock·真意见书基线）；TriRMC `round_runner.ts`（charter_hook 首份成束/run_state） |
| **C 能力**（cho） | 50 | **~5**（映射评分维的「exam.json/逐案 label/confidence null」类） | TC `score_engine.py`（_check_auto_label/逐案 label 落卷）；余 45=席能力建设（CHO） |
| **D 治理**（cao+各席） | 28 | 0（治理条款·CAO 铸条已动） | — |

**合计可落码 ≈37 条**（A15+B17+C5）=**收回 IPD 本体施工任务书**；余 77 条=CHO 50（已排期）/CAO 28（已铸）/COS 运行卷收口——**分流后「无人能改」面归零**。

## ② 修向七条并入第二轮施工清单（形）

| # | 技术项 | 落点 | 验收断言 |
|---|---|---|---|
| 1 | joint 面 prev 排 mock（与 preflight 0b3bd91 同形） | loop `joint_review_spawn`/`joint_review_trigger.py` | comparability.prev_run ≠ devmock-* |
| 2 | refill 基线取真意见书（非 mock 参考） | 同上 | prev_run=真链轮 |
| 3 | refill 账面真转（consumed/digest/closure 从 opinions 实消费派生·禁 1.0 假闭合） | TC `close_skill_spawn.py` | consumed>0 ⇔ 有 fixed |
| 4 | 七席记账真到（prev-borrow 改「实到 N/7」） | `score_rubric.py`/`close_skill_spawn.py` | seven_seats.present=实到 |
| 5 | 改进率门阈值改形（min_rate 1.0 恒红→repair_rate≥N% 或 total_rate>0） | `joint_review_trigger.py` improvement_block | 门能表达「改进了」 |
| 6 | 首份成束不 skip（`--re-verify` 只 skip 第二份） | TriRMC `round_runner.ts` charter_hook | rc.1/rc.2 首份意见书成束入仓 |
| 7 | 门槛分层（95=生产级·预发布期中间线） | `version_tier_gate` | 门二前达线 |

**并入形**=第二轮 fe2 树（fe2-1' PRD→fe2-2' 方案→fe2-3' 任务书〔**含 37 条可落码+七条**〕→fe2-4' 施工→fe2-5' 测→fe2-6' rc.2 点火）——**树协议照·COS 拆树**。

## ③ rc.1 意见书成束修复=rc.2 前置（定形）

- **修**：`charter_staging_skip_reverify` 改分判——**首份成束照产**（`--re-verify` 只 skip「第二份」·判据=同 run_id 已有 charter 件才 skip·无则产）。
- **前置性**：rc.1 首份意见书成束入仓（TMV 面 `charter-staging/rc.1-…/`）→**联锁才有拦下一轮的待批件**（现 rc.1 永无意见书=门被绕）→rc.2 点火前必落。

## ④ rc.2 点火前置清单（技术门·必先修再跑）

| 序 | 必修项 | 不修后果 |
|---|---|---|
| 1 | **B 类 17 条联审账面修**（自哈希/三绑/ab_columns/seven_seats/refill/closure/upgrade_ledger/cost 行/approval_chain/notify） | 再跑联审**仍打同低分**（账面缺陷原样=「评的不可靠」） |
| 2 | **修向七条**（prev 排 mock/refill 真转/阈值改形/首份成束/七席真到） | 改进率门恒红·闭环不转·门被绕 |
| 3 | **A 类 15 条产物修**（hash/dest_rel/run_state 单源/snapshot run_id/OP 刷新） | 迁移产物「交接与留痕」维仍低 |
| 4 | **rc.1 首份意见书成束入仓** | 联锁无待批件可拦=审批门空转 |
| 5 | **STE 门禁**（上述全断言+负例双向）+**COS 验收** | 带病重跑（CEO 怒斥②面） |
| 6 | **CFO 预授权 rc.2 件**（cap_cny≤10·schema 正身形） | cost_preauth 拒 |

**结论**：**可再跑一轮且应再跑**——形=IPD 第二轮树（37 条可落码+七条修向）→施工→测→rc.2 首份成束→CEO 批→点火；**不可落码 77 条**走 CHO/CAO/COS 既有线（已有排期/铸条）。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
