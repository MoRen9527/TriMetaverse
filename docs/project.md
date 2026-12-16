# TriMetaverse Project Workflow

版本：2.1.0（2026-12-08·五点规范化修订·CEO 20:34 批④·B2 程式内落笔——修订建议稿=CPO `trees/20261207-dem007-ipd-gate/cpo-ipd-fade008-review-20261208.md` 04ff849a4·七条 R-a..R-g；**patch 级版本号批候 CAO 批章随呈批链**）

日期：2026-12-08

- sourceOfTruth: 本文件（TriMetaverse 项目流程书；LG-034 B2 批换代版 → 2026-12-03 IPD 定形版 v2.0.0 → 2026-12-08 五点规范化版 v2.1.0）
- syncMode: manual-governed（裁决面人工明示门；事实回填走 fade 自动链+commit 留痕）
- lastSyncedAt: 2026-12-08T20:37:03+0800（写前 date 现查原值）

目标：以 TriMetaverse 为实验场，完成一整套 AI 原生的自动化工程交付流程。

## 修订说明（2026-09-11，LG-034 B2 批换代）

本版按 2026-08-21 三元宇宙架构重定义与 LG-034 组审基线整体换代（非逐句补丁）；退役口径逐条带新口径出处：

| 退役口径 | 新口径 | 出处 |
| --- | --- | --- |
| 「TriMC 统一运行面」 | 服务域=`TriMMC`+`TriRMC`（M/R 双面），本地域=`TriMLC`+`TriRLC` | `docs/三元宇宙架构与模块说明.md` §2/§4 |
| 「copilot chat shadow/正式接管」「`TriMetaverse V1 正式上线切换阶段`」 | 宿主切换叙事整体退役：M面=claude code runtime（实然·现役 write 面），R面=agent-core（应然·主开发中）；宿主切换仅 M面经 fade 渲染链 | LG-034 首件组审⑤（2026-09-11） |
| 「`TriPilot → TriLC` 直连」「以 `TriLC` 为本地主入口」 | IDE 入口=`TriPilot`，CLI 入口=**`trirlc chat`**（`trilc` 保留兼容别名·沿革注见修订说明 v2.0.0），PC 端=`TriCade`（TriRLC 层） | 同上 |
| 「`Tride` 不再作为切换后的正式宿主」 | `Tride` 已更名 `TriCode`（本地域 glue 层） | `TriMetaverse/CLAUDE.md` |
| 本文件承载商业真源 | 商业真源=`docs/tmv-whitepaper.md`；本文件为项目流程书，不承载商业裁决 | LG-034 B2 组审（BS P1） |
| 「未来 `ChiefProductOfficer` 上岗后转为由其主责」句式 | 现状事实句：CPO 已上岗（2026-08-01 宪章 V1.0 名册），产品域收口职责经 CEO 2026-09-11 裁按授权矩阵程序落格 | LG-034 B2 挂起项①（CEO 09-11 晨报裁后追平） |

## 修订说明（2026-12-03，v2.0.0 IPD 定形版）

本版按 CEO 2026-12-03 IPD 定形（十阶段骨架与时序不变·fade 填肉·四段保持）更新；旧口径逐条带新口径出处：

| 退役口径 | 新口径 | 出处 |
| --- | --- | --- |
| 「`TriDev` 承接 phase engine＋`TriCompany` 组织参与」（分工二分） | **十阶段推进＝fade 框架工作流实例编排**（工作流编排器＝现役调度面〔TriMMC/TriRMC daemon+cron+树 deps〕正式命名·不新造）；**13 席在链内当节点执行者/裁判（不设流程外参与层）**；TriDev 旧物**三分判**：人工 gate package 递送＝作废／门禁推进+分支执行+版本签发＝并入 fade〔已在役〕／编排器＝保留升格 | IPD 联合设计 2026-12-03（CEO 修正定形·CPO+CTO 联合卷） |
| 「`TriDev init` 执行模块初始化」 | **模块就绪检查/初始化工作流实例**（fade 形·原 TriDev init 动作工作流化） | 同上 |
| 十阶段每段＝独立大动作（旧理解） | **十阶段骨架与时序不变**；每段内「能标准化流程的细节工作」用 fade 工作流实现（**fade 填肉**·fade-008 即示例）；**段内细节不改变阶段门** | CEO 2026-12-03 定形 |
| 「REDTEAM/QA 并入 VERIFY-INTEGRATION」→八阶段案（曾为改善提案） | **撤**：VERIFY-INTEGRATION/REDTEAM/QA/ASSURANCE **四段保持独立·执行并行化**（fade 并行+同一收口窗+**门分设**：集成门/安全门/质量签收门/运行时保障门） | CEO 2026-12-03 拍板（CPO+CTO 联署终答） |
| CLI 入口＝`trilc chat`（旧命令名） | 正名 **`trirlc chat`**（`trilc` 保留兼容别名） | TriRLC `package.json` bin（2026-12-03 实查） |

`Development Main Controller` 等旧主控名保留为【历史】别名映射，不作现役标准名。

---

## 1. 总体原则

- 全流程采用“主线阶段串行、PRD 分支并行或先后进行、分支内串行”的编排方式。
- 10 个阶段由 M/R 双面主控体系推进：主控编排归 MC 层（M面 `TriMMC`/R面 `TriRMC`），本地执行生命周期编排归 `TriRLC` 本域；具体执行采用主执行 Agent + 子 Agent 协作，而不再单列 `Development Main Controller`【历史】。
- 每阶段必须定义输入、输出、质量门禁、失败回流。
- 主链与阶段产物命名统一以 `docs/workflow/terminology.md` 为准（单一词汇源）。
- 文档执行“严格模式”：正式章节禁止使用非标准别名（仅术语表、变更记录、自检命令可出现历史别名）。
- 对开发型产品项目，项目级十阶段默认作为 canonical 流程主线；**十阶段推进＝fade 框架工作流实例编排**（编排器＝现役调度面正式命名）；**13 席在链内当节点执行者/裁判**（不设流程外参与层）；`TriDev` 旧物按三分判处置（人工 gate package 递送＝作废／门禁推进+分支执行+版本签发＝并入 fade〔已在役〕／编排器＝保留升格）——详见修订说明 v2.0.0 与 IPD 联合设计（2026-12-03）。**IPD 唯一入口＝需求说明书**（需求评审批产件·stage1 DISCOVERY 起）；**任务书＝IPD 中段产物经 fade-008 的挂接件（非 IPD 输入）**——与 030 总纲 §2.1（`2026-W50/trees/unified-cron-api-assessment-20261207/`·81fc54daf）一字对齐（R-g·CEO 20:34 批④）。
- 对涉及既有正式模块的事项，`DISCOVERY` 阶段必须先形成 `ModuleTargetingReport`，并由**模块就绪检查工作流实例**（fade 形·原 `TriDev init` 动作工作流化）对命中模块执行 `ModuleReadinessInit`（标配审计与缺口 init）后，才进入后续开发阶段。
- 对涉及新增正式模块的事项，`DISCOVERY` 阶段必须先形成 `NewModuleBaselineRelease`（模块标配单项发布）：明确模块归属、标配件套骨架、CodeGraph 初始化与 `vendor-extraction-profile`；通过签核后由**模块初始化工作流实例**（fade 形·原 `TriDev init`）执行模块初始化。
- `INTELLIGENCE` 之后每个已审核 PRD 分支，统一通过其归属模块或归属项目的模块文档协同系统落地；在 docs bootstrap 前必须先拿到 PRD 归属路由结论，不得把当前工作区根仓默认当成 docs 落点。当前阶段该路由由 `CEOChiefOfStaff` 组织；CPO 已上岗（2026-08-01 宪章 V1.0 名册），产品域收口职责经 CEO 2026-09-11 裁按授权矩阵程序落格。十阶段负责流程推进和门禁，该系统负责承接分支真源、执行记录、状态回写、流程机制和培训导读。
- 支持两种执行形态：
  - 形态 A：主控 + 子 Agent 并行协作（推荐）
  - 形态 B：10 Agent 全自动流水执行（实验模式）

### 1.1 提交前术语自检建议命令

- 检查历史别名是否残留：`rg "产品实施文档|实施产物|产品实现文档" .`
- 检查主链关键产物名是否齐全：`rg "产品实施总结|单元测试报告|集成测试报告|红队扫描报告|QA报告|部署手册|Assurance报告|交付验收报告" docs/workflow docs/project.md docs/tmv-whitepaper.md`
- 术语权威源核对：`docs/workflow/terminology.md`
- PR 快速入口：`docs/workflow/pr-description-waterfall-alignment.md`（优先使用文件顶部“最终直接使用版（推荐）”）

### 1.2 宿主边界说明

- 研发工作流是 M/R 双面体系中的研发执行切片，不再单列 `Development Main Controller`【历史】。
- runtime 基线：M面=claude code runtime（实然·现役 write 面）；R面=agent-core，与 `TriRLC` 共用的自研内核（应然·主开发中）。
- 服务域=`TriMMC`（元虚拟主控，M面）+`TriRMC`（元现实主控，R面）；本地域=`TriMLC`+`TriRLC`。
- `TriModel`=Provider/Model 统一配置层，不承载宿主切换语义；宿主切换仅发生在 M面，经 fade 标准真源发布渲染链落项目根 `.github/`/`.claude/`。
- PC 端=`TriCade`（TriRLC 层本地自动化+编码工具）；IDE 入口=`TriPilot`，CLI 入口=**`trirlc chat`**（`trilc` 保留兼容别名）。
- TWF-001 任务树恢复机制保留：触发与恢复语义以 `docs/三元宇宙架构与模块说明.md` 为活文档锚；原「崩溃自动切换云端 fallback」表述随宿主切换叙事退役，本文件不再固化其触发细节。

---

## 2. 角色模型

### 2.1 研发工作流编排层

职责：

- 维护阶段状态机（PhaseState）
- 执行阶段顺序与门禁判定
- 管理中断、回滚、重试、恢复
- 汇总阶段结果并产出全局报告

当前运行模式：M面=claude code runtime 承载研发工作流会话语义（实然·现役 write 面）；R面=agent-core 主控适配（应然·主开发中）。主控编排归 MC 层，本地执行生命周期编排归 `TriRLC` 本域。当前无需新增独立主控进程。

### 2.2 Phase Agents（阶段执行体）

每个阶段由一个主执行 Agent 负责，可按任务拆分多个子 Agent 并行处理。

### 2.3 Subagents（并行协作）

用途：

- 文档整理并行
- 代码扫描并行
- 测试任务并行
- 风险分析并行

约束：

- 子 Agent 不直接跨阶段推进；只能在当前阶段内工作。
- 阶段是否完成由主控统一判定。

---

## 3. 十阶段主线 + 分支流程（瀑布对齐）

当前项目真源口径进一步统一为：

- 对开发型产品项目，`IPD` 不再被理解为一条独立于十阶段之外的第二套流程。
- 更准确地说，**`IPD`＝赛博公司功能模块/项目开发的标准流程**（十段·段门·回滑四型）；员工参与、资料组织、门禁完善和书面核签＝流程的**支撑属性**（非定义）。（R-a·CEO 20:34 批④·交付视角替换机制视角）
- **回滑规则**（R-b·同批）：任一阶段不过→可滑回前面任意阶段——**加需求回 DISCOVERY**（新需求走需求池正式入池程序·不私下塞在途 PRD）／**产品问题回 INTELLIGENCE**（PRD 勘正版+勘正注·原 PRD 留痕）／**方案问题回 DESIGNING**（技术方案勘正·PRD 不动·回滑打标「方案层」防误改）／**小 bug 回 CODING**（修复·不改门不改 PRD·bug 计数入段内质量读数）→重做该段再过**原门**直至全通过；**回滑必带原因打标（四型+触发席+时点）·回滑不是跳门·回滑不改段门判据**；同段对乒乓≥2 次＝升级 COS 分诊（防死循环烧成本·护栏候 N 系契约窗落）。
- 十阶段推进＝**fade 框架工作流实例编排**（见 §2.1 编排层口径）；**TriDev/TriCompany 分工二分退役**——TriDev 旧物三分判（递送作废／门禁+分支+版本签发并入 fade／编排器保留升格）；`TriCompany` 组织参与改为**链内节点矩阵**（13 席作为执行/裁判/编排/治理节点挂在各工作流实例内）；放行决策＝链内门节点（核签）+程序断言门。
- **fade-008＝通用任务承接器**（R-c/R-d/R-e·同批）：挂接拾取·plan skill 通用拆解·**不绑 IPD**——任何任务书可入（source 字段打标来源：IPD 源任务书带 stage 引用回流验门·非源任务书纯执行）；IPD CODING/VERIFY 段内嵌 fade-008＝其应用之一，**CODING＝标准外壳内嵌 fade-008（可换壳）**——段门+验收锚＝编排契约不随壳变·换壳不降锚（验收锚模板契约裁留席条款照用）；分叉承接规则（拆树多树并行·需求层问题回出 intelligence）真源＝fade-008 程序面（N2 契约）；**spec 分流**（承接段入口判·非 IPD 独有）：简单 spec 直接规划 fsd→ste→cto·复杂 spec 拆前后端/库测审——通用 fade-008 两头吃。节律语义以自有语汇落（拆树＝小批并行推进·批间对表·每批有验收——不引入外部流程类比·R-f）。**agile 外壳分支索引**（2026-12-16 CEO 批·一行索引）：minimal 直走/agile 四步外壳壳接 fade-008（A 挂=coding 段承接位）/ipd 全流程——程序面=fade-008-governance-loop.md §11（v0.4 勘正形）·正身定义案=`docs/workflow/operating-records/2026-W51/trees/agile-shell-def-20261216/`（R-c 通用承接器语义照守·零新协议面）。
- 现状（过渡中）：十阶段骨架不变；段内细节按「**fade 填肉**」逐步工作流化（fade-008＝首个标准化实例·CODING/VERIFY 段已 fade 形）；旧机制描述（ten-phase case line／独立 phase package schema 族／岗位 adapter）随分工二分退役——新设计输入＝IPD 联合设计（2026-12-03 卷·`trees/ipd-optimization-20261203/`）。

## Phase 1 - DISCOVERY（需求前准备）

目标：沉淀需求阶段所需的上游业务文档。
输入：项目基线资料与上下文。

当前在 TriCompany IPD 的教学与运行口径里，`DISCOVERY` 通常由 CEO、CEOChiefOfStaff、CMO 共同参与：CEO 提供方向与边界，总助负责任务澄清、真源草稿整理与路由，CMO 补充市场 raw 材料、机会线索和参考链接。

输出：

- 项目白皮书（对应商业需求文档）
- Discovery 真源草稿与 raw evidence pack
- Discovery 结构化上下文
- ModuleTargetingReport（如涉及既有正式模块）
- ModuleReadinessInitReport（如涉及既有正式模块）
- NewModuleBaselineRelease（如涉及新增正式模块）

通过条件：白皮书仅在人工审核通过后由审核人签发版本号（`WP-v*`）。阶段推进必须满足：首次发布存在版本号，或非首次发布时版本号已变更；若涉及既有正式模块，还需 `ModuleTargetingReport` 与 `ModuleReadinessInit` 已完成；若涉及新增正式模块，还需 `NewModuleBaselineRelease=approved` 且**模块初始化工作流实例**（原 `TriDev init`）已完成，方可进入 INTELLIGENCE。

## Phase 2 - INTELLIGENCE（需求阶段）

目标：完成需求分析与需求文档化，把 Discovery 阶段沉淀的 raw 材料整理成结构化需求资料，形成可分叉执行的 PRD 输入。
输入：Discovery 输出（白皮书、商业需求文档、真源草稿、raw evidence pack）、市场与用户补充资料（可选）、项目章程（可选）。

当前在 TriCompany IPD 的教学与运行口径里，`INTELLIGENCE` 并不意味着 CPO 单线程从零写 PRD；而是 CEO、CEOChiefOfStaff、CMO 继续参与资料梳理，把 raw notes、参考链接、机会线索整理成更结构化、可引用的输入包，再由 CPO 正式消费这些资料并做产品收口。

输出：

- 结构化需求资料包（将 raw notes、参考链接、机会线索整理为可引用输入）
- 产品需求文档（PRD，版本化）
- 线框图 / 原型图
- 用户故事地图
- 需求证据包（reference、调研摘要、可信度标注）

通过条件：PRD 与原型、用户故事一致；仅在人工审核通过后签发 PRD 版本（如 `PRD001-v1.0.0`）。阶段推进必须满足：首次发布存在版本号，或非首次发布时版本号已变更，方可进入 DESIGNING。

## 分叉规则（INTELLIGENCE 之后）

- INTELLIGENCE 产出的每个已审核 PRD，独立分叉一条执行链路：
  `DESIGNING -> CODING -> VERIFY-INTEGRATION -> REDTEAM -> QA -> DEPLOYMENT -> ASSURANCE`
- DISCOVERY 负责上游内容传导、真源草稿与 raw evidence pack 沉淀；是否新增 PRD 由 INTELLIGENCE 决定。
- 当前实验首分支为 `PRD001基础平台.md`，先完成该分支设计、编码、测试与发布验证。
- INTELLIGENCE 新增 PRD 必须先完成审核并赋予 PRD 版本号（如 `PRD001-v1.0.0`），再允许创建分支。
- 分支之间并行执行或先后执行，分支内部串行执行。
- 只回流失败分支，不阻塞已通过分支。
- 当全部 PRD 分支通过 `ASSURANCE` 后，统一进入 `DELIVERY` 聚合交付。

### 分叉承接规则（模块文档协同系统）

- 分支 docs bootstrap 的承接标准以 `../TriCompany/docs/registry/company-governance-state.md` 模块标配节（模块 docs 标准件套）为现行规范真源；本节仅保留流程视角的承接关系与推导链，件套明细不在此重述。
- 这套系统不是十阶段主线的替代品，而是十阶段在模块仓内的具体文档与执行实现面；两者关系应理解为“主线定义流程，模块文档协同系统承接流程产物”。
- 在创建任何 PRD 分支的 docs bootstrap 前，必须先拿到该 PRD 的归属路由结论与目标落位仓：当前阶段由 `CEOChiefOfStaff` 组织路由到正确真源并形成结论；CPO 已上岗（2026-08-01 宪章 V1.0 名册），产品域收口职责经 CEO 2026-09-11 裁按授权矩阵程序落格。若描述的是既有模块能力，则落在对应模块根下，并在 `DISCOVERY` 先完成 `ModuleTargetingReport` 与 `ModuleReadinessInit`；若描述的是 TriMetaverse 自身项目级 / 中央层能力，才允许落在 `TriMetaverse/docs/`；若描述的是尚未存在的新模块，则应在 `DISCOVERY` 先完成 `NewModuleBaselineRelease` 签核并由**模块初始化工作流实例**（原 `TriDev init`）落下骨架，再进入分支 docs bootstrap。
- 如涉及新的长期主模块、既有模块边界变化或中央层范围争议，当前阶段总助应先询问 `BusinessStrategy` 做范围裁决，再继续形成落位结论。
- 若尚未形成路由结论，分支初始化必须阻断，不能因为当前打开的是某个工作区根仓就默认把样板建在该仓的 `docs/` 下。
- 流程视角的对接关系如下（件套标准以 governance-state 模块标配节为准）：
  - 产品面文档：承接该 PRD 分支的范围、需求、原型映射、产品路线和产品状态。
  - 工程面文档：承接 `DESIGNING` 阶段的 Spec、技术方案、技术路线和技术状态，并为 `CODING` 提供直接输入。
  - `docs/execution/<prd-or-workstream>/<phase>/`：承接分支执行证据；标准 `phase` 应与主线保持一致，优先使用 `designing`、`coding`、`verify-integration`、`redteam`、`qa`、`deployment`、`assurance`。
  - `docs/registry/`：承接分支稳定结论对模块 business / product / code 状态的回写。
  - `docs/workflow/`：承接分支所需的 handoff、rollout、迁移、编排和治理机制。
  - `docs/training/`：承接岗位、模块、代码和流程导读，确保新成员和新人 agent 能按真源学习。
- 文档推导链（CPO 推导链，保留）：白皮书 → PRD → 产品真源 → engineering → execution → testing；与 governance-state 模块标配节件套兼容。
- 优化要求如下：
  - PRD 一经审核通过并拿到当前阶段 `CEOChiefOfStaff` 的路由结论（产品域收口职责经 CEO 2026-09-11 裁按授权矩阵程序落格），就应在目标落位点同步创建或更新对应入口，避免分支推进后产物继续散落在聊天、临时文件或单独脚本里。
  - `DESIGNING` 完成门禁前，至少应形成 `docs/engineering/DESIGN.md` 和对应执行层计划入口；否则不应进入 `CODING`。
  - `VERIFY-INTEGRATION` 及其后的阶段除产出测试、发布和保障结果外，还应同步更新产品 / 技术状态与 registry 收口，避免“执行已经发生，但模块真源没有跟上”。

## Phase 3 - DESIGNING（设计阶段）

目标：基于 PRD 产出“如何做”的设计文档。
输入：PRD、原型图。
输出：

- 系统架构设计文档
- 技术方案选型报告
- 高层模块划分图
- 数据库概念模型
- 详细设计文档（Spec）
- 接口 API 文档

通过条件：设计文档与 PRD 一致，设计资产完整可供编码阶段直接使用。

## Phase 4 - CODING（编码阶段，合并原编码与单元验证阶段）

目标：依据 Spec 与接口文档完成实现及单元级验证。
输入：详细设计文档（Spec）、接口 API 文档、UI 设计稿。
输出：

- 可运行的源代码
- 单元测试代码与执行结果
- 代码注释
- 模块集成文档
- 产品实施总结

门禁：存在阻断级编码、单测问题时，立即中止后续阶段。

## Phase 5 - VERIFY-INTEGRATION（测试阶段）

目标：依据 PRD 与 Spec 执行系统级测试验证。
输入：PRD、详细设计文档（Spec）、测试计划、测试用例。
输出：

- 测试报告
- 集成测试报告
- 缺陷清单
- 自动化测试脚本
- 质量评估报告

门禁：存在阻断级测试失败时，立即中止后续阶段。

## Phase 6 - REDTEAM

目标：执行对抗性审查，识别可被利用的高风险问题。
输入：VERIFY-INTEGRATION 通过产物。
输出：

- 红队扫描报告
- 红队报告（攻击面、滥用路径、安全与架构对抗）
- 严重问题清单（含分级）

门禁：存在 critical 问题时，主控抛出 QualityGateError，立即中止后续阶段。

## Phase 7 - QA

目标：执行非对抗质量评估与统一评分门禁。
输入：REDTEAM 修复后的产物。
输出：

- QA 报告
- 质量评分报告（文档、安全、性能、测试、代码质量）
- 综合得分与通过结论

门禁：默认阈值 80 分；支持覆盖阈值与跳过开关（仅实验场景允许）。

## Phase 8 - DEPLOYMENT（发布阶段）

目标：依据测试结果完成发布与部署交付。
输入：测试报告、PRD、部署清单、运维手册。
输出：

- 已上线可运行系统
- 发布说明
- 用户手册
- 生产环境部署文档（含部署手册）
- CI/CD 配置（现役=GitHub Actions，可扩展至其他 CI 平台）
- Dockerfile / docker-compose
- Kubernetes manifests（deployment / service / ingress / configmap / secret）

通过条件：发布资产可通过基础校验，部署结果可追溯。

## Phase 9 - ASSURANCE（发布后保障验证）

目标：每个 PRD 分支在发布后执行专项保障测试。
输入：对应 PRD 分支的发布产物与环境。
输出：

- Assurance 报告
- 服务器漏洞测试报告
- 业务压力测试报告
- 安全测试报告
- 回归测试报告
- 放行 / 回退结论

门禁：任何阻断级问题均只回流到该 PRD 分支上游阶段修复。

## Phase 10 - DELIVERY（主线聚合交付）

目标：聚合全部通过 ASSURANCE 的 PRD 分支产物，形成统一交付包。
输入：所有 PRD 分支的通过产物。
输出：

- 交付验收报告
- delivery-manifest.json
- delivery-report.md
- 版本包 zip 压缩包

通过条件：全部分支通过且必需交付项齐全、可审计、可追溯。

---

## 4. 执行模式

### 模式 A：主控 + 子 Agent 并行（推荐）

- 阶段串行推进
- 每阶段内部并行拆分
- 更可控，便于审计与干预

> 口径注（2026-12-03 v2.0.0）：模式 A/B 为执行形态历史描述；新口径＝十阶段大时序不变＋段内 fade 工作流并行编排（门分设·见修订说明 v2.0.0 与 §3 顶注）。

### 模式 B：10 Agent 全自动（实验）

- 各阶段执行体自动接力（10 阶段）
- 由主控只做状态和门禁判断
- 适合自动化成熟后压测流程稳定性

---

## 5. 主控状态机（简化）

状态：

- pending
- running
- blocked
- failed
- completed

关键异常：

- QualityGateError（红队、QA、专项测试门禁失败）
- ArtifactMissingError（交付必需文件缺失）
- DeploymentInvalidError（部署配置无效）

---

## 6. 阶段结果标准（PhaseResult）

每阶段统一返回：

- phase
- status
- startTime / endTime / duration
- qualityScore
- artifacts[]
- errors[]
- summary

主控汇总后产出全流程报告。

---

## 7. TriMetaverse 实验范围

本实验重点（按 `docs/tmv-whitepaper.md` §3.1 当前实验口径重述，实然/应然不混写）：

1. 建立可复用的主控编排方法（M面 claude code runtime 现役验证，实然；R面 agent-core 为主控演进目标，应然·主开发中）
2. 沉淀 AI 原生自动化工具配置（IDE 入口=`TriPilot`，CLI 入口=`trirlc chat`〔`trilc` 兼容别名〕，PC 端=`TriCade`）
3. 验证“从需求到交付再到专项测试”的全链路可执行性

商业真源指针：总商业模式、模块边界与宿主基线以 `docs/tmv-whitepaper.md` 为唯一商业真源；本文件为项目流程书，不承载商业裁决。

阶段目标：先在 TriMetaverse 跑通，再按模板复制到其他仓库。

---

## 8. 治理要求

- 文档更新必须遵循：白皮书 -> PRD -> 架构设计 -> 实施计划 -> 测试计划
- 任何阶段通过结论必须有证据文件
- 任何门禁放行必须可追溯

---

## 9. 实施资产入口

为将本流程从“描述”转为“可执行”，主控 Agent 统一使用以下资产：

- `docs/workflow/wsdd-v1.md`
- `docs/workflow/workflow-engine-spec.md`
- `docs/workflow/workflow-engine-config.example.yaml`
- `docs/workflow/phase-result.schema.json`
- `docs/workflow/quality-gates.schema.json`
- `docs/workflow/workflow-runbook.md`

建议：运行前先复制 `workflow-engine-config.example.yaml` 为本地 `workflow-engine-config.yaml`，再按 runbook 执行。

---

## 10. 信息源优先级

1. `docs/tmv-whitepaper.md`（总商业模式真源）
2. `docs/三元宇宙架构与模块说明.md`（架构与模块边界依据）
3. `CLAUDE.md`（宿主随附渲染产物；变更走 fade 窗+CompanyGovernanceRegistry 登记，员工检查更新）
4. `AGENTS.md`
5. `docs/tricompany.md`（TriCompany 中央摘要）
6. `docs/workflow/terminology.md`（术语单一词汇源）
7. `docs/workflow/tricompany-agent-roles.md` 与各模块本地 `docs/registry/`、`AGENTS.md`、`README.md`
