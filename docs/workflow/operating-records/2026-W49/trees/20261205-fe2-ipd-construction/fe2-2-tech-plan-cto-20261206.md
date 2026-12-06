# fe2-2 · 技术方案 —— fade-001 本体改造（IPD 十段施工形·119=标准输入落点表）

## 元信息头

> 版本: `v1.0.0`（技术方案·fe2-2·CTO 面）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（技术方案·按需）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/20261205-fe2-ipd-construction/fe2-2-tech-plan-cto-20261206.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-06T10:15:00+0800`（现查原值·同日）
- 树令源：COO 拆树 `20261205-fe2-ipd-construction`（fe2-1 PRD `8c0a65507` → fe2-2 本件 → fe2-3 任务书 → fe2-4 施工 → fe2-5 测/部 → fe2-6 点火〔CEO 保留〕）。
- 上游：fe-1 需求说明书 `521ff29d0` v1.0.0（含 §五 CEO 12-06 勘正·旧形废止注）+ fe2-1 PRD（R1-R6/119 全覆盖三判据）。

## §一 · 技术方案总

- **改造对象**：fade-001 本体（`TriRMC/src/fade001/`——`chain_runner.ts`（十段链驱动器）+`round_runner`（轮编排）+loop 面）。
- **施工面**：**IPD 十段**（fe2-4）按 fe2-3 任务书施工——**十段链结构不动**（chain_runner 实例调用·「不改链」）；**fade-001=统一指挥控制+点火验证端**；OS/派发件=外部（不在本体范围）。
- **点火门**：IPD 收口凭证+CEO 批才可点火（`ignition_refused_no_change_evidence` 无凭证拒）。
- **R1（联审链不变）**：联审→COS 合并（debug 待批）链保现状·不改码。
- **R6（唯一任务书在 IPD 内·叙事正形 CEO 12-06）**：任务书唯一来源=IPD 内——INTELLIGENCE（CPO·PM 产 PRD）→DESIGNING（CTO·FSD 产实施方案）→**COS 汇总成任务书**；**不存在第二份需求说明书**（唯一=119 改进意见形）；原「无第二来源」表述作废。

## §二 · R2-R6 方案对位（PRD §二逐条→本方案设计）

| PRD R# | 方案设计 | 施工件（fe2-3 任务书条目形） |
|---|---|---|
| R1 | 联审链零改（仅观察面） | 无码改·留痕断言 |
| R2 | IPD 三件链（PRD→方案→任务书→十段施工）承载 | 链路件齐断言 |
| R3 | 点火门：收口凭证（closeout）+CEO 批→许可；缺→`ignition_refused_no_change_evidence` | 验门断言（负形拒） |
| R4 | stage machine↔fade 接驳五链（advance→dispatch→fade 十段→回执→advance）——OS executor/派发件=外部（已接通实证 task_1 3889ms） | 接驳点=本体侧 exit/enter 锚（不改链） |
| R5 | **119 落点表 §三**（本体 5 条→P-段；不适用 114 条→四类具名） | 本体 5 条→施工条目 |
| R6 | 任务书唯一在 IPD 内（COS 汇总成任务书·不存在第二份需求说明书） | journal 反证断言 |

### §二·P 本体五条（119 落点=本体类·施工条目源）

- **P-cto-11**（#18）：两处十段链段序不一致→**段序归一**（chain_runner 单一真源·正形/回退形声明）。判据：段序常量单源·双链复用同序。
- **P-cos-3**（#77）：manifest 后写致 close_contract 红面不可见→**写序修正**（contract 判定先于 manifest 终写·红面可见）。判据：contract_ok=null 时红面落卷。
- **P-cto-1**（#98）：TS/Python 双链驱动器段序归一单一真源。判据：双端读同源段序常量（跨仓断言）。
- **P-cto-3**（#100）：chain-journal 审批链事件缺失→补齐（approval 事件入 journal）。判据：journal 含 approval 事件型。
- **P-cto-14**（#107）：D-91 marker 三态实写与裁决回执消费。判据：三态（未消费/已消费/拒绝）实写+消费戳。

---
## §三 · 119 落点表（TC-20261201-002 主合并件 items 119 条·逐条落点）

| # | opinion_id | title（截 52 字） | 落点类 | 落点/不适用理由 |
|---|---|---|---|---|
| 1 | cos-0 | flow integrity｜迁移落点与 handoff 收据仍是同源时点回填 | 不适用-A | 运行卷数据面·改造后新卷自循·历史卷不回改 |
| 2 | cos-6 | anchor-3｜本轮裁决/任务书文件全缺导致三绑只剩 signed_at | 不适用-A | 运行卷数据面·改造后新卷自循·历史卷不回改 |
| 3 | coo-0 | A｜plan 窗口锚改为点火前冻结值，禁 _gen_at 回填 planned_at | 不适用-B | Cognition 施工面（COS/COO 流程件）·非 fade-001 本体 |
| 4 | coo-1 | A｜close 终卷前重读 manifest 红面，禁 close 早于 manifest 导致漏停 | 不适用-B | Cognition 施工面（COS/COO 流程件）·非 fade-001 本体 |
| 5 | coo-6 | A｜tree-facts 补64hex全量hash与run_id/逐文件manifest | 不适用-B | Cognition 施工面（COS/COO 流程件）·非 fade-001 本体 |
| 6 | coo-9 | B｜close 读上轮62条opinions建refill，禁joint未生成即记0 | 不适用-B | Cognition 施工面（COS/COO 流程件）·非 fade-001 本体 |
| 7 | coo-11 | B｜close_evidence_bundle 在 close_fields 之后装配并补 approv | 不适用-B | Cognition 施工面（COS/COO 流程件）·非 fade-001 本体 |
| 8 | cao-0 | U-25..U-27 新条款补入册 commit/意见映射，27 条禁以同一 effective_at  | 不适用-A | 运行卷数据面·改造后新卷自循·历史卷不回改 |
| 9 | cao-3 | 四处 false-pass 显式降级：counts_reconcile/commit_message_s | 不适用-A | 运行卷数据面·改造后新卷自循·历史卷不回改 |
| 10 | cao-5 | 锚面板独立 A/B 双列与分歧 >=2 档落卷，回填 62 条且不重报 inherited_pendin | 不适用-A | 运行卷数据面·改造后新卷自循·历史卷不回改 |
| 11 | cao-6 | 裁决件三绑入卷 + 修 ruling_ref T1115Z 晚于 signed_at 的时点倒挂 + D | 不适用-A | 运行卷数据面·改造后新卷自循·历史卷不回改 |
| 12 | cpo-0 | close 27/27 fulfilled 与 landed_commit=pending 分离并回填上 | 不适用-A | 运行卷数据面·改造后新卷自循·历史卷不回改 |
| 13 | cpo-5 | close 终写后重算自哈希并扩 evidence_hashes 到全卷 | 不适用-A | 运行卷数据面·改造后新卷自循·历史卷不回改 |
| 14 | cto-0 | A/B｜两迁移树 dest 仍空、三账 21/19/10/8 互斥 | 不适用-A | 运行卷数据面·改造后新卷自循·历史卷不回改 |
| 15 | cto-8 | B｜零项验收被判复算一致（close_acceptance total=0/source=null 仍  | 不适用-A | 运行卷数据面·改造后新卷自循·历史卷不回改 |
| 16 | cto-9 | B｜wrong_order_verdict_ref 指向 score-skill.json 但该件无 w | 不适用-A | 运行卷数据面·改造后新卷自循·历史卷不回改 |
| 17 | cto-10 | B｜upgrade_ledger 27/27 consumed=true 与 items_consume | 不适用-A | 运行卷数据面·改造后新卷自循·历史卷不回改 |
| 18 | cto-11 | B｜两处十段链段序不一致，双形正形/回退形未声明 | 本体 | §二 P-cto-11 |
| 19 | cho-0 | 迁移四表并集化：OP activeTrees 18 + topLevelSupplement 9 对表， | 不适用-A | 运行卷数据面·改造后新卷自循·历史卷不回改 |
| 20 | cho-1 | 27 条 U 缺陷逐条落 owner_seat/responsibility_face，禁全 unass | 不适用-A | 运行卷数据面·改造后新卷自循·历史卷不回改 |
| 21 | cho-8 | tree-facts 全量 sha256/逐文件 manifest + 19/19 agent_read | 不适用-A | 运行卷数据面·改造后新卷自循·历史卷不回改 |
| 22 | cho-9 | 本轮七席独立落卷 + A/B 双列 + divergence + refill 守恒（禁 prev-bo | 不适用-A | 运行卷数据面·改造后新卷自循·历史卷不回改 |
| 23 | cho-10 | 证据束三绑与 false-pass 阻断：close_evidence_bundle/round_cou | 不适用-A | 运行卷数据面·改造后新卷自循·历史卷不回改 |
| 24 | cfo-0 | dce 四步与 verify/score 段缺 cost 行·补阶段级账与 stage 索引 | 不适用-A | 运行卷数据面·改造后新卷自循·历史卷不回改 |
| 25 | exp-cos-cos-flow-integrity | 暴露改进：cos-flow-integrity（cos 席 36%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 26 | exp-cos-cos-ledger-sync | 暴露改进：cos-ledger-sync（cos 席 33%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 27 | exp-cos-cos-review-discipline | 暴露改进：cos-review-discipline（cos 席 31%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 28 | exp-cos-cos-gate-compliance | 暴露改进：cos-gate-compliance（cos 席 32%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 29 | exp-coo-coo-a1 | 暴露改进：coo-a1（coo 席 37%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 30 | exp-coo-coo-a2 | 暴露改进：coo-a2（coo 席 31%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 31 | exp-coo-coo-a3 | 暴露改进：coo-a3（coo 席 30%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 32 | exp-cao-cao-3 | 暴露改进：cao-3（cao 席 34%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 33 | exp-cpo-cpo-1 | 暴露改进：cpo-1（cpo 席 36%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 34 | exp-cpo-cpo-2 | 暴露改进：cpo-2（cpo 席 38%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 35 | exp-cpo-cpo-3 | 暴露改进：cpo-3（cpo 席 36%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 36 | exp-cto-cto-5 | 暴露改进：cto-5（cto 席 34%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 37 | exp-cho-cho-1 | 暴露改进：cho-1（cho 席 38%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 38 | exp-cho-cho-2 | 暴露改进：cho-2（cho 席 35%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 39 | exp-cho-cho-3 | 暴露改进：cho-3（cho 席 32%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 40 | exp-cho-cho-4 | 暴露改进：cho-4（cho 席 31%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 41 | exp-cho-cho-5 | 暴露改进：cho-5（cho 席 39%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 42 | exp-cfo-cfo-cost-decomposability | 暴露改进：cfo-cost-decomposability（cfo 席 32%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 43 | exp-cfo-cfo-guardrail-presence | 暴露改进：cfo-guardrail-presence（cfo 席 36%<40） | 不适用-C | 能力面（席能力建设）·非本体 |
| 44 | cap-cos-flow-integrity | 能力改进：cos-flow-integrity 36.5%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 45 | cap-cos-ledger-sync | 能力改进：cos-ledger-sync 32%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 46 | cap-cos-review-discipline | 能力改进：cos-review-discipline 30.5%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 47 | cap-cos-gate-compliance | 能力改进：cos-gate-compliance 31%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 48 | cap-coo-a1 | 能力改进：coo-a1 37%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 49 | cap-coo-a2 | 能力改进：coo-a2 31%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 50 | cap-coo-a3 | 能力改进：coo-a3 30%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 51 | cap-coo-b1 | 能力改进：coo-b1 62%→80% | 不适用-C | 能力面（席能力建设）·非本体 |
| 52 | cap-coo-b2 | 能力改进：coo-b2 42.5%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 53 | cap-cao-1 | 能力改进：cao-1 42%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 54 | cap-cao-2 | 能力改进：cao-2 57%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 55 | cap-cao-3 | 能力改进：cao-3 32.5%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 56 | cap-cao-4 | 能力改进：cao-4 43%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 57 | cap-cpo-1 | 能力改进：cpo-1 38%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 58 | cap-cpo-2 | 能力改进：cpo-2 38%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 59 | cap-cpo-3 | 能力改进：cpo-3 36%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 60 | cap-cpo-4 | 能力改进：cpo-4 41%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 61 | cap-cto-1 | 能力改进：cto-1 43.5%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 62 | cap-cto-2 | 能力改进：cto-2 44.5%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 63 | cap-cto-3 | 能力改进：cto-3 45.5%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 64 | cap-cto-4 | 能力改进：cto-4 42%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 65 | cap-cto-5 | 能力改进：cto-5 34%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 66 | cap-cho-1 | 能力改进：cho-1 34.5%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 67 | cap-cho-2 | 能力改进：cho-2 38%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 68 | cap-cho-3 | 能力改进：cho-3 31%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 69 | cap-cho-4 | 能力改进：cho-4 37%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 70 | cap-cho-5 | 能力改进：cho-5 34.5%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 71 | cap-cfo-cost-decomposability | 能力改进：cfo-cost-decomposability 36.5%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 72 | cap-cfo-guardrail-presence | 能力改进：cfo-guardrail-presence 43%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 73 | cap-cfo-unit-econ-computability | 能力改进：cfo-unit-econ-computability 40%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 74 | cap-cfo-output-utilization | 能力改进：cfo-output-utilization 48%→70% | 不适用-C | 能力面（席能力建设）·非本体 |
| 75 | cos-1 | requirement_trace 14 条 U 项充 66 条任务书·fulfilled 与 land | 不适用-B | Cognition 施工面（COS/COO 流程件）·非 fade-001 本体 |
| 76 | cos-2 | close.seven_seats 以 prev-borrow 置 ok=true 且 A/B 双列缺列 | 不适用-B | Cognition 施工面（COS/COO 流程件）·非 fade-001 本体 |
| 77 | cos-3 | manifest 后写致 close_contract 红面不可见（contract_ok=null→o | 本体 | §二 P-cos-3 |
| 78 | cos-4 | 证据哈希面仅 3 件且自哈希在终写前计算（close 3fd8c2af≠实测 0eec0878） | 不适用-B | Cognition 施工面（COS/COO 流程件）·非 fade-001 本体 |
| 79 | cos-5 | 七席独立卷/分歧/回填缺机械门（close 借 prev、refill=0） | 不适用-B | Cognition 施工面（COS/COO 流程件）·非 fade-001 本体 |
| 80 | coo-2 | closure_rate 改由意见消费派生并补复盘闭环 | 不适用-D | 治理/流程具名·非本体 |
| 81 | coo-3 | fade-001 迁移拍独立时点链与静默窗实测 | 不适用-D | 治理/流程具名·非本体 |
| 82 | coo-4 | 刷新记录清单与验收面同步（A/B 双面） | 不适用-D | 治理/流程具名·非本体 |
| 83 | coo-5 | 全量证据 hash/runId 绑定与件级 evidence_ref | 不适用-D | 治理/流程具名·非本体 |
| 84 | coo-7 | 三绑补齐与 D-91 审批链接通 | 不适用-D | 治理/流程具名·非本体 |
| 85 | cao-1 | 补齐段产物 run_id 与逐件证据锚 | 不适用-D | 治理/流程具名·非本体 |
| 86 | cao-2 | 七席与 A/B 双列回填 | 不适用-D | 治理/流程具名·非本体 |
| 87 | cao-4 | close 证据 hash 重算与闭包件补锚 | 不适用-D | 治理/流程具名·非本体 |
| 88 | cpo-1 | 十段链按 e0dfa6481 66 条建 requirement_trace 并 fail-closed | 不适用-D | 治理/流程具名·非本体 |
| 89 | cpo-2 | 12 棵在途树入 W49 索引并补 family_roster 逐族核 | 不适用-D | 治理/流程具名·非本体 |
| 90 | cpo-3 | 单一 100 制 + cos-1/coo-1 应答矩阵 + 采集件回填 | 不适用-D | 治理/流程具名·非本体 |
| 91 | cpo-4 | 主观题 S1-S4 机械化 + agent_readings 逐案标签率 | 不适用-D | 治理/流程具名·非本体 |
| 92 | cpo-6 | 全件 64hex/runId 清单并复算 close 自哈希 | 不适用-D | 治理/流程具名·非本体 |
| 93 | cpo-7 | 十段产物终卷 manifest 与写序自哈希 | 不适用-D | 治理/流程具名·非本体 |
| 94 | cpo-8 | 七席本轮独立落卷 + A/B 双列 + 65→65 回填 | 不适用-D | 治理/流程具名·非本体 |
| 95 | cpo-9 | 本轮七席缺席即 partial，禁借 prev 七席判过 | 不适用-D | 治理/流程具名·非本体 |
| 96 | cpo-10 | 三绑补 round_count/signed_at/task_book_sha 与 D-88/D-91 | 不适用-D | 治理/流程具名·非本体 |
| 97 | cpo-11 | close bundle 审批链与 D-88 回执落卷 | 不适用-D | 治理/流程具名·非本体 |
| 98 | cto-1 | TS/Python 双链驱动器段序归一到单一真源 | 本体 | §二 P-cto-1 |
| 99 | cto-2 | close_contract=false 时禁发 notify/禁写 run_state=ok | 不适用-D | 治理/流程具名·非本体 |
| 100 | cto-3 | chain-journal 审批链事件缺失补齐 | 本体 | §二 P-cto-3 |
| 101 | cto-4 | close_acceptance 空卷不得判 ok | 不适用-B | Cognition 施工面（COS/COO 流程件）·非 fade-001 本体 |
| 102 | cto-5 | 测试执行证据入 run-dir 并挂 runId/hash | 不适用-D | 治理/流程具名·非本体 |
| 103 | cto-6 | COS 过载与 15 项 backfill 未定责入风险台账 | 不适用-D | 治理/流程具名·非本体 |
| 104 | cto-7 | 回滚演练从假 io 升为 run-dir 生产形演练锚 | 不适用-D | 治理/流程具名·非本体 |
| 105 | cto-12 | joint-review 先于 close 并回填 A/B/分歧 | 不适用-B | Cognition 施工面（COS/COO 流程件）·非 fade-001 本体 |
| 106 | cto-13 | 任务书 e0dfa6481 三绑入卷并落 D-88 派工回执 | 不适用-D | 治理/流程具名·非本体 |
| 107 | cto-14 | D-91 marker 三态实写与裁决回执消费 | 本体 | §二 P-cto-14 |
| 108 | cho-2 | close 先于链后七席联审致 digest 结构性为 0 | 不适用-B | Cognition 施工面（COS/COO 流程件）·非 fade-001 本体 |
| 109 | cho-3 | digest/closure/upgrade 三轴被混算 | 不适用-D | 治理/流程具名·非本体 |
| 110 | cho-4 | form_review 与 plan 生成同刻同席自证 | 不适用-D | 治理/流程具名·非本体 |
| 111 | cho-5 | seat_load 缺 CFO 且混入执行席 | 不适用-D | 治理/流程具名·非本体 |
| 112 | cho-6 | close 自哈希与 composite 不可复算 | 不适用-D | 治理/流程具名·非本体 |
| 113 | cho-7 | prev-borrow 七席被置 ok=true 的假绿 | 不适用-D | 治理/流程具名·非本体 |
| 114 | cfo-1 | 单位经济双通道读数门+按席分摊 | 不适用-B | Cognition 施工面（COS/COO 流程件）·非 fade-001 本体 |
| 115 | cfo-2 | 意见消费三计数同源+who/how/when 强制 | 不适用-B | Cognition 施工面（COS/COO 流程件）·非 fade-001 本体 |
| 116 | cfo-3 | 单源证据索引+终稿哈希复算 | 不适用-B | Cognition 施工面（COS/COO 流程件）·非 fade-001 本体 |
| 117 | cfo-4 | close 两段式：本轮 joint 未生成即 partial 禁发 | 不适用-B | Cognition 施工面（COS/COO 流程件）·非 fade-001 本体 |
| 118 | cfo-5 | round_count 入卷+D-91 链标记落证 | 不适用-B | Cognition 施工面（COS/COO 流程件）·非 fade-001 本体 |
| 119 | cfo-6 | 累计门 null 语义修正+review spawn fail-safe 对齐 | 不适用-B | Cognition 施工面（COS/COO 流程件）·非 fade-001 本体 |

**统计**：本体 **5**（#18 cto-11/#77 cos-3/#98 cto-1/#100 cto-3/#107 cto-14）／不适用-A 运行卷 **18**／不适用-B Cognition **18**／不适用-C 能力 **50**／不适用-D 治理 **28** = **119 全覆盖** ✓。
**三判据自判**：①条数=119 ✓（全覆盖·无遗漏）②每条有落点（本体 5→§二·P 段；不适用 114→四类具名）✓ ③无「点火后 119 首跑」（提法废止·119=输入）✓。
## §四 · 验收四场景判据可测化（PRD §四 照·机械断言形）

1. **接驳闭环**：触发 stage advance→断言=journal 留痕含（stage_from/stage_to/dispatch_ref/fade_run_ref/receipt_ref 五键闭环）·缺一即 FAIL。
2. **施工改造**：触发 fe2-3 任务书→断言=本体 5 条（P-cto-11/cos-3/cto-1/cto-3/cto-14）逐条 diff 落位+单测绿+收口三件（commit/diff 摘要/journal）齐。
3. **点火门**：无凭证点火→断言=`ignition_refused_no_change_evidence` 拒（负形）；有凭证+CEO 批→许可（正形）。
4. **回归**：改造完成→断言=43/43 全绿（ipd 两测试件）+fade001 既有测试件基线不降。

## §五 · 边界与回滚

- 边界：十段链结构不动/评分联审语义不变/OS 与派发件外部/任务书唯一在 IPD 内（叙事正形照·不存在第二份需求说明书）。
- 回滚：本体 5 条改动逐条 commit（原子）→任一失败 revert 该 commit（回滚窗=施工后至收口前）；收口后回滚=新一轮 IPD（不可逆面照 D-39）。
- 外部席只观察（fe2-4 施工时·不代笔不代改）。

## §六 · 本件判（方案完成判）

- **方案完成=三判**：①R1-R6 逐条对位齐（本件 §二）②**119 落点表 119 行全覆盖+三判据自判齐**（§三）③验收四场景判据可测化（§四）——**齐**。→ 递 fe2-3（COS 施工任务书·铸单门照）。

---
小狄（CTO·m-cto·fe2-2 技术方案）·卷面时戳锚=git commit 时戳（%cI 代引）

