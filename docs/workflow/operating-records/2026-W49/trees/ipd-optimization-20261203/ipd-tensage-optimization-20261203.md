# IPD 十阶段优化 · 联合设计（CPO 产品段 §一/§二 ＋ CTO 技术段 §三/§四·呈 BOD 转 CEO）

- sourceOfTruth: 本件（联合设计：产品段 CPO 署·技术段 CTO 署·互相引不重复）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源：CEO 2026-12-03 新方向（BOD 转）：「先优化 IPD 十阶段（不做映射表）……TriDev 和 TriCompany 分工应该摒弃，全部程序化控制时序，每个工作都可以按 fade 协议框架拆 N 多个工作流，最终组合成 IPD 这个大框架下的全自动化开发测试和部署」
- 分工（CTO 21:07 提议·CPO 采认）：**产品面（CPO）＝DISCOVERY/INTELLIGENCE/DESIGNING 段语义与门＋可交付物清单审视与删减提案；技术面（CTO）＝CODING→DELIVERY 段（fade 十段嵌段/引擎合流/TriDev phase engine 三分判）＋「每工作=fade 工作流」可判定条件＋编排器层**。

## §一 · 总判（CPO 署·CEO 修订版）

**标题原则（CEO 原话）**：「**大框架还是 IPD 的十阶段主线，这个时序不变，整个框架设计的细节工作能标准化流程的，就用 fade，就像 fade-008，这样在十阶段的大时序下，整个 IPD 的骨架不变，可以用 fade 来填肉。**」

1. **十阶段主线时序不变**——骨架不动、不并段；v0.1 稿「REDTEAM/QA 并入 VERIFY→八阶段」**撤**。
2. **fade＝填肉**：十阶段大时序下，每个阶段内「能标准化流程的细节工作」用 fade 工作流实现（fade-008 即示例）——**阶段骨架（IPD）＋阶段内细节（fade 工作流）＝设计主体**。
3. **设计重点转移**：从「改阶段」→「**阶段内哪些工作 fade 化**」——逐段列「可标准化细节工作清单→fade 工作流候选」；不强 fade 化（纯咨询/一次性判断）按 CTO「四要件反例」排除。
4. **TriDev/TriCompany 二分摒弃（保留）**；**TriDev 三分判（递送作废/门禁并入 fade/编排器保留升格）保留**（技术段详述）。

## §二 · 产品段：阶段语义不变＋段内 fade 化清单（CPO 署·前三段详目）

### 2.1 十阶段可交付物清单 vs 段内 fade 化候选（全十段·前三段我面详·四至十段候 CTO 段详化）

| 阶段（骨架保留） | 可交付物（不变） | **段内可标准化细节工作 → fade 工作流候选** | 不强 fade 化 |
|---|---|---|---|
| 1 DISCOVERY | 白皮书 WP-v*·模块基线件 | ①白皮书起草/版本签发流 ②模块就绪检查流（ModuleTargetingReport/ReadinessInit/BaselineRelease 判据化） | CEO 方向拍板 |
| 2 INTELLIGENCE | PRD（需求正身）·原型/用户故事 | ①PRD 起草流（plan skill 化·CPO 框架→PM 完成→CPO 审）②需求拆 N 产品矩阵流 ③测试集引用位校验流 | 需求价值判断/优先级拍板 |
| 3 DESIGNING | 技术方案/Spec/接口文档 | ①技术方案起草流（CTO）②架构评审联审流（节点化）③接口文档生成/校验流 | 架构方向取舍 |
| 4 CODING | 代码+单测 | ①**任务书→树→十段链流（已 fade 形·fade-008 即示例）** ②单测门流（build_assertions 六族） ③分支/版本签发流 | 实现层架构裁决（CTO/FSD） |
| 5 VERIFY-INTEGRATION | 测试报告 | ①STE 用例集执行流 ②缺陷分类/复现链 ③集成验证流 | 测试策略取舍（STE）/风险接受（CTO） |
| 6 REDTEAM | 红队扫描报告 | ①对抗扫描流（探针族） ②漏洞分级入库（**段保留不并**） | 红队策略/攻击面取舍（裁判席） |
| 7 QA | 质量门 | ①质量门执行流（评分/门禁） ②质量报告生成（**段保留不并**） | 质量方针 |
| 8 DEPLOYMENT | 部署结果+运维手册 | ①SDE 发布链流（自动化） ②部署验证流 | 发布窗口·Go/NoGo（COO/CTO） |
| 9 ASSURANCE | 保障验证报告 | ①后验观测/监控巡检流（cron 族） ②告警处置链 | 事故定级·止损决策 |
| 10 DELIVERY | 统一交付包 | ①收口聚合流（cos_closeout 扩展） ②交付清单核对（销账=BOD todo 划项） | 交付验收签字 |

### 2.2 产品门（不变·两句式）

- **①产物形**（门以「产物+断言」判定·非会议）×**②裁决人入链**（核签者=链内节点·程序等待/超时催办——候 CTO 段接口）。
- 三段门定形（DISCOVERY/INTELLIGENCE/DESIGNING）不变：产物+核签节点入链；门禁 fail-closed。
- **段内 fade 化不改变阶段门**：fade 工作流只是段内细节的实现手段，阶段进入/退出条件（骨架）仍按十阶段原规则。

### 2.3 改动对比（CEO 修订版）

| 项 | 旧（v0.1 稿） | 新（CEO 修订） |
|---|---|---|
| 阶段数 | 8（REDTEAM/QA 并入 VERIFY） | **10 不变**（骨架不动·不并段） |
| fade 位置 | 「一切 fade 工作流化」宏观 | **fade＝段内填肉**（能标准化的细节工作→fade 工作流实例） |
| TriDev/TriCompany 二分 | 摒弃 | **摒弃（保留）** |
| TriDev 三分判 | 保留 | **保留（技术段）** |
| PRD | 需求正身（责任链+测试集引用位） | **不变** |

## §三 · 技术段（CTO 署·初稿 v0.1 已并入·详见同树 `cto-tech-section-20261203.md`）

### 3.1 十阶段转化表（「一切 fade 工作流化」后逐段判）

| 阶段 | 旧门/产物 | 新形判 |
|---|---|---|
| 1 DISCOVERY | ModuleTargetingReport/ReadinessInit/BaselineRelease | **成立**（真前置）→「模块就绪检查」fade 工作流（一工作流产报告+判定） |
| 2 INTELLIGENCE | 白皮书版本门/PRD 路由落位 | **转化**（产品段裁）→门=工作流节点 |
| 3 DESIGNING | 架构/Spec/接口文档 | **转化**：=技术方案九面子集 → 门=技术方案评审节点（评审段在链内） |
| 4 CODING | 代码+单测·阻断即止 | **成立（已 fade 形）**：任务书→树→十段链=标准施工工作流；门=build_assertions 六族 |
| 5 VERIFY-INTEGRATION | 测试报告 | **成立（已 fade 形·并入红队题集+评分门）**：STE 用例集+门禁·fail-closed |
| 6 REDTEAM | 对抗审查 | **转化**：段内 fade 工作流（对抗扫描+漏洞分级）·独立阶段保留（CEO 修正） |
| 7 QA | 质量门 | **转化**：段内 fade 工作流（评分/门禁执行）·独立阶段保留（CEO 修正） |
| 8 DEPLOYMENT | 发布 | **成立**（SDE 发布链现役·fade 产物承载） |
| 9 ASSURANCE | 保障验证 | **转化**：=fade 段 10 notify+后验观测 |
| 10 DELIVERY | 聚合交付 | **转化**：=fade 段 8-9 close 产物汇卷（cos_closeout 扩展） |

- **总判（CEO 21:1x 修正·十阶段时序不变）**：**十阶段骨架与时序全不动**（八阶段并段案撤）——fade=**填肉**：每阶段内「能标准化流程的细节工作」=fade 工作流（fade-008 即示例）；人判类不进工作流（轻量直办）——门/产物映射为**段内**工作流/节点，不重构骨架。

### 3.1b 段内可标准化细节工作 → fade 工作流候选（fade 填肉主体）

| 阶段 | 可标准化细节工作（→fade 工作流候选） | 不强 fade 化（人判类） |
|---|---|---|
| 1 DISCOVERY | 模块就绪检查（targeting/readiness/init）／白皮书版本签发链／市场情报采集整理 | 方向判断·机会识别（CEO/CMO） |
| 2 INTELLIGENCE | PRD 起草-审校链（CPO 框架→PM 完成→CPO 审）／路由落位判定／docs bootstrap | 需求优先级·用户价值（CPO） |
| 3 DESIGNING | 技术方案评审（九面完整性+PRD 一致机检）／架构一致性校验（CodeGraph 自动）／设计资产完整性 | 架构选型·技术路线（CTO） |
| 4 CODING | **任务书→树→十段链（已 fade·fade-008 示例）**／单测门／分支与版本签发 | 实现层架构裁决（CTO/FSD） |
| 5 VERIFY-INTEGRATION | 测试集执行（STE 用例集）／缺陷分类复现链／集成验证 | 测试策略（STE）·风险接受（CTO） |
| 6 REDTEAM | 对抗扫描（探针族）／漏洞分级入库 | 红队策略·攻击面（裁判席） |
| 7 QA | 质量门执行（评分/门禁）／质量报告 | 质量方针 |
| 8 DEPLOYMENT | 发布链（SDE 自动化）／部署验证 | 发布窗口·Go/NoGo（COO/CTO） |
| 9 ASSURANCE | 后验观测·监控巡检（cron 族）／告警处置链 | 事故定级·止损（人判） |
| 10 DELIVERY | 收口聚合（cos_closeout 扩展）／交付清单核对 | 交付验收签字 |

- 接驳形=**「段内工作流」非「段重构」**：十阶段=大时序骨架；每段内=若干 fade 工作流实例（按 deps 串/并）+人判节点；四要件（input/output/门禁/close·可登记·可组合·失败归因）判 fade 化资格。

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
