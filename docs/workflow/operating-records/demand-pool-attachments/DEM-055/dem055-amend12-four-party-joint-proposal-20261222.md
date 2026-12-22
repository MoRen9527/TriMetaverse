# DEM-055 增补十二「统一 THC 形态」四方联合评估 · 合流方案卷

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/dem055-amend12-four-party-joint-proposal-20261222.md
- syncMode: 待审期合流方案卷（池条附件位·D-116·批前零动工）
- lastSyncedAt: 2026-12-22T10:45:43Z（+08=18:45·date 现查原值）
- 组织: COS（董事长助理）· 四方=CPO/COS/COO/CTO · 依据: CEO 2026-12-22 口谕（BOD §1063·commit 167b891cf·DEM-055 增补十二·第一优先级）
- 四卷（同目录）: cos / cpo / coo / cto 面卷（见 §八 卷链）

## 〇 · 结论先行（四方一致）

**方向：四方均 APPROVE（技术可行·产品 APPROVE·经营可排程·治理可接）；试点=TOS + TriRLC；批前零动工（D-116）。**

一句话方案：**统一 THC 形态 =「席位即进程、域即 daemon」**——1 个域级 daemon（五身份之一：TriRLC/TriRMC/TriMMC/TriMLC/TOS·按部署位置启用）+ N 个按 TriCompany source-agents 名册命名的独立席位进程（daemon 级常驻）· 席间 SendMessage 经域 daemon 真投递（主通道）· notify+seat-wake 域兜底 · 可不用 THC 只启域 daemon。

## 一 · 形态定稿（合流·取 CTO 卷 §三 seat contract）

- **域级 daemon**（五身份之一）= 现有五个 daemon，不新增第六种进程；职责=路由/席位注册表/投递/兜底/会话档。
- **席位进程**（THC seat）= 一席一名一进程；席名=source-agents 正名（逐字一致）；独立启动（非 daemon child）；daemon 级常驻（生命周期语义：daemon 在则席在）。
- **seat contract（引擎中立·三帧）**：① 注册 `hello {seat, pid, sessionId, capabilities}` + 心跳；② 投递帧 `{from, to, summary, message, message_id}`；③ 结果帧 `{ok, reply, session_id}` + stream_event。引擎可换（THC stream-json / dsh acp），契约不变。
- **落法（CTO 轻形）**：loopback HTTP 注册表+心跳（30s 级→超时 stale）+ re-attach；**不新建 broker**；reg 表 name→pid/endpoint/sessionId；席重启沿用 `--resume` 续档；回滚=一 flag 回旧 seat-sessions 子进程形。
- **「独立进程」增量 = 生命周期解耦 + 命名注册**（非 OS 隔离——TriRLC 现役 14 席本就是独立 OS 进程）；TriRLC 现形 `-n <seat>` 已同锚。
- **名册真源=TriCompany source-agents（COS 面）**：一席一名一进程；无名席不上进程；增席走 source-agents 变更链（CHO 交接验收/CAO 制度化·照现行员工生命周期发布链）。
- **常驻口径**：「daemon 级常驻」=生命周期语义；拉起时机可懒（热席常驻+冷席按需）→ 候 CEO 裁（见 §六裁点 1）。
- **通信分层（COO §3.3·与 COS 3.2 同构对齐）**：
  - L1 **SendMessage 进程通信**=席间主通道（同域直达·payload `{from,to,summary,message,message_id}`·默认异步·投递即回 message_id+状态 delivered|queued|deferred）；
  - L2 **派工流 D-27 v4**=业务语义层（不因通道换而换；双腿规立 1674/1689 照役）；
  - L3 **notify+seat-wake**=域兜底（触发判据=daemon 不可达 / deliver ok:false / 席未注册超窗；同一 message_id 幂等防双投）；
  - **跨域路由不动**（BOD↔该域 COS 中转照旧）；**双轨并行期不灭旧轨**；派工单一次定腿防双投（COO 建议：试点期派工照旧走现役轨·SendMessage 仅试点席间实锚用）。
- **审计（COS 3.3）**：daemon 侧 message journal（jsonl：ts/from/to/summary/message_id/outcome）供 COS 台账对表；message_id 全链路稳定（同 msg_id 引号形）；**from 由传输层认证**（CTO 提案 per-seat token·fail-closed·试点允许 loopback-only+单 token 起步并记录弱认证状态）。
- **与增补二排序**：同域不可两形并跑；**增补十二为试点主形·增补二方案 A 退位/对照**（CPO/CTO 同调·候 CEO 裁点 3）。
- **边界**：增补十（tasks/submit 是否作「调用域干活」）两候选均须 message_id+席名对齐·选型归 CTO 面；增补十一=同轴主通道。

## 二 · MVP 与 Out 边界（CPO §2）

- **MVP 三件**：① 形态骨架（一席一进程 + 域 daemon）；② 席间 SendMessage 主通道（真投递·message_id 可被台账引用）；③ notify+seat-wake 域兜底保留。
- **Out（不并入）**：DEM-058 每席模型、DEM-059 用户面+付费、>14 扩席、跨域路由规则、056/057；**不强制全量切换**（可只启域 daemon）。
- **关系**：058 依赖「席=独立进程」承载（不预裁·验收不互绑）；059 独立 DEM（对外产品面·涉外部用户面/付费先走 BusinessStrategy/CEO 边界裁）。

## 三 · 试点方案（TOS + TriRLC）

- **试点单元**=1 域：1 域级 daemon + N 席独立进程（席名册逐字对齐 source-agents）。
- **依赖序 / 阶段（合流）**：
  - 阶段 0：四方合流 → CEO 批（D-116 待审期零动工）。
  - 阶段 1 **公共件**：seat contract 定稿 + SendMessage 端点 + registry（CTO 估 2–3 人日·FSD 落码）。
  - 阶段 2/3 **TOS 与 TriRLC 试点**：两域**互不依赖→批后同时放行**（COO §3.2 无依赖即连发）；CTO 卷 Phase 2 TOS→Phase 3 TriRLC 为描述序、无相互依赖；每阶段门=收卷即验·未过冻结不扩。
  - 阶段 4 四域推广（TriRMC/TriMMC/TriMLC 按需·可只启 daemon）。
- **工作量**：试点两口 **4–8 人日**（CTO 估：公共件+SendMessage 2–3 + TOS 2–3 + TriRLC 2–3·不含推广）。
- **回滚**：CTO 一 flag 回旧 seat-sessions 子进程形；TOS 试点用 THC 席 + DEM-054 dsh 池并存作回滚锚（不同时接流量·候 CEO 裁点 2）。
- **前置在案**：DEM-054 14 席 acp 已毕（661d3d483）·TOS notify 修通（b89727bf1）·线后①（60b953599）·TriRLC 8711 现役。
- **资源账先行（CTO 硬约束 2）**：TOS 实测 4 vCPU/7456MB 总/6530MB 可用·最大 dsh RSS≈189MB→14 席全驻估 1.4–2.7GB（19–36% 可用）·目标机内存更紧→**先实测单席 RSS + 14 席全驻成本再定档位**；上限 env 可调（兜底三律：配置化/显式配置优先/可探）。

## 四 · 验收锚（合流）

- **COS 三锚（治理）**：① 席独立进程可启停 + daemon 级常驻（ps/CIM 双证）；② 席间 SendMessage 双向实锚 + message_id 落卷；③ notify+seat-wake 域兜底实锚（对端下线场景）。
- **CPO 五锚（产品）**：名册对表锚／主通道锚（message_id 可引）／兜底锚／启停·常驻锚（kill→自动拉起·重启自愈）／零退化锚。**最小通过线**=每试点域 ≥2 席「发→收→回」双向闭环 + 兜底一次 + 重启自愈一次；**取向目标**=14/14。
- **COO 经营读数**：席在岗率；派工到接令时延（基线 <5min·1690）；双轨一致性（SendMessage 与 notify 两路径零漏发）。
- **产品度量**：席位形态达标率／席间投递成功率／兜底接住率／单席重启恢复／零退化（CPO §四）。

## 五 · 四方分工

| 面 | 域 | 主责 |
|---|---|---|
| CTO | 技术 | seat contract／SendMessage 实现路径／回滚姿态／资源实测 |
| CPO | 产品 | 产品定义／验收锚／度量 |
| COO | 经营/执行 | 排程与试点组织／经营读数／阶段门 |
| COS | 治理/机制 | 名册真源／审计锚／治理路由／树收口 |
| 执行 | FSD·SDE·STE | 落码·部署·门禁（照 D-27 v4） |

## 六 · 候 CEO 裁点（四点）

1. **分档常驻**：接受「热席常驻 + 冷席按需（懒拉起·拉起后不回收）」？或要求启动即 14 席全驻。（CTO §八-1·资源账）
2. **TOS 试点用 THC 席 + DEM-054 dsh 池并存作回滚锚**（不同时接流量）？（CTO §八-2）
3. **增补十二为先·增补二方案 A 退位/推后**（同域不可两形并跑）？（CPO/CTO 同调）
4. **CFO 读数**：14 席独立进程常驻的 token/资源成本（四方不含 CFO）——提请 CFO 出读数。（COS/CPO/COO 三卷同提）

其余：批后照树执行门（COS 授权字段必载）→ COS+COO 联署拆树（TriRLC 树 + TOS 树互不依赖·无依赖即连发）→ COO 排程（deadline 形）。

## 七 · 风险（合流·择要）

R1 资源超限（先实测 RSS·热/冷分档·env 上限）；R2 控制面新构件（轻形 loopback HTTP）；R3 增补二互斥（本轮定序）；R4 双引擎分叉（seat contract 中立·契约测试·回滚锚）；R5 from 弱认证（per-seat token·fail-closed·loopback-only 起步并记录）；R6 双投（message_id 幂等）；R7 跨 OS 守护差（loopback HTTP 同形·拉管各 OS 原生）；R8 >14 扩席（roster 驱动·无名席不上进程）；R9 迁移窗席连续性（--resume 实测一例）；R10 重启风暴（supervisor 退避）。COO 追加：双轨一致性／形态差依赖／不预排（待审期）。

## 八 · 卷链（同附件位 `demand-pool-attachments/DEM-055/`）

- COS 面卷：`cos-dem055-amend12-unified-thc-perspective-20261222.md`（8484e71c4·58 行）
- CPO 面卷：`cpo-dem055-amend12-unified-thc-product-perspective-20261222.md`（261cd244d·124 行）
- COO 面卷：`coo-dem055-amend12-unified-thc-operating-perspective-20261222.md`（e40c948c1·85 行）
- CTO 面卷：`cto-dem055-amend12-unified-thc-tech-perspective-20261222.md`（8210e964c·173 行）
- SDE TOS 实勘卷：`2026-W52/trees/sde-tos-thc-survey-20261222.md`（e73b1ef86·94 行）
- 池条：`2026-W52/company-demand-pool.md` DEM-055 增补十/十一/十二（167b891cf）

## 九 · 状态

待审期合流方案卷（D-116 批前零动工）· 呈 BOD 承录转呈 CEO 裁。
