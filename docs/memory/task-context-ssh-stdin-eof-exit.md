# task 语境 ssh -N stdin-EOF 即退族（Windows 计划任务隧道）

- sourceOfTruth: TriMetaverse/docs/memory/task-context-ssh-stdin-eof-exit.md（auto-memory 随仓镜像）
- syncMode: auto-mirror
- lastSyncedAt: 2026-12-28T04:49:37Z（本地 2026-12-28 12:49:37 +0800·现查原样）

**教训一句**：Windows 计划任务/无 console 语境 spawn `ssh -N`（隧道形）会读 stdin→立刻 EOF→**秒退**（-N 本应不读 stdin·Windows OpenSSH 行为偏差）——第一秒就死的隧道先查 stdin 而非网络。

**实证链**（2026-12-28 TABLET 18708 隧道施工）：task action 直挂 ssh.exe=秒退（Ready）；keeper powershell→Start-Process hidden→ssh=同秒退；ssh stderr 空文件=无遗言即死；`-n`（stdin 解挂小写）挂上后首读 200=即死相消。

**正形**：
- task/服务语境隧道：`-n`（stdin /dev/null）或远端活命令形（`tos "sleep N"` 代 -N）。
- **Console 面**：Program Files OpenSSH（MSI 版）>System32 版>Git ssh（task 语境存活性递减·实证）；rhy-trimc-tunnel keeper（System32 powershell+裸 'ssh'）=长寿活证模板——**新 keeper 照 rhy 模板 1:1 抄·禁自创守卫/指纹击杀/redirect 偏差项**（自创偏差项与死相关联·根因未逐一定谳但模板=实证稳）。
- schtasks 触发器 1min repetition+IgnoreNew=天然看门狗（进程死→下轮触发重启）。
- ExecutionTimeLimit 必显式 ([TimeSpan]::Zero)——默认/短限=调度器到点杀树（3 分钟限杀过一次实例）。

**锚**：TABLET tcos-thc-tunnel 施工（本日）·keeper 脚本=C:\Users\jedih\AppData\Local\tcos-thc-tunnel\（rhy 模板 1:1 形）。

**关联**：[Windows 计划任务无窗纪律](windows-schtasks-no-window.md)（D-29）；[工具子进程存活+schtasks keeper 正形](bg-process-persistence-schtasks-keeper.md)。
