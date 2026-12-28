# 嵌套 ssh 吞 stdin 陷（heredoc 语境内层 ssh 吃脚本剩余文本）

- sourceOfTruth: TriMetaverse/docs/memory/nested-ssh-stdin-devour-trap.md（auto-memory 随仓镜像）
- syncMode: auto-mirror
- lastSyncedAt: 2026-12-28T02:05:28Z（本地 2026-12-28 10:05:28 +0800·现查原样）

**教训一句**：外层 `ssh host 'bash -s' <<HEREDOC` 语境下，脚本里的内层 ssh 会继承外层 bash 的同一 stdin fd，把 heredoc **剩余未读文本**当自己的 stdin 吃掉——外层 bash -s 从此读到的就是 EOF，脚本在「内层 ssh 那一行之后」被静默截断。

**指纹（识别信号）**：截断点恒=第一个内层 ssh 调用之后；该调用自身的输出正常打印（如 auth 探针 auth-ok），其后所有行（含无条件 echo）一个不出现；重跑同点复现。本会话两次同点截断（快照 B 腿施工·2026-12-28）。

**正形**：
- heredoc 内层 ssh 调用一律补 `-n`（stdin=/dev/null）——exec/探针类内层 ssh 必加。
- **rsync -e "$SSH" 通道禁加 -n**：rsync 协议数据走 rsync→ssh 子进程自身管道，不经脚本 stdin；但 ssh `-n` 会把协议输入端接 /dev/null 致 rsync 挂死/失败——拆双变量（SSHRUN 带 -n 供 exec 调用·SSH 裸形供 rsync -e）。
- 更普适替代：整段脚本调用时显式 `< /dev/null`（`ssh host 'bash -s' <<EOF ... EOF` 本身不受影响；受影响的是 heredoc 体内的内层 ssh）。
- systemd oneshot 语境 stdin 天然 /dev/null 免疫此陷——本陷只咬 manual heredoc 复用语境（恰是最常用的施工形态）。

**锚**：修复 commit 06e983c25（transcripts-snapshot-weekly.sh·SSHRUN 拆分）；收口卷 `docs/workflow/operating-records/2026-W52/sde-transcripts-snapshot-deploy-20261228.md`（361884cef·三陷修正链第 3 条）；CTO 2026-12-28 验收语认采（毒级新条）。

**关联**：[PowerShell→ssh stdin CRLF 行尾坑](powershell-ssh-stdin-crlf-trap.md)（同 ssh-stdin 家族·族内第三向）；[bash cd 后台链坑](bg-chain-cd-trap.md)（同为跨层 fd/语境遗传族）。
