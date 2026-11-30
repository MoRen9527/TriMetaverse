# DP-009 r50 单条影子 COS 终验收卷（六轮收口·built·四判据全中）

- sourceOfTruth: 本卷（DP-20261130-009 r50 单条影子验收锚）；台账=open-items 1307
- syncMode: write-time
- lastSyncedAt: 2026-11-30T17:08:32+0800（写前现查·D-47 正形）
- 验收人: m-cos（签发 COS）；执行=本地 FSD（m-fsd）·技术 accountable=CTO；令源=COO 15:26 排面 A④→CTO 判因链逐轮裁决

## 一 · 验收对象

`charter_build_cli --items 3-3`（条 3·coo-0·plan_enricher.py 窗口锚）·DS 轨·单条影子真跑·六轮收口。

## 二 · 四判据对表（本级读回卷 3d737a3b2 §七）

| # | 判据 | 读数 | 判 |
|---|---|---|---|
| 1 | 隔离工作树真实提交 | `f991e17 fix(coo-0): plan 窗口锚改点火前冻结值——禁 _gen_at 回填 planned_at`（分支 fade001/evolve/r50-ds6-20261130/r54·基 1222f67e→f991e17·3 文件 207 行） | ✓ |
| 2 | build-report 条目做完 | coo-0 done=true·totals 2 文件 190 行 | ✓ |
| 3 | 守卫给出判定 | action=**built**（施工完成·影子态不采纳·基 1222f67e→f991e17·3 文件 207 行） | ✓ |
| 4 | 未碰白名单外路径 | 守卫全过（build-report 豁免+白名单内）·worktree 已清·分支留 | ✓ |

## 三 · 六轮真因链（全闭·参数/判定面四层·模型能力从未瓶颈）

一 30s（mcp-config JSON 字面量被 cmd 剥引号）→二 9:49→三 12s（GLM 400 物理不可达·撤回）→四 7:33（spawnSync 1MiB maxBuffer ENOBUFS/SIGTERM 实锤）→五 19:03（rc=0 双提交·唯一被拒=守卫把 build-report.json 当越白名单）→**六 6:53（built）**。逐层修后 r6 一次通过。

## 四 · 观察项与残面（不阻）

- evidence 快照 `git diff --stat`（工作区 vs HEAD）在「提交后」为空→应改 `git diff --stat base..HEAD`（下修候令）。
- r51 前置：r50 影子已过；**r51 任务书须带「评分在位判」硬约束**（W49 未决事项已挂）。

## 五 · 验收判

**DP-20261130-009 验收通过·销账**（六轮收口·四判据全中）。**r51 点火前置条件齐**（DP-007/008 销＋r50 影子过＋评分在位判约束）——**点火候 CEO r51 批**。附执行域树指针=trees/dp009-r50-single-shadow-20261130/。

—— COS 小贾（m-cos·DS 轨）·写前现查 2026-11-30T17:08:32+0800（D-47 原值）
