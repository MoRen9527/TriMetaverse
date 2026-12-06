# 大循环全流程时序卷 v0.7（细版·BOD 集散·CEO 令汇编）

- sourceOfTruth: 本件（大循环全流程细版：流程图＋时序表＋参与人＋输入产出）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 2026-12-06 10:3x 三令（BOD 转·台账 3382n76）＋ 10:4x 细化令（「全流程时序表不够细…画出流程图，给出时序表，包括每个阶段参与人和输入产出」·台账 3382n81）＋ **10:5x 勘正令**（「段 7 score_skill_spawn=**2 席 spawn（cos+coo 主观题）**·客观分由 score_cli 评·两项总分决定 fade-001 本身（周迁移工作非 loop）是否 retry；**轮末 7 席联审才 7 席 spawn**，评 fade-001 是否进化；**debug→test 门槛改 A>95 且 B>95**（新改）——台账 3382n85）＋ **尾环勘正令**（「再点火→下一轮 loop→再产评分与需求说明书→**回到 loop 顶部**→需求说明外包给 IPD」·2026-12-06·台账 3382n89）＋ **分流固化令**（「挂任务书时统一分活·作为一个流程·不该手动每次搞——把流水线缺口补上」·2026-12-06·台账 3382n96）＋ **命名勘正令**（「loop 侧产出在 fade-001 这里应该叫**进化意见书**，外包给 IPD 才相当于**需求说明书/白皮书**，为了满足外包入口」·2026-12-06·台账 3382n150）＋ **版本分层令**（研发版/预发布版/生产版三分·研发版 mock 评审·预发布真跑出进化意见书·成本意识·2026-12-06·台账 3382n181）
- 基座: 大循环接驳联合设计 v0.2（72eae852a）／IPD 可执行形 v1（ec836abc5）／fade-001 loop 章（TC docs/training/fade-001/08-loop-evolution.md·v2.3.0）／round_runner.ts・chain_runner.ts・score_skill_spawn.py（TriRMC/TC·2026-12-06 实读）／CEO 12-06 系列勘正
- 定性: BOD 集散/规范表述·不做判断；代码事实以 TriRMC/TC 现役件为准

## §一 · 总流程图（v0.2·细版）

```
[点火] fade001-ignite.ts（--run-id / --checks-json 必载·档位门 A1-A4）      ← 现状=手动（CEO/派工面）
   │
   ▼
┌──────────────────────────── fade-001 的 loop（round_runner.ts·单进程 while·四态状态机）────────────────────────────┐
│                                                                                                                   │
│  每轮 R_n：                                                                                                       │
│  ┌── fade-001 十段链（chain_runner.ts·硬串行·禁跳段·段 N 前置=段 N-1 落卷真值）──────────────────────────────┐   │
│  │ 1 preflight → 2 qualify → 3 plan_scope/plan_skill → 4 dce_steps → 5 verify                                │   │
│  │ → 6 score_cli（客观分）→ 7 score_skill_spawn（2 席 spawn·cos+coo 主观题）→ 8 close_skill → 9 close_cli → 10 notify_done │  │
│  │   段 6＋段 7 两项总分 → 决定 fade-001 本身（周迁移工作·非 loop）是否 retry                                  │   │
│  └──────────────────────────────────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                                                   │
│  轮末：7 席联审评分（loop_joint_review_spawn.py·席=cos/coo/cao/cpo/cto/cho/cfo                                   │
│        两对象 A=周迁移完成质量｜B=fade-001 对 fade 协议遵循和实现度·31 维冻结表 v1.0.0·mean-of-seat-means）          │
│        → opinions.json / joint-review.json / cos-score.json                                                       │
│                                                                                                                   │
│  判级（A/B 分立·不加总）→ 状态机：                                                                                 │
│    debug→test：A>95 且 B>95（**CEO 12-06 新改**）｜　test→prod：A>95 且 B>95（唯一程序自动边）                      │
│    （进 test 至少跑一轮，持续双>95 才送 prod）                                                                      │
│    prod→test：A<95 或 B<95（跌破）　｜　test→debug：连续 N 轮未双>95（N=上线后 8/前 2）或进化轮≥8                     │
│    FUSE=8（仅 test）；debug 每轮停审批步（M4-v2·COS 出稿不代批）；prod 不入 loop（readFlag=prod 直接 throw）           │
│    首轮停点 first_round_pending（候 CEO 知情放行）                                                                  │
└──────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
   │
   │ 评分决定状态：prod→（正式迁移拍·周日 23:50 cron·单轮直走·不入环）
   │               test/debug→产生改进需求（意见集）
   ▼
[COS 汇总需求] 7 席意见集 →（意见六字段齐·缺=整卷退回）→ COS 汇总 → **进化意见书（fade-001 侧正名·119 项件即此形）**——外包 IPD 时以**需求说明书≡白皮书形**作入口
   │
   │ ★ test/debug 态**进化意见书** → 外包给 IPD 流程（入口形=需求说明书/白皮书·改造对象=fade-001 本体）
   ▼
┌──────────────────────────── IPD 十阶段（外包施工·改 fade-001 本体）────────────────────────────┐
│ 1 DISCOVERY（白皮书位入口）→ 2 INTELLIGENCE（CPO 主导·PM 产 PRD）                               │
│ → 3 DESIGNING（CTO 主导·FSD 产实施方案）→ 4 资料齐·**COS 汇总成任务书（唯一任务书）**            │
│ → 5 挂拆树（COO）→ 自动拾取（dsh 14 席）→ **CODING 执行（改 fade-001 本体）**                   │
│ → 6 **任务书收口（coding 收口）**→ 7 VERIFY-INTEGRATION → 8 REDTEAM → 9 QA                       │
│ → 10 DEPLOYMENT → 11 ASSURANCE → 12 DELIVERY（COS 收口/BOD 销账）                                │
│  （四段四门不并：VERIFY/REDTEAM/QA/ASSURANCE 各门分设·fade 工作流可同窗并行·门不并）              │
└──────────────────────────────────────────────────────────────────────────────────────────────┘
   │
   │ 改造完成凭证 = IPD 收口 + CEO 批（无凭证拒点火 ignition_refused_no_change_evidence）
   ▼
[CEO 批] → [再点火] fade-001（已进化）点火 → 下一轮 loop → 再产评分与**进化意见书** → 回到 loop 顶部（loop 持续）→ **进化意见书**外包给 IPD …
```

> 注：图中「IPD 十阶段」编号为流程序展开（DISCOVERY→INTELLIGENCE→DESIGNING→CODING→VERIFY-INTEGRATION→REDTEAM→QA→DEPLOYMENT→ASSURANCE→DELIVERY 十阶段；任务书=CODING 前汇总步，收口=CODING 后、VERIFY 前，不计为独立阶段）。

## §二 · fade-001 十段链（每轮内部·段序表）

| 段 | 脚本（TC runtime/cognition/） | 产出卷 | 判据/注 |
|---|---|---|---|
| 1 | preflight.py | preflight.json | prev 排除自身/prev-runs-root/queue-root；loop 轮恒带 `--loop-window`（进化循环不限周日） |
| 2 | qualify.py | qualify.json | 资格门 |
| 3 | plan_scope.py 或 plan_skill_spawn.py（现役默认 spawn cos 单席） | plan.json | 段预算 480s；env FADE_PLAN_SPAWN=0 回 CLI 形（回滚锚） |
| 4 | dce_steps.py | dce.json | DCE_EXECUTE=1 才真跑（默认 dry_run 段门拒止链）·CEO 已批 "dce 开关和授权窗都开" |
| 5 | verify.py | verify.json | 强制 `--strict` |
| 6 | score_cli.py | score.json | **客观分**（评分引擎·三态分立） |
| 7 | score_skill_spawn.py | score-skill.json | **2 席 spawn（cos+coo·主观题得分）**·每席 900s·段总窗≈110min（env SCORE_SKILL_SEATS 可切·缺省 2 席）；段前置硬序=score.json 在且 verdict 面（客观先于主观·违=exit 2） |
| 8 | close_skill_spawn.py（现役默认 spawn） | close.json | env FADE_CLOSE_SPAWN=0 回 CLI 形 |
| 9 | close_cli.py | manifest.json | run 终态 |
| 10 | notify_done.py | notify_done.json | 通知面 |

- 段产物缺失=下一段不跑（fail-closed）；verdict 投影：cos-score.json `joint_review_avg_score`≥95→loop_exit，<95→continue；缺=manifest 投影（ok→continue / failed→fail）。
- 段 7 spawn 通道=dsh 现役正形（D-27：零另铸替身）。
- **两面评分分野（CEO 12-06 勘正）**：段 6 客观分＋段 7（cos/coo **2 席**）主观分＝**两项总分→决定 fade-001 本体（周迁移工作·非 loop）是否 retry**；轮末 **7 席联审（cos/coo/cao/cpo/cto/cho/cfo）才 7 席 spawn**——评 **fade-001 是否进化**（A/B 进化轴）。两者分属两面，禁混。

## §三 · 状态机（评分决定状态·prod/test/debug）

| 态 | 进入条件 | 运行/停点 | 退出边 |
|---|---|---|---|
| **prod** | test 态 A>95 且 B>95（唯一程序自动边） | **不入 loop**（readFlag=prod→throw）；正式迁移拍=周日 23:50 cron 单轮直走 | prod→test：A<95 或 B<95（跌破回环） |
| **test** | debug 态 **A>95 且 B>95**（CEO 12-06 新改·原 90） | 直进多轮（不候批）·FUSE=8 轮（仅 test）·**至少跑一轮**，持续双>95 才送 prod | test→prod（双>95）；test→debug（连续 N 轮未双>95·N=上线后 8/前 2；或进化轮≥8） |
| **debug** | test 连续 N 轮未达/进化轮≥8（自动）；或人环 setFlag（CEO 令·authority_ref 必载） | **每轮停审批步**（M4-v2：COS 出稿不代批·候 CEO 批）·不适用 FUSE（审批步=天然节流） | debug→test（双>90） |
| joint_review | debug 执行子态（联审产出面） | 联审→融合→回 test | 非第五态 |

- 判级口径：A/B **两对象分立判决·不加总**；计分=mean-of-seat-means；`aggregate.average` 仅展示值（非评分值）。
- 联审：7 席×每席 3-5 维=31 维冻结表 v1.0.0；禁自创维度（越表 fail-closed）；improvements 五字段（title/target/change/verify/rollback）＋no-improvement 显式条（缺=整卷退回）。
- 轮/点火/进化：轮=一次十段链+轮末联审；点火=一次 runLoop（FUSE=8 上限）；进化=跨点火累计（M6·FUSE 到≠进化终止）。

## §四 · 全流程时序表（段位×参与人×输入×产出×判据）

### A 段 · fade-001 loop（执行引擎）

| 序 | 步骤 | 执行体 | 参与人 | 输入 | 产出 | 判据/门 |
|---|---|---|---|---|---|---|
| A0 | 点火 | fade001-ignite.ts | **CEO**（现状手动点火）/COS（派工签号）/SDE（部署值守） | run-id＋checks-json；点火三面齐（码面/冒烟面/前置面） | runDir·chain marker | 档位门 A1-A4（activation_gate）；三面缺=候 |
| A1 | 十段链每轮 | chain_runner.ts（TC 十件 CLI） | 各段脚本（含单席 spawn） | runDir/run-id/fromWeek/toWeek | preflight→…→manifest 十卷 | 硬串行禁跳段；段门 fail-closed |
| A2 | 轮末七席联审 | loop_joint_review_spawn.py（dsh 7 席 spawn） | **7 席：cos/coo/cao/cpo/cto/cho/cfo** | run 产物卷 | opinions.json·joint-review.json·cos-score.json | 两对象 A/B·31 维冻结表·improvements 五字段＋no-improvement；禁席自造文件（DP-019） |
| A3 | 判级 | computeJointGrade（round_runner） | COS（汇总观测） | A/B 分·dimension_table_version | grade/verdict | A/B 分立门槛；≥95=loop_exit 边 |
| A4 | 状态迁移 | round_runner 四态状态机 | CEO（人环 setFlag 需 authority_ref） | A/B·evolve_attempts·online_qualified | flag.json（flag/authority_ref/switched_at） | S7 迁移表；fail-closed |
| A5 | 首轮停点 | round_runner | **CEO**（知情放行·release_ref 令面） | 首轮 close+verdict | first_round_pending 出口 | 无 release_ref=拒 |
| A6 | 汇总需求 | **COS**（意见集→生成器→降级） | COS/7 席 | opinions·improvements | **进化意见书（fade-001 侧唯一·119 形）**（外包 IPD 时＝需求说明书/白皮书入口形） | 六字段齐；缺=整卷退回 |
| A7 | 状态出口 | round_runner | — | flag/A/B | prod 出口（正式拍）/debug 停审批步（候 CEO 批）/fuse（test 8 轮） | FUSE 仅 test；prod 不入 loop |

### B 段 · IPD 外包（test/debug 态**进化意见书** → 改造 fade-001 本体·入口形=需求说明书/白皮书）

| 序 | 阶段 | 主导 | 执行 | 输入 | 产出 | 门/判据 |
|---|---|---|---|---|---|---|
| B1 | DISCOVERY | COS（起草路由） | CMO（情报） | **进化意见书（fade-001 侧·外包入口形：需求说明书/白皮书）** | 白皮书 WP-v*/模块基线件 | 版本存在/变更断言＋核签 CEO/COS |
| B2 | INTELLIGENCE | **CPO** | **PM 产 PRD** | WP/进化意见书（需求说明书形） | PRD＋原型/用户故事 | PRD 签发＋一致＋测试集引用位非空＋CPO 核签 |
| B3 | DESIGNING | **CTO** | **FSD 产实施方案** | PRD | 技术方案/Spec/接口/DESIGN.md＋执行计划 | 与 PRD 一致机检＋CTO 核签/架构评审 |
| B4 | 任务书 | **COS** | COS | PRD＋实施方案 | **任务书（唯一）** | 对表 PRD/实施方案 |
| B5 | 挂拆树＋**分流分派（流水线标准步）** | **COO** | COO | 任务书 | 树/items ＋ **分流表 `dispensed_items[]`**（条目号/类别/归属 owner/处理形） | 拆树规范（树文件落 operating-records 周目录）；**判据：可落代码/测试/部署面→入树；否→按域分流派单**（A 运行卷/B Cognition/C 能力/D 治理 各归其主）；**树收口核「分流项全有归属单」**（防分流变丢弃·非每次手动召集） |
| B6 | 自动拾取＋执行（CODING） | COO 调度 | **dsh 14 席（FSD/SDE/STE）** | 任务书·树 | 代码＋单测＋回执 | build_assertions 六族＋单测门＋分支签发；fail-closed |
| B7 | **任务书收口（coding 收口）** | **COS** | COS 对账 | 执行结果 | 收口记录＋对账表 | 任务书逐项对上；**收口毕方可进 verify-integration**（CEO 12-06 勘正） |
| B8 | VERIFY-INTEGRATION | STE | STE | 构建＋测试集 | 测试报告 | 用例全过＋缺陷清单闭环；STE 核签 |
| B9 | REDTEAM | 裁判席 | 裁判席 | 构建 | 红队扫描报告 | critical=0（有=中止） |
| B10 | QA | QA 面 | QA 面 | 修复后产物 | QA 报告·质量评分 | 评分门≥阈值（默认 80） |
| B11 | DEPLOYMENT | SDE/CTO | SDE | 发布物 | 部署结果＋运维手册 | 资产校验＋可追溯＋发布后验证窗；COO 窗口 |
| B12 | ASSURANCE | STE/SDE | STE/SDE | 生产环境 | 保障验证报告 | SLO/监控/告警读数齐＋阻断=0（或回流） |
| B13 | DELIVERY | **COS** | COS | 全分支产物 | 交付验收报告/manifest/版本包 | 全分支过＋交付项齐＋可审计；**BOD 销账** |

### C 段 · 批准与再点火

| 序 | 步骤 | 参与人 | 输入 | 产出 | 判据 |
|---|---|---|---|---|---|
| C1 | CEO 批 | **CEO**（保留权） | IPD 收口＋交付件 | 批准凭证 | 改造完成凭证=IPD 收口+CEO 批 |
| C2 | 再点火 | CEO（点火）/COS（签号）/SDE（部署） | 已进化 fade-001 码面＋凭证 | 新 runDir·loop 起跑 | 无凭证拒点火（ignition_refused_no_change_evidence） |
| C3 | 循环 | — | 新一轮 loop | 新评分＋新**进化意见书** | **回到 loop 顶部（loop 持续跑）**；**进化意见书外包给 IPD（并行分支）** |

## §五 · 参与人总表（按席）

| 席 | 职责段 | 说明 |
|---|---|---|
| CEO | A0 点火（现状手动）/A4 setFlag 人环/A5 首轮放行/C1 批 | 点火权·批权·机制本体改造呈批（M4-v2） |
| COS | A6 汇总需求/B1 DISCOVERY 路由/B4 任务书/B7 收口/B13 收口 | loop 侧出稿不代批（M4-v2）；IPD 内唯一任务书汇总 |
| 7 席联审（cos/coo/cao/cpo/cto/cho/cfo） | A2 评分 | 两对象 A/B·31 维冻结表·只打分不自创 |
| CPO | B2 INTELLIGENCE 主导 | PM 产 PRD·CPO 核签 |
| PM | B2 PRD 起草 | 对 CPO 负责 |
| CTO | B3 DESIGNING 主导/门禁 | FSD 产实施方案·架构评审 |
| FSD | B3 实施方案/B6 施工 | |
| COO | B5 拆树/B11 窗口 | 节奏与拆树 |
| SDE | A0 部署/B6 施工/B11 部署/B12 保障 | 发布链 |
| STE | B6 施工/B8 验证/B10 QA 参与/B12 保障 | 测试门禁 |
| 裁判席 | B9 红队 | critical=0 |
| QA 面 | B10 质量 | 七席评分节点 |
| BOD | B13 销账/值班监视 | 集散/记录·不做判断 |
| dsh 14 席 | B6 自动拾取执行面 | 注册 14/14 已达；按席名投递 b 面候 v1.3 复验 |

## §六 · 输入产出物链（一条线）

评分＋意见集 → **进化意见书（fade-001 侧·119 形）** →（外包 IPD 入口形：需求说明书/白皮书）→ 白皮书 WP → **PRD** → **实施方案** → **任务书（唯一·COS 汇总）** → 代码＋单测＋回执 → **收口对账** → 测试报告 → 红队报告 → QA 报告 → 部署＋手册 → 保障报告 → 交付包/manifest → **CEO 批（改造完成凭证）** → 点火 → 下一轮 loop → 再产评分＋**进化意见书** → **回到 loop 顶部（loop 持续）＋进化意见书外包给 IPD（并行分支）** …

## §七 · 现状口径注（如实）

- **点火=手动**（CEO 现状口径）；自动化点火后置。
- **修复外包 IPD 流程**；fade-001=统一指挥控制＋点火验证端（不自改）。
- **119=fe-2 输入**（**进化意见书·119 形**；外包 IPD 时以需求说明书/白皮书形入口）；「119 首跑」提法废止。
- 叙事正形（CEO 12-06 命名勘正）：fade-001 侧产出正名＝**进化意见书**（唯一）；外包 IPD 时才相当于**需求说明书/白皮书**（外包入口形）；**唯一任务书在 IPD 内**（COS 汇总）；「charter」称谓废止。
- 任务书收口（coding 收口）→ 方可进 verify-integration（CEO 12-06 勘正）。
- dsh 14 席：注册 14/14 已达；按席名投递（b 面）**已收官 PASS**（STE 三验：a=14／b=双 200 精确真答／c=spawn 直起·COS 收口卷在）。
- **状态门槛 CEO 12-06 新改**：**debug→test 双>95**（原码 >90·round_runner 现役仍 90 实读）——候 CTO/FSD 改码＋部署；**DP-021 charter-skip 门槛（90）是否随迁请 CTO 对表**（BOD 只记不动）。
- **loop↔IPD 并行语义（尾环勘正·CEO 12-06）**：点火后 **loop 回顶继续多轮**；loop 产出的**进化意见书外包给 IPD（并行分支·入口形=需求说明书/白皮书）**；IPD 收口+CEO 批后**再点火**进入下一轮 loop——两线接续/并行，非串成一条直线。
- **分流分派＝流水线标准步（CEO 12-06 定）：**挂任务书→拆树时统一分活，规则机械化（可落代码面入树／否则分流表按域派单＋归属单＋收口核），**不得每次临时手动召集**——下一外包周期直接走该步。

## §八 · 版本分层（CEO 12-06 定谳·研发→预发布→生产·成本意识）

- **研发版本（dev）**：基础设施快速修；**禁真跑大循环**；2 席/7 席联审用**模拟数据**过关（不真跑）；自有版本号体系；目＝快速稳定。
- **预发布版本（pre-release）**：研发版稳定后发布；**允许真跑**——出分、出**进化意见书**（合格 run 的产出）；**进化意见书＝fade-001 预发布版本号更新的驱动**；此阶段出现 bug（含基础设施问题）→ 经**进化意见书外包 IPD** 修；此阶段跑大循环的目的＝**真能发布第一个生产版本**；自有版本号体系。
- **生产版本（prod）**：预发布大循环验证通过后发布首个生产版。
- **成本纪律**：三档各有版本号；研发版 mock 评审**不入真账**、不耗真席；预发布真跑成本入账（CFO 记账口径随版本分级）；**研发设计必须带成本意识**（CFO 指出面·CEO 定）。

---

—— BOD（集散汇编·不做判断）·落款=本件 commit 时戳（%cI 代引）
