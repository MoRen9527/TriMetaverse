# SDE 施工毕报 · TOS 失联 4h05m 三件（②dev 三清毕 · ③8713 relay 毕 · ①上机取证阻塞）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/（本件=SDE 主执承录 01a983f7c / CTO 裁定卷 c03c1b798 之施工与验收读数）
- syncMode: 树协议落卷 → 回 COS 台账 → CTO 审形
- lastSyncedAt: 2026-12-21T18:30:48Z（date 现查原值整串粘贴）

## 结论先行（三件状态）

| 件 | 本席状态 | 验收读数（现查） |
|---|---|---|
| ① 目标机失联 4h05m + keeper 自愈 | **根因照 CTO 裁（目标机整机离线态·非 WAN 断）· 上机取证 BLOCKED** | dev→172.16.221.78 ping 100% loss · TCP 22=False · TCP 3389=False；无 sshd 转发腿 → 回 COS 协调 CEO 通道（附命令块） |
| ② dev 旧 keeper 三清 | **毕（a/b/c 全落+验收绿）** | native-keeper 环杀+归档；HKCU Run 值删+任务 Disabled；keeper.cmd 删 -R 18711 死腿 → 新 ssh 59912（`-L 18708:127.0.0.1:8708 -R 18713:127.0.0.1:8713 TOS`）；TOS 18711 监听消失 · 18713 LISTEN · curl 18713/healthz=200 trimlc |
| ③ 8713 链路 | **毕（TOS 本地 relay 落地+验收绿）** | tcos-tunnel-dev inactive/disabled → tcos-relay-8713.service active/enabled（socat 127.0.0.1:8713→127.0.0.1:18713 · MainPID 211422）→ curl 8713/healthz=200 service trimlc |

## ③ 8713 链路 · 施工与验收读数（TOS · 2026-12-22 02:27–02:30 CST）

### 施工前基线（2026-12-22 02:27:36 CST 现查）
- `ss -ltnp`：127.0.0.1:8713 + [::1]:8713 ← ssh pid 187615（tcos-tunnel-dev · MainPID 187615 · 2026-12-21 10:59:34 起）；127.0.0.1:18713 + [::1]:18713 ← sshd pid 206139（dev keeper ssh 反向）；127.0.0.1:18711 ← sshd 206139（dev -R 18711 死腿）；8711 ← sshd 206541（目标机 legS）；8712 ← ssh 147973（sg TriMMC）；8710 ← sshd 147896。
- curl：127.0.0.1:8713/healthz = 000（Connection reset）· 18713 = 200 service trimlc · 8711 = 200 service trirlc。
- 单元态：tcos-tunnel-dev = active·disabled；socat-8711.service = failed（transient `/run/systemd/transient/socat-8711.service` · socat TCP-LISTEN:8711→127.0.0.1:18721）。

### 施工步与读数
1. **2026-12-22 02:27:40** `sudo systemctl disable --now tcos-tunnel-dev.service` → is-active=inactive · is-enabled=disabled；8713 释放（ss 8713 消失）。
2. `sudo systemctl reset-failed socat-8711.service` → transient 单元消失（systemctl list-units 无 socat；/run/systemd/transient/socat-8711.service 不存在）——顺清毕。
3. 新建 `/etc/systemd/system/tcos-relay-8713.service`（root:root 644）全文：

```
# TCOS local relay: TOS 127.0.0.1:8713 -> 127.0.0.1:18713 (dev TriMLC 8713 feed leg)
# Created 2026-12-22 per CTO verdict cto-tos-outage-three-item-verdict-20261222.md (item ③)
[Unit]
Description=TCOS local relay TOS 127.0.0.1:8713 -> 127.0.0.1:18713 (dev TriMLC feed leg)
After=network.target

[Service]
Type=simple
User=fleet
ExecStart=/usr/bin/socat TCP-LISTEN:8713,bind=127.0.0.1,reuseaddr,fork TCP:127.0.0.1:18713
Restart=always
RestartSec=2

[Install]
WantedBy=multi-user.target
```

4. `daemon-reload` → `enable --now tcos-relay-8713.service`。
5. **施工插曲（native-keeper 抢绑实证·已随 ②a 清零）**：relay 首启即 `bind 8713: Address already in use` 连续重启（NRestarts 累计 31）——占位者=dev native-keeper 环的 ssh（dev pid 65644 · cmd 21832 子 · 2026-12-22 02:27:43 起）。TOS secure 原文：02:27:44.665 `Accepted publickey for fleet from 36.143.2.255 port 53668 ... SHA256:ApXOEou…`（dev key）+ 02:27:44.709 sshd[211182] `error: bind [127.0.0.1]:8711: Address already in use`——**-R 8713 绑成 / -R 8711 撞绑时该 ssh 会话并未退出（ExitOnForwardFailure=yes 未生效实证·会话存活至 02:28:56 我方杀 dev ssh 65644 才释放）**，持续占 TOS 8713 约 72s。→ ②a 杀环后 relay **2026-12-22 02:28:58** bind 成功（MainPID 211422 · ActiveEnterTimestamp 02:28:58 CST · NRestarts 定格 31 未再增）。
6. **验收（2026-12-22 02:29:44 / 02:29:53 CST 现查）**：
   - ss：`127.0.0.1:8713 LISTEN socat pid=211422`；`127.0.0.1:18713 + [::1]:18713 sshd pid=211443`（keeper.cmd 新 ssh 59912 的新会话）；**18711 已消失**；8711 sshd 206541（照旧）；8712 ssh 147973（照旧）；8710 sshd 147896（照旧）。
   - `curl 127.0.0.1:8713/healthz` = **200** `{"ok":true,"service":"trimlc","mc_link":"connected","mc_peer":"trimmc","trimc":"connected","uptime":187242,...}`（serverTime 2026-12-21T18:29:43.964Z）。
   - `curl 127.0.0.1:18713/healthz` = 200；`curl 127.0.0.1:8711/healthz` = 200 service trirlc（照旧）；`curl 127.0.0.1:8712/healthz` = 200（照旧）。
   - 单元态：tcos-relay-8713 = active·enabled；tcos-tunnel-dev = inactive·disabled（unit 文件留档未删）；socat-8711 = inactive·not-found。
   - TCOS_DAEMON_ROUTES 未动（`m-` → `http://127.0.0.1:8713` 照旧 · tcos.env 无改写）。

### 观察项（照实）
- 旧 ssh -L 为双栈（127.0.0.1 + ::1）；新 relay 按 CTO 裁形只绑 127.0.0.1 —— **::1:8713 不再监听**。现役消费方路由值=127.0.0.1 字面量 → 无影响；候审形注记。
- NRestarts=31 系首启撞 native-keeper 期间（2026-12-22 02:27:51–02:28:56）计数；02:28:58 后零新增。

## ② dev 旧 keeper 三清 · 施工与验收读数（dev · 2026-12-22 02:28–02:29 CST）

### 施工前基线（2026-12-22 02:17–02:20 CST 现查）
- keeper.cmd loop：cmd pid 5728（2026-12-13 00:07:51 起）→ ssh pid 58496（2026-12-21 23:52:35 起）`-L 18708:127.0.0.1:8708 -R 18711:127.0.0.1:8711 -R 18713:127.0.0.1:8713 TOS`（ServerAlive 30×6 · ExitOnForwardFailure=yes）。
- native-keeper.cmd loop：cmd pid 21832（2026-12-13 00:07:22 起）每 10s 重起 ssh `-R 8711:127.0.0.1:8711 -R 8713:127.0.0.1:8713 TOS`（native-keeper.log 864,285 字节）；2026-12-22 02:27:43 起的 ssh 65644 在 8713 释放后成功抢绑（见 ③ 插曲）。
- 自启面：Startup 目录 `tcos-native-tunnel.vbs`（起 native-keeper.cmd）与 `tcos-tunnel.vbs`（起 keeper.cmd）；HKCU Run `bod-tcos-tunnel-dev` = `schtasks /Run /TN bod-tcos-tunnel-dev`；schtasks `bod-tcos-tunnel-dev`：State=Ready · Action=`powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\jedih\AppData\Local\tcos-tunnel-dev\tunnel-keeper.ps1`（P2 v2 keeper · LastRun 2026-12-14 19:23:08 · RC 0xC000013A）。

### 施工步与读数
- **②a**：杀 cmd 21832 + 其 ssh 子 65644（Stop-Process -Force）→ survivors 零；Startup `tcos-native-tunnel.vbs` 移出；`native-keeper.cmd / native-keeper.ps1 / native-keeper.log / native-schtasks.log` + `tcos-native-tunnel.vbs` 移档 `%LOCALAPPDATA%\tcos-tunnel\archive-20261222\`（留证不删）。
- **②b**：HKCU Run 值备份至 archive（`hkcu-run-bod-tcos-tunnel-dev.txt`）后 Remove-ItemProperty（复核=已删）；`schtasks /Change /TN bod-tcos-tunnel-dev /DISABLE` → `Status: Disabled`（任务留壳）。
- **②c**：`keeper.cmd.bak-20261222` 备份（371 字节原样）→ 删 ` -R 18711:127.0.0.1:8711` 段（371→347 字节 · CRLF 保持 · ASCII 无 BOM）→ kill ssh 58496 → 02:29:14 loop 起新 ssh **pid 59912**（`-L 18708:127.0.0.1:8708 -R 18713:127.0.0.1:8713 TOS`；cmd 5728 存活）。
- **验收（2026-12-22 02:29:14–02:29:53 CST）**：
  - TOS 18711 listener 已消失；18713 LISTEN（sshd 211443）· curl 18713/healthz=200；8713（relay 口径）healthz=200。
  - dev 127.0.0.1/::1:18708 LISTEN pid 59912（-L 腿 · curl 127.0.0.1:18708/healthz=200 实测）；127.0.0.1:8713 dev TriMLC pid 18808 照旧；18710/18712 两条 keeper 腿（59664 / 41496）零触碰。
  - Startup 目录残 `tcos-tunnel.vbs` 一条（keeper.cmd 仍自启）；native-keeper 无残进程。
  - 留档：`archive-20261222/` 六件（hkcu-run 备份 + native-keeper 四件 + tcos-native-tunnel.vbs）。

## ① 目标机失联 4h05m · 承核回执（上机取证 BLOCKED）

- **根因照 CTO 裁**：目标机整机离线态（睡眠/休眠/关机最可能 · 非 WAN 断）；keeper=迟来自愈（00:00:00 同秒三腿 accepted）。
- **本席补证（TOS 现查读数 2026-12-22 02:29:54 CST）**：TOS 8711 healthz = ok·trirlc · `uptime 9241s`（反推 daemon 起 2026-12-21 23:55:53 CST · 与 CTO 卷 2026-12-21 23:55:49 一致±秒级）· mc_link connected · trimc connected · mc.totalFailures 26 · lastFailureAt 2026-12-21T16:46:30Z（00:46:30+08 · timeout 5000ms · 恢复后单次瞬断）· notifyFailures 24。
- **上机通路实测（BLOCKED）**：
  - dev（192.168.1.197 · WLAN）→ 172.16.221.78：ping 2 发 0 收（100% loss）；Test-NetConnection TCP 22 = False；TCP 3389 = False。
  - TOS 侧无法直达 172.16.221.78（私网地址）。
  - 现役远程面核实：TOS 8711（legS · TriRLC API · healthz 200）；TOS 18790（legD · RDP 3389）—— dev 127.0.0.1:13389（tmp-rdp-tunnel-13389 任务 · ssh 25404 · 2026-12-22 01:25:01 起）TCP connect = True（RDP 隧道形活）。**无 sshd 转发腿**。
- **回 COS**：① 上机取证需协调 CEO 通道（CEO 经 RDP 会话直接执行，或授权通道）；不擅自开口（照 CTO 卷）。
- **CEO 侧可直接执行取证/修复命令块（目标机 PowerShell）**：
  - `Get-WinEvent -LogName System -MaxEvents 400 | Where-Object { $_.Id -in 42,107,506,507,6005,6006,6008,12,13 } | Select-Object TimeCreated,Id,ProviderName,@{n='M';e={$_.Message.Substring(0,[Math]::Min(120,$_.Message.Length))}} | Format-Table -AutoSize`
  - `Get-WinEvent -LogName 'Microsoft-Windows-Power-Troubleshooter/Operational' -MaxEvents 10 | Format-List TimeCreated,Id,Message`
  - `powercfg /lastwake; powercfg /a; powercfg /q SCHEME_CURRENT SUB_SLEEP`（看 STANDBYIDLE / HIBERNATEIDLE 现值）
  - `Get-ScheduledTask | Where-Object TaskName -match 'trirlc|tunnel|keeper|leg' | Get-ScheduledTaskInfo | Select-Object TaskName,LastRunTime,NextRunTime,LastTaskResult`（腿 keeper 拍痕）
  - 修复（CTO 裁）：`powercfg /change standby-timeout-ac 0; powercfg /change hibernate-timeout-ac 0` → 回读 `powercfg /q SCHEME_CURRENT SUB_SLEEP STANDBYIDLE`（AC 值=0）。

## 使用依据

- CTO 裁定卷：同树 `cto-tos-outage-three-item-verdict-20261222.md`（c03c1b798）；COS 转办 01a983f7c
- TOS：/var/log/secure（DN8O/ApXOE Accepted/Timeout 原文 · 2026-12-22 02:27:44 sshd[211182] 抢绑原文）；ss -ltnp；systemctl show/journalctl -u tcos-relay-8713；unit 文件；curl healthz 8711/8712/8713/18713
- dev：Win32_Process / Get-NetTCPConnection / Get-ScheduledTask / HKCU Run / Startup 目录 / `%LOCALAPPDATA%\tcos-tunnel` 现势
- 台账 §878 / §879 / §915 / §916；D-24 对象断言 · D-46 值面零印（本卷无值面）· D-47 落款现查

## next_agent

- COS：① 上机取证协调 CEO 通道（RDP 会话执行命令块或授权通道）→ 取证读数回台账。
- CTO：审形（TOS unit 变更：tcos-tunnel-dev 停 / relay 新建 / socat-8711 清 · dev keeper.cmd 改 · 验收读数复核）。

## CTO 审形回执（2026-12-22 02:34:42 CST · CTO 卷 b323ae199）

- **②③ 验收过（APPROVE）· ① BLOCKED 认可**；CTO 独立复验读数（TOS relay/ss/curl 三面 + dev keeper.cmd 347 字节/ssh 59912/Startup/HKCU Run/任务/archive 六件）与本卷一致。
- 审形注记：① ExitOnForwardFailure=yes 未生效实证照单收（勘正入册·原卷选形理由之一被削弱·选型结论不变）；② **衍生挂账（候窗·不阻本轮）**：keeper.cmd 现仅 -R 18713 一条转发——若 TOS 18713 被占，ssh 可能存活但静默无转发（进程存在探活看不出）→ 后窗加真链路探活（与腿半开探活同族）；③ ::1:8713 不再监听接受（route 127.0.0.1 字面量无影响）；④ ① 命令块审阅可用，候 CEO 通道读数回 → CTO 复核。
- SDE 承接：衍生挂账随后窗推进（本轮不动）；① 候 CEO 通道读数回 → 读数回 CTO 复核。
