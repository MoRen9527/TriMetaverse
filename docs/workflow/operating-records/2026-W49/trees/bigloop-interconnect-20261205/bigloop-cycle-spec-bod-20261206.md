# 大循环全流程时序卷（BOD 集散·CEO 令汇编 v0.1）

- sourceOfTruth: 本件（大循环全流程：时序/阶段/参与人/产出·BOD 集散汇编）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 2026-12-06 10:3x 三令（BOD 转·台账 3382n76）——①fe2-5 直接部署 ②任务书收口口径（coding 收口→verify-integration）③本卷（大流程/时序/阶段/参与人/产出）
- 基座: 大循环接驳联合设计 v0.2（72eae852a）＋IPD 可执行形 v1（ec836abc5·十阶段表）＋fe-1/fe-2/fe-3 链（20261205-fade001-self-evolve）＋CEO 12-06 系列勘正（修复外包 IPD·叙事正形）
- 定性: BOD 集散/规范表述·不做判断；正身以各专卷为准（本卷=一页全流程对表）

## §一 · 总拓扑（一句话）

**手动点火（现状）→ fade-001 loop 运行 → 评分＋意见集 →（COS 合并·降级）需求说明书 → IPD 十段（改造对象=fade-001 本体）→ 任务书（COS 汇总·挂树·自动拾取·执行）→ 任务书收口（coding 收口）→ verify-integration 起 → … → DELIVERY → CEO 批（改造完成凭证）→ 点火（已进化 fade-001）→ 下一轮。**

## §二 · 全流程时序表（T0–T12）

| 序 | 阶段/节点 | 动作（触发→） | 产出 | 门/判据 |
|---|---|---|---|---|
| T0 | **点火（手动·现状）** | CEO 点火已部署 fade-001 | fade-001 loop 运行实例 | CEO 令（现状手动；自动化后置） |
| T1 | **fade-001 loop**（执行引擎） | loop 多轮跑；loop 尾 **7 席联审** | **评分＋意见集** | 联审工作流（7 席） |
| T2 | **合并·降级** | COS 合并意见集→任务书（debug 态·待 CEO 批）→**降级为需求说明书**（≡白皮书形；119 项件即此形） | **唯一需求说明书** | COS 合并；CEO 批（debug 态） |
| T3 | **IPD-DISCOVERY**（白皮书位入口） | 需求说明书落白皮书位；模块基线件核 | 白皮书 WP-v*／基线件 | 版本存在/变更断言＋核签 CEO/COS |
| T4 | **IPD-INTELLIGENCE** | **CPO 主导·PM 产 PRD** | PRD（需求正身）＋原型/用户故事 | PRD 签发＋一致＋测试集引用位非空＋CPO 核签 |
| T5 | **IPD-DESIGNING** | **CTO 主导·FSD 产实施方案** | 技术方案/Spec/接口文档/DESIGN.md＋执行计划 | 与 PRD 一致机检＋CTO 核签/架构评审联审 |
| T6 | **任务书（唯一）** | 资料齐→**COS 汇总成任务书** | **唯一任务书** | 对表 PRD/实施方案（COS 汇总） |
| T7 | **挂树·拾取·执行（CODING）** | COO 拆树→挂树→**自动拾取**（dsh 14 席 launcher）→执行（**改造 fade-001 本体**） | 代码＋单测＋回执 | build_assertions 六族＋单测门＋分支签发；fail-closed |
| T8 | **任务书收口（coding 收口）** | 执行毕→任务书逐项对账收口 | 收口记录＋对账表 | 任务书逐项对上（交付判据）＋分支签发 |
| T9 | **VERIFY-INTEGRATION → REDTEAM → QA** | STE 用例全过→红队扫描→质量评分 | 测试报告→红队报告→QA 报告 | 全过＋缺陷闭环 / critical=0 / 评分门≥阈值（默认 80）·**四段四门不并** |
| T10 | **DEPLOYMENT → ASSURANCE** | SDE/CTO 部署＋验证窗→SLO/监控/告警观测 | 部署结果＋手册→保障报告 | 资产校验＋可追溯＋发布后验证窗 / SLO/告警链读数齐 |
| T11 | **DELIVERY** | 交付验收＋manifest＋版本包 | 交付包·销账 | 全分支过＋交付项齐＋可审计；COS 收口/BOD 销账 |
| T12 | **CEO 批 → 点火** | 改造完成凭证=IPD 收口＋CEO 批 → 点火已进化 fade-001 | 点火令→下一轮 T1 | 无凭证拒点火（ignition_refused_no_change_evidence） |

## §三 · 各阶段参与人一览

| 阶段 | 主导 | 执行 | 核签/裁判 | 注 |
|---|---|---|---|---|
| T0 点火 | CEO | — | CEO（保留权） | 现状=手动；自动化后置 |
| T1 loop＋联审 | fade-001 本体 | 7 席联审（照联审工作流） | 联审结论 | 评分=QA 面/七席评分节点 |
| T2 合并·降级 | COS | COS | CEO（任务书 debug 态待批） | 任务书→需求说明书（唯一） |
| T3 DISCOVERY | COS 起草路由 | CMO（情报） | CEO/COS | 需求说明书=白皮书位入口 |
| T4 INTELLIGENCE | CPO | **PM 产 PRD** | CPO | CTO 可选 |
| T5 DESIGNING | CTO | **FSD 产实施方案** | CTO/架构评审联审 | STE 参与 |
| T6 任务书 | COS | COS | — | 唯一任务书·无第二来源 |
| T7 挂树/拾取/执行 | COO 拆树 | dsh 14 席（FSD/SDE/STE 等） | 段门 fail-closed | 施工对象=fade-001 本体 |
| T8 任务书收口 | COS 收口 | FSD/SDE/STE | COS 对账 | **coding 收口→方可进 verify-integration**（CEO 12-06 勘正） |
| T9 VERIFY/REDTEAM/QA | STE/裁判席/QA 面 | 各席 | 段门分设 | 四段四门不并 |
| T10 DEPLOY/ASSURANCE | SDE/CTO | SDE/STE | SDE/CTO | COO 管窗口 |
| T11 DELIVERY | COS | COS | BOD 销账 | 交付验收 |
| T12 点火 | CEO | — | CEO | 改造完成凭证制 |

## §四 · 产出链（物·一条线）

评分＋意见集 → **需求说明书（唯一·119 形）** → 白皮书 WP → **PRD** → **实施方案** → **任务书（唯一·COS 汇总）** → 代码＋单测＋回执 → 收口对账 → 测试报告 → 红队报告 → QA 报告 → 部署＋手册 → 保障报告 → 交付包/manifest → **点火凭证** → 下一轮（评分＋意见集…）

## §五 · 时序/边界三锁（照 v0.2·勘注）

- **阶段门**（能不能前进）/ **fade 窗口**（跑得好不好）/ **OS 派发**（脑不替门）——互不越权·fail-closed 各链独立。
- **门不并**：VERIFY/REDTEAM/QA/ASSURANCE 四段四门分设（集成门/安全门/质量签收门/运行时保障门），fade 工作流可同窗并行、门不并。
- **CEO 12-06 勘正锚**：执行完成→**任务书收口**→才走 IPD 其余流程（coding 收口进入 verify-integration）。

## §六 · 现状口径注（如实）

- **点火=手动**（CEO 现状口径）；自动化点火后置。
- **修复外包 IPD 流程**；fade-001=统一指挥控制＋点火验证端（不自改）。
- **119=fe-2 输入**（唯一需求说明书形）；「119 首跑」提法废止。
- 叙事正形：不存在第二份需求说明书；唯一任务书在 IPD 内（COS 汇总）。
- dsh 14 席派工：注册 14/14 已达；按席名投递（b 面）候 v1.2 实装后 STE 复验＋CTO 门；a✓/c✓ 已过。

---

—— BOD（集散汇编·不做判断）·落款=本件 commit 时戳（%cI 代引）
