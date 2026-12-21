# CTO 裁定卷 · TOS 失联 4h05m 三件承核（①根因+keeper 自愈 ②dev 旧 keeper 清理 ③8713 链路）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/
- syncMode: 落卷即正身·呈 COS 台账（承录 01a983f7c·CEO 02:15 口谕三件）·SDE 主执·CTO 裁面
- lastSyncedAt: 2026-12-21T18:25:20Z（date 现查原值整串粘贴）

## 结论先行（三件裁定）

| 件 | 裁定 | 一句话 |
|---|---|---|
| ① 失联根因+keeper | 根因=**目标机整机离线态**（睡眠/休眠/关机——非 WAN 断）·keeper 无责（睡眠期调度器不触发·醒后 00:00:00 同拍三腿重连=迟来自愈） | 需 SDE 上机 Event Log 定型（睡眠 vs 休眠 vs 断电）；制度修=主机电源策略 AC 常开禁睡 |
| ② dev 旧 keeper 清理 | **准·三清**（native-keeper 杀+删自启；HKCU Run bod-tcos-tunnel-dev 删+任务 disable；keeper.cmd 删 -R 18711 死腿） | 18713 腿=**现役**（实测 200 trimlc）保留；它是 ③ 修复后的 feed 腿 |
| ③ 8713 链路 | 断链属实：TOS 8713 → tcos-tunnel-dev → sg 18713 死口（12-13 P2 后 sg 18713 冗余腿停） | 修在名义口：停 tcos-tunnel-dev → TOS 本地 socat relay 127.0.0.1:8713→127.0.0.1:18713；不改 TCOS 路由值 |

## ① 目标机失联 4h05m 根因 + keeper 为何没自愈

### 活体现查读数（TOS 侧 · 现查 2026-12-21T18:18:13Z，TOS date 原值）

- TOS sshd 值面：clientaliveinterval 15 · clientalivecountmax 3（=45s 无响应判超时）· gatewayports no。
- secure 日志（目标机 key DN8O）：
  - 三会话建立（2026-12-21）：10:19:57.959 sshd[186428] · 10:55:53.353 sshd[187427] · 11:02:10.869 sshd[187758]（均 from 101.30.16.117）
  - 超时断链（2026-12-21）：19:54:37.379 sshd[187761]「Timeout, client not responding」（port 47143）· 19:54:43.723 sshd[186431]（46179）· 19:54:57.299 sshd[187430]（50118）
    → 反推最后响应时点（2026-12-21）≈19:53:52–19:54:12（45s 判死窗）
  - 重连：00:00:00.788 sshd[206519] · 00:00:00.858 sshd[206521] · 00:00:00.970 sshd[206523] Accepted DN8O from 36.143.2.255（ports 53434/53437/53438）——同秒三连=同一 keeper 拍拉起三腿
  - 中断期间（19:54→00:00）：DN8O 零 Accepted · 零重连尝试
- 出口 IP 时间线（同 NAT 旁证）：dev 自身 key（ApXOE）accepted 按小时计——18-21 时 101.30.16.117（347/350/343/292 条）→ 22 时 101.20.201.173（326 条）→ 23 时 101.20.201.173 86 条 + 36.143.2.255 47 条 → 00/01/02 时 36.143.2.255（686/683/495 条）。
  → dev 与目标机同一出口 NAT（10-11 时目标机 DN8O 会话源同 101.30.16.117）· dev 在 19:54→00:00 全时段连接连续（每 10s 循环照跑）→ **出口/WAN 未断**；出口 IP 22-23 时两次变换=家庭路由器重拨（与目标机失联无关）。
- TOS 8711 healthz：ok=true · service trirlc · mc_link connected · trimc connected · uptime 8925s @ 2026-12-21T18:24:34Z → 反推 daemon 起 2026-12-21 23:55:49+08；mc.totalFailures 26 · lastFailureAt 2026-12-21T16:46:30Z（00:46:30+08 · timeout 5000ms · 恢复后单次瞬断）。

### 时间线重建

| 时点（+08） | 事件 | 证据 |
|---|---|---|
| 2026-12-21 10:19:57 / 10:55:53 / 11:02:10 | 目标机三腿会话建立（DN8O） | TOS secure |
| 2026-12-21 ≈19:53:52–19:54:12 | 目标机侧停止响应（最后响应） | ClientAlive 45s 反推 |
| 2026-12-21 19:54:37/43/57 | TOS sshd 三会话 Timeout 判死关闭 | TOS secure |
| 19:54→00:00 | 目标机零重连尝试（DN8O 无 Accepted） | TOS secure 全量 |
| 19:54→00:00 | dev 同出口连接照常（WAN 在） | ApXOE hourly 计数 |
| 2026-12-21 ≈23:55:49 | 目标机恢复 · TriRLC daemon 起 | uptime 8925s 反推 |
| 2026-12-21 23:55:49→00:00:00 | daemon 取链失败 25 次（00:03 读数 mc.totalFailures 25） | §878 读数 |
| 00:00:00.788/.858/.970 | 三腿同秒重连成功（源 36.143.2.255） | TOS secure |
| 00:00 起 | TOS 8711 healthz 200 · 全链绿 · daemon 至 02:24 未再断 | 现查 uptime 8925s |

### 判定

1. **根因=目标机侧整机离线态**，不是 WAN/出口断（同 NAT 的 dev 全程在线 · DN8O 零重连尝试=目标机当时无网络栈行为）。CEO 补料「晚 7-11 点断网」从外部看成立，内部形态按证据=机器不在线（睡眠/休眠/关机/断电最可能）。「睡眠 vs 休眠 vs 关机」由 SDE 上机 Event Log 定型（见下）。
2. **keeper「没自愈」= 表象不是失灵**：腿 keeper 是 Windows 计划任务 2 分钟拍——整机睡眠/休眠期间调度器不触发（OS 层事实，keeper 无从跑起）；醒来后 00:00:00 同拍三腿重拉成功（3 accepted 同秒）=自愈实际发生，只是时点由「机器恢复时点」决定（2026-12-21 23:55:49→00:00:00 空窗=醒来后旧 ssh 半开进程等 ServerAlive 判死退出，下一个 2 分钟拍才重拉）。
3. **制度修（裁）**：daemon host 不得睡眠——目标机 AC 供电下 sleep/hibernate 超时=0（powercfg /change standby-timeout-ac 0；有 hibernate-timeout-ac 一并 0；确认「插入电源时从不睡眠」）。根因层唯一永久修；keeper 逻辑无改必要。
4. **可选挂账（不获本轮裁）**：腿探活=Win32_Process 进程存在性探针，辨不出半开态（本轮醒来后 ServerAlive 判死自愈已够）；若后续有「醒来→重拉」时延诉求，另窗改 TCP/ssh 探活。

### SDE 上机取证清单（定型「睡眠 vs 休眠 vs 断电」+ 电源策略）

- Get-WinEvent -LogName System：Kernel-Power 42/107（睡眠/唤醒）· 506/507（Modern Standby 进入/退出）· EventLog 6005/6006/6008（开关机）· Kernel-General 12/13（启动/关机）
- Microsoft-Windows-Power-Troubleshooter 事件 1（睡眠/唤醒原因）
- powercfg /lastwake · powercfg /a · powercfg /q（当前计划 SLEEP/HIBERNATE 超时现值）
- 网卡事件（可选·排除 WLAN 省电）
- 目标机腿 keeper / daemon keeper 任务 LastRunTime（预期腿 keeper 00:00:00 拍有痕迹）
- 修复后回读：powercfg /query 对应超时值=0

（上机通路说明：目标机现役远程面=TOS 8711（legS·TriRLC API）+ TOS 18790（legD·RDP 3389）；无 sshd 转发腿。SDE 走内网直连（若同网）或经 CEO RDP 隧道形；如无直连位，回 COS 协调 CEO 通道，不擅自开口。）

## ② dev 旧 keeper 循环清理

### 现势读数（dev 活体现查 · 2026-12-22 02:17-02:20）

| 对象 | 现态 | 判读 |
|---|---|---|
| keeper.cmd loop（cmd pid 5728 · 2026-12-13 00:07:51 起） | ssh pid 58496（2026-12-21 23:52:35 起 · dev 醒后重连）指令=-L 18708:127.0.0.1:8708 -R 18711:127.0.0.1:8711 -R 18713:127.0.0.1:8713 TOS（ServerAlive 30×6 · ExitOnForwardFailure=yes） | -R 18711→dev 8711=**死口**（TriRLC 已迁出 · dev 8711 FREE）；-R 18713→dev 8713=**活**（TOS 18713 curl=200 trimlc）；-L 18708 现 0 连接（dev→TOS 8708 通道 · 留） |
| native-keeper.cmd loop（cmd pid 21832 · 2026-12-13 00:07:22 起） | ssh -R 8711:127.0.0.1:8711 -R 8713:127.0.0.1:8713 TOS 每 10s 重起（现无存活 ssh 子进程） | 恒撞绑失败循环（TOS 8713 被 tcos-tunnel-dev 占 · 8711 被 legS 占）→ 昨晚 legS 空窗曾短暂抢绑 TOS 8711 后整条退出（§878）→ 有害噪声 |
| 自启入口 1 | Startup 目录 tcos-tunnel.vbs（起 keeper.cmd） | 保留 |
| 自启入口 2 | Startup 目录 tcos-native-tunnel.vbs（起 native-keeper.cmd） | 删（native-keeper.cmd/.ps1/log 归档） |
| 自启入口 3 | HKCU Run「bod-tcos-tunnel-dev」= schtasks /Run /TN bod-tcos-tunnel-dev | **隐患**：下次登录会拉起 P2 期 v2 keeper（tunnel-keeper.ps1 · -R 127.0.0.1:8713:127.0.0.1:8713 + -R 127.0.0.1:8711:127.0.0.1:8711）→ 与现役冲突（8713 被 relay 占 → ExitOnForwardFailure 整条退 → 60s 循环噪声 · 8711 空窗可抢绑）→ 删 Run 键 + 任务 disable |
| schtasks bod-tcos-tunnel-dev | State=Ready · Last=2026-12-14 19:23:08 · Result=0xC000013A · action=powershell tunnel-keeper.ps1 | v2 keeper 已死（keeper.log 末行 2026-12-14T11:45:40Z=19:45:40+08 · 「tunnel alive (8713=200 8711=200)」）→ disable（目录留档） |

### 18713 腿现役性厘清（COS 点名「先厘清再动」）

**现役**：TOS 127.0.0.1:18713 LISTEN（sshd · dev keeper ssh 反向）· curl 127.0.0.1:18713/healthz = HTTP 200 {"ok":true,"service":"trimlc",…}（2026-12-21T18:20:01Z 实测）· dev 8713 监听（pid 18808 · TriMLC）。全夜无消费连接（除探针）→ ③ 修复后它就是 TOS 8713 的 feed 腿 → 必须保留。

### 裁定（准 · SDE 执行序）

1. 杀 native-keeper 环：Stop-Process cmd pid 21832（及其任何 ssh 子进程）→ 删 Startup tcos-native-tunnel.vbs → native-keeper.cmd/.ps1/log 移档（或删）。
2. 删 HKCU Run「bod-tcos-tunnel-dev」→ schtasks /Change /TN bod-tcos-tunnel-dev /DISABLE。
3. 改 keeper.cmd：删 -R 18711:127.0.0.1:8711 段（备份 keeper.cmd.bak-20261222）→ kill ssh pid 58496 → 等 10-12s loop 重起新 ssh → 验：TOS 18713 LISTEN 仍在 · TOS 18711 监听消失 · curl 18713/healthz 200。
4. 验收后应剩：dev 仅 keeper.cmd 环一条（-L 18708 + -R 18713）· 无 native 环 · 无 v2 keeper 复活风险。

## ③ 8713 链路核

### 实测（TOS/sg 活体现查 02:18-02:22）

- TOS 8713=LISTEN（ssh pid 187615 · tcos-tunnel-dev · MainPID 187615 · 2026-12-21 10:59:34 起）；curl 127.0.0.1:8713/healthz = HTTP 000
- journal tcos-tunnel-dev：「channel N open failed: connect failed: Connection refused」（12-20 22:35 四连 · 12-22 00:02-00:03 · 02:20-02:22）
- unit ExecStart：ssh -N … -L 8713:127.0.0.1:18713 fleet@47.245.122.61（47.245.122.61=M-SG）→ 该「127.0.0.1:18713」是 sg 的 loopback
- sg ss -ltnp：仅 8712（node · TriMMC）→ sg 18713 无监听（sg 18713 是 12-13 P2 前两跳形遗留 · P2 后 wake-tunnel keeper 冗余腿停）
- 沿革：P2（12-13）后 TOS 8713 由 bod-tcos-tunnel-dev v2 keeper 直绑（-R 127.0.0.1:8713）→ keeper.log 证明 8713=200 活至 2026-12-14 19:45:40 停 → 此后 TOS 8713 长期失能；12-20 22:45 迁移中 re-enable tcos-tunnel-dev（-L 8711 / -L 8713 via sg）→ §835 撤 -L 8711 段后只剩 -L 8713 指向 sg 死口
- TCOS_DAEMON_ROUTES（tcos.env）：m- → http://127.0.0.1:8713（m-* 席位=dev TriMLC）· r- → 8711 · r-duty- → 8710 · m-duty- → 8712 → **8713 死 = TOS 派 m-* 席位面自 12-14 19:45 起断**（除偶发探针外零流量）

### 裁定

1. 「8713 正常」仅 LISTEN 面确不成立——链路实测断 · 断点=tcos-tunnel-dev 的 sg 18713 目标死口。
2. 修法（准 · 在名义口修 · 不改路由值）：TOS 侧停 tcos-tunnel-dev（systemctl disable --now）→ 建本地 relay 单元（socat TCP-LISTEN:8713,bind=127.0.0.1,reuseaddr,fork TCP:127.0.0.1:18713 · Restart=always · systemd 托管）→ enable --now。socat 已在机（socat-8711 先例）。
   - 不选「dev keeper 直绑 -R 127.0.0.1:8713」：keeper ssh 带 ExitOnForwardFailure=yes，任一转发冲突→整条 ssh 连坐退（含 -L 18708 与 -R 18713）→ blast radius 大；TOS 侧 relay 独立进程 · 故障域隔离。
3. 顺清：socat-8711.service failed 遗留（systemctl disable + rm unit + daemon-reload）。
4. 验收：TOS curl 127.0.0.1:8713/healthz=200 service trimlc · ss 8713=socat / 18713=sshd · curl 8711/healthz=200 trirlc 照旧 · m-* route 不动。
5. 次序：TOS 侧（③）与 dev 侧（②）可并行；② 的 keeper.cmd ssh 重起在 ③ relay 落地后做（免中间态 8713 空窗）。

## ④ 分工与回执

- SDE 主执 ①②③ 施工与验收读数 → 卷/回执回 COS → CTO 审形。
- CTO 审形点：TOS unit 变更（停 tcos-tunnel-dev · 新建 relay 单元 · 清 socat-8711）与 dev keeper.cmd 脚本改（删 18711 腿）→ 在役行为变更 · SDE 落卷后本席复核读数。
- ① 上机取证若受通路阻塞，回 COS 协调 CEO 通道（不擅自开口）。

## 使用依据

- TOS /var/log/secure（DN8O/ApXOE hourly 统计 · 19:54/00:00 原文）；TOS sshd -T（clientalive 15/3）；TOS journalctl -u tcos-tunnel-dev；systemctl cat/show；TCOS_DAEMON_ROUTES（tcos.env · 键/URL 读 · 无值面）
- TOS 8711/8713/18713 curl 实测；sg ss -ltnp；dev Get-NetTCPConnection / Get-CimInstance Win32_Process / Get-ScheduledTask / Startup 目录 / HKCU Run / tcos-tunnel 与 tcos-tunnel-dev 日志读数
- 台账 §825-§837、§878-§879、§915-§916；P2 段（§363-§365）；TN1 冗余腿停段（§2688）
- 教训族照役：D-24 对象断言 · 活体优先诊断 · D-46 值面零印（本卷无值面）· D-47 落款现查
