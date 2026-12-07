# C4 checkpoint·CHO A 规则表正身+agent_readings 三键落+P8 门族毕（r-duty-fsd 主刀·并行第三件）

- 执行: r-duty-fsd（sg·第二轮 IPD 主码席）；令面=C1/C3/C4 并行派工单+任务书 C4 行+PRD 卷 P6（规则表面）/P8+CHO 三维立项（规则表机械面规格 f32d521e0）
- 交付锚: **TriCompany dev eca1e39**（推 sg bare b5d53f9..eca1e39 ✓·ls-remote 对表 eca1e39ac862 ✓·单笔 revert 一键形）
- 现查: 2026-12-07T01:4xZ（D-47）

## 一 · 门面读数（P6 规则表面/P8 断言源）

| 项 | 落地面 | 拒因/断言 |
| --- | --- | --- |
| CHO A 规则表版本化入正身 | `CHO_A_OWNER_RULES`（批 3 九条全录·源锚=cho1-rule-extension-20261202.json 现勘）+`_cho_a_owner_for` 机械指派（顺序敏感命中即停·未命中=None 禁 silent）——close_skill_spawn._enrich_upgrade_list 消费接线（owner 缺→机械指派→未命中 unassigned 由 C1 P6 门 fail-closed） | 规则表版本号 cho-a-owner-rules-v1(b3-9) 入 plan.c4_gates 载荷 |
| ⑦ agent_readings owner/batch_no/due_at 落 | owner=规则表命中/未命中显式 pending_assign（CHO 非 silent 形）·batch_no=AR-{域}-{序} 稳定形·due_at=窗口锚源（fallback to_week） | 三键非空断言（白盒 3 例） |
| ⑧ P8 断言 1 confidence/label 必填 | keep/migrate/families/agent_readings 全件族落值（低置信显式 low·label 族标显式）+违例记录双写 | count(confidence!=null)==items·confidence_null 记录面 |
| ⑧ P8 断言 2 超界件 pending_review | 无去向判（无段属∧无族归着∧无分批 或 owner 缺）→plan.pending_review+disposition=pending_review | orphan_overflow_items 具名·pending_review 数==超界件数（构造恒等断言） |
| ⑧ P8 断言 3 窗口链 | planned_at（点火前冻结锚·A/DP-057b 既有形复用）<=check_time<=gen_at violations 具名 | 窗口锚倒挂/时标倒挂两面 |
| snapshot hash+run_id+dest_sha | migration_snapshot 三键齐（run_id/trees_dest_sha256_16 逐树/snapshot_sha256_16 canonical 键序无关） | snapshot_hashless 断言面（快照件全带三键） |

## 二 · 白盒读数（负路径案）

- **DpC4FacesTest 7 例全绿**：规则表九条全命中+未命中 None/agent_readings 三键落（CHO 命中/pending_assign 显式/batch_no/due_at）/必填违例双写（fam:A:A1 具名）/超界件入 pending_review（X9 具名·有归着件零误标）/窗口链倒挂具名+正案零违例/snapshot 三键齐
- 四测试文件 **199 绿**（plan_enricher 32+close_skill_spawn 72+dce_steps 66+plan_scope 29）——dce_steps 3 红=HEAD 预存基线同款（ExecuteGuardTest×2+Dp033VerdictCriteriaTest×1·基线清单逐条对表）零外溢

## 三 · 既有不退与触点面（如实）

- **dce_steps 零触点实锚**：任务书 C4 落点列 plan_enricher+dce_steps——dce 侧实勘（_run_overflow_checks 三检=迁移结构检非 orphan 面·snapshot 面零存在）→C4 改面收敛 plan_enricher（snapshot 面=migration_snapshot 既有落点）+close_skill_spawn 规则表消费一行——如实载非漏施
- 窗口锚=点火前冻结值：A（DP-057b·coo-0）既有形在（_resolve_planned_window 三源序）——C4 复用+P8 断言 3 链判补挂·零重施工
- families 件族归着标注入（成员面原在父族·去向判据修复=本件补）

## 四 · 技术债与候裁面（如实）

1. **批 1 18 条规则卷全域实勘不可得**（cho0-op-union/TC-20261201-002/performance-scoring-workflow.md 附录均无·W46-W49 trees 广搜零命中）——正身现载批 3 九条（真实源锚零编造）·**批 1 卷候 CHO 补供**（列表形扩展接口在·append 即扩版本号随批升）
2. keep/migrate ②段 owner 缺省 COS 保留（charter 镜像/raci COS 问责面同源·非本件 silent 默认域）——规则表机械面覆盖域=agent_readings+upgrade_ledger（CHO 立项原意面）
3. pending_review 数==超界件数=构造恒等断言（enrichment 单遍确定性·重入 replace 不累积）——负路径案=超界件不入列必红（X9 例实证）

## 五 · 使用依据

C1/C3/C4 并行派工单+任务书 C4 行+PRD 卷 P6/P8 条目+cho1-rule-extension-20261202.json（九条现勘）+CHO 三维立项（机械面规格）+plan_enricher/close_skill_spawn eca1e39 diff+四测试文件读数+HEAD 基线对照
