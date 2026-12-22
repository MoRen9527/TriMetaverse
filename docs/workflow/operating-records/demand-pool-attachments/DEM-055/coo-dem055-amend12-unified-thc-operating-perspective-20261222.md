# COO 面卷 · DEM-055 增补十二 统一 THC 形态（四方联合评估·COO 经营/执行面）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/coo-dem055-amend12-unified-thc-operating-perspective-20261222.md
- syncMode: 待审期评估卷（池条附件位·D-116·批前零动工）
- lastSyncedAt: 2026-12-22T10:42:59Z（+08=18:42·date 现查原值）
- 依据: CEO 2026-12-22 口谕（BOD §1063·commit 167b891cf·DEM-055 增补十二·第一优先级）；COS 四方联合评估征询（e2ab2519→COO 面）

## 一、域界（COO 面域界）

COO 面=**经营/执行面**：试点组织与排程、SendMessage 与现行派工流/notify+seat-wake 域兜底的分层口径、落地节奏与验收。技术形/可行性归 CTO 面，产品定义归 CPO 面，治理名册/审计锚归 COS 面——本卷不越域代评。

## 二、形态要点（照 CEO 原话·不改写）

- **14 个 CLI 命名的独立进程启动且 daemon 级常驻 + 一个域级 daemon**（五身份可选：TriRLC/TriRMC/TriMMC/TriMLC/TOS·按部署位置启用；可用自研 CLI-THC·也可不用 THC 只启域 daemon）。
- THC 同 Claude Code 一样可建超过 14 席（**按 TriCompany source-agents 定**）。
- **席间 SendMessage 进程通信**；**notify+seat-wake = 域兜底机制**。
- 试点= **TOS 和 TriRLC**；优先级= **DEM-055 第一优先级**；评估= CPO/COS/COO/CTO 四方联合评估出方案。

## 三、经营/执行面要点

### 3.1 试点组织（TOS + TriRLC 两域各一队）

- 试点域=TOS、TriRLC（CEO 点名）；**试点单元**=1 域：1 域级 daemon + N 席独立进程（席名册按 source-agents 逐字对齐·COS 3.1 面）。
- **四方分工对表**（试点期）：试点 owner/技术形=CTO 面；排程与节奏=本席（COO 面）；名册/治理/审计锚=COS 面；产品验收锚=CPO 面。执行为本域值席/施工面照 D-27 v4。
- **起步最小形**：先单席往返实锚（1 席→1 席 SendMessage 双向实锤）再扩全 14 席——**扩席=依赖门槛过了才放行**，不一次铺满（照排工正形·依赖即门槛）。
- **试点前置件已就位**（现役读数）：TOS 14 席 dsh acp 部署毕（DEM-054·验收定销 661d3d483·探针 14/14 PASS·提前 27h）；TOS notify 修通断言达（五域读数表 b89727bf1·TOS→m-cos 四读数齐）；TOS executor acp 池增量路由（线后① 60b953599·冒烟全链 PASS 4414ms＋board 席真回复）；TriRLC=本机 8711 域 daemon 现役在役。
- 试点开工=**候 CEO 批**（待审期零动工·D-116）。

### 3.2 排程（依赖即门槛·无依赖即连发·禁人为时段门）

照 CEO 11-13 令④ 排工正形 + deadline 形勘正（「窗」=deadline 非开始时间·排工表述一律 deadline 形）。依赖序：

1. 四方联合评估卷合流（COS 21:30 前）→ 呈 CEO 批（第一优先级）
2. 批后=树执行门（COS 授权字段必载·树执行门禁照守）→ 试点树拆（TriRLC 树 + TOS 树·两树互不依赖）
3. 试点树内依赖序：席独立进程+daemon 常驻铸形 → SendMessage 进程通信 → notify+seat-wake 兜底挂接 → 验收

**两域试点互不依赖→批后同时放行（无依赖即连发）**；上序收卷毕下序即开跑（收卷即验·零候门间隙）。时点只列 deadline 形，不排开始时间。

### 3.3 运营分层口径：SendMessage=席间主通道 / 派工流=业务语义层 / notify+seat-wake=域兜底

- **L1 通道层（SendMessage 进程通信）**：席→席主通道·同域直达——与现役 cross-session message（本席日常在用的「令面直发」形）同构。
- **L2 派工语义层（现行派工流 D-27 v4）**：COS 交单→COO 派执行→执行席接令承——**派工语义不因通道换而换**；「令面直发+转达腿并行」双腿规立（1674 定立·1689 首实证）照役。
- **L3 兜底（notify+seat-wake·域 daemon 职责）**：对端不在线/投递失败→域兜底（与 COS 卷 3.2 分层一致）；域兜底=fallback 非主通道。
- **审计引用**：台账引 message_id 对表（本席台账 msg_id 引号形现役同构）——COS 3.3 已提·本席认。
- **跨域路由不变**：跨域交互照现行「BOD↔该域 COS 中转」（按现行制度）。
- **双轨并行期**：现役 notify+seat-wake twin / cross-session message 与新 SendMessage 试点期并行在役——**试点期不灭旧轨**（验收过才换单轨）。

### 3.4 落地节奏（分阶段 rollout·阶段门收卷即验）

- **阶段 0**：四方评估合流 → CEO 批（待审期零动工 D-116）。
- **阶段 1**：TriRLC 试点（单域·本机 8711 现役 daemon 基础）——最小形 2 席双向 SendMessage 实锚 → 扩 14 席。
- **阶段 2**：TOS 试点（DEM-054 14 席 acp 已毕=基础在）——14 席独立进程 + TOS 域级 daemon（五身份之 TOS）。
- **阶段 3**：四域铺开（TriRMC/TriMMC/TriMLC 按部署位置启用；照 CEO 原话「可用自研 CLI-THC·也可不用 THC 只启域 daemon」——分域形可各选）。
- 每阶段门=收卷即验（零候门间隙）；阶段未过→冻结该阶段不扩下一域。

### 3.5 验收锚（COO 执行面·与 COS 三锚对表）

1. 席独立进程可启停 + daemon 级常驻：ps/进程双证。
2. 席间 SendMessage 互通：≥1 次双向投递实锚 + message_id 落卷。
3. notify+seat-wake 域兜底：对端下线时兜底读实锚。
4. **经营读数（本席采）**：
   - 席在岗率与 30min 判据稳态（值守域「有落卷/报文」ratio 同检验）；
   - 派工到接令时延（观测目标：COS 交单→COO 派单→席接令承 wall-clock 读数·现役双腿形实测 <5min 级 1690 为基线）；
   - 双轨期一致性：SendMessage 与 notify 两路径派工单校验零漏发。
5. **恢复动作**：试点失败/验收不过→回滚现役 notify+seat-wake 形·冻结该阶段不扩（回滚姿态由 CTO 面定形·本席只登记经营面停扩/冻结位）。

## 四、风险与升级（COO 面）

1. **成本**：席进程数上升（14 席×域）→ token 成本增量无 CFO 读数（四方不含 CFO）——建议合流卷提请 CFO 读数（与 COS 卷同提）。
2. **双轨期一致性风险**：试点期 SendMessage 与 notify+seat-wake 并行在役——**派工单走哪条腿须一次定死**·不经双发（防双投/防漏发）。本席建议：试点期内派工单照旧走现役轨·SendMessage 主通道仅试点席间实锚用——验收过再切主副。
3. **形态差依赖**：「14 席独立进程」vs 现役同宿主多会话（claude-session）——迁移窗席连续性（会话数据/任职连续性）待 CTO/CPO 面卷说明·本席排程面记此依赖。
4. **不预排**：待审期零动工（D-116）·本卷不构成排程承诺·候 CEO 批后照 3.2 对轨成行。

## 五、与同批条关系

- **增补十**（tasks/submit 是否作「调用域干活」方案）：无论选哪条「调用域干活」通道，派工形态（D-27 v4）与督办台账引用口径不变；裁归 CTO 面。
- **增补十一**（SendMessage 全内部消息 THC 内实现·前提 14 席独立进程）：与 3.3 同轴——本席认分层口径。
- **DEM-059**（TOS 用户提交任务入口）：独立待审·不在本单（与 COS 卷同）。

## 六、依据

- CEO 2026-12-22 口谕（BOD §1063·commit 167b891cf）
- W52 company-demand-pool.md DEM-055 增补十/十一/十二原文
- COS 卷 cos-dem055-amend12-unified-thc-perspective-20261222.md
- 现役运营依据：D-27 v4 派工形（COS 交单→COO 派执行）；1674/1689 双腿规立与首实证；DEM-054 验收定销 661d3d483；TOS notify 修通 b89727bf1；线后① 60b953599；D-116 批前零动工；CEO 11-13 令④ 排工正形
