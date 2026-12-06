# 归并后施工件总清单（IPD 37 条+七条 × CHO 三维落码件·按落点去重·3 技术方案前置）

## 元信息头

> 版本: `v1.0.0`（归并清单·供 COS 任务书汇总取用）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（清单件·按需）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/bigloop-interconnect-20261205/cto-merge-ipd-cho-codelist-20261206.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-06T21:29:00+0800`（现查原值·同日）

**归并原则**：①按**落点（文件:模块）去重**——同一落点只入一次·标归属线（IPD 生成件/CHO 组织件）；②**全部落码件统一走 sg 任务书通道**（迁移后本地零施工·CHO 卷「FSD 落码 dp018 C 组承接」改 sg 交单形）；③同维只算一次（CHO「三维≥70」与 CPO「生成机制维 55-65」同口径对表）。

## §一 · 施工件总清单（按落点去重·12 件）

| # | 落点（文件:模块） | 内容（IPD 条+CHO 件归并） | 归属线 | 验收断言 |
|---|---|---|---|---|
| **C1** | TC `close_skill_spawn.py`（close 账面） | IPD B 类：自哈希后算/three_bindings 派生/refill 真转（consumed/digest/closure 从 opinions 实消费）/closure 禁 1.0 假闭合/upgrade_ledger owner 落/notify 空收件拒/approval_chain null 拒 linked + **CHO C「留痕 minimum set+机械检查点」**（closeout 缺件 fail-closed·D-94 同构） | IPD（含 CHO C） | 自哈希=实测/consumed>0⇔fixed/closeout 缺件=rc2 |
| **C2** | TC `score_engine.py`+`score_rubric.py`（评分账面） | IPD B 类：ab_columns 双列必齐/seven_seats 实到（禁 prev-borrow 记 ok）+ C 类 exam.json/逐案 label/confidence + **1b 门槛分档落码**（nextStateTransition/JGT 读 tier 档值表）**〔回指：本括「读 tier 档值表」读法已被任务书 v1.3/v1.4 及勘正卷 a5fe2a86b 取代·以任务书正文 C8 行为准=门槛按 **flag 态**读（debug→test 双>70／test→prod 双>95）·非 tier·撤档值表；C8 已由 sg FSD 施工 7466f3c（round_runner L107/L110）〕** + **CHO B「覆盖矩阵 v1+复读闸」**（score-skill 源头禁手填） | IPD（含 CHO B） | ab 双列齐/seven_seats=实到/档值表三层案/手填=拒 |
| **C3** | TC `loop_joint_review_spawn.py`+`joint_review_trigger.py`（联审） | 修向①joint prev 排 mock（与 preflight 0b3bd91 同形）②refill 基线取真意见书③改进率门阈值改形（min_rate 1.0 恒红→repair_rate≥N%/total_rate>0） | IPD | prev_run≠devmock/门能表达改进 |
| **C4** | TC `plan_enricher.py`+`dce_steps.py`（迁移产物） | IPD A 类：agent_readings owner/batch_no/due_at 落/fallback_governance 待审入/snapshot hash+run_id+dest_sha/dest_rel 对实盘/OP 刷新 + **CHO A「owner 指派机械面」**（规则表版本化入正身） | IPD（含 CHO A） | 71 条 null→owner 齐/snapshot hash 齐 |
| **C5** | TriRMC `round_runner.ts`（loop 面） | 修向⑥charter_hook 首份成束分判（`--re-verify` 只 skip 第二份）/run_state 单源（manifest/close/notify 三账同源）/retry_seq/retry_of/failure_class 补 + **rc.2 前置⑧ runner-state 归零**（独立 queue-root `round-queue-rc2/` 或 resume 前重置 round_count/fuse_marker） | IPD | rc.1 首份意见书入仓/run_state 三账同源/queue 隔离 |
| **C6** | TriRMC `src/os/`+TC `cost_preauth_schema.py`（成本面） | IPD B 类 cost 行（stage/attribution_face/per-spawn 单位经济）+ cost-preauth 记账轨与 spawn 实跑轨一致性（spawn model 实证条=rc.2 前置⑦）+ cap_cny≤10 闸 | IPD | cost 行齐/记账轨=spawn 轨 |
| **C7** | `/home/fleet/.dsh/patches/headless-agentpresets-overlay.yml`（spawn 模型层） | 修向⑧**overlay 模型行随轨切换**（切 GLM/DS 时 profile+overlay 同改·防漏切）——配置件非码·入运维手册+切换脚本 | 运维（SDE） | 切轨脚本含 overlay 面/session model=目标轨 |
| **C8** | `version_tier_gate`+`rubric-thresholds.json`（版本门） | 1b 门槛分档落码（dev 50/rc 70→85/prod 95 单源表·门一/二断言读 tier 档）+ 门二前达线断言 **〔回指：本行「tier 档值表」读法已被任务书 v1.3/v1.4 及勘正卷 a5fe2a86b 取代·以任务书正文 C8 行为准=两轴分离：版本层门一/二四件断言**不含分**·运行态门槛按 flag 态读（debug→test 双>70／test→prod 双>95）·撤 tier 档值表〕** | IPD | 三层×两门边界案 |
| **C9** | `weekly_plane.py`/`plan_scope.py`（周迁移幂等） | A 类 OP 刷新/pre-image/rollback 段/W49 索引退休 + 幂等 skip 留痕（4d2c63b 已在·补 OP 刷新面） | IPD | OP 随迁移刷新/rollback 段在 |
| **C10** | `fade001/chain_runner.ts`（十段链信号） | chain_end 信号补 retry/failure_class（与 C5 run_state 同源）+ ipd_bridge_signal 入 IPD 派发面（接驳 v0.2） | IPD | 信号字段齐 |
| **C11** | CHO 组织件（非码·不入施工清单） | CHO A 规则表**制度面**/B 覆盖矩阵**治理面**/C 留痕 minimum set**制度面**——制度归 CHO/CAO 铸条·**仅其机械面入 C1/C2/C4** | CHO（制度） | 制度卷落·码面在 C1/C2/C4 |
| **C12** | CHO 能力建设（C 类 45 条·非码） | 席能力培训/路径——CHO 既有线（已排期） | CHO | 不入码清单 |

**合计落码件=C1–C10（10 件）**·C11/C12=非码面（制度/能力·CHO 既有线）。

## §二 · 去重对表（低分维→落点唯一）

| 低分维（cho ≤25） | IPD 落点 | CHO 落点 | **归并唯一落点** |
|---|---|---|---|
| 岗位责任归属清晰度（18/22） | C4 plan_enricher owner 面 | A 规则表机械面 | **C4**（规则表版本化入 plan_enricher 正身） |
| 岗位覆盖与负载合理性（20/22） | C2 seven_seats 实到 | B 覆盖矩阵+复读闸 | **C2**（覆盖矩阵=score-skill 源头禁手填·同落点） |
| 交接与留痕链完整性（20/23） | C1 close 自哈希/三绑+ C5 run_state | C 留痕 minimum set+检查点 | **C1**（minimum set 入 close_skill_spawn fail-closed·C5 为其上游信号） |

**同维只算一次**：三维各唯一落点（C4/C2/C1）——CHO「三维≥70」与 CPO「生成机制维 55-65」对表=**同三件读数**。

## §三 · 通道与序

- **通道**：C1–C10 **全部 sg 任务书**（本地零施工·迁移执行单 v1 照）；C7 运维件=SDE 面脚本+手册。
- **序**（依赖）：C8（档值表）→C2（读档）→C1/C3/C4（账面·可并行）→C5/C10（loop 信号·依赖 C1 run_state）→C6（成本·依赖 spawn 实证⑦）→C9（幂等补面）；C7 随轨切换即时。
- **rc.2 前置八项对表**：①B17=C1+C3 ②七条=C3/C5/C8 ③A15=C4+C9 ④首份成束=C5 ⑤STE+COS ⑥CFO rc.2 件 ⑦spawn model 实证=C6/C7 ⑧runner-state 归零=C5。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
