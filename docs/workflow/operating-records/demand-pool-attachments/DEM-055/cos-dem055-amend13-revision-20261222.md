# COS 面卷（修订）· DEM-055 增补十二按 CEO 四裁点之裁（增补十三）· 四方联合评估

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/cos-dem055-amend13-revision-20261222.md
- syncMode: 待审期评估卷（池条附件位·D-116·批前零动工）
- lastSyncedAt: 2026-12-22T11:02:27Z（+08=19:02·date 现查原值）
- 依据: CEO 2026-12-22 19:01 口谕（BOD §1066·commit 9feb55882·DEM-055 增补十三）；BOD 转办 msg 48c0934b；COS 四方修订征询（msg 708ece24→CPO / 179c465f→COO / 54fba6fa→CTO）
- 修订对象: cos-dem055-amend12-unified-thc-perspective-20261222.md（8484e71c4·COS 面原卷）

## 一 · 承裁（照 CEO 原话·不改写）

1. **裁点 1 命令行分档**：`-n`=启动即 14 席常驻；`--headless`/`-p`=冷席按需；`--daemon`=守候属性；`--disable thc`=只有域。
2. **裁点 2 试点分工 + 总编排新定**：新加「**总编排**」——internal/v1/agent、tasks/submit 等归入总编排调度总流程；IPD、FADE 等未来都总编排来做（全公司制度流程）；**daemon 负责本域管理**（本域识别、席位维护、工作维护、通信维护等）。试点三域：**TOS**=TOS 域（启用总编排·开域 daemon·关闭 THC）+dsh acp；**TriRMC** 保持（关闭总编排·开域 daemon·关闭 THC）+dsh headless；**TriRLC**=（关闭总编排·启用域 daemon·启用 THC）域+CLI 都自研。
3. **裁点 3**：方案 A 退位；把其中与设计有关有用的提出来（比如拆模块）。
4. **裁点 4**：域 daemon 功能开启还需给 CFO、CHO 等提供各域的成本和人力信息。

## 二 · COS 面按裁修订的要项（治理/机制面）

### 2.1 名册与档位可观测（承裁点 1）

- 席名册真源仍=TriCompany source-agents（不变）；**命令行档位（-n/--headless/-p/--daemon/--disable thc）为席面配置态**——COS 面要求：每席当前档位可被观测/对表（ps 双证 + 名册对表），台账写席态时注明档位。
- 「-n=启动即 14 席常驻」与「--headless/-p=冷席按需」属形态度切换；**档位切换不留无名席**（名册外禁上进程）。
- 「--disable thc=只有域」=合法态（五域可只启域 daemon·照 CEO 原话）。

### 2.2 总编排 vs 域 daemon —— COS 面接口要求（承裁点 2）

- **总编排**=全公司制度流程调度总流程（internal/v1/agent、tasks/submit 等可归入；IPD、FADE 等未来都总编排来做）；**域 daemon**=本域管理（本域识别、席位维护、工作维护、通信维护等）。
- COS 面对总编排的接口要求（不越域裁技术形，只提治理面）：
  - **可审计**：总编排发起的调度/派发须留可引用 id（message_id/任务 id 形），供 COS 台账对表；
  - **与 COS 记录中枢关系照旧**：董事会会议记录/整理、董事会令呈批流转、台账催办归 COS；总编排承接的是**制度流程调度**（IPD/FADE 等），不替代 COS 的记录/呈现职能；
  - **跨域路由照旧**：BOD↔该域 COS 中转原则不动（本单不改）。
- 三域试点分工照 CEO 裁照录：TOS（总编排开·域 daemon 开·THC 关）+dsh acp｜TriRMC 保持（总编排关·域 daemon 开·THC 关）+dsh headless｜TriRLC（总编排关·域 daemon 开·THC 开）域+CLI 自研。

### 2.3 方案 A 退位（承裁点 3）

- 增补二方案 A 退位（记录留档）；「与设计有关有用的提出来（如拆模块）」→ 归 CTO 面提；COS 面只记：**退位条的保留提法须入池留痕**（不静默消失）。

### 2.4 域 daemon 给 CFO/CHO 的成本与人力信息（承裁点 4）

- COS 面治理要项：域 daemon 须能向 CFO/CHO 提供**各域成本与人力信息**——建议信息项清单（候四方合流 v2 细化·CFO/CHO 会签）：
  - **人力面（CHO 面）**：在册席名/席位形态/在岗状态（席在岗率·档位）/任职连续性（席=source-agents 名册）；
  - **成本面（CFO 面）**：席/域 token 消耗、常驻资源占用（RSS 等）、按域/按席分账读数；
  - 口径：信息项字段、采集频率、归属（谁采谁签）——四方合流 v2 列明，**必要时提请 CFO/CHO 面会签**。
- COS 面承诺：台账/审计 journal 可对表（message_id 全链路），为成本/人力信息提供审计锚（不代 CFO/CHO 裁口径）。

## 三 · 验收锚（COS 面修订·三锚+新增）

- ① **名册对表锚**：三域在册席（source-agents）逐字一致·一席一进程可数·档位可观测（ps/CIM 双证）；
- ② **主通道锚**：席间 SendMessage 双向实锚 + message_id 落卷；
- ③ **兜底锚**：notify+seat-wake 域兜底实锚（对端下线场景）；
- ④ **新增（裁点 4）**：域 daemon 成本/人力信息可读实锚（供 CFO/CHO 读）；总编排调度可审计 id 实锚（TOS 试点域）。
- 最小通过线（照 CPO 五锚）：每试点域 ≥2 席双向闭环 + 兜底一次 + 重启自愈一次；目标 14/14（取向）。

## 四 · 卷链 / 时点

- 四方按裁修订：各面修订卷 21:00 (+08) 前落 demand-pool-attachments/DEM-055/ 并回执 COS → COS 21:30 前合流修订版 v2 呈 BOD 承录转呈 CEO。
- 原卷链：COS 8484e71c4 / CPO 261cd244d / COO e40c948c1 / CTO 8210e964c / 合流卷 d16db97b6 / 增补十三 9feb55882。
- 状态：待审期评估卷·批前零动工（D-116）。
