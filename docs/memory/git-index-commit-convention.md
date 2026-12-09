---
name: git-index-commit-convention
description: 本工作区共享 index——D-94 五步形必填（2026-12-01 起）：add显式路径→diff --cached核对→git diff <路径>先验空→commit -- <路径>→post-check；旧「禁用 commit -- <路径>」已被取代；rename 批次路径单须含新旧两侧（2026-12-07 增）
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 09468c16-026b-403b-9070-654973b0f8de
  modified: 2026-12-07T12:16:52.914Z
---

> **⚠️ 2026-12-01 D-94 新令取代旧形（CEO 令·CAO 定形·TC `d6f9654`）**：旧形「统一 git add + git commit·禁用 git commit -- <path>」**已废止**——今晚实证：共享 index 高并发下批量 add 会卷走并行席改动（本席账本 2 行被卷=互踩第四例）。
>
> **现行五步形（必填·账本件尤须）**：
> ① `git add <显式路径>`（禁 `-A`/`.`/目录通配）
> ② `git diff --cached --name-only` 核对（只应有自己路径）
> ③ **`git diff <我的路径>` 先验空**（工作区该路径应无未暂存改动=确认无并行改）
> ④ **`git commit -- <我的路径>`**（`--` 原子封竞态窗口——这是关键，旧形禁用他是错的）——**注意 `-m`/`-F` 必须前置**：`git commit -m "…" -- <路径>` ✓（`-m` 后置则被当路径·报 `did not match any file(s)`·CPO 2026-12-01 首用实锚）
> ⑤ post-check（`git log --oneline -1` + `git show --stat` 确认只含自己文件）
>
> `git restore --staged` 降为辅助手段（仍可用但非主形）。lock 冲突（`cannot lock ref 'HEAD'`）时：sleep 后重试·**不改用旧形**。

> **⚠️ 2026-12-07 增补：pathspec 限提交×rename=删除半边出单（RDT 6b3d4fb/285ec0b 实锚·BOD sg 树探抓漏）**
> `git commit -- <路径单>` 只提交与路径单匹配的路径——git mv 产生的 rename=「add 新路径+delete 旧路径」两半，**旧路径不在路径单内时其删除被静默排除**（删除滞留 index staged 不入 commit；本地 status RM 看着正常·push 后远端树旧文件仍在）。
> **正形两条**：
> ① rename 批次的路径单必须**新旧两侧全含**——目录树内 rename（如 fade-001 01→beginner-guide 同目录）父目录路径单自然覆盖✓；**跨目录 rename**（training 根→ipd/ 子目录）旧路径必须显式列入路径单；
> ② rename 批次 post-check **必须加树内容断言**：`git fetch <remote> && git ls-tree --name-only <remote>/dev -- <目录>` 验旧路径零残留——ls-remote hash 级只证提交到达·抓不住漏删（BOD 20:1x 复核实锚）。
> 补救：滞留删除仍在 index staged，`git commit -- <旧路径>` 补笔即可（285ec0b 形）。


> **📌 以下为历史沿革（2026-12-01 前口径·已被顶部 D-94 五步形取代·仅供考古·不得按此执行）**
>
> 本工作区（编排层与多个 Agent 实例共享同一 git 索引）提交纪律：统一走 `git add <file>` + `git commit`，**禁用 `git commit -- <path>`**——共享 index 不被刷新会埋残留坑（小贾 2026-08-14 当天踩两次并修复）。

**Why:** 多实例并行在同一工作区落盘时，`git commit -- <path>` 只提交指定路径而不刷新 index 中其他暂存项，会把他人/他实例的暂存状态滞留或错挂进后续 commit，造成覆盖事故（如本日 init-to-collab-design.md 的 ca7b7c36 覆盖回退、a7e8cbad 被 reset 排除）。

**How to apply:** 落盘前先 `git status --short` 确认目标文件状态；只 add 自己负责的文件（`git add <exact-path>`，不用 `git add -A`）；提交后复查 `git log --oneline -1` 与工作区清洁度。发现分支被 reset/重写时先查 `git reflog` 再决定是否重做，不盲目重提交。相关：[[closeout-commit-hygiene]]、[[verification-style-confirmed]]。

**例外口径（2026-10-04 CAO 裁，COS 教训④并档）**：多席并行在途场景（工作区有他人未暂存在途文件时），`git add <exact-path>` + `git commit -- <exact-path>` path-scoped 提交系**防捎带正形例外**——原条禁「commit -- <path>」针对的是「他人已暂存项滞留/错挂」坑；他人文件**未暂存**（纯 working tree 修改）时 path-scoped 恰好隔离防捎带（CAO 窗内 TC 提交一贯形态：他人在途 README.md/restore-claude-config.ps1 并行不涉）。判据：他人文件 M 未暂存=path-scoped 安全；他人文件已暂存（index 里有非己项）=禁 path-scoped 先协调。

**多席并行在途例外（2026-10-04 CAO 裁④ 入）**：同文件含他席在途未授权笔时，path-scoped commit（`git commit -- <path>`）系**防捎带正形例外**——先备份在途笔+恢复该段 HEAD 原文+pathspec 限定提交自己的改动+commit 后回植在途笔原状（存档候归属认领）。2026-10-04 COS agent-body L19 在途笔隔离案例实证；「禁 commit -- path」主律针对的是共享 staged 混入场景，防捎带他笔场景以隔离优先。
