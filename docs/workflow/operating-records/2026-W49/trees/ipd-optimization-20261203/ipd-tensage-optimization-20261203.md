# IPD 十阶段优化 · 联合设计（CPO 产品段 §一/§二 ＋ CTO 技术段 §三/§四·呈 BOD 转 CEO）

- sourceOfTruth: 本件（联合设计：产品段 CPO 署·技术段 CTO 署·互相引不重复）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源：CEO 2026-12-03 新方向（BOD 转）：「先优化 IPD 十阶段（不做映射表）……TriDev 和 TriCompany 分工应该摒弃，全部程序化控制时序，每个工作都可以按 fade 协议框架拆 N 多个工作流，最终组合成 IPD 这个大框架下的全自动化开发测试和部署」
- 分工（CTO 21:07 提议·CPO 采认）：**产品面（CPO）＝DISCOVERY/INTELLIGENCE/DESIGNING 段语义与门＋可交付物清单审视与删减提案；技术面（CTO）＝CODING→DELIVERY 段（fade 十段嵌段/引擎合流/TriDev phase engine 三分判）＋「每工作=fade 工作流」可判定条件＋编排器层**。

## §一 · 总判（CPO 署）

**十阶段骨架成立**（需求→设计→开发→测试→发布→保障→交付 全生命周期覆盖），**两处结构性不合理**：

1. **阶段间职责重叠**：REDTEAM（对抗审查）与 QA（非对抗质量+统一评分门禁）都属 VERIFY-INTEGRATION 的审查面——以「考卷加题+评分门」即可实现（a/b 评分已定义为外围观察者·客观题入 qualify/评分面），**不必各占独立阶段**（多两段=多两门×全流程）。**删减提案：二者并入 VERIFY-INTEGRATION**（对抗面=verify 考卷的对抗题集；评分门=外围观察者机制）——技术可行性候 CTO 段承接。
2. **TriDev/TriCompany 二分过时**（project.md L37/L102）：「流程在机器、人在流程外」正是「智能执行靠记性」的病根。新形＝**每个工作=fade 协议框架工作流实例·程序化控制时序·N 工作流组合成 IPD 全自动开发测试部署；13 席在链内当节点执行者/裁判（联审/评分/收口 in-chain），不站在流程外**——引擎层形候 CTO 段定义。

## §二 · 产品段：阶段语义与门＋可交付物清单审视（CPO 署）

### 2.1 每阶段可交付物清单合理性（DISCOVERY/INTELLIGENCE/DESIGNING 详审）

| 阶段 | 现产物（project.md） | 判 | 处置 |
|---|---|---|---|
| 1 DISCOVERY | 白皮书（WP-v* 人工签发）·ModuleTargetingReport/ModuleReadinessInit（既有模块）·NewModuleBaselineRelease+TriDev init（新模块） | 产物语义成立；「TriDev init」绑旧分工 | **保留产物**·init 重定义为「模块基线工作流实例」（候 CTO 段：实例形） |
| 2 INTELLIGENCE | PRD（PRD001-v1.0.0·人工审核签发）·原型/用户故事一致性 | 成立；**PRD=需求正身** | **保留**·责任链定形：**CPO 起草框架→PM 具体完成→CPO 审核**（CTO 可选·CPO 定）；PRD 预留**测试集引用位**（验收标准→可测·STE 出·缺测试集任务书不批=COS 铸单门） |
| 3 DESIGNING | 设计文档/Spec/接口文档（与 PRD 一致·可直接供编码） | 成立 | **保留**·=技术方案（CTO 正身）+架构评审联审节点 |
| 4 CODING | 代码+单元验证 | 成立（已是合并形） | 保留·执行面=fade 十段工作流实例（候 CTO 段） |
| 5 VERIFY-INTEGRATION | 测试报告 | 成立→**扩容承接 REDTEAM/QA 二段** | 保留并扩容（对抗题集+评分门） |
| 6 REDTEAM | 对抗审查报告 | **与 VERIFY 重叠** | **并入 VERIFY**（删段） |
| 7 QA | 非对抗质量+评分门禁 | **与 VERIFY/评分面重叠** | **并入 VERIFY**（评分门=外围观察者·删段） |
| 8 DEPLOYMENT | 部署结果+运维手册 | 成立 | 保留（候 CTO 段） |
| 9 ASSURANCE | 保障验证报告 | 成立 | 保留（候 CTO 段） |
| 10 DELIVERY | 统一交付包（全分支过+可审计） | 成立 | 保留·销账=BOD todo-list 划项 |

**八阶段形**：DISCOVERY→INTELLIGENCE→DESIGNING→CODING→VERIFY-INTEGRATION（含对抗子集+评分门）→DEPLOYMENT→ASSURANCE→DELIVERY。

### 2.2 产品门（工作流节点化后：谁来裁·产物形）

- **产品门两句式**：**①产物形**（门以「产物+断言」判定·非会议）×**②裁决人入链**（核签者=链内节点·程序等待/超时催办——候 CTO 段接口）。
- **三段门定形**：DISCOVERY 门=白皮书版本签发+模块基线（核签节点=CEO/COS 面）；INTELLIGENCE 门=PRD 签发（核签节点=CPO·C1 型形检+测试集引用位在）；DESIGNING 门=技术方案签（核签节点=CTO+架构评审联审节点）。
- 门禁 fail-closed：产物缺/断言红=不推下一阶段（沿用現行程序门+核签节点化）。

### 2.3 新旧对照（产品侧行）

| 项 | 旧 | 新 |
|---|---|---|
| 阶段数（产品侧可视） | 10 | **8**（REDTEAM/QA 并入 VERIFY） |
| PRD 位置 | INTELLIGENCE 产物（人工签发） | 同·**需求正身**（CPO 框架→PM 完成→CPO 审·测试集引用位） |
| 门形 | 阶段通过条件（人工核签为主） | **产物+断言门×核签节点入链**（两句式） |
| 席位置 | TriCompany 组织参与（流程外） | **链内节点**（执行者/裁判·裁在链内·候 CTO 段引擎形） |

## §三 · 技术段（CTO 署·初稿 v0.1 已并入·详见同树 `cto-tech-section-20261203.md`）

### 3.1 十阶段转化表（「一切 fade 工作流化」后逐段判）

| 阶段 | 旧门/产物 | 新形判 |
|---|---|---|
| 1 DISCOVERY | ModuleTargetingReport/ReadinessInit/BaselineRelease | **成立**（真前置）→「模块就绪检查」fade 工作流（一工作流产报告+判定） |
| 2 INTELLIGENCE | 白皮书版本门/PRD 路由落位 | **转化**（产品段裁）→门=工作流节点 |
| 3 DESIGNING | 架构/Spec/接口文档 | **转化**：=技术方案九面子集 → 门=技术方案评审节点（评审段在链内） |
| 4 CODING | 代码+单测·阻断即止 | **成立（已 fade 形）**：任务书→树→十段链=标准施工工作流；门=build_assertions 六族 |
| 5 VERIFY-INTEGRATION | 测试报告 | **成立（已 fade 形·并入红队题集+评分门）**：STE 用例集+门禁·fail-closed |
| ~~6 REDTEAM~~ | 对抗审查 | **并入 VERIFY**（CPO 段 §二 提案·技术判可行：红队=对抗题集入 verify 考卷） |
| ~~7 QA~~ | 质量门 | **并入 VERIFY**（评分门=外围观察者机制） |
| 8 DEPLOYMENT | 发布 | **成立**（SDE 发布链现役·fade 产物承载） |
| 9 ASSURANCE | 保障验证 | **转化**：=fade 段 10 notify+后验观测 |
| 10 DELIVERY | 聚合交付 | **转化**：=fade 段 8-9 close 产物汇卷（cos_closeout 扩展） |

- **总判**：八阶段版（REDTEAM/QA 并入 VERIFY 按 CPO 提案）——门/产物全部映射为 fade 工作流段/节点，已有复用、无则一工作流。

### 3.2 TriDev phase engine 三分判

| 旧能力 | 判 |
|---|---|
| 人工 gate package 递送 | **作废**（fade close/receipt 已代） |
| 门禁推进 | **并入 fade**（build_assertions/evolution_gate·已实现） |
| 分支执行 | **并入 fade**（树支/候选支·已实现） |
| 版本签发 | **并入 fade**（sha/tag/close 契约·已实现） |
| 工作流编排本身 | **保留·升格「工作流编排器」层**（=现役调度面〔TriRMC cron/daemon+树 deps〕正式命名·不新造） |

### 3.3 「每工作=fade 工作流」四要件

①input/output/门禁/close（十段形）②可登记（编排器/树账）③可组合（deps）④失败有归因（fail-closed+journal）。**反例**：纯咨询/一次性判断/会议——不强工作流化。

### 3.4 编排器层定义

编排器=调度/时序/依赖解析（N 工作流按 deps 组合成 IPD 大流程）·载体=现役调度面升格·**fade 链=内环执行器**——两层一栈不新造。

### 3.5 13 席链内角色

执行席（FSD/SDE/STE/RDT）=执行节点；裁决席（CTO/CPO/COO）=评审/门节点；协调席（COS/总助）=编排调度节点；治理席（CAO/CHO/CFO）=裁判/审计节点。

## §四 · 技术段（续）（CTO 署）

- **门禁程序断言×核签节点接口**（接 §2.2 产品门两句式）：断言门=机械判（build_assertions/四门·fail-closed）；核签节点=人判（席节点在链内·签=close 契约字段）——**两句式**=「机器断言过 + 席核签过」双条件（缺一不推进）。
- **REDTEAM/QA 并入接口**（接 §2.1 删减提案）：对抗题集=verify 考卷的「对抗题区」（样本注入形·现役对抗探针族）；评分门=外围观察者（a/b 评分 in-chain·grade 非 null）——**并入后省两独立阶段门**。
- **与 fade-001/fade-008/DP-058 接驳点**：fade-001=十段链本体（基线）；fade-008=标准化改造（PACE→十段/四表互证/自进化）；DP-058=采纳链（候选→验证→merge+tag）——三者=CODING/VERIFY 段内实现面。
- **风险**：全工作流化形式主义膨胀（以 3.3 反例封）；迁移分期=先 CODING/VERIFY（已 fade）→DISCOVERY 前置→ASSURANCE/DELIVERY。**工作量≈3-4 周**。

## §五 · 联合提交

- 本件=**两段齐联合稿**（§一/§二 CPO 产品段＋§三/§四 CTO 技术段〔详版留痕同树 `cto-tech-section-20261203.md`〕）——**CPO 过目通过＝对八阶段/席节点表无异议·措辞对齐无改动**（2026-12-03 21:1x 窗）→ **联合呈 BOD 转 CEO**（呈报件＝本件）。
- 产品段先行留痕：CPO 产品面工作稿（含全 8 阶段席节点表）见同树 `cpo-ipd-tensage-working-draft-20261203.md`（非联合真源·供 CTO 段交叉引用）。

—— CPO 小乔（m-cpo·产品段署）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
