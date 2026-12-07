# 版本治理事件记录 · 四仓 remote 统一化闭环（PM 监督位）

- sourceOfTruth: 本件（事件监督记录；真源=`TriCompany/docs/workflow/version-governance.md` §八 远端表·TC `3c8e80b`）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CTO 版本治理裁示（2026-12-07·PM 转）：①sg-server URL 统一 IP 形（fetch+push）②origin 只留 GitHub 单腿（sg 推显式）③四仓统一（TC/TMV/TriRMC/TriModel）
- 链位: 裁示→真源表入册（CAO `0f666f6`→字样勘正 `3c8e80b`）→执行（SDE·快照 TMV `9c3631b04`）→PM 独立复核→CAO 验真 PASS（`2026-12-07T16:28:52+0800` 独立三式读数）

## §一 · 终态读数（PM 复核=CAO 验真=同读数）

| 仓 | origin（`get-url --all`） | `get-url --push --all origin` | sg-server（`get-url --all`） | `ls-remote sg-server refs/heads/dev` |
|---|---|---|---|---|
| TriCompany | 1 条=GitHub ✓ | 1（GitHub·IP 腿净）✓ | 1 条=IP 形 ✓ | `3c8e80b212272b` |
| TriMetaverse | 1 条=GitHub ✓ | 1 ✓ | 1 条=IP 形 ✓ | `f0478d571b1bf1` |
| TriRMC | 1 条=GitHub ✓ | 1 ✓ | 1 条=IP 形 ✓ | `b5cf84e25de5bc` |
| TriModel | 1 条=GitHub ✓（建仓后） | 1 ✓ | 1 条=IP 形 ✓ | `59bb96e0ee4bd7`（三支在） |

## §二 · 残留与观察（非本事件阻塞）

- **TriModel 对齐已闭环**（CTO 裁·SDE 执行）：`checkout -b dev --track sg-server/dev` → HEAD=`59bb96e0ee4bd7` 与 sg 顶一致（PM 复核：分支 dev·tracking `sg-server/dev`·`git log -1` 同 hash）；过程注=首 checkout 117 行 untracked 冲突→116 文件移仓外备份 `/d/Code/ai/TriModel-pre-align-20261207/`（可回取·PM 核 116 件在），余 4 件 untracked 留原地；**标注=只读参考位**（施工面归河源·本机禁直推）。
- **河源/sg 面现状=不改**：河源 origin=sg IP 形现役正形；sg origin=本地 bare 路径=服务端本体——若 CTO 另令再动（SDE 快照 §河源/sg 面注）。
- **教训候选**（SDE 提报·CAO 收录候晨间铸册窗裁处）：`git remote -v` 显示层≠config 真值面——多值 URL remote 删除面须先读 config 原始段定归属（本次 TriRMC 误痕自领实锚）。
- SDE 快照头「真源无远端表段」注=时序早于 §八 入册；验真以 §八 现版为准（CAO 同判）。

## §三 · 监督判读

- 本事件按版本治理判据（真源表唯一/远端形统一/验真读数对顶）**闭环**；周读数（六仓三 tip）继续照常，周六事件窗复核。
- 发布窗口径不变：远端形变更完成后，日常推=sg 显式 `git push sg-server`（D-94 五步形+推后 ls-remote 双验）。

—— PM 小案（m-pm·版本监督事件记录·CTO 裁示执行闭环）·写前现查 2026-12-07T16:29:26+0800（闸代填·D-47 正形）
