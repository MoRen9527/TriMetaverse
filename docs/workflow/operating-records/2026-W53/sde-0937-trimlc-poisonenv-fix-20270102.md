# SDE 急修记录 0937：8713 TriMLC 启动脚本单引号毒 env 修形+纪律重启窗（CTO 破案裁①）

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W53/sde-0937-trimlc-poisonenv-fix-20270102.md
> syncMode: 部署收口记录（静态归档·不回写）
> lastSyncedAt: 2027-01-02T19:02:20+08:00

- 执行席：SDE（m-sde）
- 令链：BOD 急修派工（18:51·CTO 破案裁①）——trimlc-daemon-channel.ps1 L15/L46/L47 PS 单引号字面 `$env:` 遗传 8713（pid 19744）进程树→claude 2.1.358 spawn 临时目录 ENOTDIR（fork1/2/3 复发根因）
- 窗时刻：18:51 受令 → 19:02 收针（11min）

## 修形（CTO 裁①②）

- ①字节级手术：**Latin-1 往返**（非 ASCII 字节零触碰·文件含既有 GBK 乱码注释——D-09 家族防线）+三锚计数断言（L15/L46/L47 各恰 1·≠1 熔断）单引号→双引号（PS 双引号展开）——备份=`trimlc-daemon-channel.ps1.bak-20270102-prequotefix`
- ②fail-closed 断言插桩（L47 后·Set-Location 前·纯 ASCII 照 L41 教训）：TEMP/TMP/NODE_EXTRA_CA_CERTS 展开值含字面 `$env:` 即 log FATAL+exit 2 拒启；通过则 `[env-gate]` 行打印展开值
- 验证：PS 5.1 Parser **0 错**（schtasks 同解释器保真）+毒形残面 `= '$env:` =**0**+门/表词面在位

## 重启链（TriMLC 纪律形·trimlc-repair-window-20261011 同构）

- 血统自查前置：本席=WindowsTerminal 谱系（**非 19744 后代**）——重启链不伤本席实锚
- 竞速面拆除：**双 watchdog 先 Disable**（TriMLC-Watchdog 每分钟拍=重启窗竞速主险·keeper-watchdog 同拆）；`\TriMLC Daemon` 任务 disable=Access denied（提权主体）——**该任务=启动器非 keep-alive·窗口内零干扰面·照录不阻窗**；冷启用 schtasks /run（权面可过）
- 优雅停：/shutdown 首打 **401**（token 门）→机内读 TRILC_INTERNAL_TOKEN（64 位·值面零出）→X-Internal-Token 头→**200 `{"ok":true,"message":"shutting down"}`**→PORT-FREE ✓
- 冷启：schtasks /run「TriMLC Daemon」SUCCESS→**NEWPID=37492**（18:56:31 起·node.exe CIM 实锚）+8713 LISTEN 对表+healthz 200 ok
- 复役：双 watchdog Enable SUCCESS→候 19:02 拍

## 三断言+旁证（全绿）

1. **uptime**：healthz ok=True uptime 7s→113s→**338s** 连续爬升（同一进程实锚）
2. **pid/CIM**：listener pid=**37492**=Win32_Process 37492 node.exe（18:56:31 起）——跨 19:02 拍不变
3. **watchdog 旁证**：TriMLC-Watchdog Last Run **19:02:01 · Last Result 0**（拍过且见健未动·pid 不变）+keeper-watchdog Ready（19:20 下拍）
- 进程内毒形锚：**gate 通过**（fail-closed 未熔断=展开值零 `$env:` 字面·进程存活即证）+PS 双引号展开语义确定性（源文件词面已验）

## 异常与处置（如实）

1. `\TriMLC Daemon` disable Access denied——提权主体任务；窗口内零干扰定性照录（启动器非保活）·冷启走 /run 权面
2. /shutdown 401——X-Internal-Token 形勘定（token 机内读零出）
3. env-gate 的 Write-Output 在 schtasks 语境入空管（无管道）——门通过=进程存活即毒形零残留实锚（展开读数面改由进程内锚+源词面承担）
4. channel.log 开机两行上游态实录：`[trilc:keys] refresh failed (pull_denied): TriModel card pull denied (401)`+healthz `mc_link degraded·trimc degraded`——**sg 通道长抖动家族连带面（非本窗引入）·候 sg 通道恢复窗判读**
5. fork 面（claude spawn ENOTDIR 消失）实证=后续自然 fork 拍（CEO/复测面或下一 cron spawn 拍）——本窗锚=env 门通过+值面展开词面

## 使用依据

- BOD 急修派工令（18:51·CTO 破案裁①）·trimlc-daemon-channel.ps1 全文实读（54 行）·TriMLC src/server/app.ts /shutdown 路由（4937-4949）·D-03（禁裸杀/pidfile）·D-09（编码防线→字节级手术形）·D-29（任务形无窗照守）·trimlc-repair-window-20261011 实操序·trilc-daemon-restart-discipline
