# CEO 之问答卷（CTO 技术/机制面·一页·逐条证据·只评机制不评态度）

## 元信息头

> 版本: `v1.0.0`（CEO 之问答卷·CTO 主审面·与 CPO 卷并列）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（答卷·按需）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/bigloop-interconnect-20261205/cto-ceo-qa-joint-review-119-20261206.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-06T19:54:21+0800`（现查原值·同日）

**CEO 之问**：「为什么 119 项改进都改了，7 席联审分仍旧 40 多分？他们自己提的改进意见，改了为什么不能提高他们的联审评分？」

**一句话答**：**分数没动是因为「改的东西」和「打分的东西」是两套对象**——119 项里只有 5 条改跑链码、其余 114 条是分派给各席的改进建议（不是跑链产物）；而联审 7 席打分评的是「**本轮周迁移产物与协议遵循度**」——本轮产物恰恰在那些被打低分的维度上**没有实质变化**（周迁移是幂等重入·产物 1 行）。**不是评分不认账·是本轮没产出能让分数变的东西。**

## §一 · 四条审阅面逐条证据

### ① 总流程图 v0.7 与现役实现逐段对表

| 流程图段 | 现役实现（rc.1 真跑实证） | 对表 |
|---|---|---|
| preflight→qualify→plan→dce→verify→score→score_skill→close_skill→close→notify | 十段全过（chain_end ok·TC 30960f4d1） | ✓ 流程图=实现 |
| 轮末 7 席联审→A/B 双列→grade→charter | **联审席仅 cos/coo 2 席实到**（opinions 7 件在盘·score-skill.final.seats=[cos,coo]）·`seven_seats` **借 devmock-092137 轮记 7 席 ok**（prev-borrow·degraded=true） | ✗ **流程图写 7 席·实现=2 席+借用** |
| 意见→refill→下轮消化 | refill 75 承接（prev 70→75）·`items_consumed=0`/`digest_rate=0.0`/`closure_rate=1.0` 并存 | ✗ **闭环账面假闭合** |

### ② 联审卷实读（seat_means/低分维度归属）

- `seat_means`：**A=44.44／B=40.08**（seats_a/b=7 记账·实到 2 席评）。我逐席复算 opinions 件（55 维度打分）：cos a=48.0／coo a=43.75／cto a=53.0／cao a=47.0／cfo a=49.75／**cho a=25.6**／cpo a=44.0——**cho 席最低分拉低总均**（cho 五维 ≤25）。
- **低分维度归属（≤25 共 6 条·全 cho）**：岗位责任归属清晰度（a18/b22）／交接与留痕链完整性（a20/b23）／岗位覆盖与负载合理性（a20/b22）——rationale 实锚：`plan.agent_readings 91 条 71 条 family/confidence=null 全无 owner_seat`／`close.upgrade_ledger 11 条 owner 全 unassigned`／`chain-journal 5 次 chain_start/4 次 stage_fail 无 retry_of·run_state 三账并存`／`实际评审席仅 cos/coo·七席借 mock 轮`。
- **判**：低分=**真实现状**（治理/留痕/责任归属面确缺）·非评分失真。

### ③ 119 项落地面 vs 联审评分面映射（核心断链）

| 面 | 内容 | 与联审维度对应 |
|---|---|---|
| **119 项本体 5 条**（P-cto-11/cos-3/cto-1/cto-3/cto-14） | chain_runner 段序/写序/双链归一/approval 事件/D-91 三态 | 对应「flow integrity/gate compliance」（**已修·这两维 cos 给 56/54=A 面最高段**） |
| **114 条不适用四类**（A 运行卷 18/B Cognition 18/C 能力 50/D 治理 28） | **分派给各席的改进建议**（COO dispensed_items 逐条回填） | **非跑链产物**——对应「岗位责任归属/评审闭环/留痕链」等维（**各席未动→维度分不变**） |
| **今日九跑修链那批**（a9c4fa3/0b3bd91/93df272/f3c848f/30960f4…） | preflight/plan_enricher/close_skill/幂等/联锁/版本门/cost 门 | **让链跑得通**（起不来→跑通）·**不改周迁移产物质量** |
| **周迁移产物本体** | dce migrate 幂等重入（W50 已建→skip·OP 刷 1 行） | **产物无变化→「周迁移完成质量」分无从变**（a 44=基线） |

**映射断链实证**：联审评「周迁移完成质量+协议遵循度」（a/b 两对象 55 维）；**119 项改的是「跑链基础设施」+「分派建议」**——改的面（工程性修复）与评的面（治理/留痕/责任/产物质量）**交集仅 flow/gate 两维**（且这两维已是 A 面最高分 56/54）。

### ④ 评分标尺与改进闭环是否脱节

- **两套评分勿混**：score 89.5（段 6 客观+段 7 两席主观·决定本体 retry）／联审 A/B（轮末 7 席·决定晋级·门槛双>95）——rc.1 score=89.5 pass 而联审 44/40=**两套对象不同**（score 评跑链产物自洽·联审评治理面）。
- **标尺与闭环脱节三证**：①**门槛 95 vs 实际 40**（门槛按「生产级」设·量规 55 维治理面从零起——首跑即 40=正常起点·但**无一维因「改了跑链」而加分**=改进闭环与评分面不通）②**refill 账面**：`items_consumed=0/digest_rate=0.0/closure_rate=1.0` 并存（意见承接了 75 条·消费 0 条·闭合率 100%=**假闭合**·闭环未真转）③**七席记账 7 实到 2**（prev-borrow 记 ok·联审「7 席」名实不符）。

## §二 · 机制结论（五条·只评机制·含 COS 亲读四证复核）

1. **改进→评分的通路未建**：119 项的 114 条是「分派建议」·各席未把它们落成本席产物（owner_seat/landed_commit 全 pending/unassigned）→联审评的治理维度**无物可评**→分数按现状打。**改「建议」不改「评分面对象」**。
2. **本轮产物零变化**：周迁移幂等重入（产物 1 行）+跑链修复只保「跑通」→「周迁移完成质量」维度无新证据→A 面停基线。
3. **闭环账面失真**：refill/consumed/seven_seats 三处「记 ok 实未达」（假闭合·prev-borrow）——**改进闭环未真转而账面显示已转**=评分与账面脱节（cho 席低分正是打这里）。
4. **★回灌基线错位（COS 实证①·我复核）**：`comparability.prev_run`=**devmock-…092137Z（mock 轮）**·`improvement_rate.prev_run=None`——联审「上轮意见改没改」的基线取了 **mock 轮参考意见**而非真意见书（真链轮已作废·joint 面 prev 解析**未做 mock 排除**=preflight 0b3bd91 同族漏面）；refill.items「fixed」判定取结账表 status（verified_at 有 11-25 旧戳）**非本轮复核**。
5. **★改进率门阈值失真（COS 实证②·我复核）**：`improvement_block.threshold.min_rate=1.0`·实读 `total_rate=0.0382`·各维 rate −5.3%~+16.8%·`repair_rate=0`（should_fix=24/fixed_prev_pending_resolved=0）→**要求每维相对提升 100%=恒红**·门表达不了「改进了」（below_threshold_dims=32）。

## §三 · 建议（机制修向·非本件裁）

- **建「改进→评分」映射表**：114 条分派建议各挂联审维度+落地判据（各席产物 owner/landed_commit 实落）——下轮联审「改了什么」可对表加分。
- **refill 账面真转**：consumed/digest/closure 三账从 opinions 实消费派生（禁 1.0 假闭合·cho/cpo 意见已指）。
- **七席记账真到**：prev-borrow 记 ok 改「实到 N/7」如实（名实相符）。
- **门槛分层**：95=生产级门槛（研发/预发布期按版本层设中间线·门二前达 95）。
- **joint 面 prev 排除 mock**（与 preflight 0b3bd91 同形）+**refill 基线取真意见书**（非 mock 参考）。
- **改进率门阈值改形**：`min_rate=1.0`（每维+100% 恒红）→改「repair_rate≥N%」或「total_rate>0 且 below_dims 递减」可表达改进的形。
- **成束未入仓机理（COS ⑤·journal 实锚）**：rc.1 每次重起带 `--re-verify`→`charter_staging_skip_reverify`（hook 判重跑不产第二份）**但 rc.1 首份意见书从未成束**（前四次未到 close_skill）→rc.1 永无意见书·联锁无从拦下一轮=**门被绕**——修向=首份成束与重跑 skip 分判（`--re-verify` 只 skip「第二份」·首份照产）。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
