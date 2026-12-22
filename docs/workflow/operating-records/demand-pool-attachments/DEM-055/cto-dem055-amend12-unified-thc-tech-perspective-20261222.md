# CTO 面卷 · DEM-055 增补十二 统一 THC 形态（四方联合评估·技术面）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/cto-dem055-amend12-unified-thc-tech-perspective-20261222.md
- syncMode: 待审期评估卷（池条附件位·D-116·批前零动工）
- lastSyncedAt: 2026-12-22T10:43:54Z（+08=18:43·date 现查原值）
- 依据: CEO 2026-12-22 口谕（BOD §1063·commit 167b891cf·增补十二 第一优先级）；COS 四方联合评估征询（b06c4949→CTO）；SDE TOS 实勘卷 e73b1ef86
- 域界: 本卷=技术面（架构形态/取舍与可行性/独立进程+域 daemon 落法/SendMessage 进程通信实现路径/工作量与风险）；产品定义归 CPO·排程归 COO·治理名册归 COS

## 〇 · 结论先行

**技术面：方向可行（APPROVE 技术面）·建议 TOS + TriRLC 两域试点分阶段·须先立三条硬约束。**

一句话形态：**统一形 = 1 个域级 daemon（五身份之一）+ N 个按名注册的独立席位进程（daemon 级常驻）+ SendMessage 经域 daemon 真投递 + notify/seat-wake 域兜底**。不启席、只启域 daemon 形合法（现 TriMMC/TriMLC/TriRMC 形保留）。

三条硬约束（本轮先裁）：

1. **「独立进程」的增量 = 生命周期解耦 + 命名注册，不是 OS 隔离**——TriRLC 现役 14 席本来就是独立 OS 进程（daemon spawn 的 child process·每席一进程）。改形要买的是：daemon 重启席不死 / 按名 attach / 跨域同形。代价 = 加一层轻「本地控制面」（注册表+心跳+loopback 投递），**不是**复刻 Claude Code 整套 harness。
2. **资源账先行**——TOS 实测 4 vCPU · 总 7456MB · available 6530MB；现役最大 dsh 进程 RSS 约 189MB。14 席全常驻 node 进程估 1.4–2.7GB（占可用 19–36%）· 目标机（TriRLC）内存更紧 → **先实测 RSS 再定常驻档位**（全常驻 vs 热席常驻+冷席按需）；上限 env 可调（兜底三律）。
3. **与增补二排序**——增补二方案 A（daemon 内会话表·无子进程·每回合现读配置）与增补十二（独立进程形）是互斥的席位承载形态：**同域不可两形并跑**。技术面建议：增补十二为 TOS/TriRLC 试点主形（CEO 已定第一优先级）；增补二 A 退为「不启 THC 席的域」轻形或留对照（与 CPO 卷同调）。

## 一、CEO 口谕要点（照录）

- **形态**：14 个 CLI 命名的独立进程启动且 daemon 级常驻 + 一个域级 daemon（五身份可选：TriRLC / TriRMC / TriMMC / TriMLC / TOS，按部署位置启用；可用自研 CLI-THC，也可不启用 THC、就只启用域 daemon）。
- **可扩席**：THC 同 Claude Code 一样可建超过 14 席（按 TriCompany source-agents 定）。
- **席间 SendMessage 进程通信**；**notify+seat-wake = 域兜底机制**。
- **试点** = TOS 和 TriRLC；优先级 = DEM-055 第一优先级；评估 = CPO/COS/COO/CTO 四方联合评估。

## 二、as-is 现状：三形态并存（2026-12-22 现查）

| 域 | 域级 daemon | 席位进程面 | 席间通信 | 形态标签 |
|---|---|---|---|---|
| TOS | TOS 8708（TCOS·DaemonDispatchExecutor） | 14 席 dsh acp 池（acp-<seat> profile·dsh 0.3.0-rc.4·stdio serve 每客户端一进程·按需） | 无席间直通（走 TOS dispatch 投递） | acp 池形（外部引擎 dsh） |
| TriRLC | 8711（目标机） | 14 席 trirlc chat --headless 常驻**子进程**（seat-sessions.ts·懒拉起·--resume 续档·单飞闸·超时硬清） | SendMessage=进程内桩（无投递）；实投走 notify/seat-wake 或 TOS dispatch | headless 子进程形（自研 THC） |
| TriMLC | 8713（dev） | —（daemon 内 agentLoop 入口） | — | 仅 daemon 形 |
| TriMMC | 8712（sg） | — | — | 仅 daemon 形 |
| TriRMC | 8710（河源） | —（headless 族） | — | 仅 daemon 形 |

关键现势事实（live 读数）：

- **TriRLC 席进程**：seat-sessions.ts spawnSeat → `node dist/cli.js chat --headless --agent <agent> -n <seat> --timeout-ms 300000 [--model <m>] [--resume <id>]`；stdio 三管（stdin/stdout/stderr）；child env 显式钉 TRILC_PROJECT_ROOT / TRILC_SEAT_DOMAIN_NOTE / TRILC_SEAT_NAME（席级 cwd / writeAllowlist / allowedTools 卡片字段已有）。「-n <seat>」= CLI 命名已同锚。
- **TriRLC 投递/入口面**：`POST /internal/v1/agents/{employeeId}/message`（app.ts:2609·seatManager.deliver·回 {ok,reply,task}）· `/internal/v1/agent`（app.ts:3163-3260·connMgr connected 时先代转 TriMMC·失败→本地 agentLoop fallback）· `/internal/v1/tasks/submit`（app.ts:3766）· `/v1/messages`（2904+）· `/chat/completions`。
- **SendMessage 工具**：src/tools/send-message.ts = 进程内 Map 桩（from 硬编码·无投递/无持久化/无消费方）——**不可当实现基底**（增补十一所记）。
- **TOS 面**（SDE 实勘 e73b1ef86）：在役派工 = DaemonDispatchExecutor → `POST /internal/v1/agents/{employeeId}/message`（入口 8708 /v1/dispatch 等）；routes 表 r-→8711（TOS legS → 目标机 TriRLC）· m-→8713（relay→dev TriMLC）· r-duty-→8710 河源 RMC · m-duty-→8712 sg MMC；`/internal/v1/tasks/submit` 在役调用方=无；TOS THC 现役仅 BOD acp-ssh→dsh acp-board（THC 纯 ACP 客户端·不注册本地工具）。
- **TOS 14 席 dsh acp 池**（DEM-054·验收 661d3d483）：acp-<seat> profiles·dsh 0.3.0-rc.4·stdio serve 按客户端一进程·session.v4 档 resume。

## 三、目标形态的技术定义（seat contract）

### 3.1 术语

- **域级 daemon（五身份）**：= 现有五个 daemon（TriRLC/TriRMC/TriMMC/TriMLC/TOS），不新增第六种进程。职责：路由 / 席位注册表 / 投递 / 兜底 / 会话档。
- **席位进程（THC seat）**：一席一名一进程；命名=source-agents 正名（TriRLC 现形 -n <seat> 已同锚）；独立启动（非 daemon child）；daemon 级常驻（daemon 在则席在）。
- **席位契约 seat contract（引擎中立·最小三件事）**：
  ① 注册：`hello {seat, pid, sessionId, capabilities}` + 心跳；
  ② 投递帧（user envelope）：`{from, to, summary, message, message_id}`；
  ③ 结果帧：`{ok, reply, session_id}` + 中间 stream_event 帧。
  引擎可换（THC stream-json 或 dsh acp），契约不变。
- **SendMessage**：经域 daemon 的消息投递（主通道）；**notify+seat-wake** = 域兜底。

### 3.2 「统一」的边界（技术面建议）

- 统一的是：进程拓扑（1 daemon + N 席）· 寻址（按名）· 消息语义（SendMessage）· 兜底（notify+seat-wake）· 审计锚（message_id）。
- 不强制统一：引擎内部实现（THC / dsh）；也不强制所有域启 THC 席（只启域 daemon 合法）。
- 引擎并存期：TOS 试点用自研 THC 席进程；DEM-054 的 dsh acp 池留作回滚锚 / 对照臂——**并存但不同时接 dispatch 流量**（切换走开关）。

## 四、取舍与可行性（逐条技术判断）

### 4.1 独立进程 vs 现状子进程

- 现状（child_process + stdio pipe）优：现成；已过 B4/BN1 四件可靠性（sessionId 续档·单飞闸·waiter 绑定·超时硬清）；零新基建。
- 改独立进程（detached）的增量：
  - 收益：daemon 重启不杀席；按名 attach（TUI/外部/他域）；跨域同形（TOS 与 TriRLC 一份 seat contract）；席数=roster 驱动（>14 天然支持）。
  - 代价：新控制面（注册表 name→pid/endpoint/sessionId·心跳·本地传输·重名/孤儿/僵尸处理·daemon 重启后的 re-attach）。
- **落法（建议轻形·不新建 broker）**：
  - 传输走 **loopback HTTP**（现役已有 daemon HTTP 面·Windows 目标机与 Linux TOS 同形）——避免 unix socket / named pipe 两套实现；
  - 席进程启动后 `POST /internal/v1/seats/hello {seat, pid, sessionId}` → daemon registry 记 name→seat runtime；心跳 30s 级 → 超时标 stale；
  - 席进程 detached spawn 由「席位启动器」拉起（Linux: systemd-run/setsid · Windows: schtasks/Start-Process 独立）；daemon 只看注册表+探活，不做父进程；
  - daemon 重启 → 读 registry → 按名 re-attach 或 re-deliver；席重启沿用现 seat-sessions 的 --resume（sessionId 落盘）；
  - 回滚：一 flag 回旧 seat-sessions 子进程形（同 deliver 接口即插即换）。
- 可行性结论：**可行**·工作量集中在一个「席位注册表 + 投递」小控制面（TriRLC 试点估 ≤2 人日）·不引入外部依赖。

### 4.2 常驻与资源账（硬约束）

- TOS 现查（2026-12-22 18:43 +08）：Mem 7456 total / 6530 available / 4 vCPU；最大进程 dsh acp-board RSS ≈189MB（193348KB）；TOS server 95MB · 另 node 92MB · bod-relay 83MB。
- 估：14 席全常驻 ≈ 14×100–190MB = 1.4–2.7GB（占 TOS 可用 19–36%）。
- 目标机（TriRLC·Surface Pro 1 级小内存机）更紧——必须实测。
- 建议（裁决点）：
  - 试点期 = **「热席常驻 + 冷席按需拉起」**（缺省 lazy 同现 TriRLC seat-sessions：首次 deliver spawn 后不回收），而非启动即 14 席满驻；
  - 常驻上限/阈值 env 可调（例 TRILC_MAX_RESIDENT_SEATS·缺省=roster 数）——兜底三律（配置化·显式配置优先·可探）；
  - 试点首测=「单席 RSS + 14 席全驻成本」（STE/SDE 读数）→ 再定档位。
- 口径说明：CEO 口谕「daemon 级常驻」= 席生命周期与 daemon 同级（daemon 在则席恒在）；技术面理解 = **常驻语义**·拉起时机可为懒拉起（拉起后不回收）。

### 4.3 引擎选择（自研 THC vs dsh acp）

- THC = TriMetaverse Harness CLI 统称；TriRLC 现役席 = trirlc chat --headless（stream-json·agent-core loop.ts + TriModel）。
- TOS 现役 = dsh 0.3.0-rc.4 acp 池（DEM-054·12-19 毕）。
- 建议：试点 TOS 用 THC 席进程（统一 THC 形态字面义）；dsh 池并存留回滚锚；seat contract 中立 → dsh acp 亦可作落地实现（薄帧翻译层）。
- 风险：双引擎分叉 → 同一套 contract test 跑两引擎；观察窗后定弃留。

## 五、SendMessage 进程通信实现路径（含兜底判据·答 COS 3.2 面）

### 5.1 现状

- TriRLC send-message.ts 进程内桩 → 弃。
- 现役席间实际投递 = notify/seat-wake（外腿）或 TOS dispatch → /internal/v1/agents/{id}/message。
- 已存在的 deliver 端点 = `POST /internal/v1/agents/{employeeId}/message`（body {message, timeoutMs}·x-internal-token）。

### 5.2 最小实现（复用既有件·不新建 broker）

1. 新端点 `POST /internal/v1/messages/send`（domain daemon·loopback）：body {from, to, summary, message, message_id} → daemon 校验 from（见 5.3）→ 查 seat registry → 同域：deliver（busy→DEFER 入席 inbox；idle→唤醒）→ 返 {ok, message_id, delivered: delivered|queued|deferred, queue_len}。
2. 跨域：域 daemon 转 TOS 8708 /v1/dispatch（或 routes 表）→ 对端域 daemon `/internal/v1/agents/{id}/message`。跨域路由规则不变（COS 面）。
3. 席→daemon 通道：seat 进程 env 注入 daemon base（例 TRILC_DAEMON_URL=127.0.0.1:8711）+ seat token。
4. 收件形态：对端席收到一行 user envelope，含 from: <seat> / summary / message / message_id；席内 SendMessage 工具实现 = POST 5.2.1。
5. 消息形态（答 COS 3.2 问）：to（席正名）·summary（短标）·message（正文）·message_id（uuid·稳定）·from（由传输层认证·见 5.3）。

### 5.3 身份与鉴权（from 不得可伪造）

- 现状：单 X-Internal-Token·无 per-caller 身份（增补十所记）→ 不能为 SendMessage 的 from 背书。
- 提案：**每席一枚 seat token**（env TRILC_SEAT_TOKEN_<SEAT> 或 seats-rlocal.json 卡字段·值不入日志/不入卷）；daemon 由 token→seat 映射校验请求 from（不符→403 fail-closed）。
- 试点允许 loopback-only 绑定 + 单 token 起步；须在卷/台账记录「from 弱认证」状态与升级时点。

### 5.4 持久 / 去重 / 兜底判据 / 审计锚

- 每席 inbox 落盘（JSONL·每席一档·ack 位）→ 消息不丢；message_id 幂等：同 id 重投=去重。
- 兜底：notify+seat-wake 保留——触发判据 = daemon 不可达 / deliver 返 ok:false / 席未注册超窗；**双投抑制** = 同一 message_id 幂等（notify 侧信封亦带 message_id）。
- 审计锚（答 COS 3.3 面）：daemon 侧 message journal（jsonl：ts / from / to / summary / message_id / outcome）供 COS 台账对表；message_id 全链路稳定（同本席跨会话 msg_id 形）。
- 同步/异步语义：默认**异步**（投递即回 message_id+状态）；要回执的调用方看 inbox/result 事件。与现 deliver 的同步 reply 形分开（不混）。

### 5.5 工作量

- 端点+messages journal+inbox 持久 ≈1.5–2 人日；seat token ≈0.5–1 人日；契约测试 ≈0.5 人日。合计 ≈2–3.5 人日（含测试）。

## 六、试点落地路线（技术依赖序·排程归 COO 面）

- **Phase 0**（本轮）：四方合流 → COS 21:30 前合流卷 → CEO 批（D-116 批前零动工）。
- **Phase 1 公共件**（seat contract 定稿 + SendMessage 端点 + registry）≈2–3 人日（FSD 落码）。
- **Phase 2 TOS 试点**（THC 席进程形·≈2–3 人日）：
  - TOS 14 席 THC 席位进程启动器（detached/常驻）+ 注册；TOS 8708 按名投递往返；验收 = 先 1→1 双向 SendMessage 再扩 14 席·按名寻址·daemon 重启席存活/re-attach·双投抑制·notify 兜底一例。
  - DEM-054 dsh 池保留回滚锚。
- **Phase 3 TriRLC 试点**（≈2–3 人日）：
  - seat-sessions 子进程 → 独立进程（可先兼容两形并存·switch 选形）；--resume / 单飞闸 / 超时 / 白名单 / 工具过滤与现行为对表；观察窗。
- **Phase 4 推广**（TriMMC/TriMLC/TriRMC 按需；可只启 daemon）。

总估：试点两口 **4–8 人日**（FSD 落码 + SDE 部署 + STE 门禁）·不含推广。

## 七、风险清单与缓解

| # | 风险 | 级 | 缓解 |
|---|---|---|---|
| R1 | 资源超限（14 席常驻内存·小内存机） | 高 | 先实测 RSS；热席常驻/冷席按需；上限 env 可调；OOM 观察 |
| R2 | 控制面新构件（注册/心跳/re-attach） | 中 | 轻形 loopback HTTP；复用 seat-sessions 既有可靠四件；试点门（杀 daemon 验席存活） |
| R3 | 增补十二 vs 增补二 互斥 | 中 | 本轮定序：十二为主形·二 A 退位/对照；同域不可两形并跑 |
| R4 | 双引擎分叉（dsh 池 vs THC 席） | 中 | seat contract 中立；契约测试；回滚锚并存 |
| R5 | from 伪造 / 单 token 弱认证 | 中 | per-seat token；loopback only；fail-closed |
| R6 | 双投（SendMessage 主 + notify 兜底） | 中 | message_id 幂等 |
| R7 | 跨 OS 进程守护差（Windows 目标机 vs Linux TOS） | 中 | 传输 loopback HTTP 同形；拉起/守护各 OS 原生（schtasks/systemd）；契约不含 OS 细节 |
| R8 | 席数 >14 扩容 | 低 | roster（source-agents）驱动；无名席不上进程（COS 面） |
| R9 | 迁移窗席连续性（COO 面问） | 中 | 会话=agent-core session-history JSONL 档（--resume 续档现役在）·迁移不丢档·需实测一例 |
| R10 | 重启风暴 / 运维噪声 | 低 | supervisor 退避（acp-pool-manager NRestarts 教训照役） |

## 八 · 候四方合流与 CEO 裁的三点（CTO 面）

1. **形态定稿**：统一形定义（§三）；「常驻」= 生命周期语义·拉起时机可懒（热席常驻 + 冷席按需）——请 CEO 确认是否接受分档常驻（或要求启动即全 14 席）。
2. **引擎与存量**：TOS 试点用 THC 席进程 + DEM-054 dsh 池并存作回滚锚（不同时接流量）——请 CEO 确认。
3. **增补二排序**：增补十二先·增补二方案 A 退位/推后（同域不可两形并跑）——与 CPO 卷同调，请 CEO 裁。

## 使用依据

- CEO 2026-12-22 口谕（BOD §1063·167b891cf·DEM-055 增补十二 第一优先级；增补十/十一）
- SDE TOS 实勘卷 e73b1ef86（2026-12-22 16:15）
- TriRLC src/orchestration/seat-sessions.ts（spawnSeat args/env/child stdio）· src/cli/chat-headless.ts · src/tools/send-message.ts（进程内桩）· app.ts 端点（2609 / 3163-3260 / 3766 / 2904+）
- TOS tcos.env TCOS_DAEMON_ROUTES（键/URL 读·无值面）· acp-pool-manager.py v3 头注 · TOS free -m 与 ps RSS 现查（2026-12-22 18:43 +08）
- 本席前卷：cto-lc-headless-eval-20261219（四象限）· cto-two-group-matrix-20261219（两组服务域矩阵）· DEM-054 验收卷 661d3d483
- COS/COO/CPO 同批面卷（demand-pool-attachments/DEM-055/ 三卷）
