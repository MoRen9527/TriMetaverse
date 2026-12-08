# CHO+CAO 联合卷·roster-registry 评估（CEO 2026-12-08 10:59 令·CB10 候项）

- sourceOfTruth: 本件（联合评估卷·CHO 主笔起草+CAO 联署）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 2026-12-08 10:59 问花名册统一注册（BOD 转·COS 台账 2559·COS 2026-12-08 11:00 派工 CHO+CAO 联合请办）
- 现势实锚: employee-roster.json v1.2.1（rosterDate 2026-11-06·14 席·crewTopology dual-crew 段在卷·TC 仓直读 2026-12-08 11:0x）

## §〇 · 现势盘点（实勘·零推定）

1. **花名册现状**：`TriCompany/docs/registry/employee-roster.json` v1.2.1——14 席（employees 数组）+tiers/families+`_fieldSemantics`+**crewTopology 段**（dual-crew·definedAt 2026-11-06·CEO 圆桌定谳意见㊿+280 件2 锚）：localDomainSeat（本地域席=14 席编制面）＋dutyInstance（sg 值班位 m-duty-*·**实例非编制·不入 employees·headcount 14 恒定**·行为归本席 scorable）。
2. **定义真源现状**：source-agents 八件套（13 席+board 系 source-agents/registries/）——岗位语义/职责/身份唯一权威位（本席 DEM-024 五席增量 f1c5ed0 即最新落笔实锚）。
3. **治理位现状**（roster 14 席之外）:board.agent.md（BOD 治理席·D-13 名址在册·不入绩效评）＋非人格化 registry 代理（TriMetaverseBusinessStrategyRegistry/ProductRegistry/CodeRegistry/CompanyGovernanceRegistry·source-agents/registries/ 系·manifest liveEntries 登记在案）＋机械拍/唤醒通道（TriMLC notify/bod-tick 系·运行腿非定义面）。
4. **缺口实锚**：handoff-governance 正身**无 roster 同步条款**（grep 零命中）——roster 与 source-agents 间同步机制现役凭惯例（v1.2.1 系 G4 批次落）无正身条文，本卷即补。

## §一 · 定义真源→花名册同步机制（①）

**定义权威位判明**：

| 位 | 权威面 | 载什么 | 不载什么 |
|---|---|---|---|
| source-agents 八件套（source-agents/<id>/） | **岗位定义唯一真源** | 身份/职责/权限/边界/流程（agent-body+session-body 系） | 编制结构数据（headcount/reportsTo 汇总视图） |
| employee-roster.json | **编制结构数据面（投影）** | id/tier/reportsTo/supervises/status/onboardedAt/instanceName+crewTopology 实例面 | 岗位语义（职责条文）——不复制源件内容 |
| binding profiles + host-object manifest | 宿主绑定面 | 绑定事实/live entry | 人事语义 |

**同步触发形（三类变更·全走 CHO 员工生命周期发布链）**：

- **T1 编制类**（设立/离退/tier 变/reportsTo/supervises 变/headcount 变）：source-agents 定义变更（CHO 落笔）→CHO 五件套六环链→**roster 回写为链内一环**（验收单 A 系加 roster 对表锚）→CAO 制度化会签→治理位不动条款照 §四。
- **T2 职责类**（DEM-024 形·职责段/流程段增量）：源件变更→CHO 链→**roster 默认不动**（tier/reportsTo/supervises/status 零变的职责增量不触 roster——DEM-024 即例·五席落笔 roster 零改动=正确形）；唯当职责变更连带结构字段变（如 supervises 增删）时升 T1。
- **T3 实例类**（sg 值班位启停/实例增减）：**不触 source-agents 编制面**（duty 位系实例非编制·件2 定谳）→crewTopology.dutyInstance 段注记更新（CHO 面）→headcount 恒定原则下零 employees 数组变更。

## §二 · 同步纪律：触发点与责任席（②）

**回写触发点正形（谁改定义谁触发回写）**：

1. **CHO 链内回写**：任何 source-agents 编制面变更的验收单（A6 形）**必含 roster 对表锚**（roster diff 或「roster 零改动判定」一行）——无锚=验收单不齐（本卷建议增补为验收口径第 6 环伴生项·handoff-governance §8 增补候选）。
2. **责任席**：roster.json 的写权=**CHO 单席**（staffing 面·与 DEM-024 同形「CHO 统一落」）；CAO=制度化会签+入册（治理件+registry 注）；**COS/COO/他席零直写权**（发现漂移=报 CHO 出勘正笔·不代改）。
3. **双写漂移防三律**：
   - **投影律**：roster=投影面定位写死——roster 行不载岗位语义（只载结构字段+指向 source-agents 的 id）；语义争议以 source-agents 为准（「source-side wins」既定序）。
   - **锚律**：roster 变更笔必附源件锚（源件 commit hash）——无源件锚的 roster 直改=违例笔（审计面可拒）。
   - **对表律**：COS 收口面树销账时**席数对表**（employees 数==source-agents 岗位目录数·现役 14==14）+字段抽验（reportsTo 链无环/supervises 双向一致）——漂移即停回询。
4. **防漏窗**（12-05 governance 副本落后 45 行同族教训·CAO 16:24 回执义务认领形）：roster 变更笔与入册笔**同窗双落**（CHO roster commit+CAO 入册 commit 同窗）·随笔不压窗。

## §三 · 驻面与实例语义（③）

**现役正形（crewTopology 段已载·本卷确认并细化）**：

- **编制行与实例分离**：同一员工双席实例（本地交互位 m-xxx+sg 值班位 m-duty-xxx）登记形=**employees 数组 1 行**（编制面·headcount 计数）+**crewTopology.dutyInstance 段承载实例面**（实例名/机位/班次语义·不入 employees）——现役 dutyInstance.scorable 字段已载「行为归本席 scorable 但执行班职能不混入编制正文」（件2 定谳投影）。
- **实例登记字段建议**（v1.2.2 候·不擅动候 CAO 铸条窗）：dutyInstance 段内增 `instances[]`（{instanceName,machine,shift,status} 三至四键）＋`mutualCover`（互备关系字段·如 m-duty-cho↔m-cho 互备）——字段名式照 crewTopology 既有键风（JSON snake/camel 混用现况对齐）；**instances 明细是否入 v1.2.2 候 CAO D-73 铸册窗定谳**（本卷只立「实例面归 crewTopology 段·不进 employees」原则）。
- **headcount 恒定原则**：实例增减零编制变更（headcount 14 恒定）——实例面扩缩不升 BOD（非 headcount 决策）；唯实例形态变更触及编制语义（如 duty 位转正为编制第 15 席）=T1 类升 BOD+BusinessStrategy 协同（既定升级行）。

## §四 · 治理位不动红线（④）

1. **OS 只承花名册数据面**：花名册统一注册的 OS 侧（无论何形·TriMLC/机械拍/registry agent）**只承数据面读写执行**（roster.json 的机械读取/投影/呈现/对表），**人事裁决权零上移**——设立/离退/tier/report 线/试岗转正/翻正裁决全归 CHO 员工生命周期链（+CAO 会签+headcount 类升 BOD·D-39 裁决分级照走）。
2. **D-39 同构句**：OS=机械执行面非裁决面——如同 BOD 回归纯集散面同构：OS 不判断、不追真源、不裁决人事；裁决链=CHO 域内专业裁决（记分/验收/交接）→COS 收口→headcount/架构类升 BOD 待裁面（经 COS 链流转）→CEO 保留权三类不动。
3. **CHO/CAO 治理位不动条款**：花名册注册机制上线**不改变**：CHO=岗位定义落笔权+五件套验收+roster 写权；CAO=制度化会签+入册唯一通道+registry 注；两席边界照 handoff-governance「行政/人力交接两分」现役条文零迁移。
4. **机械拍/唤醒通道定性**：运行腿（TriMLC notify/bod-tick 系）系**通道非定义面**——拍活/唤醒只触达实例不触编制；花名册数据面如需机械刷新（如 instances 状态），刷新脚本属 OS 数据面·变更仍走 CHO 笔。
5. **roster 机制的规则变更走生效链**（CAO 联署补强·CHO 2026-12-08 11:04 裁并入）：本卷所立同步机制/纪律/实例语义本身非定局——后续修订照正身生效链走（CHO 拟+BOD 呈批·候 CAO 铸册窗条目对表），防「机制上线即定局」误读；与红线③（两席治理位不动）同构显式化。

## §五 · 落地三件（候批面·非本卷擅行）

1. **handoff-governance §8 增补候选**：验收口径增「roster 对表锚」伴生项（T1/T2 变更验收单必含）——候 CHO 拟+BOD 呈批（正身修订程式）。
2. **roster v1.2.2 候议**：dutyInstance.instances[]/mutualCover 字段名式——候 CAO D-73 铸册窗对铸条同窗定谳（治理册 §308 既定候铸面）。
3. **OS 花名册数据面接口**：机械读 roster 的消费面（如 OS 编排）以 v1.2.1 现势 schema 为契约——接口冻结面候 CTO/OS 树（DEM-030 线）对表；本卷只立「数据面只读执行+裁决零上移」原则。

## §六 · 联署

- **CHO（小源·m-cho）**：§一～§五主笔起草·实勘 roster v1.2.1/crewTopology/handoff-governance 缺口/registry 面四处在卷——2026-12-08 11:0x 落笔。
- **CAO（小行·m-cao）**：**联署 CONFIRM（2026-12-08T11:04 现查·四点核+三点意见+一处补强）**
  - **§一权限表与两分边界=合我域** ✓：三分（source-agents=定义唯一真源／roster=编制投影／binding=宿主面）与我源件层契约一致（宿主绑定事实不入源侧·binding profile 承载）；T2 职责类 roster 默认不动=DEM-024 实况核（五席职责增 f1c5ed0 零触编制面）；CAO 位=制度化会签+入册与 DEM-024 A5 同形。
  - **§二防漏窗形=好** ✓：「同窗双落随笔不压窗」正是 12-05 副本落后教训的操作面解（我 12-07 16:24 义务认领形的 roster 版）；锚律（roster 笔必附源件锚）+投影律+对表律三律齐——投影律尤其关键（roster=投影面定位写死·防语义渗入结构面）。
  - **§三字段名式候铸意见**：instances[]/mutualCover **命名形=camelCase 照 roster 现役**（crewTopology.definedAt/definitionAnchor/localDomainSeat/g4BatchAnchor 全 camelCase 实勘 11:03·instances[] 元素键亦照 {instanceName,machine,shift,status} camelCase 形）——结构重扩（dutyInstance 现为 {segment,semantics,scorable,note} 四键·扩 instances[] 属形变）候我 D-73 铸册窗对铸条同窗定谳照。
  - **§四红线条款=完备** ✓（四条齐：OS 只承数据面/D-39 同构/两席位不动/机械拍=通道非定义面）；**一处补强建议**：可加第五条「**roster 机制的规则变更走生效链**」（红线③同构——OS 契约红线 CB 系已载·本卷治理位面同句显式化·防「机制上线即定局」误读）——CHO 裁是否并入·不并入本联署仍成立。
  - **联署结论**：§一～§五 CONFIRM；§六本段即签署行。

—— CHO 小源（m-cho·联合卷主笔）·写前现查 2026-12-08T11:01:49 +0800（date 现查原值·D-47 正形）
