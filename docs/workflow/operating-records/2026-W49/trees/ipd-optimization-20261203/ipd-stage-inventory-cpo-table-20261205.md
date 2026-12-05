# IPD 十阶段程序化 · 段内通用流程/技术盘点（CPO 产品面表·与 CTO 技术面表共签）

- sourceOfTruth: 本件（②段内盘点产品面表＋①产品口径要求给 CTO）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源：CEO「先把 IPD 十段的时序用程序化做出来，卡住时序，然后 CPO&CTO 讨论每个段应该采用哪些做通用的流程、技术，避免重复造轮子，一个段一个段的实现测试落地」（BOD 转＋COS 11:37 流转：**①程序化实现=CTO 技术牵头·②段内盘点=CPO 产品面表**）
- 基座候选（照）：CTO 技术段初稿 `0ff93b42c`／**fade-008 v0.5 `3d48e3f4e`（PACE→十段映射+程序化 loop）**／FADE-001 十段链

## §A · ①「十阶段时序程序化」产品口径五条（给 CTO 的输入）

1. **卡时序判据**：时序＝**卡在门与产物上，不卡时钟**——前一阶段「门=程序断言 pass＋核签节点在」才进下一段；无旁路（禁跳段/禁插队）；回退仅限「失败分支回流至失败段」（记 journal·不倒退已通过段）。
2. **门挂点 fail-closed**：每段门挂点=**断言（机械）＋核签（人）双件**；断言红/核签缺=不推下一段＋journal 具名原因；核签节点超时=催办（模板零 LLM）。
3. **审计 journal 行形**（产品口径要求每段转换一行）：`{ts, project/prd_branch, stage_from, stage_to, assertions[]{name,ok}, signer, artifacts_ref[]}`——可复算、可按分支溯源。
4. **段间×段内两层**：段间=stage machine 锁序（①新建）；段内=若干 fade 工作流实例（既有 fade 框架·按段内候选表 2.1 实例化）。
5. **产物登记面**：每段产物落「阶段产物登记」（registry/树 pointer）——门断言读登记面不读会话。

**ETA（产品口径）**：本表即交（②）；①详设与落码=CTO 面（我面支持：门断言逐段细化表已在 `ipd-executable-process-v1-20261204.md` §一）。联审后逐段落地。

## §B · ②逐段「已有可复用 vs 需新建」产品面表

| 段 | 产物（不变） | 门（断言+核签） | 席位 | **已有可复用（实锚）** | **需新建（产品口径）** |
|---|---|---|---|---|---|
| 1 DISCOVERY | 白皮书·模块基线 | 版本签发+基线件／CEO·COS | CEO/COS/CMO | 白皮书流程（纸·project.md）·CMO 情报面·模块就绪检查动作（TriDev init 旧动作） | **白皮书流实例化**（轻）·**ModuleReadiness 断言化**·情报采集流 |
| 2 INTELLIGENCE | PRD（需求正身） | PRD 签发+测试集引用位／CPO | CPO/PM（CTO 可选） | `charter_generator`（opinions→五字段·plan 基座）·PRD 现流程（纸） | **PRD 起草 skill 形**（fade-008 v0.5 plan skill 化）·**拆 N 产品矩阵工具**（DEM-027 承接形） |
| 3 DESIGNING | 技术方案/Spec | 方案一致机检+DESIGN.md／CTO+评审 | CTO/FSD/STE | 技术方案现流程（CTO 签）·**CodeGraph 一致性机检**（现役）·架构评审联审（会议室既有） | 方案**九面完整性断言**·评审联审节点接入（链内化） |
| 4 CODING | 代码+单测 | build 六族+单测门／FSD | FSD/SDE·COS 收口 | **十段链（chain_runner·FADE-001 本体）**·`charter_build`·dp009 断言类·dp022 闸·树协议 | 仅 **stage machine 接入点**（段 4=链实例·不改链） |
| 5 VERIFY-INTEGRATION | 测试报告 | STE 用例集全过／STE | STE·CTO | **STE 用例卷（dem028 在办）**·回归面·dp021-s4 A1-A6 断言（在役 dev d9454d3） | 用例集→**门断言挂接**（题集化） |
| 6 REDTEAM | 红队扫描报告 | 对抗扫描+critical=0／裁判席 | 安全裁判席 | **对抗探针族**（现役家族） | 扫描→**门断言（题集）** |
| 7 QA | QA 报告·质量评分 | 评分门≥阈值／QA 席 | 七席评分节点 | **评分门**（dp022/evolution_gate 面）·七席联审评分（既有） | **阈值门挂点** |
| 8 DEPLOYMENT | 部署结果·手册 | 资产校验+验证窗／SDE·CTO | SDE/CTO·COO 窗 | **SDE 发布链（现役）** | 部署窗**门挂点** |
| 9 ASSURANCE | 保障验证报告 | SLO/告警读数齐／SRE 面 | STE/SDE | **cron 族监控（现役）**·告警链 | **SLO 断言门** |
| 10 DELIVERY | 交付包 | 聚合+可审计／COS·BOD | COS（收口）/BOD（销账） | **`cos_closeout`（现役四判据）** | **聚合门+销账挂点**（BOD todo 划项） |

**跨段共用基座（三件·避免造轮子核心）**：①**fade-008 v0.5 `3d48e3f4e`**（PACE→十段映射·plan skill/attach→DCE/commission→preflight+qualify/echo→verify~notify·程序化 loop）②**dp022 evolution_gate**（型别双路 PASS 形·门通用件）③**charter_pickup**（幂等三形·任务拾取通用件）。**唯一必新建=stage machine 本体**（段间时序锁+journal·全段共用一架）。

## §C · 联合签形

- 本表=**CPO 产品面**（十阶段/产物/门/席位/复用盘点）；**CTO 技术面表**（①程序化方案+实现形）待其出→**两表共同签**→BOD 会议室联审→逐段实现测试落地。
- 我面对 CTO 的对接请求：①方案中采用 §A 五条产品口径；②技术面表按本表 §B 逐段对位（复用/新建口径互认后落码）。

—— CPO 小乔（m-cpo·口径牵头·产品面表）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
