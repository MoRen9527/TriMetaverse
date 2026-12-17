# TOS per-seat TUI 接入·详细分析文档（CEO 呈阅卷·批前零动工）

- sourceOfTruth: 本卷（CEO 2026-12-16 23:19 口谕③「这套写个文档给我，我要看详细的分析」·SDE 归口）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 实勘基线: 2026-12-16T15:25:06Z（=23:25:06+08·TCOS /v1/seats/summary generated_at 原值锚）TOS 活体探针（本卷 §〇）+ b10 卷族四件（relay 部署/daemon-attach/dispatch-auth/bodchat 取回）+ relay-server.ts 源面
- 性质: **分析文档·批前零动工**（全篇无施工动作·裁决面归 CEO/CTO）

## §〇、现势总览（活体实勘 2026-12-16 23:25）

| 面 | 读数 |
|---|---|
| CEO 现役 TUI 链 | `/srv/fleet/bin/bod-chat`（bash wrapper·B10 缺③统一 TUI 2026-12-14 换装）→ node TriRLC dist/cli.js chat **--bod** → **ws://127.0.0.1:18714**（TOS 本机 relay·零隧道）→ bod-relay.service（**active+enabled·M-6 已激活**）→ HolderTurnRunner → **dsh22 BOD 会话** |
| 旧链 | tcos-bod 8709（dsh 直服）=**inactive**（退役 standby·bod-chat python 复刻件已归档 bak-pre-node-tui） |
| relay 面 | relay-server.js 库形+relay-main.js 入口（active）·鉴权=X-Internal-Token 族 token→seat 反查（seat==ceo）·ArbiterQueue 优先级 ceo/human/task/remind·journal=/srv/fleet/bod/relay-dispatch-journal.jsonl·回填 200 轮·loopback only |
| 席会话宿主矩阵 | BOD=TOS 本地（dsh22·relay 专用）；**13 席=全在域机**（本机 8711/8713·sg 8712·河源 8710——TCOS /v1/seats/summary 员工 14/live 43/online 29 全域机承载）·**TOS 零非 BOD 席进程** |
| TUI 后端族 | TriCode B10 TUI **三后端=daemon/acp/daemon-attach**（CEO 01:13 勘正：bod 不单列=acp 的 TOS 预设形·协议层同族·「出厂预插好 TOS 线」现成形）；attach 形已实现+活体六断言 PASS·r-cos 实证：TUI↔daemon-held 帧双通·退出不杀席·重开续史 |
| 跨机口 | TOS 本机回环：8710（R4 隧道→河源 daemon）·8712（tunnel-sg→sg daemon）·8711/8713（本机笔记本腿 sshd 端点→本机 daemon）——**四域 daemon 口 TOS 回环全可达** |
| 鉴权新料 | TD-024 今日 release：caller 表新 5 席键（ceo/m-duty-cos/r-duty-cos/r-cos/m-cos）+daemon 表四域键（mmc/mlc/rmc/rlc）双读窗在役——**per-seat TUI 的 token 形料已备** |

## §① TOS 侧 per-seat 会话通道

**现势**：会话通道=BOD 专用双代（现役 relay 18714 单席 + 退役 8709）；per-seat 通道不存在——非 BOD 席的会话进程宿主全在域机，TOS 只有调度面（TCOS 8708）与 BOD 面面。

**路线两案**：
- **A（推荐）·TUI 客户端化+attach/relay 路由**：TOS 不新增席进程——TUI 经回环隧道腿直连域 daemon 的 attach WS（8710/8711/8712/8713 的 `/internal/v1/seats/{seat}/attach`·daemon-attach 形现成）或经泛化 relay 转发。席会话宿主不动（对齐四域 daemon-plane locality 矩阵）。
- B·TOS 本地宿主化（详见 §④）：TOS 起非 BOD 席进程——架构扩边案。

**依赖**：A=attach WS 的 TOS 侧可达性（已满足·隧道腿现役）+每席内部 token 在 TOS 侧投影（TD-024 daemon 新键值=TOS tcos.env 已有·同源可引）；B=CC 宿主上 TOS+全席 launch面+模型端点+存储面（重）。

**工作量估**：A=relay 泛化或 TUI 直连腿接线，FSD 1-3 天窗级；B=3-5 天窗级+矩阵改边（另议）。

**风险**：A=attach WS 帧鉴权 token 的 TOS 投影面（值面分发纪律 D-46 照守）+席忙 UX（seat_busy 排队已实现）；B=TOS 职责漂移（调度面变宿主面·与 daemon-plane locality 矩阵冲突·relay/TCOS 职责边界重划）。

## §② relay 按席路由映射

**现势**：relay=**BOD 专用单席形**——token 反查钉 seat==ceo·HolderTurnRunner 钉 dsh22（BOD 会话 holder）·ArbiterQueue 全局单队·journal 单路。

**按席泛化三件**：
1. **HolderRunner 按席注册表**：bod=dsh22 现形保留；CC 席=attach 代理形（不经 dsh——CC 席 holder=域 daemon SeatSessionManager，relay 转 attach WS 代理而非本地 spawn）。
2. **ArbiterQueue 按席分队列**：现全局单队列拆 per-seat 队（priority 族保留）——防跨席阻塞。
3. **鉴权/路由按席**：token 反查表扩席键（TD-024 caller 新键族=现成料：ceo/m-duty-cos/r-duty-cos/r-cos/m-cos+daemon 四域键双读窗）；journal 按席分路（`relay-dispatch-journal.jsonl` → per-seat 路径或字段隔离·append-only 照守）。

**依赖**：TD-024 D3 新键窗（今日已落 ✓）；TriCode WebSocketTransport（在役）；M-6 激活已毕（bod-relay active ✓——泛化改在役面上做=窗内段纪律照守）。

**工作量估**：FSD 2-4 天窗级（注册表+分队列+按席鉴权+白盒扩案；relay 31 白盒基线在档可续）。

**风险**：在役 relay 改形=现役 CEO 通道行为变更（**CTO 窗裁+灰度序**：先影子端口/并行 relay 实例验证再切主口）；token 投影值面纪律；回填 200 轮按席语义。

## §③ TUI 端 per-seat 连接形

**现势**：TUI=TriRLC cli.js chat（node 统一渲染·CEO 本机 bod-chat.cmd 同源同渲染）·后端族四件（daemon/acp/bod/daemon-attach）——**per-seat 的 TUI 能力已内建大半**：daemon-attach 后端=`--agent <席>` 发现+预检运行中常驻席+attach（origin 标签 holder/tui·席忙排队·退出不杀席·重开续史·活体六断言 PASS）。

**接线三件（TOS 位）**：
1. `chat --agent <席>` 的 daemon-attach 后端 base 可配化：本机形=127.0.0.1:8711；TOS 形=按席域路由表（rmc/r-duty-*→127.0.0.1:8710·rlc/r-*→18711·mlc/m-*→18713·mmc/m-duty-*→8712——四腿现役回环全通·零新隧道）。
2. per-seat token 投影：TUI 侧 attach auth 帧 token=对应域 daemon 内部 token（X-Internal-Token 同源·TD-024 daemon 新键双读窗值=TOS env 已备）。
3. 入口 wrapper 泛化：`/srv/fleet/bin/bod-chat`（BOD 专口）旁增 `/srv/fleet/bin/seat-chat`（`seat-chat <席>`·按域路由表选 attach base+token 键）——CEO 单入口习惯保持（一个 TUI·席参数切换）。

**依赖**：TriCode TUI attach 后端（已实现）+域路由表（本卷 §① 已列）+token 投影（值面纪律照守）。

**工作量估**：FSD 1-2 天窗级（后端 base 可配+路由表+wrapper；活体断言套照 daemon-attach 六项复用）。

**风险**：低——attach 形活体已验证；新增面=跨机腿的 WS 稳定性（隧道腿现役成熟）+席忙/离席 UX（预检失败回自起形照旧=断链面 CEO 明示接受语义需 per-seat 复述确认）。

## §④ TOS 上启动非 BOD 席的会话进程面

**现势**：TOS 零非 BOD 席进程——13 席会话宿主=域机（daemon-plane locality 矩阵·CEO 2026-10-14 定谳机位），TOS=TriCompany OS 调度+relay 面。

**两案对照**：
- **B（推荐）·TOS 不启席进程**：席会话宿主不动，TUI/relay 走 §①A+§② 泛化——TOS 保持调度面纯粹性；非 BOD 席的「TOS 会话进程面」=**零新增**（需求由客户端化满足）。
- A·TOS 本地宿主化：TOS 起 CC 宿主+全席 launch 面（node22 在役✓但 CC 宿主/模型端点/seat 存储/心跳 reaper 全套新建）=四域矩阵改四域半（TOS 变第五宿主面）——架构扩边。

**依赖**：B=§①②③ 全件；A=CC 宿主部署+13 席 launchers+模型端点路由+TCOS seat-registry 扩 TOS 域键（os-central 已预留）+存储/心跳全套。

**工作量估**：B=含于 §①②③；A=FSD 3-5 天窗级**+架构改边裁决成本**（daemon-plane locality 矩阵修订=CEO/CTO 级）。

**风险**：A=矩阵职责漂移（调度面/宿主面混装·心跳/ reap 面重复建设·域席与 TOS 副本双活冲突）；B=低（客户端化·矩阵零改）。

## §总路线建议（候裁决）

**建议组合=①A+②泛化+③TUI 接线+④B**：TOS 零新增席进程；TUI `seat-chat <席>` 经现役回环隧道腿 attach 域席（近途）；relay 泛化按席（远途/无人值守 face 备用）；分两窗走——窗1=§③ TUI 接线（1-2 天·attach 形活体已验证风险最低·CEO 可先得 per-seat 能力）；窗2=§② relay 泛化（2-4 天·在役面改形走 CTO 窗裁+灰度）。**批前零动工照守**。

## §补·daemon 后端同席防呆实勘（CEO 01:13 问句「同席已活会不会双开」·2026-12-17 01:29 源面实勘）

**直答：不会双开——SeatSessionManager 三道防呆形**（TriRLC src/orchestration/seat-sessions.ts 源锚）：

| # | 防呆形 | 源锚 | 语义 |
|---|---|---|---|
| 1 | **幂等闸** | L313-320「幂等：已 running 零动作」`existing && exitCode===null && !killed → return` | 同席进程在位=spawn 请求零动作（不产第二进程） |
| 2 | **resume 续档** | L5「崩溃后下次 deliver 自动 --resume 重连」+L144-145 sessionId 落盘续档（内存态优先·落盘档兜底） | 进程死后重生=同一 sessionId 续线（会话唯一·非新开线） |
| 3 | **单飞闸 seat_busy 两道** | L10/L87-88：CLI 内层 busy 拒=第一道+管理器层 busyTurn waiter=第二道 | 同席并发轮不重叠（拒/排队·B10 四点修③排队观感在档） |

- **看板形路线确认**：多席同屏天然走 **daemon-attach 形**（attach 总线订阅已活席·「绝不静默自起第二会话」在档——daemon-attach 收口卷）——CEO 判断与实现一致；daemon 后端（默认新起形）仅用于席未活时的首轮拉起（懒拉起=首次 deliver 时 spawn·L5）
- TUI daemon 后端与 holder 同走 SeatSessionManager（attach 收口卷：deliver 复用原单飞闸·holder /agents/{id}/message 路径不改）——防呆闸对所有调用方统一生效
- per-seat 看板接线含义（§③ 续）：`seat-chat <席>` 各窗独立 TUI 进程各 attach 各席=零双开风险面；单窗多席看板=attach 形多席订阅（后端能力在档·UI 面候 TriCode 排工）

## §使用依据

- TOS 活体探针（23:25:06+08 窗·bod-relay active/8709 inactive/bod-chat wrapper/TCOS summary/隧道腿谱）
- b10 卷族四件（bod-relay 部署卷/daemon-attach 收口卷/dispatch-auth 修复卷/bodchat 取回卷）+ relay-server.ts 源面（TriCompany dev）
- TD-024 今日 release（D3 caller/daemon 新键双读窗=per-seat token 料源）
