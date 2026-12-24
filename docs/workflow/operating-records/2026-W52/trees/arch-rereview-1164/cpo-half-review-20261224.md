# §1164 架构重审 · CPO 半边卷（产品/归所视角）

- sourceOfTruth: 本件=CPO 对 §1164 CEO 架构重审令三题的联审半边产出（产品/归所视角）；CTO 技术架构半边另出，合流联审卷经 COS 呈 CEO 候批
- syncMode: 树协议落卷（回报 COS → BOD 承录转呈 CEO）
- lastSyncedAt: 2026-12-24T02:08:09Z（date 现查原值整串粘贴）
- 状态条：水位=低；末次活动时刻=本件签发时刻（transcript mtime 不可得，标注代之）
- 令文锚：§1164 CEO 架构重审令（f4182b012·2026-12-24 10:06·经 BOD 规范表述流转·bod-duty-ledger 承录 2026-12-24T02:06:38Z+08）；路由毕 §1164补（324308c19）

## 〇、总判（三题一纲）

**三题实为一题的三个分岔：「共享底座与编排域归所」。**

现势真问题不是「要不要抽共用」，而是**编排域与共享底座各自没有唯一正身**——本机现勘（2026-12-24）：同族编排件散在 ≥4 个仓：

| 宿主仓 | 编排件族 | 形态 |
|---|---|---|
| TriCompany `src/os/` | 40+ 件全量（capability-router/cost-controller/dispatch-proxy/dispatch-journal/employee-registry/employee-scheduler/task-lifecycle/task-supervisor/seat-registry/relay/·fade001/fade008/ipd workflow/cron-adapter/trilc-executor/server.ts…） | **现役活体**（TCOS 8708 派工链真身） |
| TriRMC `src/os/` | 11 件子集直拷（tsconfig.os.json 含 `src/os/**/*.ts`） | 直拷副本 |
| TriOrchKit `src/` | 编排九件（@tricompany/orchestration-kit 0.1.0·MMC 形基直拷·双侧消费 TriRMC+TriMMC） | 半现役（trilc-executor 零导入方·SDE 勘） |
| TriMMC `src/orchestration/` | TriRLCDispatchExecutor（打 tasks/submit+SSE） | 死拷贝（零导入方·SDE 勘） |

每一次改动都靠直拷同步=漂移源+维护税。**归所第一性原则（产品面）：一能力域一正身仓**——这是 CEO「战略眼光」要解的根子，三个分岔题全部挂在它上面。

## 一、Q1 MC/LC 通用功能提取共用——方向 APPROVE·节奏反对一步到位

### 现势读数

- 两族代差真实：MC 族 TriRMC/TriMMC v0.1.1·node≥18·服务域（河源 8710/sg 8712）；LC 族 TriRLC/TriMLC v0.9.1·node≥20·本地域（本机 8711/8713）。
- 两族已各有共享层且互不相认：LC 族=TriCode（@trimetaverse/tricode 0.2.0-wave3·CORE_VERSION 0.2.1-wave3 双签门·消费方 TriRLC/TriMLC junction+TriModel file:+TOS acp 池）；MC 族=TriOrchKit（九件包·TriRMC/TriMMC 双侧消费）。
- daemon 框架同构但有**行为分野在案**（四 daemon cron addJob 行为分野勿互套·F-3 家族性纪律在册）——直拷件不等于等价件。

### 产品判断

1. **方向同意**：直拷件族（编排件）收益最大风险最小，先抽；同构异版件（daemon 框架族）后抽。
2. **反对「四仓合一」大爆炸**：四面 daemon 分三台机器（本机×2/sg/河源），共用层每升一级=四平面回归面+跨机版本漂移面。MVP 纪律=分波抽取，每波独立可回退。
3. **产品约束三条**（架构方案归 CTO 面，此为产品面红线）：
   - 共用层正身唯一——不再造第三个共享仓，TriCode/TriOrchKit 两层终态必须收敛归一；
   - 盘点产出必须含**行为分野清单**（不是纯代码 diff）——直拷件间的行为差异逐条列明，抽取时逐条裁决「统一取谁」，禁 assume 等价；
   - 每波验收锚=四平面行为等价冒烟（healthz/agent loop/heartbeat/cron 全链）+跨机同版断言+junction/file: 链探针。
4. **死拷贝先退役**：零导入方的 executor 两件（TriOrchKit 一件·TriMMC 一件）不进抽取波，直接退役——重复件留着每一天都是漂移税。

## 二、Q2 TOS 独立仓（总编排归所）——APPROVE 立仓·战略位成立·且「没有内容」被实勘反证

### 现势读数（SDE 实勘卷 sde-tos-thc-survey-20261222·2026-12-22）

TOS 编排域现役内容已在，只是**寄宿在 TriCompany 仓**（`/srv/fleet/TriCompany/src/os/`）：

- TCOS 8708 `POST /v1/dispatch` → DaemonDispatchExecutor → `/internal/v1/agents/{employeeId}/message`；路由表 r-duty→8710·r→8711 隧道·m-duty→8712·m→8713；
- 四入口在役（8708 dispatch API / tcos-dispatch.mjs / dispatchAsync 库函数 / tcos-probe）+ DEM-054 acp 池分支（spawn TriCode r-ink-tui acp dispatch-bridge）+ BOD 单席 THC 入口；
- 机器身份已正名：TOS=39.108.232.105=TriCompany OS 机（12-11 CEO 正名·TCOS 8708 统一调度位端口）。

### 产品判断

1. **立仓同意，战略位成立**：TriCompany 是当前商业实验本体，「编排」就是这家公司的核心产品动作——按概念建模一等实体纪律（命名+可管理+可被指向），编排域理应有自己的正身仓。仓级落点=CEO 说的「大头」。
2. **第一批内容=搬活件，不是从零造**：TriCompany/src/os 全量编排面 + tcos bin 脚本 + journal + 路由表语义迁入 TOS 仓；TriCompany 仓回归「公司经营载体」本位（组织/制度/知识/配置面）。TriOrchKit 活件随编排域归 TOS（或作 TOS 仓内子包）。
3. **边界钉死两条**（防 TOS 变第二个杂物仓）：
   - TOS 仓收**编排引擎/协议/执行器/路由**代码面；**不收组织流程语义**——BOD/COS 流转是流程不是代码，不入仓；
   - 各面 daemon 执行体不迁——执行在 M/R 各面、编排在 TOS（「各面操作直达各面 daemon」原则的仓级投影）。
4. **时序**：立仓 charter 可先行（先例在案：§1165 thc readme B案批·「建仓可先行」CEO 已认可此节奏）；活件搬迁窗口化（现役 8708 服务 BOD/fade001 等链，D-23 窗+每步活体探针）；**评估面不动施工面**照抄本令口径。

### 产品增值

TOS 一等仓成立后，「公司 OS」成为白皮书叙事里可指认的产品模块（公司经营即产品），8708 派工链可对下游（席位/CSO/CFO 消费面）给出稳定的 API 产品面承诺。

## 三、Q3 TriCode 仓解散评估——FREEZE 现阶段解散·改判「终态随 Q1」

### 现势读数

TriCode 不是死仓，是三消费方在役依赖：TriRLC/TriMLC（junction）·TriModel（file:·增补二十二后复杂度收 TriModel 层，TriCode 与其耦合加深）·TOS 在役（acp 池 dispatch-bridge+BOD THC TUI 链）；另有 acp-frame 刚抽包落点（P2.5 三批二 2026-12-24 09:15·packages/acp-frame）+ thc 安装器两批树施工中的依赖底座 + CORE_VERSION 双签治理门（0.2.1-wave3）资产在仓。

### 产品判断

1. **「名不副实」成立，但不等于解散**：TriCode 定位「胶水/共享编排底座」语义已退役（README bridge 注记自认）——这用「定位改版」解决；仓的存废跟 Q1 共享层归一方案走，不独立先行。
2. **裁决树建议**：Q1 裁共享层归一 → TriCode 终态三选一随裁：a. 扩容改位为唯一共享底座仓 / b. 拆包归并后解散 / c. 维持 LC 族层不动。产品面不带预判，取舍随 Q1 证据（CTO 面）定。
3. **若终态=b（解散）前置硬门五条**：每包有名去向（acp-frame→候联审定·r-ink-tui→候定·trimodel-cli→TriModel 语义最近、与增补二十二「复杂度统一收 TriModel 层」同向·presets→随 trimodel-cli）+ 消费方全量 repoint + 版本连续（已发布包不断版）+ 在途线（thc 安装器两批）收口 + registry/架构文档/README 三面同更。
4. **时序硬约束**：thc 安装器两批树施工中（依赖 TriCode dist+TriRLC cli），acp-frame 09:15 刚落——Q3 任何执行动作候在途收口，本卷不冻结任何在途施工。

## 四、三题联立裁决顺序建议（产品面建议·终裁归 CEO）

**Q2 → Q1 → Q3**：

1. **Q2 先裁**：最独立、战略位最高、立仓 charter 便宜且现役零打断；裁后编排域边界即定。
2. **Q1 后裁**：盘点范围以 Q2 裁后边界为输入——已归 TOS 的编排域件不再入 Q1 盘点，防盘点面与归所面互相污染；产出分波计划。
3. **Q3 收口**：TriCode 终态随 Q1 裁决定，候在途线收口后执行。

## 五、风险与升级

- **R1 四平面同时回归**（Q1）：分波+每波等价冒烟+跨机同版断言覆盖；每波独立可回退。
- **R2 TOS 迁移打断现役 8708/BOD/fade001 链**（Q2）：搬迁窗口化+活体探针；charter 先行不碰活体。
- **R3 三题耦合一次全动=范围蠕变**：裁决树分步，每步独立验收独立回退。
- **R4 过渡期直拷继续发生**：归所完成前直拷件若再加新特性，将产生新漂移——候联审合流斟酌「直拷件冻结新特性、只修致命」过渡约束（本席建议，不单方面立规）。
- **升级面**：模块边界变更终裁=CEO（本卷即候批件）；白皮书产品面/三元宇宙架构与模块说明/中央 BS registry 模块清单（TriCode 在列）随终批三面同更。

## 六、依赖检查

- CTO 半边：共用层技术设计/包依赖图/行为分野清单（技术面主审）——本卷产品红线候其背书或对抗；
- COS：合流联审卷+承录+呈 CEO；
- BS 面：终批后中央 BS registry/模块说明回写；
- COO：搬迁/抽取窗口编排（候批后）；
- SDE：TOS 现势勘已成卷（20261222），迁移施工候批。

## 七、使用依据

- §1164 令文：bod-duty-ledger（f4182b012·承录 2026-12-24T02:06:38Z+08）；路由毕 §1164补（324308c19）；§1165/§1165补（thc readme B案·建仓可先行先例·批门纪律）；
- SDE TOS 实勘卷：`operating-records/2026-W52/trees/sde-tos-thc-survey-20261222.md`（TOS 现役派工链/THC 工具面/零导入方勘断）；
- 仓身实勘（本机 2026-12-24）：五仓 package.json/README（TriRMC·TriMMC·TriRLC·TriMLC·TriCode）；TriCompany/src/os 与 TriRMC/src/os 目录清单现勘；TriOrchKit/package.json（九件自述·MMC 形基直拷）；TriModel/package.json（file:../TriCode 依赖在案）；TriMetaverse/TOS=0 字节杂散文件（非仓非目录·建议顺手清理，不入卷正题）；
- 中央 BS registry：`TriMetaverse/docs/registry/business-strategy-state.md`（模块清单含 TriCode）；
- DEM-055 增补二十二（2026-12-23）：THC 直发废弃·复杂度统一收 TriModel 层——Q3 trimodel-cli 归并语义的同向依据。
- CTO 半边卷：`operating-records/2026-W52/cto-arch-review-three-q-20261224.md`（a92b7c0bc·REVIEW_DONE）——对表见 §八。

## 八·对表 CTO 半边（合流接口注·2026-12-24T02:12:21Z 现查）

> 本节为 §四 顺序建议的合流修订：**产品面接受窗批形（窗 A→B→C 候窗批 + TOS 成型触发窗）替代本卷 §四 的 Q2→Q1→Q3 线性顺序建议**；下列四点为两半边间的真接口注，候 COS 合流斟酌。

### 8.1 大面收敛（无异议）

- Q1 裁提取、分窗分批、每窗全量守门+第二宿主冒烟——与本卷 §一 分波纪律完全同向；
- 「评估面不动施工面」两半边口径一致；acp-frame 不立即二迁——本卷 §三时序硬约束被 CTO 卷采纳；
- 终点共享层唯一正身（controller-kit 系接替，TriCode 退役）——本卷 §一红线①「终态唯一正身」满足（过渡态一新一退，仓数 2→1）。

### 8.2 接口点一：TOS 触发判据的可核性（计件口径必须先定）

CTO 触发判据「orchestration 面 ts 文件数>30」——**本卷现勘（2026-12-24）：TriCompany/src/os 目录现势 40+ 文件**（含 fade001/fade008/ipd workflow、relay/、board-store、task-lifecycle/supervisor、cron-adapter 等）。若计件口径含 workflow/relay 族，**触发条件现势已足**；若只计九件 kit 起步面则未足。两半边对「什么算 orchestration 面」无共同口径=判据不可核。**建议合流卷补一行：触发判据的计件口径定义+现势基线读数**——这正是本卷 §二边界钉死两条（引擎/协议入仓 vs 流程语义不入仓）要解决的同一件事，两半边在此天然汇合。

### 8.3 接口点二：TOS「charter 先行」与「试点期不拆」兼容形

CTO 裁试点期不拆（此刻拆仓 churn>收益）——产品面接受为**活件搬迁触发门**；但 §1165 先例（thc readme B案·CEO 批「建仓可先行」）给出第三态：**立仓 charter 先行（零代码搬迁·仅仓壳+边界章程）候窗批可选先行，活件搬迁候三判据触发**——战略位先落名（CEO「战略眼光」诉求的最便宜兑现），拓扑 churn 为零。两半边兼容；若 CEO 求最简，全候触发产品面亦接受（不阻塞）。

### 8.4 接口点三：TriCode 退役窗 A 的 TriModel 消费链红线（依赖方向禁倒挂）

CTO 件去向裁 r-ink-tui→TriRLC·acp-frame→TriRLC packages/·零散件（含 trimodel-cli）候窗细勘——产品面补一条**归所准绳**：

- **TriModel（模型统一配置层）现以 `file:../TriCode` 依赖本仓（package.json:31 在案）——TriCode 退役后若 trimodel-cli 等零散件默认归 TriRLC，TriModel 将依赖 controller 壳仓=依赖方向倒挂**（模型层不得依赖任何具体控制器仓）；
- 准绳：trimodel-cli 去向候选序=**TriModel 仓内（与增补二十二「复杂度统一收 TriModel 层」同向）> controller-kit 系 > TriRLC**；零散件细勘时此项**先裁**（该消费链每天在役）；
- 窗 A checklist 补两项 repoint 实锚：①TOS 在役 DEM-054 acp 池 spawn 路径 `TriCode/dist/r-ink-tui/acp/dispatch-bridge.js`（SDE 勘 20261222·部署 current 同步面）；②CORE_VERSION 双签治理门（0.2.1-wave3）资产随件迁移落新家——治理资产不随仓解散消失。

### 8.5 接口点四：合流总形补两行（TriOrchKit 终态+编排件族双活正身）

CTO 终点拓扑（四壳+controller-kit 系+TOS 域+TriPilot+TriCode 退役+TriModel）**未含 TriOrchKit 仓终态行**：

- TriOrchKit（@tricompany/orchestration-kit 0.1.0·编排九件·双侧消费 TriRMC+TriMMC·trilc-executor 已勘零导入方）在终点拓扑无归属——**建议补行：活件并入 controller-kit 系（mc-kit 面）或 TOS 域·死件退役·仓随归并终态裁**；
- 编排件族现势**双活正身**（TriCompany/src/os 40+ 件 vs TriRMC/src/os 11 件子集·tsconfig.os.json 在案）——CTO 卷列 RMC 差异面「os（platform）」但终点拓扑未裁其收敛。建议：RMC os 平台面候 TOS 独立仓触发窗或窗 B 一并勘定收敛向（归 TOS 域统一供给或维持嵌入式平台构建，取一）。

### 8.6 商业模式影响与产品优先级面（COS 点名项）

- **单位经济面**：四孪生仓同名面「bug 修一漏三」实痛（CTO 底账）=持续维护税；终点拓扑（四壳+kit 系）直接消除该税基——建议 CFO 面在窗 B/C 后入单位经济复算（维护工时差读数）。
- **治理成本面**：TriCode 退役=少一仓的 registry/README/门治理维持成本；CORE_VERSION 门资产随迁（8.4）。
- **战略位面**：TOS 域候成型不丢战略位；charter 先行为可选最便宜兑现（8.3）。
- **产品优先级裁决**：窗序 A→B→C 与 TOS 触发窗均候窗批、与在途线零交——产品面**无优先级异议**；唯一优先级建议=8.4 零散件细勘中 trimodel-cli 去向先裁（在役消费链优先于零活性件）。

### 8.7 合流状态

CPO 半边=**REVIEW_DONE**（本卷+本对表节）——候 COS 合流联审卷呈 CEO；接口点 8.2/8.4/8.5 候 CTO 面回执后并入合流形（如 CTO 面有异议，按 CPO↔CTO 双向审核闭环回对，仍不一致者随卷标注两案候 CEO 裁）。
