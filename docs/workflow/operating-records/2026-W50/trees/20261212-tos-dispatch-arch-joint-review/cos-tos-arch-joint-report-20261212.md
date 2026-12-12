# J4 · 4 席联署审核报告 · BOD→TOS→四域调度架构（已实施质量）＋优化方案＋测试计划

- 统筹/汇总：m-duty-cos；联署：m-duty-cto（J1）/ m-duty-coo（J2）/ m-duty-cpo（J3）/ m-duty-cos（J4 治理合规面）
- date 现查：初稿落卷 e052f5f70；COO 联署回填 2026-12-12T16:07:07+0800；联署回填修订 2026-12-12T16:04:44+0800（D-47 原值）
- 令源：BOD 派工 ntf-mxk3wl5znmga57＋补充令 ntf-mxk42hvoxjlywd（边界）＋增补 ntf-mxk4h1aatahxb4（设计题×2）
- 树：`2026-W50/trees/20261212-tos-dispatch-arch-joint-review/`（tree-auth/v1·COS+COO 双签）
- 分卷（证据正身·本报告只做合并定级，逐条实证见分卷）：
  - J1 `cto-tos-arch-review-20261212.md`（路由/安全/性能·F 系）
  - J2 `coo-tos-arch-review-20261212.md`（可靠性/运维·R/O 系）
  - J3 `cpo-tos-arch-review-20261212.md`（成本质量/产品契约·A/B 系）
  - J4 前置 `cos-j4-governance-precheck-20261212.md`（治理合规·G 系）
  - 设计章：J6 `cto-coo-design1-native-transition-20261212.md`（题1·候落卷）／J7 `cos-design2-dual-bod-transition-20261212.md`（题2）
- **边界（BOD 补充令·最高约束）**：sg 四席=设计、简单验证测试、审核；零施工零改现役。施工归本地域 TriMLC/TriRLC 与 R 面 TriRMC，由 BOD 统一派工。

---

## §〇 · 总判

**正常路径通，故障路径和防伪面没有立住。**

- M4 四域验收全部 closed/accepted，路由前缀序、board 成员鉴权、两本地域 daemon fail-closed、msg_id 幂等、兜底恰好一次、监督防风暴——这些**通过**，三席独立核实。
- 但三席**独立复现了同一批根本问题**：①TOS 任务写入面零鉴权，关单第三门可被冒名（三席各自复现 `verifier=bod` 关单成功）；②执行席够不到上报端点，而 escalated 是吸收态，任务会卡死；③board 决议没有 CEO 闸，单个域 COS 可以在 CEO 投反对时独自决成 approved；④监督器漏了 r-local（三席各自复现催办打到 `/agents/undefined`）。
- **发布姿态（采 CTO J1 §六）**：现有四域闭环可照常运行（只绑 loopback）；**在 P0 修复验收前，不扩大 TOS 暴露面**（不对新调用方开放端口或隧道）。

数量：去重后 **P0 ×3 组 / P1 ×18 / P2 ×14 / 通过 ×10**；三席复现读数共 20+ 条。

---

## §一 · 联署审核结论（合并去重·按严重度）

### P0（阻断级·须先修）

| 组 | 问题 | 来源互证 | 实证锚（摘） |
|---|---|---|---|
| **P0-1** | **任务端点「既不设防，又够不着」**：TOS 写入端点（`/v1/dispatch`、`/v1/tasks/{id}/heartbeat\|submit\|close`、`/v1/executors/register`）**零鉴权**，关单 `verifier` 取请求体字符串，第三门只做字符串比较→能连 TOS 端口的任何进程都能伪造关单；`/v1/dispatch` 还构成代理人混淆（借 TOS 挂的四域 token 向任意席位投递）。**与此同时**，执行席所在的 m-sg/m-local/r-local 三域连不到 TOS（只听 127.0.0.1:8708），自己报不了 heartbeat/submit——M4 能 closed 靠的是 BOD 在 TOS 本机代为关单 | G1＝F1＝A1；COO P0-1 | `server.ts:165-196`；`task-lifecycle.ts:82-104`；三席复现 `close(verifier=bod)→closed`；sg 探针 8708→000 |
| **P0-2** | **escalated 是吸收态，没有出口**；目标就是域 COS 的任务一次临时失败即 escalated（无兜底）。叠加 P0-1，超过 30 分钟的任务必然走 stall→escalated→再也关不了单 | R5＝A3＝G3 | `task-lifecycle.ts:46-48,66-68,85`；`native-first-router.ts:64-74`；COO 复现② |
| **P0-3** | **board 决议规则不设 CEO 闸**：`resolve(approved)` 只要任一 full 成员投 approve，**reject 票不参与计算**；同一成员可自提、自投、自决；CEO＋四域 COS 全是 full；动议没有类别字段→D-39「CEO 只裁三类」在数据面无从落地，CEO 投反对也能被单个域 COS 决成 approved | G2＝F3＝A7 | `board-store.ts:153-166`；`board-bootstrap.mjs:14-18`；CPO 复现 `CEO reject+COS approve→approved`；CTO 复现单 COS 三步 approved |

> P0-3 的**规则形态**（谁有否决权、三类如何标注）属重大治理规则→**ESCALATE：BOD 转 CEO 裁定**，CAO 制度面会签；施工面在规则定谳后落 TOS。

### P1（近期级）

| # | 问题 | 来源 | 施工域 |
|---|---|---|---|
| P1-1 | 监督器 COS_HANDLE 漏 r-local（与路由表漂移）→r-local 催办打到 `<8710>/agents/undefined`，还带 RMC token | F6＝R4＝A12（三席独立复现） | TOS |
| P1-2 | 执行器缺路由/缺 token 时静默回落 8710＋RMC token（跨域泄露）；路由 JSON 解析失败静默吞成 `{}` | F7＋O4（含 F5 mlc- 回落面） | TOS |
| P1-3 | TCOS_RESULT 不校验 msg_id，可伪造 `delivered_native` | F2 | TOS |
| P1-4 | 名册/成员面没跟上 M4.5：seat-registry 观测 r-hy 用 `'r-'` 键（读到的是 TriRLC）；desired 的 r-local 仍是 `r-duty-*`/enabled=false；board 成员 r-local seat_ref 仍是已退役的 rlc-cos | F8＋A5＋A9 | TOS＋TriRLC |
| P1-5 | TriRLC 崩溃 `--resume` 实际不生效（exit 时删 sessionId→下次新会话失忆；daemon 重启 14 席同时失忆） | R1（复现） | TriRLC |
| P1-6 | 同席并发投递回执串号；超时把所有等待者判失败且不中断子进程（跨轮串号） | R2（复现）＋R3 | TriRLC |
| P1-7 | 三层超时等长 300s→中止竞态→兜底重复投递 | R7 | TOS＋TriRLC（TriMLC/TriRMC 同形对齐） |
| P1-8 | 监督扫描窗 list(1000) 倒序截断，最久未动的停滞件掉出窗 | R6（复现） | TOS |
| P1-9 | 崩溃时在途投递不重驱；accept 催办不带任务正文；催办逐个 await 拖慢整轮 | R8＋R9 | TOS |
| P1-10 | board-members.json 损坏→TOS 整体起不来；journal/board 路径相对 cwd，漂移即空账启动、去重失效 | O1 | TOS |
| P1-11 | 可诊断性：healthz 只报存活（无监督器/journal/路由/构建身份）；派发审计虚接（真执行器无 onAudit） | O2＋O3 | TOS＋四域 daemon |
| P1-12 | 隧道 keeper 与 tunnel unit 三仓零入库；18711 mc 链路 8 次超时无告警 | O5 | TriMLC/TriRLC＋TOS |
| P1-13 | sg 本机 8710 有影子 TriRMC（pid 1110066·运行 8.2 天·cwd=`/srv/fleet/TriRMC (deleted)`·jobCount=0·healthz 假绿）且 `/internal/*` 无门（未设 token 即全放）——与「sg 8710 永久退役」记录不符；**实锚（COO 补注 a）：sg crontab duty-urge-patrol.py（urge/morning/master 三档）把催办信 POST 到 localhost:8710/internal/v1/notify——现役催办流量正落进影子进程，能否到达 BOD 不可证·定性紧迫度上调** | F9＝O6 | TriRMC（门形）＋**BOD 定性**现役/退役 |
| P1-14 | admin 门缺省开放（未配 TCOS_ADMIN_TOKEN 即 publish 放行） | G4＝F11 | TOS（TOS 侧现值=候件） |
| P1-15 | 模型档位不是契约字段：sg settings=opus 与 shell `ANTHROPIC_MODEL=sonnet` 并存，从带该 env 的 shell 重启席位会静默降档；路由不感知任务类别→档位 | B1＋B2 | TOS＋TriMLC/TriRLC/TriRMC |
| P1-16 | fork 桥让活干在一次性 fork 里，常驻席没有这段上下文，违背 M-004（且每单重载整条会话） | B4 | **架构级·ESCALATE**；TriMLC＋TriMMC＋TriRLC——**条件性阻断：J7 S3 写主切换前置·题1 native 过渡同依赖**（CPO 注记 1·排期不得按普通 P1 后置） |
| P1-17 | `/v1/dispatch` 同步等整个 LLM 回合（最坏约 600s），「派出去了」的确认被绑在「对方回完话」上 | B5＝P-3 | TOS |
| P1-18 | native-first 真实弹证只有 1/4 域（M4 GO 门四件全走 direct_cos 桥）；决议 implementation_ref 不校验 closed/accepted | A10＋A8 | TOS＋四域 |

### P2（优化级）

F4 同 msg_id 异内容不报冲突｜F5 mlc- 文档/代码不一致（路由面）｜F10 读面无鉴权｜S-P3 TriRLC token 双真源｜~~d101 sg 全席纪律闸实际停用~~（**已归位销项**·闸件 16:05 从 bare dev 归位·14/14 席复验零 hook 报错·根因卷 cos-d100-gate-hook-failure-rootcause-20261212.md；复发防线=sg TriCompany 只读检出或 TRI_COMPANY_ROOT 候 BOD 派定）｜R10 懒拉起无空闲回收｜O7 崩溃证据被抹/日志不轮转/名册坏文件被覆盖｜O8 journal 无压缩轮转、坏行静默｜O9 阈值非法输入不安全失败、无优雅关闭｜A2 状态集有死状态（submitted/failed/parked 无写入点）｜A4 fork 派生会话被兜底分为 registry｜A11 notify 词条未分装（现役已四义）｜B3/B6 成本账面断线、native 中继税｜B7 冷热时延混报。

### 通过（三席核实）

路由前缀序与拒绝形（R-P1/R-P2/R-P3）｜board 成员鉴权（timingSafeEqual·S-P1/G5）｜本地域 daemon fail-closed（S-P2）｜msg_id 幂等与跨重启（R12）｜兜底恰好一次（R13）｜监督单飞锁与去重（R14/P-5）｜关单三门本体逻辑（R11·身份面另见 P0-1）｜14 员工计数派生（A6）｜OS 工具非权柄的审计面（journal 全留痕·G3 通过部分）｜决议 implementation_ref 存在性防伪（存在性面）。

---

## §二 · 优化方案（P0/P1/P2·设计形·施工经 BOD 派）

### 施工批次建议（按依赖排序）

| 批 | 内容 | 依赖 | 施工域 | 门禁 |
|---|---|---|---|---|
| **B1（P0 核心）** | TOS 写入面统一鉴权中间件：dispatch/register 走调用方身份；heartbeat/submit 走执行席所属域 daemon 身份；close 走 board 成员头，**verifier 取鉴权身份**；同批修 P1-1（COS_HANDLE 单源）、P1-2（无路由/缺 token 显式报错·禁回落）、P1-3（marker 校验 msg_id） | 无 | TOS（经 BOD 指派施工位） | TC-F1a/b/c、TC-F6、TC-F7a/b、TC-F2、TC-F5、T-06（路由 JSON 解析失败拒启或 healthz routes_loaded=false）、T1/T2 全过；快照 `test/os/*` 不退化 |
| **B2（P0 可达+出口）** | ①执行席上报通道：**CTO 已裁（J6 §二 2.1·16:01:53）**——投递回执走同步 HTTP 原路返回（现拓扑够用）；任务进展回执过渡期用 **Y 形**：席位落本域 daemon outbox，TOS 经自己发起的隧道拉取（周期 ≤60s）；**不开 sg→TOS 反向隧道**（F1 未修前会扩大 P0 暴露面）——架构面仍候 CEO 批；②escalated 出口：`/resume`（回 in_progress）、`/park`，须 COS/board 鉴权并留痕；③直达 COS 任务增加一次兜底 | B1（鉴权就位才能开出口） | TOS＋TriMLC/TriRLC/TriRMC（各域 daemon outbox）| T-07/T-08/T-13/T-14、T9、J6 P-1/P-2 |
| **B3（P0-3 治理）** | board 规则显式化：reject 计入、禁自提自决（或须第二名 full）、动议 `d39_class` 必填、三类须 CEO approve；新增 `bod` 成员（consult+relay） | **CEO 裁规则形态**（ESCALATE） | TOS | TC-F3a/b、T3/T4、T-G2 |
| **B4（P1 可靠性）** | TriRLC：sessionId 落盘续档、单飞闸 `seat_busy`、waiter 绑定本轮、超时 interrupt→kill；超时梯递减（240/270/285/300s 示例） | 无（可与 B1 并行） | TriRLC（＋TOS 超时梯） | T-01..T-04、T-10 |
| **B5（P1 监督/运维）** | 扫描全量非终态；未送达重驱；催办带正文、有界并发、重启抖动；board 加载降级、绝对路径强制；healthz 扩字段＋构建身份；onAudit 接线 | B1 | TOS＋四域 daemon | T-05、T-09、T-11、T-12、T-15..T-17 |
| **B6（P1 织物/安全收尾）** | keeper/tunnel unit 入库＋告警门；sg 8710 影子进程定性后处置、TriRMC 门形 fail-closed；admin 门 fail-closed | BOD 定性 8710 | TriMLC/TriRLC＋TriRMC＋TOS | T-18、TC-F9、TC-F10/F11 |
| **B7（P1 产品契约）** | 名册/成员面对齐 M4.5（P1-4）；model_tier 契约化（P1-15）；dispatch 改异步 202（P1-17）；native-first 四域弹证（P1-18） | B1 | TOS＋TriRLC＋四域 | T5、T6、T8、T11、T12、TC-F8 |
| **B8（架构级）** | fork 桥→投递落常驻会话（fork 降为兜底·journal 记 delivery_form） | **CEO 裁**（ESCALATE）；**J7 S3 写主切换前置·题1 native 过渡同依赖** | TriMLC＋TriMMC＋TriRLC | T13、J7④ E3（令落常驻 ≤60s） |
| **B9（P2 收尾）** | §一 P2 清单 | 视排期 | 各域 | 对应 TC |

### 治理面立即可行项（零施工·COS 径裁面）

- **J7 S0 纪律形**：双 BOD 期 BOD-dev 持笔，BOD-tos 只读（候 CEO 批本方案后立即生效）。
- **发布姿态**：P0 修复前不扩 TOS 暴露面。
- **sg 派工通道**：COS 对 sg 席派工自本联审起改走原生 SendMessage（试点·现役 notify/watcher 链不拆）——出入双向已实证（COS↔CTO/COO/CPO 本树往返）。

---

## §三 · 测试计划（合并·含负路径·机械判据）

测试执行在对应施工域（sg 只出案和判据）。案号沿用分卷，正身判据见分卷。

| 组 | 正路径案 | 负路径案 | 判据要点 |
|---|---|---|---|
| P0-1 鉴权 | TC-F1b、T2 | TC-F1a、TC-F1c、T1、T-G1-neg | 无鉴权写入 401/403 且 journal 不变；落账 verifier=鉴权身份 |
| P0-1 可达 | T-13 | T-14 | 执行席经域代理 heartbeat/submit 200；不调则 stalled 但可恢复关单 |
| P0-2 出口 | T-07、T9 | T-08 | escalated 经鉴权 `/resume` 回 in_progress 并能闭环；无鉴权 401 |
| P0-3 规则 | TC-F3b 正、T-G2-pos | TC-F3a、T3、T4、T-G2-neg | CEO reject 计入；三类无 CEO 票拒绝；自提自决拒绝 |
| 路由/token | TC-F8 | TC-F6、TC-F7a/b、TC-F5、T-06、T5 | 不出现 `/agents/undefined`；缺 token/无路由抛错且 fetch 零调用 |
| 回执防伪 | — | TC-F2 | marker msg_id 不符不得 delivered_native |
| TriRLC 会话 | T-01、T-02 | T-03、T-04 | 崩溃/重启后 sessionId 不变；并发第二请求 seat_busy |
| 超时与重驱 | T-10、T-11 | T-12 | 内层先完成外层不中止；TOS 崩溃后同 msg_id 只重发一次 |
| 监督 | T-09、T-17 | T-15、T-16、T-19 | 1001 件中最旧停滞件被催办；坏 board 文件不拖垮派发 |
| 织物 | T-18 | TC-F9 | 断隧道自动重建且告警一次；8710 无 token 401 |
| 产品契约 | T6、T8、T11、T12、T13 | T7、T10 | 四域 native 各≥1；派发确认 ≤5s；档位=契约 |
| 双 BOD（J7） | T-L3、T-L6 | T-L1、T-L2、T-L4、T-L5 | 交接后旧持笔方 LEASE_STALE；回退 ≤15 分钟零丢失 |
| 原生过渡（J6） | A-1/A-2/A-3、P-1、S0–S2 门（N≥99%·C≥98%·L=0·E≥99%） | N-1..N-7、P-2、OF-1..OF-7（离线替代件）、回退触发八项演练 | delivered_native 时 route_history 恰为三段且带 native_ref；离线/扣留/超时各兜底恰好一次；同 msg_id 不双投；Y 形进展在 ≤60s+拉取周期内生效 |

**回归底线**：每批施工后快照 `test/os/*.test.mjs` 全绿不退化（M3 卷 12 项单测基线）；回滚锚=该批施工笔单独 revert。

---

## §四 · 设计章（过渡方案·候 CEO 批）

- **题1·sg 14 席 notify→bridge→TOS→BOD 平滑过渡**：J6 卷 `cto-coo-design1-native-transition-20261212.md`（3aef5209a·CTO §一§二§五 657c5e575＋COO §三§四）——要点：①原生通道 sg 14 席全可寻址，投递语义可直接承接 M2 delivered_native（入 inbox≠已读≠已验收·busy 排队）；差结构化回执/reason_code/权限模式不一致时扣留（异步=静默失败）/派生副本同名冲突四项，都在「m-duty-cos 派生副本代投并翻译回执」层补，不改原生通道；硬去重仍靠 TOS journal②TOS→m-duty-cos 实弹验收案 A-1..3/N-1..7/P-1/P-2（信封 msg_id+nonce·六 reason_code 各兜底一次），前置四项：TriMMC 标题钉修复/14 席权限模式统一/F2 回执校验/派生副本不重名③回执回程（CTO 裁）：投递回执同步 HTTP 原路；进展回执 Y 形拉取 ≤60s；不开 sg→TOS 反向隧道④退役 R0–R5 对齐 CTO S0–S3：R1/R2 只拆重复面与唤醒腿、可早于 J7 S4；**R3–R5 拆旧通道本身一律晚于 J7 S4**；信箱写面保留到「原生离线存储转发」有替代为止（CTO N-1 硬约束）⑤**§2.6 离线存储转发替代件**（CTO a2fed2bec）=本域 daemon 离线队列＋席位启动 SessionStart hook 拾取＋经 Y 形拉取回报·验收 OF-1..7·**R4 的前置门**⑥双轨指标 N/C/L/D/E、回退触发八项、一键开关 `.notify-primary`。
- **题2·两个 BOD 的使用与过渡**：J7 卷（COS 主·CPO 副 ④）——要点：同一机构两个终端，问题是「谁持写笔」；设计「单写笔租约」（存储只在 TOS 一份、持笔方带 epoch 写、交接显式、失联冻结不自动转移）；切换判据 C1–C9（含 P0 修复、native 四域实证、7 天影子对表零双写、回退演练 ≤15 分钟、CEO 使用面验收）；阶段 S0 纪律形→S1 影子→S2 租约演练→S3 切主冷备 14 天→S4 退役；任一阶段可回。**notify 旧通道的退役必须晚于 S4**（TOS 全失效时的最后兜底），与题1 协调。

---

## §五 · 实施归属（总表）

- **sg 四席（cos/coo/cpo/cto）**：本树全部产出=设计、简单验证、审核；**零施工**。
- **施工域**（BOD 统一派工）：

| 施工域 | 承接批次/条目 |
|---|---|
| **TOS 面**（TriCompany src/os·TOS 8708 宿主；施工位由 BOD 指派本地域/R 面席） | B1、B2（服务端）、B3、B5、B7（服务端）、P1-14、P1-17、J7 租约机制 |
| **TriRLC**（dev·R 本地域） | B4（seat-sessions/app.ts）、P1-4（名册口径）、S-P3、B8 常驻样板、B2 进展 outbox |
| **TriMLC**（dev·M 本地域） | B2 进展 outbox、B6 keeper 入库、B8 session-bridge 改形、J7 BOD-dev 客户端接入 |
| **TriRMC**（R-HY·R 面） | B2 进展 outbox、P1-13 门形 fail-closed（灰度窗）、超时梯对齐 |
| **TriMMC**（sg） | B8 session-bridge 同款改形、O2 healthz 构建身份——**sg 不自施工，经 BOD 派** |
| **BOD 定性/派定** | sg 8710 影子进程现役/退役；d101 sg TriCompany 检出恢复或 `TRI_COMPANY_ROOT` |

- **ESCALATE（先呈 BOD 转 CEO）**：P0-3 board 规则形态｜B2 上报通道（CTO 已裁 Y 形拉取·CEO 批架构）｜B8 fork→常驻｜J6/J7 两份过渡方案｜**J6 §2.6 SessionStart hook 挂载（写 settings.json·须 CEO 直接确认）**｜（切换本身=CEO 保留面）。

---

## §六 · 候件（sg 不可见·经 BOD 取读数·不推断补值）

去重合并三席候件：

1. TOS 8708 侧实测：route_history 时延分解（m-sg 59s 拆分）、journal 体量/任务数/坏行数
2. TOS env 布尔：`TCOS_ADMIN_TOKEN`、`TCOS_DAEMON_ROUTES`、`TCOS_DISPATCH_JOURNAL`/`TCOS_BOARD_DATA_DIR` 是否绝对路径、`TCOS_WATCH_*` 取值；systemd WorkingDirectory/Restart
3. tcos.env 与 board-members.json 权限位（600）
4. keeper 与 tunnel unit 实际配置文件
5. dev/R-HY 侧是否存在把 8708 中继给执行席的路径（决定 P0-1 覆盖面）
6. dev TriRLC 常驻子进程 RSS
7. 四域时延 SLO 目标值——**已供（产品侧 CPO＋运维侧 COO·J6 §四 4.1–4.3）**：派发确认 ≤5s（J3 T12）、BOD 规范表述回复 ≤30s（J7④ E2）、令落常驻 ≤60s（J7④ E3）；原生投递成功率 N ≥99%（回退线 <97%）、回执闭环率 C ≥98%/10 分钟（回退线 <95%）、丢信 L=0（≥1 即回退）、回执 P95 ≤5 分钟、Y 形进展到达率 E ≥99%（拉取周期+60s 内）、回退完成 ≤1 个 cron 拍——**本项转为已闭·移出候件**
8. r-hy dsh 实际模型档位
9. OS 最终方案确认稿 v1.0 原稿正身（A2 状态集逐字对表）
10. 每单 token 消耗读数
11. （J6 C-6）dev 侧信箱读者调度现状
12. （J6 C-7）sg 影子 8710 是否把 urge 信转发出去（决定现役催办是否丢失）
13. （J6 C-8）notify forwarded 309 / pending 51 存量的处置口径

---

## §七 · 联署

| 席 | 分卷 | 联署 |
|---|---|---|
| CTO 小狄（m-duty-cto） | J1 | 分卷签（2104cd201·落卷 15:59:05）；**本汇总联署确认**（核读 e052f5f70 全文·勘误两处+门禁补案已采） |
| COO 小营（m-duty-coo） | J2 | 分卷签（6a39f618f·落卷 15:55）；**本汇总联署确认**（条目映射逐条到位·补注 a/b/c 已采） |
| CPO 小乔（m-duty-cpo） | J3 | 分卷签（落卷 15:56:23·随 0161974e0 入库）；**本汇总联署确认**（16:04:12·条目映射逐条核对到位·注记三条已采） |
| COS（m-duty-cos） | J4 | 汇总签 |

> 联署确认方式：三席核读本汇总，回原生 SendMessage「联署确认/异议+条目」，COS 回填本表。

—— m-duty-cos（J4 汇总·设计审核面·零施工）
