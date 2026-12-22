# COS 面规划卷 · 总调度编排 + 各域管理 细化（CEO 2026-12-22 晚令·COS 制度流转面）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/cos-dem055-refinement-orchestration-domain-mgmt-20261222.md
- syncMode: 待审期规划卷（池条附件位·D-116·批前零动工）
- lastSyncedAt: 2026-12-22T11:47:58Z（+08=19:47·date 现查原值）
- 依据: CEO 2026-12-22 晚口谕（BOD 转办）「不急，把总调度编排具体内容和流程还有各域的管理也细化出来，让四席给规划和意见」；COS 流转 msg e1d39eb6(CPO)/23b8bf61(COO)/2e9c5c42(CTO)；台账 82377fc67
- 域界: COS 面=**制度流转面**（制度流程如何映射总调度编排·记录/呈批/催办/台账/审计锚边界）；技术形归 CTO·产品定义归 CPO·经营排程归 COO
- 前置: 增补十三（9feb55882）总编排新定 + 增补十四（d8fcd9f8c）+ 增补十五（6eb67b989）+ 合流 v3（5f8e45e20·批暂缓）

## 一 · 承令

CEO 对 v3 定稿呈批回「**不急**」→ 批暂缓（批前零动工 D-116 不变），先做本细化件：**总调度编排（具体内容+流程）** 与 **各域管理**。四席各按域出规划与意见，COS 收口合卷呈 CEO。

## 二 · 总调度编排（COS 制度流转面）

### 2.1 管什么（职责与对象·COS 读法）

- 增补十三定义：**全公司制度流程调度总流程层**（IPD、FADE 等未来归总编排）· 物理承载=TOS · internal/v1/agent、tasks/submit 等归入。
- COS 制度流转面读法：总编排管「**一件事按什么制度流程走、走到哪一步、过哪道门**」——对象=制度流程实例（一个 DEM 的评审→批→树→派工→收口→销账；一个 FADE 节点的流转等）；
- **COS 的制度流程样例（供总编排承接的流程清单候选）**：DEM 评审流 / 董事会令流转（BOD→COS 呈批·记录·转发 → COO 排工 → 执行 → 收口）/ 树协议（建树→执行→销账）/ 联审 / 周平面迁移 / 收口报账。
- **不归总编排**：董事会会议记录与整理、呈批、催办、台账（归 COS 记录中枢）；岗位授权（CHO/CAO）；专业裁决（CPO/CTO 域）。总编排可消费 COS 台账读数，不代行 COS 职能。

### 2.2 入口与执行流程（COS 提议·与现行制度链对表）

- **统一入口**：`tasks/submit` · `/internal/v1/agent` 等「提交一段活」入口 → 归总编排总流程步骤（试点期物理位置不动）。
- **流程七段（COS 制度流转面参照链·与现行 BOD→COS→COO→执行 链对齐）**：

  1. **受理**：入口收到请求 → 生成任务 id（可审计 id）；
  2. **分诊（归属路由）**：按〈公司管理层路由〉分诊（产品/技术/治理/经营/跨域）——归属不明由 COS 分诊标注，不越域代决；
  3. **排程**：COO 排工/派工（D-27 v4·任务书）；总编排读入排程（deadline 形·防双时点）；
  4. **派发**：总编排选域 → 域 daemon（`POST /internal/v1/agents/{employeeId}/message` 现役原语）；
  5. **执行**：域 daemon 本域管理 + 席执行；总编排收 result 帧；
  6. **验收/收口**：CTO 技术验收 / COS 收口（合入证据核+树销账·COS 收口含启、关）· 董事会面呈报；
  7. **销账 / 留痕**：COS 台账（LG 系）销账附验证锚；总编排留调度 journal（task id↔message_id↔状态）。

- **门禁**：树执行门（COS 授权字段必载）· D-116 批前零动工 · D-39 裁决分级——总编排按门禁走，不自设新门。

### 2.3 与各域 daemon 的边界与交接

- **总编排**决定「做什么、给谁、走什么流程」；**域 daemon** 决定「本域怎么认、怎么养席、怎么记活、怎么送信」；**COS** 决定「怎么记、怎么呈、怎么催、怎么对账」。
- 交接原语：总编排 → 域 daemon = `POST /internal/v1/agents/{employeeId}/message`（TOS routes 照旧）+ 8708 `/v1/dispatch`；域 daemon → 总编排 = result 帧 · 状态查询 · metrics。
- **跨域一律经总编排**；**制度上的跨域往来仍照现行「BOD↔该域 COS 中转」原则**（总编排是调度面，不改制度路由）。
- 交接协议必须带**可引用 id**（task id / message_id）——COS 台账才能对表。

### 2.4 调度面承载物

- 物理承载 = **TOS 域**（8708 TCOS·不新增第六种 daemon）。
- COS 面要求承载物含：**调度 journal（append-only·task id/message_id/状态/时间）** 可被 COS 台账按 id 对表；**流程定义表**（哪条制度流程·步骤/门禁/归属席）版本化（谁改谁签）。
- 调度读数（在途/完成/卡住）可被 COS 巡检/催办腿消费（只读）。

## 三 · 各域管理（域 daemon 四维护·COS 制度流转面逐项）

| 项 | 内容（域 daemon） | COS 面要求（接口/边界） |
|---|---|---|
| **本域识别** | 域身份（五域之一）+ roster 对表 | 域名=五域正名（TOS/TriMMC/TriMLC/TriRMC/TriRLC）与 daemon 机位矩阵同名；roster 只读自 source-agents（不得改名册·无名席不上） |
| **席位维护** | seat registry/心跳/起停/重启/re-attach；档位（-n/-p/--daemon/-c） | 席位态（resident/active/states/档位）可读；台账写席态注明档位；增席走 source-agents 变更链（CHO/CAO） |
| **工作维护** | 会话/任务状态·单飞锁·超时·队列 | 工作状态可读（task id↔状态）；产出落 operating-records；COS 收口对表 |
| **通信维护** | SendMessage 投递·message journal·inbox 持久·notify/seat-wake 兜底 | message journal（ts/from/to/summary/message_id/outcome）可读供台账对表；message_id 全链路稳定；兜底（notify+seat-wake）照旧 |

- **域 daemon 边界**：不直接跨域（跨域经总编排）；不做董事会记录/呈批/催办；不改名册；不代裁专业口径。
- **metrics（裁点 4·CTO 定谳 a5fd6a380+r1）**：运行事实量=域 daemon 真源（成本计价归 CFO·在岗判据归 CHO·名册 source-agents 只读）；口径变更向 CTO 提。
- **各域管理 vs COS 流转边界**：域 daemon 出「事实读数」；COS 出「制度记录」（谁批的、什么令、台账行、催办）；两者 id 对表。

## 四 · 卷链与时点

- 增补十三 9feb55882 / 十四 d8fcd9f8c / 十五 6eb67b989 / 合流 v3 5f8e45e20（批暂缓）/ 台账 82377fc67
- 四方规划卷：**COS 本卷**（19:47）·候 CPO/COO/CTO 卷（21:00 前）→ COS 收口合卷 21:30 前呈 BOD→CEO
- 状态：待审期规划卷·批前零动工（D-116）
