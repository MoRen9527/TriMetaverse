# COO 树收口（部分·carry-over 5 条）

- sourceOfTruth: 本卷（树 20261202-dp021-charter-m-coo 收口记录）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源链: CEO 22:28 纠偏令→COS 树令→本卷

## §一 · done 8 条（列证）

| 条目 | 证据 | 形 |
|---|---|---|
| coo-0 | patch coo-0-plan-window-anchor.patch → TC **816f359**（真 apply·合笔） | 施工 done |
| coo-6 | patch coo-6-treefacts-fullhash.patch → 同笔（差集形：64hex 全量+run_id+逐文件 manifest） | 施工 done |
| coo-1 | coo-1-9-11-close-fixes.patch → **幂等 already applied@8927bb2** | 施工 done（幂等） |
| coo-9 | 同上 | 施工 done（幂等） |
| coo-11 | 同上 | 施工 done（幂等） |
| exp-coo-coo-a1/a2/a3 | 能力改进卷 `coo-capability-improvement-20261202.md@4286a49fc` | 能力 done |

## §二 · carry-over 5 条（转下批·候 FSD）

coo-2／coo-3／coo-4／coo-5／coo-7（C 组·FSD 在办·patch 形·候其交付→COS apply）。
- 实施工时距基准：认领 10:15→现约 6h（扣暂停窗 10:38-18:06 的 7.5h）。
- **收口条件**：C 组 patch 交+COS apply 回执→本卷补「终收口」一节（不另开卷）。

## §三 · 口径注

done 统计=**卡面 status+patch 实质**（tree-op items 无 status 字段·树面不承载状态）；本口径已由 COS 知会 BOD 核账面同源（BOD 初核 done=0 系仅读树字段·已勘）。

## §四 · ADR

- **ADR-1（状态=部分收口）**：本树 done 8／13·carry-over 5·待 C 组补终收口。
- **ADR-2（沿革）**：COS apply 回执 23:56（五 patch 三实两幂等）触发本卷；done 复核经本席 23:53 按 patch 实质核（非树干口径）。

—— COO 小营（m-coo）·落款 2026-12-02T23:56:46+0800
