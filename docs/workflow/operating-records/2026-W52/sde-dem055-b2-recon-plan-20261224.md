# SDE 部署批首步卷 · DEM-055 B2 试点三域分工部署（现况核对 + 回滚预案 + R17 基线）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-dem055-b2-recon-plan-20261224.md
- syncMode: 部署批首步（现况核对·回滚预案·R17 基线·阻滞点呈报）
- lastSyncedAt: 2026-12-24T11:55:53Z（时刻现查·+08=19:55:53）
- author: SDE 小布（m-sde bcc6d8）
- 令源: COO B2 重发派工 7ef1143a（19:02:24 +08 信面）+ COO 准起手答（19:54:21 +08 信面）+ 增补二十七任务书 §七 COS 联署（authorized=true·TS 2026-12-23T16:36:42Z）+ 增补十三 三域试点配置矩阵
- 状态: `B2_RECON_DONE`（首步毕·候 R17 单席实测口径 + thc exec 接线口径；未施工）

## 一 · 三域现况核对（19:54–19:55 +08·只读）

| 域 | 目标机/口 | 现况 | 目标矩阵（增补十三） | 差 |
| --- | --- | --- | --- | --- |
| TOS | TOS 机 8708 | healthz ok·service=tri-company-os（legacy trirmc-os）·version 1·uptime ~759761s·PID 152041（Dec 16 00:50 起）·cwd=/srv/deploy/tricompany/releases/20261215T165040Z-93c1be0684c4·env TCOS_PORT=8708·TCOS_DAEMON_ROUTES 4 路由（r-duty-→8710·r-→8711·m-duty-→8712·m-→8713） | 总编排启用·域 daemon 开·THC 关·引擎 dsh acp | 域 daemon 开=在役 ✓；「总编排启用」现役落点/开关待核（见 §五-2） |
| TriRMC | r-hy 8710 | healthz ok·service=trirmc·cron jobCount 7·**degraded:true·consecutiveFailures 15**（既有态·如实注记）·PID 1941047（Dec 21 09:54 起）·cwd=/srv/fleet/TriRMC·env TRIRMC_PORT=8710·TRIRMC_EXEC_MODE=dsh | 保持（总编排关·域 daemon 开·THC 关·引擎 dsh headless） | **保持=零变更** ✓ |
| TriRLC | 本机 8711 | **停**（status running:false·port 8711·healthz false·pidfile 残值 46332·8711 无监听）·data-dir C:\Users\jedih\AppData\Local\trirlc（seats-rlocal.json 14 席在册·daemon.log 末 Dec 20 22:38） | 总编排关·域 daemon 启用·THC 启用·域+CLI 自研（14 席常驻+域=15 进程） | **需启 daemon 8711 + 14 席常驻（15 进程）** ← 本批主施工面 |

- 14 席名册（seats-rlocal.json·在册 14）：r-cos·r-cao·r-cfo·r-cho·r-cmo·r-coo·r-cpo·r-cso·r-cto·r-fsd·r-pm·r-rdt·r-sde·r-ste（与 seat-sessions.ts DEFAULT_SEATS 一致）。
- thc-domain 出厂档与矩阵一致（tos=orchestration:true+seatProfile:dsh-acp·trirmc=dsh-headless·trirlc=thc-resident）。

## 二 · 回滚预案（先于施工）

- 施工前初始态留档：TriRLC 8711=停（status running:false·pidfile 残值 46332·无监听）·seats-rlocal.json 14 席在册未动·daemon.log 末 Dec 20 22:38；TOS 8708 与 TriRMC 8710 在役健康（不动）。
- 回滚步骤（TriRLC）：① `node dist/cli.js stop --port 8711`（或按 PID）停 daemon ② 按施工时记录的 seat PID 清单逐一停止 seat 进程 ③ 验 8711 不在听 + seat 进程零残留 → 回到初始态（停止态）。数据文件零删除。
- TOS / TriRMC：**零变更**（保持现役）→ 无需回滚；如后续动配置，先留档原文件再改。
- 通道保全：三台 ssh 管理通道现活（19:03 巡检在位）；本机执行面=本会话。
- D-121 四条照守：逐域逐台（本批三域互不依赖→逐域独立验收）·回滚预案先于施工（本节）·活体验证后收口·单腿翻新。

## 三 · R17 基线实测（15 进程上线前·先行）

- 本机（TriRLC 目标机 · TABLET=Surface Pro 7+ · 8 逻辑核）读数（19:54 +08）：
  - TotalVisibleMemorySize 16,594,112 kB（~15.8GiB）· FreePhysicalMemory 1,100,428 kB（~1.05GB）
  - 性能计数器 AvailableMBytes **1158MB**（可用余量紧）· Cache 156MB · Committed 34494MB
  - Top WS：Memory Compression 1857MB·Code 684/419/239MB·MsMpEng 303MB·WeChatAppEx 297MB·claude 296MB·explorer 289MB·Weixin 246/213MB·chrome 225/223MB
  - node 进程 49 个·WS 合计 139MB
- 观察：**本机可用余量 ≈1.16GB**——14 席常驻前必须先实测单席 RSS（起 1 席 chat-headless 测 RSS）；若 14×单席 RSS 超余量 → 照 v1 §4.2「上限 env 可调·实测作数（若超限候 CEO 报数降档）」→ 呈报候裁，不硬起。本席尚未起任何席。

## 四 · 阻滞点（候 COO/CTO 裁 / FSD 口径）

1. **thc CLI 执行层未接线**：dev top 8d7594b 的 cli-thc 对 domain / named 两模式仍 `exit 2 "not wired yet — P2.3/P2.4 pending"`（P3 卷注「cli-thc 薄执行层下窗补」·P2.5 候窗件族列明）。plan 层可产 argv 形：domain→`node dist/cli.js start`；seat→`node dist/cli.js chat --headless --agent <agent> -n <seat> --timeout-ms 300000`。→ **15 进程无 thc 入口**。问：以 plan argv 直接拉起（SDE 部署批代行）或候 FSD 接薄执行层窗？
2. **TOS「总编排启用」现役落点待核**：8708 现役 release 20261215T165040Z 的总编排开关/路由（amend16 提 `POST /internal/v1/orchestration/submit` 等）是否已在役·需否配置变更——候 CTO 给形/指路。
3. **R17 单席实测口径确认**：本席拟先起 1 席 chat-headless 测 RSS → 测算 14 席总账 → 过则全起、超则降档呈报（候确认）。

## 五 · 下一步（候令）

- 候 1/2/3 口径回执 → 按序：单席 RSS 实测 → 14 席+daemon 起（逐席记录 PID）→ 活体验证（8711 healthz·/internal/v1/registry/seats 14 席态）→ 收口读数入卷报 COO/CTO。
- THC 安装器写面 I2/I4/I6 同窗（待主施工面起手同批做·写前留档 hosts/ssh config 现值）。
- 优先序照 COO 答：云 SG 到位回执 → S1 优先（停 B2 当前步）。

## 六 · 使用依据

- COO B2 重发派工 7ef1143a · COO 准起手答（19:54:21）· 增补二十七任务书 §七 · 增补十三 配置矩阵
- CTO v3 卷 cto-dem055-amend14（§三 常驻档落法：TriRLC=域 daemon 1 + 14×`thc -n <seat>`=15 进程）
- 实测：tos / r-hy ssh 只读（ps·ss·/proc/PID/environ·healthz）· 本机 PowerShell 读数（status/内存/进程）
