# N1a 契约源清单盘点卷（DEM-030·COO 派工令 20261208 令一）

- sourceOfTruth: 本卷（m-fsd 盘点产出·零写面 cognition 实锚）
- syncMode: write-time
- lastSyncedAt: 2026-12-08T00:25:53+08:00（生成时戳·D-47 原值）
- 令源链: CEO 00:17:22 批生效（5ae931592）→ COO 拆树（6b964e71a）→ COS 投递 → 本卷
- 盘点域: TriCompany/runtime/cognition 全域——**顶层 174 件（派工令计数口径·ls 顶层）+子目录 67 件（contracts/dispatch/kernel/runners/providers/tasks/proving-ground）=241 件**（__pycache__ 排除）——界定「编排契约」源件集
- 三契约面: **段序**（S·IPD 十段 stage 序与状态迁移序+链段序）／**门判据**（G·各段门禁判据面）／**状态账**（L·ipd-state.json/ipd-journal.jsonl 记账形）；T=契约型（契约的型定义支撑）
- 界定判据: 件头 docstring/承录自证其承载 IPD/FADE-001 十段编排的段序、段门判据或记账形之一（禁凭名猜——逐件实读头部+关键结构定位）

## §一 契约源件集（49 件·逐件 path+sha256_16+三面标注）

| # | path | sha256_16 | 面 | 面注（实锚依据） |
|---|------|-----------|----|----------------|
| 1 | `ipd_stage_machine.py` | `0c8a4b1a6ba370ff` | S/G/L | IPD 十段 STAGES（L36 DISCOVERY→…→DELIVERY）+STAGE_ASSERTERS（L413）段迁移锁；_journal_append→ipd-journal.jsonl 与 ipd-state.json 写面独占（grep 全 cognition 唯一写者实锚） |
| 2 | `ipd_case_engine.py` | `a38174b9cb7933e6` | S/G | IPD 平台案引擎：DST-01..06 stable 契约标记（码内承录）+_STAGE_TEMPLATES 十段模板+submit_stage_output 六阶段真证据校验+packageHash 签链门 |
| 3 | `chain_runner.py` | `6fe80829c40a6dd3` | S/G | 十段链参数化执行器：链段序 1 preflight→…→10 close_cli 硬序（notice-207 件①承录）+段 N+1 前置真值断言+--resume-stage 段级重跑 |
| 4 | `round_runner.py` | `5152ce9b6ab1446d` | S/L | loop 引擎宿主（S1 件）：load_state/save_state 队列账形（queue_root state.json 记账形） |
| 5 | `dce_steps.py` | `f9bb2f259991c056` | S | DCE 确定执行段序编排（阶段 4 骨架·mock 双免态在码） |
| 6 | `weekly_plane.py` | `fe72e0fb0ca72a2b` | S | ADE 周工作平面 CLI（周平面挂树/拾取序） |
| 7 | `weekly_plane_shift.py` | `87922cfa03a80158` | S | 定时周平面迁移包装（迁移序） |
| 8 | `tree_op.py` | `3a2c04420b8641da` | S | ADE Tree 操作 CLI（创建/验证/拆树序·树协议执行层标准） |
| 9 | `charter_pickup.py` | `4c6b985dac7e0f21` | S/L | 任务书拾取幂等状态机（COO 三形判据表）——拾取序+幂等账 |
| 10 | `orchestrate_tick.py` | `3753848b50ea7900` | S | TriMMC 7×24 编排工作循环（M2 正身·形二席组形改造正身） |
| 11 | `close_skill.py` | `5a3022e185975ebe` | S | FADE-001 阶段 8 close skill 复盘收口段骨架 |
| 12 | `close_cli.py` | `d0baf46e985c1558` | S | FADE-001 阶段 9 close cli run 终态落卷段骨架 |
| 13 | `plan_scope.py` | `2e9bb42e3c60b1da` | S/G | FADE-001 阶段 3 plan skill 迁移范围预审段（APPROVE 判据） |
| 14 | `joint_review_trigger.py` | `09ab0982cf5474d3` | S | FADE-001 联审触发段（best-effort 尾段·非链内§三承录） |
| 15 | `loop_convene.py` | `934e20cee0df5b29` | S | loop 联审召集面（V2-1 convene_mode 扩展+dimB 初判器） |
| 16 | `loop_convene_auto.py` | `c19aeddb6c6c4c2b` | S | loop 自动召集面 |
| 17 | `loop_autoreview.py` | `f768ae7d5f1adb32` | S | loop 自动复盘面 |
| 18 | `loop_joint_review_spawn.py` | `dc416e27270d4064` | S | loop 联审 spawn 段 |
| 19 | `charter_draft_gen.py` | `e4ee4267b3f00940` | S | M2-1 循环自生成器（任务书草稿段） |
| 20 | `charter_merge.py` | `7db5618c77f9fe30` | S | 两件任务书合并（合并序） |
| 21 | `charter_wrap_template.py` | `dc4f57de7012242a` | S | 过渡转换器（任务书包装模板·DP-057） |
| 22 | `dispatch/task_resolver.py` | `fb446d488db8cada` | S | ScheduleSpec→task 解析（dispatch 段序面） |
| 23 | `dispatch/dispatch_scheduler.py` | `76fe7a3d54117ee2` | S/G | CTO quality gate scheduler（Phase D·调度序） |
| 24 | `dispatch/host_dispatcher.py` | `049905d529f47ff6` | S | HTTP 派发器（派发执行序） |
| 25 | `preflight.py` | `6c0aa74c780943ac` | G | FADE-001 要点② trigger 段 preflight 薄壳入口（跑前门判据·check_ceo_ruling/cost_preauth/prev 解析在码） |
| 26 | `qualify.py` | `5a3452be9c9ba9bb` | G | 载体资格五断言（执行侧资格面·preflight 放行后分层判） |
| 27 | `verify.py` | `40a827624c671ecd` | S/G | FADE-001 阶段 5 verify cli 迁移验证段（同族退出码形） |
| 28 | `close_skill_spawn.py` | `ec5aea9bd31e6438` | S/G | 段 8 close_skill spawn cos 化形（charter_ref/cost_preauth 四态/两账隔离门在码） |
| 29 | `close_retry_gate.py` | `de5d26b6866e10f0` | G | FADE-001 D5 写面 retry 分叉门 |
| 30 | `activation_gate.py` | `af9ae47a0e317eb8` | G | FADE-001 D6 写面激活判据件（挡位边） |
| 31 | `evolution_gate.py` | `bec9d68eec141aa4` | G | 进化闸（CEO 2026-12-02 令·CTO 出形 FSD 写码） |
| 32 | `cos_decision_gate.py` | `67badc5112e499af` | G | FADE-001 D3 层 2 COS 进化判决门 |
| 33 | `tree_mount_gate.py` | `07fc907268a519cb` | G | 树挂载 CAO 批门（一源三处同判据第三处·规范 v1.1） |
| 34 | `score_engine.py` | `ef1357676e954d62` | G | FADE-001 阶段 6 score 实弹引擎（families A-I 判据） |
| 35 | `score_rubric.py` | `6d06c389e8a47ba9` | G | FADE-001 阶段 7 score skill 考卷面骨架（标尺判据） |
| 36 | `score_cli.py` | `dea8a092650407da` | G | score CLI（mock 参考分/门槛面在码） |
| 37 | `rubric-firstshoot.json` | `719725fefbb56de2` | G | 首射标尺判据 JSON（collection_cmd/runs-root 判据面） |
| 38 | `plan_skill_spawn.py` | `3503956d405a828f` | S/G | 段 3 plan spawn cos 化形（树名清单/输出格式/verdict 判据） |
| 39 | `score_skill_spawn.py` | `be79836253cac534` | S/G | score CLI→Skill 硬序段（notice-207 件①链内位） |
| 40 | `charter_sign.py` | `f35c4fd2ba88ce2d` | G | CAO 任务书签批命令（DP-057·复核退修五处落定） |
| 41 | `clock_skew_check.py` | `4c94e4c3a2dbadcd` | G | 时钟偏移检查（报时门支撑判据） |
| 42 | `ceo_ruling_probe.py` | `3308e1273786f398` | G | ceo-ruling 在场探测探针（rmc-orchestrate-tick 宿·门判据支撑） |
| 43 | `gate_probe_production.py` | `33d73864c375b205` | G | D3 层 3 生产探针薄适配件 |
| 44 | `fade_instance_audit.py` | `b02ac4dc0936b05b` | G | FADE 实例审计线（审计面判据·00:01 job 同频） |
| 45 | `dispatch/failure_policy.py` | `2164ecb4ca9fc309` | G | 失败冻结判定（freeze/fail 状态迁移判据） |
| 46 | `contracts/run_record_contract.py` | `caae18e8c799b641` | T | 运行记录契约（dataclass frozen 形） |
| 47 | `contracts/schedule_spec_contract.py` | `0a38b4e39974c7e9` | T | 调度规格契约（ScheduleSpec 型） |
| 48 | `contracts/provider_contract.py` | `5fc9b70875e041bf` | T | 供给契约（CognitionNamespace/Protocol 型） |
| 49 | `contracts/namespace_policy.py` | `242f3e73ca734005` | T | 命名域政策（provider_contract 消费） |

## §二 排除面（192 件·按族归档·逐件列名）

### 测试面（契约行为验证器·非契约源）（43 件）

- `test_activation_gate.py`
- `test_carry_periodic.py`
- `test_carry_periodic_whitelist.py`
- `test_chain_runner.py`
- `test_charter_pickup.py`
- `test_charter_sign_c4b.py`
- `test_close_cli.py`
- `test_close_retry_gate.py`
- `test_close_skill.py`
- `test_close_skill_spawn.py`
- `test_cos_closeout.py`
- `test_cos_decision_gate.py`
- `test_cos_decision_write.py`
- `test_cos_final_summary_spawn.py`
- `test_dce_steps.py`
- `test_delivery_plugins.py`
- `test_duty_collection_auto.py`
- `test_evolution_gate.py`
- `test_gate_probe_production.py`
- `test_ipd_stage_machine.py`
- `test_ipd_stage_machine_ste_independent.py`
- `test_joint_review_recycle.py`
- `test_joint_review_trigger.py`
- `test_loop_autoreview.py`
- `test_loop_convene.py`
- `test_loop_convene_auto.py`
- `test_loop_joint_review_spawn.py`
- `test_notify_done.py`
- `test_plan_enricher.py`
- `test_plan_scope.py`
- `test_plan_skill_spawn.py`
- `test_preflight.py`
- `test_qualify.py`
- `test_score_cli.py`
- `test_score_engine.py`
- `test_score_rubric.py`
- `test_score_skill_spawn.py`
- `test_shift_notify_fail.py`
- `test_tenstage_pipeline.py`
- `test_tree_mount_gate.py`
- `test_verify.py`
- `test_weekly_plane.py`
- `test_weekly_plane_shift.py`

### validation 面（发布/桥面/供给验证器）（28 件）

- `ade_legacy_guard_validation.py`
- `backend_validation.py`
- `chief_of_staff_bridge_validation.py`
- `chief_of_staff_ipd_case_validation.py`
- `chief_of_staff_llm_wiki_validation.py`
- `chief_of_staff_operating_review_closeout_validation.py`
- `chief_of_staff_registry_closeout_validation.py`
- `chief_of_staff_schedule_staging_validation.py`
- `chief_of_staff_wiki_recall_validation.py`
- `chief_of_staff_workflow_validation.py`
- `contract_validation.py`
- `employee_host_binding_profile_generation_validation.py`
- `employee_host_publish_validation.py`
- `employee_onboard_validation.py`
- `employee_source_kit_validation.py`
- `external_validation.py`
- `http_backend_validation.py`
- `integration_validation.py`
- `lg024_session_upgrade_validation.py`
- `lg025_m0d_validation.py`
- `lg025_m0e_two_rulings_validation.py`
- `rd_trainer_host_object_generation_validation.py`
- `role_employee_workspace_validation.py`
- `source_publish_check_validation.py`
- `supermemory_live_validation.py`
- `supermemory_sdk_validation.py`
- `supermemory_validation.py`
- `weekly_plane_shift_validation.py`

### 工具支撑族（编排外围·面注归档）（19 件）

- `ade_legacy_guard.py`
- `agent_supply_check.py`
- `carry_periodic.py`
- `carry_periodic_whitelist.json`
- `cos_closeout.py`
- `cos_decision_audit.py`
- `cos_decision_probe.py`
- `cos_decision_write.py`
- `cos_final_summary_spawn.py`
- `daily_progress_patrol.py`
- `delivery_plugins.py`
- `dem009_monday_check.py`
- `duty_collection_auto.py`
- `mc_link_check.py`
- `plan_enricher.py`
- `report_envelope.py`
- `rule_injection.py`
- `smoke_test.py`
- `web3_signing.py`

### 其他（面注待补族）（17 件）

- `.pytest_cache/.gitignore`
- `.pytest_cache/CACHEDIR.TAG`
- `.pytest_cache/README.md`
- `.pytest_cache/v/cache/lastfailed`
- `.pytest_cache/v/cache/nodeids`
- `contracts/__init__.py`
- `dispatch/__init__.py`
- `dispatch/wiki_compiler.py`
- `joint_review_recycle.py`
- `knowledge_workspace.py`
- `lg025_m0e_batch1_social_apply.py`
- `lg025_m0e_graft.py`
- `lg025_m0e_ruling_a_apply.py`
- `project_trainer_host_object_generation.py`
- `rd_trainer_host_object_generation.py`
- `seats_pipeline.py`
- `weekly_plane_shift_fade.py`

### tasks 子域（审批/wiki/收口任务件·知识域）（17 件）

- `tasks/__init__.py`
- `tasks/approval_queue_digest.py`
- `tasks/approval_timing.py`
- `tasks/checkpoint_task.py`
- `tasks/email_task.py`
- `tasks/operating_review_closeout_task.py`
- `tasks/registry_closeout_summary.py`
- `tasks/registry_closeout_task.py`
- `tasks/reminder_task.py`
- `tasks/wiki_approval_report_task.py`
- `tasks/wiki_approval_task.py`
- `tasks/wiki_compile_task.py`
- `tasks/wiki_governance_summary.py`
- `tasks/wiki_ingest_task.py`
- `tasks/wiki_promotion_task.py`
- `tasks/wiki_recall_checkpoint_task.py`
- `tasks/wiki_workbench_task.py`

### proving-ground（IPD 平台验证场·IPD-20260611-PLATFORM-001）（15 件）

- `proving-ground/IPD-20260611-PLATFORM-001/assurance-evidence.json`
- `proving-ground/IPD-20260611-PLATFORM-001/assurance-scorecard.json`
- `proving-ground/IPD-20260611-PLATFORM-001/candidate-delivery-manifest.json`
- `proving-ground/IPD-20260611-PLATFORM-001/candidate-delivery-report.json`
- `proving-ground/IPD-20260611-PLATFORM-001/coding-evidence.json`
- `proving-ground/IPD-20260611-PLATFORM-001/deployment-evidence.json`
- `proving-ground/IPD-20260611-PLATFORM-001/design-review-scorecard.json`
- `proving-ground/IPD-20260611-PLATFORM-001/final-delivery-manifest.json`
- `proving-ground/IPD-20260611-PLATFORM-001/final-delivery-report.json`
- `proving-ground/IPD-20260611-PLATFORM-001/qa-scorecard.json`
- `proving-ground/IPD-20260611-PLATFORM-001/recovery-validation-report.json`
- `proving-ground/IPD-20260611-PLATFORM-001/redteam-report.json`
- `proving-ground/IPD-20260611-PLATFORM-001/rollout-plan.json`
- `proving-ground/IPD-20260611-PLATFORM-001/runtime-observation-report.json`
- `proving-ground/IPD-20260611-PLATFORM-001/verify-integration-report.json`

### providers 子域（供给 backend 消费面·provider_contract 实现）（10 件）

- `providers/__init__.py`
- `providers/builtin_markdown.py`
- `providers/chief_of_staff_wiki.py`
- `providers/external_adapter.py`
- `providers/external_http_backend.py`
- `providers/org_shared.py`
- `providers/repo_asset_provider.py`
- `providers/storage.py`
- `providers/supermemory_backend.py`
- `providers/supermemory_sdk_backend.py`

### COS 桥面族（工作台/操作评审/注册收口等编排外围）（9 件）

- `chief_of_staff_cognition.py`
- `chief_of_staff_ipd_case.py`
- `chief_of_staff_knowledge_workbench.py`
- `chief_of_staff_llm_wiki_refresh.py`
- `chief_of_staff_operating_review_closeout.py`
- `chief_of_staff_resident_runner.py`
- `chief_of_staff_schedule_staging.py`
- `chief_of_staff_workflow_bridge.py`
- `chief_of_staff_workflow_sync_hook.py`

### kernel 子域（元认知内核/wiki 页注册·知识域）（9 件）

- `kernel/__init__.py`
- `kernel/meta_cognition_kernel.py`
- `kernel/recall_context.py`
- `kernel/reviewer_router.py`
- `kernel/schedule_registry.py`
- `kernel/wiki_frontmatter.py`
- `kernel/wiki_page_registry.py`
- `kernel/wiki_page_spec_registry.py`
- `kernel/wiki_source_registry.py`

### 发布管线族（host publish/object 生成域）（7 件）

- `employee_host_binding_profile_generation.py`
- `employee_host_object_generation.py`
- `employee_host_publish.py`
- `employee_onboard.py`
- `employee_source_kit.py`
- `host_object_generation.py`
- `source_publish_check.py`

### runners 子域（cron/驻留 runner·宿主面）（6 件）

- `runners/__init__.py`
- `runners/audit_sink.py`
- `runners/cron_runner.py`
- `runners/resident_runner.py`
- `runners/wiki_batch_refresh_runner.py`
- `runners/wiki_refresh_runner.py`

### COS wiki 族（知识工作区域）（3 件）

- `chief_of_staff_wiki_approval.py`
- `chief_of_staff_wiki_batch_refresh.py`
- `chief_of_staff_wiki_paths.py`

### 通知面（3 件）

- `notify.py`
- `notify_done.py`
- `shift_notify_fail.py`

### wiki 契约（知识域契约）（2 件）

- `contracts/wiki_page_spec_contract.py`
- `contracts/wiki_source_contract.py`

### 目录说明（1 件）

- `README.md`

### 包初始化（1 件）

- `__init__.py`

### 维度配置（score 引擎消费配置面）（1 件）

- `fade001-dimensions-v1.json`

### 超记忆族（记忆域）（1 件）

- `supermemory_live_finalize.py`

## §三 界定汇总

- 全域 241 件 = 顶层 174（派工令口径）+子目录 67；契约源件集 **49**（顶层 41+子目录 8）+ 排除面 **192**
- 段序两面正身实锚：①IPD 十段=ipd_stage_machine.py STAGES（业务段序）②链十段=chain_runner.py（编排段序·notice-207 件①硬序）——两序关系=链十段编排 IPD 十段的执行载体面
- 状态账写面独占实锚：`grep -rl "ipd-state.json|ipd-journal.jsonl"` 全 cognition 源码唯一命中=ipd_stage_machine.py（round_runner 队列 state.json 形独立在案）
- 零码迁断言：本卷生成只读（sha256 扫描）·cognition 源件零写面

—— m-fsd（小全）·DEM-030 N1a owner·生成脚本一次性只读扫描
