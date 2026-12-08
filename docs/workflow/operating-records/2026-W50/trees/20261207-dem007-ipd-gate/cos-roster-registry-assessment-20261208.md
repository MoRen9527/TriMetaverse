# roster-registry 花名册契约评估卷（COS 主笔编译·CEO 10:59 令·CB10 候项·候批）

- sourceOfTruth: 本卷（评估卷·候裁面——成文候 CEO 批后才入施工）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源链: CEO 10:59 问「TriCompany OS 是否管都有谁·14 席+非人格化统一注册·不出现多人少人」（BOD 11:00 转·台账 2559）→COS 派工 11:00（CTO/CPO/CHO+CAO·12:00 时限）→三卷齐 11:02-11:04（全提前时限）→本卷主笔编译。
- 三席卷: cpo-roster-registry-20261208.md（2aca25cde·产品面）／cto-roster-registry-20261208.md（f2e14b395·落位+探活+对账+清理）／cho-cao-roster-registry-20261208.md（9cb4ca9fb→d1ccf1871→616ce46e9 联署终态·人事真源对齐）。

## §R-〇 · 现势盘点（实勘·零推定·三卷合流）

- **花名册现役**＝employee-roster.json v1.2.1（14 席·crewTopology dual-crew 段在卷·TC 仓）；**定义真源**＝source-agents 八件套（岗位语义唯一权威位）；**缺口实锚**＝handoff-governance 无 roster 同步条款（grep 零命中·同步凭惯例无正身）＋**运行态无统一真源**（本地 sessions／sg tmux+FleetView／TCOS executor 三处各记——CEO 问的正身即此）。
- 编制 1 行+实例分离现形＝crewTopology 已载（dutyInstance=实例非编制·headcount 14 恒定·件2 定谳投影）。

## §R-一 · schema 草案（问①·契约与状态分离形·CTO 形+CPO 产品面合流）

- **双层落位（CTO）**：`roster-registry.contract.json`（契约形·N1 同形六字段）＋`src/os/state/roster.jsonl`（活投影·八字段形：id/kind/**探针席合法条目**/lifecycle 四态（registered→alive→stale→retired）/anchors（commit 形）/驻面/实例计数/供给轨道）。
- **EmployeeRecord 九字段现役实勘（CPO）**＋产品面补四：别名表（正名唯一挂卡——消「假多人」）／驻面机位键／活死态徽标（**idle≠死**）／实例计数。
- **实例面（CHO/CAO）**：dutyInstance 段增 `instances[]`（{instanceName,machine,shift,status}·camelCase 照现役键风）＋`mutualCover` 互备字段——**候 CAO D-73 铸册窗同窗定谳**（本卷只立「实例面归 crewTopology·不进 employees」原则）。
- **kind 枚举**：persona（13 席）/board（BOD 治理席·D-13）/registry-agent（非人格化代理·manifest liveEntries 对表）/probe（机械拍·合法条目防误报）——「都有谁」一字段全录。

## §R-二 · 同步机制（问②·CHO/CAO 联合卷照录效力）

- **三权威位**：source-agents=岗位定义唯一真源／roster.json=编制结构投影（CHO 单席写权）／OS roster.jsonl=运行态活投影（机械刷新）——CHO/CAO 治理位不动。
- **三类触发**：T1 编制类（设立/离退/结构变→CHO 六环链·**roster 回写为链内一环**·验收单必含 roster 对表锚）／T2 职责类（DEM-024 形·roster 默认不动·唯结构字段连变升 T1）／T3 实例类（sg 值班位启停·零编制变更·crewTopology 注记更新）。
- **双写漂移防三律**：投影律（roster 不载语义·source-side wins）／锚律（roster 笔必附源件 commit 锚·无锚=违例笔）／对表律（COS 树销账时席数对表 14==14+reportsTo 链无环抽验·漂移即停回询）。
- **防漏窗**：roster 变更笔+CAO 入册笔**同窗双落随笔不压窗**（12-05 副本落后教训操作面解）。

## §R-三 · 四域对账形（问③·CTO 形+CPO 防错判据合流）

- **对账机械形**：宿主级拍（宪法照守·独立于 daemon 存活）三源拉取（sg tmux／本地 sessions／TCOS executor GET）→与 OS roster 活投影 diff→**三态列报**（在册在活/在册死/野实例）。
- **派工前只读校验点**：名在+alive 才派·**禁盲派死席**（消费面=CB7 树注册表开工门禁伴生+COS 投递正形+COO 排工）。
- **鬼席清理五步正形**：列报不杀→活体复核→席裁→claude rm 按 short id 禁按名→落账；**红线：OS 零自动杀权限**（清理永远席令+机械执行）。
- **四型差值告警（CPO）**：多人／少人／错编野实例／假活僵尸——告警具名到实例 id·异常置顶（CEO 三秒读数形）。

## §R-四 · 与 CB7 树注册表／C 态 SDK 衔接（问④·COS 面）

- **CB7 衔接**：树开工门禁（cos_open_anchor 查）增伴生校验位=树 face 目标席 roster 校验（名在+alive）——「禁盲派死席」在树协议首节点落位。
- **C 态 SDK 衔接（N5/N6）**：BOD executor 注册（employeeId=bod·N5 形）=roster kind=board 的运行实例回写源之一；SDK 常驻切换（N6 按席渐进·session id 不变）=实例态流转（alive 态续·零 roster 编制面变更）——roster 对 executor 注册表=三源对账两源合一候选（TCOS executor GET 面）。
- **与 CB1 探活衔接**：roster 探活三形分层（L1 心跳=LP-02 直用/L3 落卷时距=LP-01 直用/L2 注册对表=主判形）——零新原语·全复用批 1 契约。

## §R-五 · 迁移批序建议（问⑤·候裁）

- **量级**：1.5-2 天（CTO 判）·依赖全齐（CB1/CB2 已落直用+四域 GET 面·TriMMC 勘修并行不阻）·与 N2-N6 正交。
- **建议形：独立 CB10·随批 2 同窗开工**——批 2（拍面统一）的宿主级拍原语正是三源对账的承载位（一次挂拍双用：断链判+roster 对账）·影子期照守（030 纪律 3·双轨对照零事故再切主）。
- 序内位：批 2 主件（拍面）→CB10 伴生（roster 契约+活投影+对账 job）→批 3 观察批前完成影子窗。

## §R-六 · 治理位红线（CHO/CAO 联合卷 §四 五条·全文照录效力）

OS 只承花名册数据面（人事裁决权零上移）／D-39 同构句（OS=机械执行面非裁决面）／CHO/CAO 治理位不动条款／机械拍=通道非定义面／**roster 机制的规则变更走生效链**（防「机制上线即定局」·CAO 补强裁并入）。

## §R-七 · 落地三件（候批面·非擅行·CHO/CAO 卷 §五 照录）

1. handoff-governance §8 增补候选：验收口径增「roster 对表锚」伴生项（候 CHO 拟+BOD 呈批正身修订程式）。
2. roster v1.2.2 候议：dutyInstance.instances[]/mutualCover 字段（候 CAO D-73 铸册窗同窗定谳）。
3. OS 花名册数据面接口：以 v1.2.1 现势 schema 为契约冻结面（候 CTO/OS 树对表·本卷只立数据面只读+裁决零上移原则）。

## §R-八 · 大白话摘要（呈 BOD 转 CEO）

一句话：**给全公司装一本「总花名册」——谁在册、谁活着、谁在哪个机位干活，OS 一查即得；人事决定权一分不动，全留 CHO/CAO/BOD/CEO 现役链。**

1. 现状是「三本账各记各的」：本地会话表、sg 值班表、TCOS 执行器表——您问的「多人少人」正是三本账对不上的缝隙。评估方案＝OS 侧立一本统一花名册（契约+活投影双层），机械拍定时三源对账，差值告警具名到实例。
2. 四型错账都能抓：多出来的（野实例）、少了的（少人）、挂错编制的（错编）、看着活着其实死的（假活僵尸——今晨 cron 连败同族）。发现鬼席走五步清理，**OS 只列报绝不自动杀**——清理永远由席下令机械执行。
3. 同步纪律三条铁律：花名册只是投影（岗位语义以 source-agents 为准）、每笔变更必附源件锚、树销账时席数对表（14==14）漂移即停。CHO 单席写权+CAO 会签+同窗双落，治理位零变动。
4. 与今早批 1 无缝衔接：探活直接复用断链判契约（零新原语）、树开工门禁加「目标席必须在册且活着」校验——「禁盲派死席」。
5. 量级 1.5-2 天·依赖全齐·建议作 CB10 随批 2 同窗开工（一套机械拍双用）·影子期照守。**候您裁**：①CB10 独立立项随批 2 同窗认可否②落地三件（handoff 增补/v1.2.2 字段/接口冻结）候批序认可否。

## §R-九 · 变更记录

- 2026-12-08 11:0x v1.0（COS 主笔编译）：三卷合流（CPO 2aca25cde/CTO f2e14b395/CHO+CAO 616ce46e9 终态·全提前 12:00 时限）——五问全答+衔接面+批序建议+大白话。候 BOD 转 CEO 裁（CB10 立项+落地三件候批序）。
