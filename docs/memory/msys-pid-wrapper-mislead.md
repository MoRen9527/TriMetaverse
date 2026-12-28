# msys 包装 pid 误导（Git Bash kill/kill-0 打在包装层非真身）

- sourceOfTruth: TriMetaverse/docs/memory/msys-pid-wrapper-mislead.md（auto-memory 随仓镜像）
- syncMode: auto-mirror
- lastSyncedAt: 2026-12-28T04:49:37Z（本地 2026-12-28 12:49:37 +0800·现查原样）

**教训一句**：Git Bash 里 `cmd &` 的 `$!`/`kill`/`kill -0` 打在 **msys 包装层**——「DEAD」读数时真身 Windows 进程（ssh.exe 等）可能仍活着并握着端口——**存活性断言禁用 bash 侧 pid 语义**。

**实证链**（2026-12-28 隧道存活窗观测）：`ssh ... & kill -0 $!`=DEAD 但同刻 `curl 127.0.0.1:18708/healthz`=200——msys 包装已退、真身 ssh.exe 仍 LISTENING（netstat 实证 44636）。

**正形**：
- 真身存活断言=Windows 侧工具链：`netstat -ano | grep <port>`（LISTEN 行在=活）或 PowerShell `Get-CimInstance Win32_Process -Filter "Name='ssh.exe'"` 按 CommandLine 匹配。
- 清理真身=Stop-Process/任务管理器 pid（netstat 末列）·bash `kill $!` 只清包装层（真身成孤儿=端口占用幽灵）。
- 后台长活进程正形仍=schtasks keeper（[工具子进程存活+schtasks keeper 正形](bg-process-persistence-schtasks-keeper.md)）——但跨调用存活实证：nohup+disown 的 bash spawn 可跨调用活（同日 18708 实证 200 跨调用读数）· Caveat 照旧不依赖。

**锚**：TABLET 18708 隧道施工观测（2026-12-28）。
