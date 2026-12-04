# IPD 可执行项目流程 v1（十阶段×产物×门×席位表·CPO 牵头·DEM-028 首战用）

- sourceOfTruth: 本件（IPD 可执行形总表+段内工作流实例+门断言+DEM-028 首战排程）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 2026-12-04 10:4x（解冻令）＋11:10 查进度（BOD 转）；基座=IPD 联合卷（0e07fc459·十阶段骨架不变+fade 填肉+四段保持定形）+修订 v2.0.0 project.md
- 状态如实：本卷=解冻令后启动的可执行形首稿（单域 DEM-028 定义已于 10:41 先交 4fcb9a6cd）

## §一 · 十阶段×产物×门×段内工作流×席位（可执行总表）

| 段 | 主产物（不变） | 门（程序断言＋核签节点） | 段内 fade 工作流实例（能标准化者） | 席位（执行/裁判/核签） |
|---|---|---|---|---|
| 1 DISCOVERY | 白皮书 WP-v*·模块基线件 | **断言**：产物版本存在/变更＋（涉模块）ModuleTargetingReport+ReadinessInit/NewModuleBaselineRelease=approved／**核签**：CEO/COS | 白皮书起草流·模块就绪检查流·市场情报采集流·**单域 DEM-028：本卷+CEO 令=上游输入（已具）** | CEO（方向）/COS（起草路由）/CMO（情报） |
| 2 INTELLIGENCE | PRD（需求正身）·原型/用户故事 | **断言**：PRD 版本签发＋与原型/用户故事一致＋测试集引用位非空／**核签**：CPO（框架→PM 起草→CPO 审） | PRD 起草流（plan skill 化）·拆 N 产品矩阵流·测试集引用校验流·**DEM-028：单域版升 PRD**（4fcb9a6cd 为上游） | CPO/PM/CTO（可选） |
| 3 DESIGNING | 技术方案/Spec/接口文档 | **断言**：方案与 PRD 一致机检（九面完整）＋DESIGN.md+执行计划在／**核签**：CTO＋架构评审联审 | 技术方案起草流·架构评审联审流·接口文档校验流·**DEM-028：CTO 施工量+技术方案（在办·候）** | CTO/FSD/STE |
| 4 CODING | 代码+单测 | **断言**：build_assertions 六族全绿＋单测门＋分支签发；阻断=立即中止 | 任务书→树→十段链流（fade-008 示例）·单测门流·分支签发流·**DEM-028：TriMMC 席组施工（sg 已跑·FSD 首件在办）** | FSD/SDE/STE·COS 收口 |
| 5 VERIFY-INTEGRATION | 测试报告 | **断言**：STE 用例集执行=全过＋缺陷清单闭环／**核签**：STE | 用例执行流·缺陷复现链·集成验证流·**DEM-028：STE 用例卷在办（sg）** | STE·CTO（风险接受） |
| 6 REDTEAM | 红队扫描报告 | **断言**：对抗扫描 done＋critical=0（有=中止）／**核签**：裁判席 | 对抗扫描流·漏洞分级入库流 | 裁判席（安全） |
| 7 QA | QA 报告·质量评分 | **断言**：评分门≥阈值（默认 80）＋质量报告齐／**核签**：QA 席 | 质量门执行流·质量报告生成 | QA 面（七席评分节点） |
| 8 DEPLOYMENT | 部署结果·运维手册 | **断言**：部署资产基础校验＋可追溯＋**发布后验证窗启动**／**核签**：SDE/CTO | SDE 发布链流·部署验证流 | SDE/CTO·COO（窗口） |
| 9 ASSURANCE | 保障验证报告 | **断言**：SLO/监控/告警链读数齐＋阻断=0（或回流）／**核签**：SRE 面 | 后验观测流·告警处置链 | STE/SDE |
| 10 DELIVERY | 交付验收报告·manifest·版本包 | **断言**：全分支过＋交付项齐＋可审计／**销账**：BOD（todo 划项） | 收口聚合流（cos_closeout 扩展）·交付清单核对 | COS（收口）/BOD（销账） |

**四段保持定形（⑤-⑦保持独立·执行并行化）**：VERIFY-INTEGRATION/REDTEAM/QA/ASSURANCE 各段门分设（集成门/安全门/质量签收门/运行时保障门）·fade 工作流可同窗并行·门不并。

## §二 · 段内工作流实例清单（实例级·可执行）

每实例=四要件（input/output/门/close）＋可登记（编排器/树账）＋可组合（deps）＋失败有归因（fail-closed+journal）。单域 DEM-028 涉及的实例：

1. `prd-draft`（段2）：input=Discovery 产物/DEM-028 定义；output=PRD；门=CPO 审；close=PRD 版本号
2. `techplan-draft`（段3）：input=PRD；output=技术方案+DESIGN.md；门=CTO 签+评审；close=方案版本
3. `charter→tree→ten-stage`（段4·fade-008 形）：input=任务书；output=代码+单测+回执；门=build 六族；close=收口 ready
4. `ste-suite-run`（段5）：input=测试集+构建；output=测试报告；门=全过；close=报告
5. `redteam-scan`（段6）：input=构建；output=扫描报告；门=critical=0
6. `qa-gate`（段7）：input=修复后产物；output=评分+报告；门=阈值
7. `deploy-chain`（段8）：input=发布物；output=部署+手册；门=资产校验+验证窗
8. `assurance-observe`（段9）：input=生产环境；output=保障报告；门=SLO/告警
9. `delivery-aggregate`（段10）：input=全分支产物；output=交付包；门=聚合+销账

## §三 · 门断言速查（fail-closed 通用式）

每段门=**程序断言（机械·链内）+ 核签节点（人·链内）双件**；断言不过=不推下一段+journal 具名；核签缺=程序等待→超时催办（模板零 LLM）。**门不并**（四段四门）；**产物缺/断言红=不推**。

## §四 · DEM-028 首战排程（DISCOVERY 起·练手验证 IPD）

| 段 | 产物 | 责任人 | 状态 |
|---|---|---|---|
| 1 DISCOVERY | 白皮书上游输入（CEO 令+单域定义 4fcb9a6cd 即上游）| CPO 呈 BOD | **已具**（令+定义在档；白皮书增量候 BOD 句） |
| 2 INTELLIGENCE | PRD（单域版） | PM 起草（CPO 框架） | **候起**（4fcb9a6cd 为上游·ETA 次件） |
| 3 DESIGNING | 技术方案+施工量 | CTO | **在办**（候其回执） |
| 4 CODING | 代码+单测 | TriMMC 席组（FSD 首件在办·sg） | **在跑** |
| 5 VERIFY | 测试报告 | STE（sg 用例卷在办） | **在跑** |
| 6-10 | 红队/QA/部署/保障/交付 | 各席 | 候施工+验证推进 |

## §五 · 差几步差与 ETA（如实）

- **已具**：联合卷（骨架/fade 填肉/四段保持/段内候选表/产品门两句式/TriDev 三分判）·project.md v2.0.0·单域定义。
- **本卷补齐**：十阶段×产物×门×席位总表（§一）·实例清单（§二）·门断言速查（§三）·首战排程（§四）。
- **余项**：①PRD（PM·候起）②CTO 施工量/技术方案（在办）③后续段随施工推进。
- **ETA**：本卷=可执行形首稿（即日即时交）；PRD 候 PM+我框架（CTO 技术面回执后同窗）。

—— CPO 小乔（m-cpo·IPD 可执行形首稿）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
