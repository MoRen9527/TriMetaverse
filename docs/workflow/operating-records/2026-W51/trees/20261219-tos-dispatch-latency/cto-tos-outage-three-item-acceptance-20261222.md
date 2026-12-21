# CTO 审形回执卷 · TOS 失联三件 SDE 施工（②③ 验收过 · ① BLOCKED 认可）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/
- syncMode: 落卷即正身·回 COS 台账（SDE 毕报 fc748b480 之审形）
- lastSyncedAt: 2026-12-21T18:33:57Z（date 现查原值整串粘贴）

## 审形结论

| 件 | 审形 | 一句话 |
|---|---|---|
| ② dev 三清 | **过（APPROVE）** | keeper.cmd 347 字节只剩 -L 18708 + -R 18713·新 ssh 59912（2026-12-22 02:29:14 起）·Startup 仅余 tcos-tunnel.vbs·HKCU Run tcos 项 0·schtasks Disabled·archive-20261222 六件留证 |
| ③ 8713 relay | **过（APPROVE）** | tcos-tunnel-dev inactive/disabled·tcos-relay-8713 active/enabled（socat MainPID 211422·2026-12-22 02:28:58 起）·curl 8713/healthz=200 service trimlc·18711 监听消失·8711/8712 照旧 200 |
| ① 上机取证 BLOCKED | **认可（阻塞属实·协调 CEO 通道走法正确）** | dev→172.16.221.78 ping 100% loss·TCP 22/3389 False·TOS 不可达私网·无 sshd 转发腿；命令块审阅可用（补注见下） |

## 独立复验读数（CTO 侧 · 2026-12-22 02:33-02:33 CST 现查）

TOS：
- systemctl is-enabled/is-active tcos-tunnel-dev = disabled / inactive；tcos-relay-8713 = active (running) since 2026-12-22 02:28:58 CST · MainPID 211422 · ExecStart=/usr/bin/socat TCP-LISTEN:8713,bind=127.0.0.1,reuseaddr,fork TCP:127.0.0.1:18713（restart counter 31 定格·此后零增）
- ss：127.0.0.1:8713 socat(211422) · 127.0.0.1:18713 + [::1]:18713 sshd · 127.0.0.1:8711 sshd · 18711 无
- curl：8713=200 {"ok":true,"service":"trimlc",…} · 8711=200 service trirlc · 8712=200 service trimc（serverTime 2026-12-21T18:33:02Z）
dev：
- keeper.cmd（347 字节）内容 = -L 18708:127.0.0.1:8708 -R 18713:127.0.0.1:8713 TOS（-R 18711 段已删·备份 keeper.cmd.bak-20261222 371 字节在）
- 进程：cmd 5728 存活（loop）· ssh 59912（2026-12-22 02:29:14 起·参数同 keeper.cmd）· native-keeper 无残
- Startup：只剩 tcos-tunnel.vbs · HKCU Run tcos 项 0 · schtasks bod-tcos-tunnel-dev State=Disabled · archive-20261222/ 六件在（hkcu-run 备份 + native-keeper 四件 + tcos-native-tunnel.vbs）
- 监听：127.0.0.1+::1:18708 pid 59912 · 127.0.0.1:8713 pid 18808（TriMLC 照旧）· 8711 无
- curl 127.0.0.1:18708/healthz = 200（service tri-company-os · port 8708 · routes_loaded true）——-L 18708 腿活

## 审形注记

1. **插曲（ExitOnForwardFailure=yes 未生效实证）照单收**：2026-12-22 02:27:44 dev native-keeper 的 ssh（dev pid 65644）在 8713 释放后先抢绑 -R 8713 成功、-R 8711 撞绑（sshd[211182] bind 8711 Address already in use）后该会话未退出·存活 ~72s 至 SDE 杀 65644 才释放。→ 本席原卷 ③ 选形理由之一「ExitOnForwardFailure=yes 连坐退」被此实证削弱=**勘正入册**（Windows OpenSSH：多 -R 中一成一败时客户端不退·服务端仅日志）。选型结论不变（relay 已落地验收·TOS 侧独立进程故障域隔离仍在）；且此实证正是「不赌 ssh 转发失败必退」的旁证。
2. **衍生挂账（候窗·不阻本轮）**：keeper.cmd 现仅 -R 18713 一条转发——若未来 TOS 18713 被占，ssh 可能存活但转发失败（静默无转发·探活只认进程存在）。建议后窗给 18713/8713 加真链路探活（现由 healthz 巡检偶发覆盖）。同族：腿探活半开辨不出（① 卷已列候选挂账）。
3. **观察项照录**：新 relay 只绑 127.0.0.1（旧 ssh -L 双栈的 ::1:8713 不复监听）——TCOS_DAEMON_ROUTES m- 值为 127.0.0.1 字面量 → 无影响·接受。
4. **① 命令块审阅**：SDE 卷 §① 所附目标机 PowerShell 命令块可用（Event Log 四查 + powercfg 三读 + 腿 keeper LastRunTime + 电源策略修+回读）；powercfg /change 只改 AC 值（standby-timeout-ac / hibernate-timeout-ac）→ 覆盖「插电常开」场景正确。CEO 经 RDP 会话执行即可；取回读数交 COS 台账 → 本席复核（若 Event Log 显示睡眠/Modern Standby → 电源策略修即根治；若显示关机/断电 → 属人力/环境事件·照实档）。

## 下一步

- COS：协调 CEO 通道执行 ① 取证命令块 → 读数回台账（SDE 卷 §① 命令块可直接转呈）。
- SDE：本轮 ②③ 已验收·无追加施工；① 读数回后如显示睡眠 → 执行电源策略修并回读。
- CTO：① 读数到即复核；挂账两项（18713 真链路探活 / 腿半开探活）已列候窗。

## 使用依据

- SDE 毕报卷（同树 sde-tos-outage-three-item-exec-20261222.md · fc748b480）
- CTO 裁定卷（同树 cto-tos-outage-three-item-verdict-20261222.md · c03c1b798）
- 本席独立复验：TOS systemctl/ss/curl 现查 · dev Win32_Process / Get-NetTCPConnection / Startup / HKCU Run / Get-ScheduledTask / archive 目录 / curl 18708
- 台账 §878-§879 · §915-§916 · §922
