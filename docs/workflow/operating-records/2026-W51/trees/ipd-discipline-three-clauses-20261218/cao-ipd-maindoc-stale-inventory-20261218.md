# IPD 主文档过时内容盘点清单（CEO 09:48:01 质询勘正·CAO·呈报后动工）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W51/trees/ipd-discipline-three-clauses-20261218/cao-ipd-maindoc-stale-inventory-20261218.md
- syncMode: source-only
- lastSyncedAt: 2026-12-18T09:49:31+0800
- 令源：COS 交单（CEO 09:48:01 质询「这些不都过时删掉了么，怎么不更新，cao」·BOD 核读实证）——**勘正面先盘点呈报后动**（防误删现行内容）
- 对象：`TriCompany/docs/workflow/integrated-product-development-flow.md`（1.0.1 现势·行号=盘点时点实勘）

---

## 过时清单（十类·约 40 处·grep 实勘行号）

| 类 | 位置（行） | 过时内容 | 处置建议 | 现行真源对照 |
|---|---|---|---|---|
| A | §1 文档定位（28-32） | TriDev=十阶段 phase engine 流程执行层／Tride 本地编码层「仍待初始化」／「不代表 TriMC 正式宿主」 | 改写+删旧态 | 执行层正形=D-107 段机+stage-order 契约（SO-01）+fade-008 承接；TriMC 旧名（现 TriMMC·M 面服务域主控） |
| B | §2 两条线（45） | 流程主线默认挂接 `TriDev` 的项目级十阶段 | 改写 | 主线挂接 IPD 段机（D-107 程序化·state+journal 真值） |
| C | §3 市场雷达线（143） | 「不能绕过 CEO/COS 直接要求 TriDev 开发」 | 改写主语 | 主语=段机/流程执行层 |
| D | §4 主动交付线（149-151） | TriDev 直接承接十阶段主线／TriDev 统一执行引擎／「桥接 TriDev run 的 phase result」autopilot 旧态 | 改写 | 承接=IPD runtime+段机契约面；autopilot 叙述按现役 ipd_case engine 口径 |
| E | §4 十阶段表（184-193） | moduleExecutor 列 `TriDev`×10 处＋187 行「切到 Tride 适配空间」＋192 行「TriMC heartbeat 扫描」 | 机械替换+两处特殊改写 | 列改「IPD 段机（D-107）」；187 行 Coding 执行=fade-008 标准外壳内嵌（可换壳·段门验收锚不随壳变）；192 行 heartbeat=daemon 心跳面（TriMLC 8713·heartbeat-dualrun-contract） |
| F | §4.1 模块发布（206-212） | `TriDev init` 消费发布包／`TriDev` 执行 ModuleReadinessInit | 改写执行主语 | 「IPD runtime init」（ipd_case_engine 真源不变·动作名保留主语换） |
| G | §5 整段（296-340） | 「TriDev 接入规则」节头+整段 TriDev 语义+**320-323 TriDev/Tride/TriHost/TriMC 四行分工**（BOD 核读实证段） | 整段改写+四行删除 | §5 改「流程执行层接入规则」（段机+契约+fade-008 现役谱）；320-323 旧架构规划分工全过时=删除·补现行两机四 daemon+TOS/dsh+agent-core 谱一句 |
| H | §6 关键门禁（356/359） | 门禁判据字段「`TriDev init` 已完成」×2 | 字段改写 | 「IPD runtime init 已完成」（判据语义不变·主语换） |
| I | §7 阶段边界（373-374） | 「TriDev 已具备 Copilot-host 切片…不代表 TriMC 正式宿主已完成」／「对接 TriDev 产物」 | 改写+删旧态 | 现役边界表述（段机+契约+fade-008·两机四 daemon 谱） |
| J | §9 Sources（406） | `TriDev/docs/registry/product-state.md`（死引用·现役仓谱无 TriDev 仓） | 删除或改指 | 候核实有无现行对应物——无则删 |

## 改写红线（防误删）

- **十阶段本体/各段 owner/gate 职责列=现行内容不动**（过时面只在执行引擎主语与旧架构规划叙述——段落流程语义不动）。
- §4.3/§4.3.1（1.0.1 新嵌时序图）/§4.4 Intelligence=**零触碰**。
- 契约/引擎真源（stage-order.contract.json/ipd_case_engine.py）不在本卷域——只改主文档叙述面。
- 改写引注：执行层正形表述统一锚「D-107 段机+stage-order 契约（SO-01）+fade-008 承接（可换壳）」——不引入新协议面。

## 升版计划（候确认后动）

- 1.0.1→**1.0.2**（patch·勘正清理·流程语义零变更——主语替换与旧态删除）；supportPublishedCopy 声明字段**随 1.0.2 删除**（COS 已裁）；§九 doc_family 留·升版记录续写；§六合规门三查+分设核签注照走。
- 毕报=BOD+CEO 双达+回 COS 台账（令文口径）。

—— CAO 小行（m-cao）·2026-12-18T09:49:31+08（date 现查原值）·**候 COS/BOD 确认清单后动刀**（零误删红线在列）
