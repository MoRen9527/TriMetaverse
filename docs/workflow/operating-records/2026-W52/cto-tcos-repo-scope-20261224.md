# CTO 技术方案卷 · §1174 TCOS 独立仓定③④（内容迁移范围+在途线接口）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·CTO 技术方案（§1174 候裁③④定形·D-116 正形照守）
- lastSyncedAt: 2026-12-24T03:46:57Z（时刻现查·+08=11:46:57）
- author: CTO 小狄（m-cto）
- 状态: `FORM_DEFINED`（③④定形毕·呈批候 CEO 正式批·COO 排工准备并行）
- 与 §1164 评估卷关系：CEO 方向批「现在建·不等触发窗·charter 触发启用」=**仓壳先立（立仓段零搬迁）+内容候触发窗迁移**——本卷即触发窗迁移清单+在途接口预注（评估卷 §二 charter 要点并入）。

## 三·内容迁移范围（③定形·两段形）

### 立仓段（现在·零搬迁）

- TCOS 仓立壳：README+charter（§1164 评估卷 §二要点并入：触发条件/仓形/域职责）+目录骨架（orchestration/flow-registry/task-ledger/domain-routing 预留位）——**不含任何代码迁移**（现役引用链零动·评估面不动施工面）。
- 定①仓名/定②公开性候 CEO 随批（本卷不裁）。

### 触发窗段（charter 触发启用·迁移清单）

判据照 §1164 评估卷 §二两线齐（文件数线已过〔os 40+〕+接口签名稳定线〔=编排件族双活正身收敛后可验〕）：

| # | 迁移件 | 现役位 | 去向 | 备注 |
|---|---|---|---|---|
| 1 | TriCompany/src/os 面（40+ 文件·TOS 域归所正身） | TriCompany | TCOS/orchestration | §1164 四接口点③正身裁定承接 |
| 2 | TriCompany orchestration-kit 面 | TriCompany | TCOS/orchestration | 增补十六 TOS 域归所 |
| 3 | TriRLC A7 任务账本最小面（task-ledger.ts+orchestration-journal 挂接） | TriRLC | TCOS/task-ledger | 总编排承载件·迁后 TriRLC 消费面 repoint |
| 4 | TriOrchKit 仓活件（与 TOS 域同职责者） | TriOrchKit | TCOS | 死件 archive 退役（§1164 ③终态承接·细勘清单候窗 A 前勘） |

**不迁清单**：thc 命令族+安装器 I 系（TriRLC 控制器域）·keeper legs（运维面）·TriRMC/src/os 11 件（R 面 platform 消费子集·主从同步照 §1164 裁）·TriCompany 公司域面（source-agents/治理面）。

### 与现役仓边界划法

- **TCOS 仓=TOS 域专仓**（总编排/flow registry/task ledger/域路由）。
- TriCompany=公司经营载体+治理面（os 面迁出后保留公司域）·TriRLC=R 面控制器（thc/安装器/席会话）·边界=域职责非仓名惯性。

## 四·迁移与在途线接口（④定形）

### 立仓段接口=零

- **安装器 I 系零接口**：TriRLC 仓施工照役（thc install=控制器域·TCOS 立仓不波及；候裁批 I2/I4 在途照旧·§1169 波 1 TCOS 名面照用）。
- **keeper legs 零接口**：运维面非代码归所（波 2 翻新照 §1172/D-121 防线细则独立线）。
- **orchestration-kit/A7 照役**：立仓段零搬迁=现役面零动——在途线（安装器/055 余运维面）零阻 ✓。

### 触发窗迁移时接口（预注·候窗勘）

- os 面/kit 面迁 TCOS=TriCompany 侧消费面 repoint 全清单（COS 审计基准/引用面·候窗勘）。
- A7 迁 TCOS=TriRLC deliver 链 repoint（thc-execute orchestration-journal 调用面+P3 journal 端点 journalPathFor 数据面）。
- **迁移窗回归门=消费面 repoint 全清单+全量守门+第二宿主冒烟**（抽包族范式照用）。
- TriRMC os 子集同步关系：主形迁 TCOS 后子集随主形版本走（生成/同步关系·主从照 §1164 裁——同步机制候触发窗设计）。

## 五·使用依据

§1174 CEO 方向批（ba003c5e8 草案·现在建 charter 触发启用）· §1164 评估卷（a92b7c0bc+c9f4648a0·§二 charter 要点/四接口点③正身裁/TriOrchKit 终态）· 增补十六（TOS 总编排定形）· 抽包族范式（迁移纪律）· D-116 正形（CEO 正式批后 COO 排工）

## 六·§1176 T3/T4 扩围定形（T1/T2 已毕后补·2026-12-24T10:03:49Z +08=18:03:49）

**T1/T2 已毕**：TCOS 仓建（MoRen9527/TCOS PRIVATE）+ 骨架 root-commit 2c91c7d（README+charter+四预留位·零搬迁·FSD 毕报 dabdb426d）。

### T3 内容迁移/落码路线（055-059 扩围·五 DEM 归属裁）

**总原则**：按域职责切——**总编排/TOS 域面落 TCOS 仓；各域执行体/控制器面不迁（§1174 不迁清单照旧）**。

| DEM | 需求 | TCOS 仓件（落码 TCOS 仓） | 不迁（在别处） |
|---|---|---|---|
| **055 族** | 统一 THC/抽件/总编排 | 总编排面=触发窗段 4 件清单照旧（os 面 40+/orchestration-kit/A7 账本/TriOrchKit 活件） | thc 命令族/安装器（TriRLC 控制器域·§1174 不迁清单） |
| **056** | 收 IPD 进 TOS 调四域执行 | **IPD 调度面代码**（TOS 调四域执行调度/流程状态机·orchestration 目录） | 四域执行体（各域 daemon 本体）·IPD 流程定义文档（治理面） |
| **057** | 统一规划 FADE 实例 | **FADE 实例执行/调度代码面**（属总编排调度面） | FADE 规范/治理文档（TriCompany 治理面） |
| **058** | TriModel 每席模型配置 | **TCOS 消费端**（TCOS 读取每席模型配置的消费代码）·配置真源单源=TriModel 配置层 | TriModel 本体（TriModel 仓）·席位卡真源（TriRLC 席档区） |
| **059** | TOS 用户提交任务入口 | **用户面接口**（提交入口/自动解析/计划/实施编排）+付费储值对接消费端 | 支付/储值账本面（财务面） |

- **落码时点**：各 DEM 自身立项批后按定形落码 TCOS 仓（不预排·D-116）——T3 产出=本路线清单。
- **落码形**：orchestration/ 目录承接 056/057 调度面；flow-registry/ task-ledger/ domain-routing/ 照 charter 四预留位；「消费端」（058/059）=TCOS 仓 interface 层代码。

### T4 真源管理职能落位

- **TCOS 仓=TOS 域真源管理位**（域代码+域文档）：
  1. **模块级 Code Registry**：`TCOS/docs/registry/code-state.md`（各模块 code-state 同族形）归 **CTO 面 owner**（本席 CodeRegistry 经营 owner 照兼）。
  2. **域文档（charter/README/域协议）**：TCOS 仓内（已立）。
  3. **公司级/中央真源不动**：TriCompany docs/engineering + TriMetaverse docs（公司级技术真源/经营记录）——**分层**：公司级=TriCompany/TriMetaverse；模块级=TOS 域→TCOS 仓。
- **变更流程**：TCOS 仓真源变更=同抽包族流水（分件毕报→审形→落卷推验）·分支/PR 形照 github-repo-governance。
- **T4 落地形**：TCOS 仓补 docs/registry/code-state.md 骨架（T4 首件·候 FSD 随单）·CodeRegistry 登记行随（本席面）。
