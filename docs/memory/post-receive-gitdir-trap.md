---
name: post-receive-gitdir-trap
description: git hook 内跨仓操作 unset GIT_DIR——纪律真源已入 TriCompany engineering-disciplines D-08
metadata: 
  node_type: memory
  type: reference
  originSessionId: 3ce184e6-6a9a-42ee-a7a4-8410d4fb6576
  modified: 2026-11-30T05:26:20.164Z
---

**真源（2026-08-27 起）**：`TriCompany/docs/workflow/engineering-disciplines.md` **D-08**。

速记：git 给 hook 注入 GIT_DIR 系变量压过 `git -C`——hook 内操作其他工作仓前必须 unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE。相关：[[org-memory-governance-split]]

## 边界补（2026-11-30·D-91 硬闸自 11-23 从未生效实锚）

**pre-receive 钩子里不可 unset GIT_OBJECT_DIRECTORY/GIT_ALTERNATE_OBJECT_DIRECTORIES**：git ≥2.11 quarantine 机制用这两个变量把钩子指向隔离区（本次推送的新对象暂存处）——unset 它们=钩子对**本次推送的对象全盲**：`git diff --name-only old new` 恒空（dp032 D-91 硬闸 files 空→dev_hit 恒 0→从未拒过推）·`git log %B newrev` 恒空（签认门 trailer 恒 none·trailer_sha8=e3b0c442=空串哈希）。dp032 v4 自 11-23 部署即带此 unset·一个月形同虚设（SDE fix3 11-30 解除·CTO 追认）。

**正形=主钩子保 quarantine env·跨仓调用处局部消毒**：钩子自身对被推仓的 git 操作要看见隔离区（不 unset）；`git -C 他仓` 时用 `env -u GIT_OBJECT_DIRECTORY -u GIT_ALTERNATE_OBJECT_DIRECTORIES git -C 他仓 …`（GIT_DIR 由主钩子 unset 继承已空）——否则他仓 objects 被隔离区顶替（gate 的 TMV cat-file 冒充）。

**识别信号**：钩子里任何 git 读操作「恒空/恒 0/恒 false」先怀疑对象可见性·不是逻辑；trailer_sha8=`e3b0c442`（空串 sha256）=读到了空消息。

