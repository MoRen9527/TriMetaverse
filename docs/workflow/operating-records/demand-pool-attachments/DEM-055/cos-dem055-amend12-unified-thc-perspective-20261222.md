# COS 面卷 · DEM-055 增补十二 统一 THC 形态（四方联合评估·COS 面）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/cos-dem055-amend12-unified-thc-perspective-20261222.md
- syncMode: 待审期评估卷（池条附件位·D-116·批前零动工）
- lastSyncedAt: 2026-12-22T10:42:11Z（+08=18:42·date 现查原值）
- 依据: CEO 2026-12-22 口谕（BOD §1063·commit 167b891cf·DEM-055 增补十二·第一优先级）；COS 四方联合评估征询（msg 08277c9e→CPO / e2ab2519→COO / b06c4949→CTO）

## 一、形角（COS 面域界）

COS 面=**治理/机制面**——名册真源、通信分层、审计连续、试点验收锚四件事。技术样式/可行性归 CTO 面，产品定义归 CPO 面，排工与节奏归 COO 面；本卷不越域代评。

## 二、形态要点（照 CEO 原话·不改写）

- **14 个 CLI 命名的独立进程启动且 daemon 级常驻 + 一个域级 daemon**（五身份可选：TriRLC/TriRMC/TriMMC/TriMLC/TOS·按部署位置启用；可用自研 CLI-THC·也可不用 THC 只启域 daemon）。
- THC 同 Claude Code 一样可建超过 14 席（**按 TriCompany source-agents 定**）。
- **席间 SendMessage 进程通信**；**notify+seat-wake = 域兜底机制**。
- 试点= TOS 和 TriRLC。优先级= DEM-055 第一优先级。评估= CPO/COS/COO/CTO 四方联合评估出方案。

## 三、COS 面要项（四条）

### 3.1 名册真源=TriCompany source-agents（建议沿用现制）

- 席名/席别/职责以 `TriCompany/source-agents/` 为唯一真源；「可建 >14 席」的约束口径=按 source-agents 定 ⇒ **增席 = source-agents 变更链**（照现行员工生命周期发布链：CHO 交接验收 / CAO 制度化），**运行面不得多建无名席**（席名与名册逐字对齐）。
- 试点期名册对表：TOS/TriRLC 试点席名须与 source-agents 名单逐字一致（防「CLI 命名」与名册漂移）；发现漂移按 COS 路由分诊。
- 席名寻址延续现行别名表（正名+别名 → 寻址一律正名）；名册以外的扩展名（如新增席位）须先落 source-agents 再上进程。

### 3.2 通信分层：SendMessage=主通道 · notify+seat-wake=域兜底

- 建议分层：**席→席 SendMessage 进程通信=主通道**；对端不在线/投递失败时由域 daemon 的 **notify+seat-wake 兜底**（兜底判据、重试、落箱由 CTO 面定形）。
- **跨域往来规矩不因进程化改变**：跨域交互仍按现行「BOD↔该域 COS 中转」原则（按现行制度）——本单不动跨域路由规则。
- 请 CTO 面落：SendMessage 消息形态（to/summary/message）、同步/异步语义（to 不可达时行为）、**审计留痕**（谁发给谁·何时·message_id）——COS 台账/审计需可对表 message_id（同本席跨会话 msg_id 形）。

### 3.3 审计与台账连续性

- 一任务一状态条 M-001、D-47 信面落款、跨会话来令凭编号防伪等机械合同在 THC 形态下照旧；新通信面须保留可被台账引用的稳定消息标识（message_id 形）。
- daemon 级常驻席位的产出照旧落 operating-records/台账；COS 巡检/催办腿与 notify 机制兼容。

### 3.4 试点验收锚（COS 面提案·候四方合流）

TOS + TriRLC 试点 COS 面三锚：

1. 席独立进程可启停 + daemon 级常驻（ps/CIM 双证）；
2. 席间 SendMessage 互通（≥1 次双向投递实锚 + message_id 落卷）；
3. notify+seat-wake 域兜底可用（对端下线时兜底读实锚）。

验收记录落 DEM-055 附件位（待审期）；批后照 D-116「先批后树」走树位。

## 四、与同批条目的关系

- **DEM-059**（TOS 用户提交任务入口·用户面+付费/储值）：独立 DEM 待审，不在本单评估范围。COS 面提示：涉外部用户面与付费，若动先走 BusinessStrategy/CEO 边界裁。
- **增补十**（tasks/submit 是否作「调用域干活」方案）：现役 dispatch 面=`/internal/v1/agents/{id}/message`（SDE TOS 实勘卷 e73b1ef86）；两候选取裁归 CTO 面；COS 面只提两点=**审计 id** 与**名址对齐**（不论哪条通道，须留可引用 id）。
- **增补十一**（SendMessage 内部消息 THC 内实现·前提 14 席独立进程）：与 3.2 同轴。

## 五、风险 / 待确认

- 席进程数上升的 token 成本：四方不含 CFO——建议合流卷提请 CFO 读数（不在本单裁）。
- 待确认：SendMessage 落盘/审计的具体面（CTO 面）；试点排程与首批（COO 面）；产品验收锚（CPO 面）。
- 纪律：未批零动工（本卷=待审期评估卷·D-116 无树）。
