# DEM-046 四席清单 · 项① 各阶段 skill 规格（COO 面领项·准备活清单初稿·候批链前置）

- sourceOfTruth: 本件（CEO 立项令承录=COS 分诊信文转达·令发两笔 02:27:11 与 02:28:16·活性定性=准备活批前零动工·minimal 流程管理）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 遍历留痕: TriSkill 仓 skills 全遍历 25/25（engineering 19+productivity 6·每 skill 作用段实抽·本席实勘 02:29-02:30·数与 CEO 令「25 skills」吻合）

## 件一 · IPD 十段 skill 规格表

| # | 阶段 | 谁参与 | 时序 | 输入 | 输出 | 门禁控制 | 资料审核传递 | 挑选 skill |
|---|---|---|---|---|---|---|---|---|
| 1 | DISCOVERY | COS（+CEO 直连） | 首段 | CEO 模糊想法 | 7-slot 磨锐计划 | DISCOVERY 段专用·无 codebase 前提 | tri-handoff 压缩 handoff 件（CPO 新会话拾取·步骤 1-2 同一不间断上下文窗） | tri-grill-me |
| 2 | INTELLIGENCE | CPO | 承 handoff | handoff 件+codebase | 产品需求磨锐+CONTEXT.md+ADR | codebase 对表（stateful）+**M 面现役能力收编条款**（见下注） | 产 intake 备 spec 合成 | tri-grill-docs |

- **INTELLIGENCE 追加条款**（CEO 02:30:05 补充·已录池 d3f3069a3）: M 面现役模式（安装行业优秀软件→指导 R 面自研）**形式化收编进 Intelligence 阶段规格**（非新造·现役能力入规格——与 rea 用 M 面+拆解走 R 面 dev 沙盒同谱）——Intelligence 阶段输入面增「行业优秀软件安装位/指导自研路径」勘定步·skill 规格随批面细化
| 3 | DESIGNING | CPO/CTO | 承 intake | intake+领域词汇 | 统一 spec（产品+技术双域）·设计验证原型·深化机会报告 | 深模块词汇 prerequisite·不可逆决策=ADR | spec 双域合流（CPO 初稿+CTO 延展） | tri-to-spec · tri-codebase-design · tri-domain-modeling · tri-prototype · tri-improve-codebase-architecture · tri-wayfinder |
| 4 | CODING | CTO（TriDev 模块执行） | 承 spec+tickets | spec+tracer-bullet tickets | 实现+测试先行代码+commit | tdd 红绿重构循环+typecheck 门 · gate 到 VERIFY-INTEGRATION | tickets 状态机跟踪 | tri-implement · tri-tdd · tri-to-tickets（拆票 CPO/CTO） |
| 5 | VERIFY-INTEGRATION | CTO | 承 CODING | 分支/diff vs 固定点 | 双轴 review（Standards+Spec） | 双轴过=门过 | review findings 下传 REDTEAM | tri-code-review |
| 6 | REDTEAM | CTO（TriTest 模块） | 承 findings | hard bugs/性能回归 | 六相诊断循环+post-mortem | 假设纪律+feedback loop 构造 | 诊断结论回 QA/修复线 | tri-diagnosing-bugs |
| 7 | QA | CTO（TriTest 模块） | 承 VERIFY/REDTEAM | 特性/缺陷 | 测试先行验证 | tdd 循环 | 测试读数进 DEPLOYMENT 决策 | tri-tdd |
| 8 | DEPLOYMENT | CTO（TriDeployment 模块） | 承 QA | 验证毕产物 | 部署执行 | 模块=TriDeployment（非角色·CTO 统一承担） | 部署读数进 ASSURANCE | （TriSkill 现役无专 skill·候模块执行形·如实注） |
| 9 | ASSURANCE | CTO | 承 DEPLOYMENT | 部署态 | 保障验证 | — | 读数进 DELIVERY | （现役无专 skill·如实注） |
| 10 | DELIVERY | CTO | 末段 | 全链读数 | 交付闭环 | closeout 门（COS 面收口协同） | 交付归档+复盘 | （现役无专 skill·如实注） |

- 横切全段: tri-ask（总路由·全席）·tri-research（设计问题文档化研究·全席）·tri-triage（来件路由·CTO/CPO）·tri-handoff（阶段过渡桥+上下文窗满桥·smart zone 约 120k 门）·tri-teach（按需教学·全席）·tri-writing-great-skills（skill 作者面）
- FADE-011 族（非 IPD 十段直映·文档维护实例规程）: tri-fade011-plan（Plan 冻结段·COS 协铸/COO 协定）·tri-fade011-score（Score 段·COS+CAO 双席评分）·tri-fade011-close（Close 段·四态终裁）
- 周面: tri-weekly-shift（COS 专用·周迁移规划 ADE 第 2 段）
- productivity 用户面: grilling（用户直连·stress-test 非席用）·tri-grill-me（DISCOVERY 专用）
- 下游注（tri-ask 真源勘定）: 模块≠角色——TriDev/TriTest/TriDeployment=模块（仓）非角色·CODING→DELIVERY 八段由 CTO 统一承担·未来招募下游角色后 handoff 链再延伸

## 件二 · 25 skills 全遍历留痕表（每 skill 作用+挑选状态）

| skill | 域 | 作用（遍历实抽） | 项①挑选 |
|---|---|---|---|
| tri-ask | eng | TriSkill+IPD 总路由（角色×阶段映射） | 挑·横切 |
| tri-code-review | eng | 双轴 code review（Standards+Spec）·VERIFY-INTEGRATION | 挑·段 5 |
| tri-codebase-design | eng | 深模块设计词汇·DESIGNING 基座·多 skill prerequisite | 挑·段 3 |
| tri-d-lookup | eng | D 系纪律速查索引 v1.0（D-110 批·三层定位） | 挑·横切（纪律前置） |
| tri-diagnosing-bugs | eng | 六相诊断循环·REDTEAM | 挑·段 6 |
| tri-domain-modeling | eng | 领域模型+CONTEXT.md+ADR·DESIGNING 横切 | 挑·段 3 |
| tri-fade011-close | eng | FADE-011 Close 段四态终裁规程 | 挑·FADE 族 |
| tri-fade011-plan | eng | FADE-011 Plan 冻结段规程（COS 协铸/COO 协定） | 挑·FADE 族 |
| tri-fade011-score | eng | FADE-011 Score 段双席评分规程 | 挑·FADE 族 |
| tri-grill-docs | eng | codebase 对表产品磨锐·INTELLIGENCE/DESIGNING | 挑·段 2 |
| tri-implement | eng | CODING 执行框架（拾票+tdd 循环+commit） | 挑·段 4 |
| tri-improve-codebase-architecture | eng | 深化机会扫描+grill·DESIGNING/IMPLEMENTING | 挑·段 3 |
| tri-prototype | eng | 一次性原型（逻辑 TUI/UI 变体）·DESIGNING 验证 | 挑·段 3 |
| tri-tdd | eng | 红绿重构测试先行·CODING/QA | 挑·段 4/7 |
| tri-to-spec | eng | 会话→统一 spec 合成·DESIGNING | 挑·段 3 |
| tri-to-tickets | eng | spec→tracer-bullet tickets 拆分（阻塞边声明） | 挑·段 4 前置 |
| tri-triage | eng | 问题状态机路由（categorise/verify/grill/brief） | 挑·横切 |
| tri-wayfinder | eng | 大工程调查票地图+逐解·DESIGNING/IMPLEMENTING | 挑·段 3 |
| tri-weekly-shift | eng | 周迁移规划 JSON（ADE 第 2 段·小贾专用） | 挑·周面 |
| grilling | prod | 用户面 plan stress-test（非席用） | 不挑（用户直连面） |
| tri-grill-me | prod | 7-slot CEO 想法磨锐·DISCOVERY 专用（无 codebase·stateless） | 挑·段 1 |
| tri-handoff | prod | 会话压缩 handoff 件（IPD 阶段过渡桥） | 挑·横切（阶段桥） |
| tri-research | prod | 主源研究+Markdown 研究笔记 | 挑·横切 |
| tri-teach | prod | 教学方法论（TriTraining 内容在模块） | 挑·按需 |
| tri-writing-great-skills | prod | skill 写作参考（作者面） | 挑·作者面 |

- 遍历留痕注: 25/25 作用段实抽自各 SKILL.md 头部（name/description 原文摘录）·未读全文面如实注（遍历深度=作用段定谳级·全文精读候批后各段启用时——批前零动工照守）
- 三段无专 skill（DEPLOYMENT/ASSURANCE/DELIVERY）=如实注候形（模块执行形/候新铸 skill·候批链裁量）

## 件三 · 清单初稿边界注

1. 本件=COO 面领项①产出初稿·回 COS 合卷联署→BOD 转呈 CEO 批——**批前零动工**（minimal 流程管理照守）
2. 协同面候合: 项②工具选型（CTO 主·候件）+项③阶段实质（CPO/CTO 面·候件）——三席清单齐→合卷
3. 时序/门禁列=skill 真源（tri-ask 映射表+各 SKILL.md）实锚·非新设计（照录形·候批面裁量）
