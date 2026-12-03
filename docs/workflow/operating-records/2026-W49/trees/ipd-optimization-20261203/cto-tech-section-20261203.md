# IPD 十阶段优化·CTO 技术段（联合卷·产品段=CPO 面）

## 元信息头

> 版本: `v0.1.0`（技术段初稿·候 CPO 对齐→联合呈 BOD）
> version_approved_by: `pending`
> cao_reviewed_by: —
> cao_review_at: —
> cao_review_ref: —
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/ipd-optimization-20261203/cto-tech-section-20261203.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-03T21:07:35+0800`（现查原值）

- 令源：CEO 12-03 21:0x（BOD 转）「先优化 IPD 十阶段·弃 TriDev/TriCompany 分工·每工作=fade 工作流·全程序化时序·N 工作流组合成全自动开发测试部署」。
- 基线：`docs/project.md` 现版（十阶段+TriDev/TriCompany 分工正身 L37/L102）；fade 十段链=FADE-001 在役实现。

## §三 · 技术段（CODING→DELIVERY·引擎合流）

### 3.1 十阶段转化表（「一切 fade 工作流化」后逐段判）

| 阶段 | 旧门/产物（project.md 现版） | 新形判 |
|---|---|---|
| 1 DISCOVERY | ModuleTargetingReport / ModuleReadinessInit / NewModuleBaselineRelease | **成立**（仍是真前置）→ 化为「模块就绪检查」fade 工作流（一工作流产出报告+判定） |
| 2 INTELLIGENCE | 白皮书版本号门 / PRD 路由与落位 / docs bootstrap | **转化**（产品段裁·CPO 面）→ 门=工作流节点 |
| 3 DESIGNING | 架构/选型/模块图/概念模型/详细设计/API 文档·「与 PRD 一致且完整」 | **转化**：输出清单=技术方案九面子集（我九面更全）→ **门=技术方案评审节点**（fade 工作流内评审段） |
| 4 CODING | 代码/单测/注释/集成文档/实施总结·「阻断即中止」 | **成立（已 fade 形）**：任务书→树→十段链（段 1-10）即此段标准施工工作流；门=build_assertions 六族+门禁（已实现） |
| 5 VERIFY-INTEGRATION | 测试报告/缺陷/脚本/质量评估·「阻断即中止」 | **成立（已 fade 形）**：STE 用例集（`docs/testing/` 已建）+门禁；门=fail-closed（已实现） |
| 6 REDTEAM | 红队扫描报告 | **转化**：fade 工作流内红队节点（席裁判·对抗探针已有家族） |
| 7 QA | 质量门 | **转化**：复用 VERIFY 门+评审线（不另立） |
| 8 DEPLOYMENT | 发布 | **成立**：SDE 发布链（现役）·fade 产物（tag/manifest）承载 |
| 9 ASSURANCE | 发布后保障 | **转化**：ASSURANCE=fade 段 10 notify+后验观测（监控族已有） |
| 10 DELIVERY | 主线聚合交付 | **转化**：聚合=fade 段 8-9 close 产物汇卷（cos_closeout 扩展） |

- **总判（CEO 21:1x 修正·十阶段时序不变）**：**十阶段骨架与时序全不动**（八阶段并段案撤）——「门/产物」全部映射为**段内** fade 工作流/节点（fade=填肉·不重构骨架）；上表 6/7 两行为**独立阶段**（REDTEAM/QA 不并段·其工作用段内 fade 工作流实现）。

### 3.1b 段内可标准化细节工作 → fade 工作流候选（技术面主体·CEO「fade 填肉」形）

| 阶段 | 可标准化细节工作（→fade 工作流候选） | 不强 fade 化（人判类·反例适用） |
|---|---|---|
| 1 DISCOVERY | 模块就绪检查（targeting/readiness/init）／白皮书版本签发链／市场情报采集整理 | 方向判断·机会识别（CEO/CMO 人判） |
| 2 INTELLIGENCE | PRD 起草-审校链（CPO 框架→PM 完成→CPO 审）／路由落位判定／docs bootstrap | 需求优先级取舍·用户价值判断（CPO 人判） |
| 3 DESIGNING | 技术方案评审（九面完整性+PRD 一致性机检）／架构一致性校验（CodeGraph/模块边界自动校）／设计资产完整性检查 | 架构选型取舍·技术路线判断（CTO 人判） |
| 4 CODING | **任务书→树→十段链（已是 fade 工作流·fade-008 即示例）**／单测门（build_assertions）／分支与版本签发 | 实现层架构裁决（CTO/FSD 人判） |
| 5 VERIFY-INTEGRATION | 测试集执行（STE 用例集工作流）／缺陷分类复现链／集成验证 | 测试策略取舍（STE 人判）·风险接受（CTO 人判） |
| 6 REDTEAM | 对抗扫描（探针族工作流）／漏洞分级入库 | 红队策略·攻击面取舍（裁判席人判） |
| 7 QA | 质量门执行（评分/门禁工作流）／质量报告生成 | 质量方针（人判） |
| 8 DEPLOYMENT | 发布链（SDE 自动化工作流）／部署验证 | 发布窗口·Go/NoGo（COO/CTO 人判） |
| 9 ASSURANCE | 后验观测·监控巡检（cron 族工作流）／告警处置链 | 事故定级·止损决策（人判） |
| 10 DELIVERY | 收口聚合（cos_closeout 扩展工作流）／交付清单核对 | 交付验收签字（人判） |

- **判定沿用 3.3 四要件**（input/output/门禁/close·可登记·可组合·失败归因）；人判类=不进工作流（轻量直办）。
- **接驳形**：**「段内工作流」非「段重构」**——十阶段=大时序骨架；每段内=若干 fade 工作流实例（可并行/串行·按 deps）+人判节点。

### 3.2 TriDev phase engine 三分判

| 旧能力 | 判 |
|---|---|
| phase 推进的人工 gate package 递送 | **作废**（fade close/receipt 已代） |
| 门禁推进 | **并入 fade**（build_assertions 六族/evolution_gate/四门·已实现） |
| 分支执行 | **并入 fade**（树支/候选支机制·已实现） |
| 版本签发 | **并入 fade**（sha/tag/close 契约·已实现） |
| 「工作流编排」本身 | **保留·升格为「工作流编排器」层**（=现役调度面〔TriRMC cron/daemon+树 deps〕的正式命名·**不新造**） |

### 3.3 「每工作=fade 工作流」可判定条件（四要件）

1. 有 input/output/门禁/close（十段形骨架）；
2. 可登记（编排器/树账）；
3. 可组合（deps 声明）；
4. 失败有归因（fail-closed+journal·现役断言族）。

- **反例**：纯咨询/一次性判断/会议——**不强工作流化**（轻量直办·避免形式主义成本）。

### 3.4 编排器层定义（新层·旧名升格）

- **工作流编排器**=调度/时序/依赖解析（N 工作流按 deps 组合成 IPD 大流程）——**载体=现役调度面**（TriRMC cron/daemon+树协议）升格命名，**不新造引擎**。
- 与 fade 十段链关系：**编排器=编排 fade 链（作为工作流实例）·fade 链=内环执行器**——两层一栈。

### 3.5 13 席在链内=节点/裁判

| 席位类 | 链内角色 |
|---|---|
| 执行席（FSD/SDE/STE/RDT 等） | fade 工作流内的**执行节点**（段内 spawn 者） |
| 裁决席（CTO/CPO/COO 等） | **评审/门节点**（段内 gate 裁定） |
| 协调席（COS/CEOChiefOfStaff） | **编排调度节点**（派工/收口/时序） |
| 治理席（CAO/CHO/CFO） | **裁判/审计节点**（门禁审计/成本/编制） |

## §四 · 风险与分期

- **风险**：①「全工作流化」形式主义膨胀（轻量事硬套）——以 3.3 反例封；②旧 TriDev 依赖面（ModuleReadinessInit 等）一次性转工作流=迁移面大——分期：先 CODING/VERIFY（已 fade）→再 DISCOVERY 前置→最后 ASSURANCE/DELIVERY。
- **工作量**：设计（本联合卷）→ 编排器命名与文档（1 周）→ DISCOVERY 前置工作流化（1-2 周）→ 全链组合验证（1 周）——**≈3-4 周**（含 STE 用例面）。
- **与 CPO 产品段接口**：产品段定「阶段语义与产品门」·本段定「技术执行与引擎合流」——两段互引不重复。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
