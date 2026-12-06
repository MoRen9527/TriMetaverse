# COO 面·sg 遗留清除清单（CEO 令 n105·会同 CTO 定界）

- sourceOfTruth: 本卷（COO 面执行清单·备份位+证据）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源: CEO 令（BOD n105 转·12-06）「sg 遗留清除·会同定界」·安全红线三条

## §一 · 清除清单（三笔 fe2-ignite 失败 run）

| # | 原路径（sg） | 处置 | 证据 |
|---|---|---|---|
| 1 | `/srv/fleet/TriRMC/fade001-runs/fe2-ignite-20261206T032019Z/` | **移至存档位**（空目录·无 journal） | 目录存在性移前核 |
| 2 | `/srv/fleet/TriRMC/fade001-runs/fe2-ignite-20261206T032043Z/` | 移至存档位 | `chain-journal.jsonl` md5=`044869510360f9c3aa6517d4e4d0696d` |
| 3 | `/srv/fleet/TriRMC/fade001-runs/fe2-ignite-20261206T032124Z/` | 移至存档位 | `chain-journal.jsonl` md5=`7dcd9c256bc142864e9d7f0f6a1c4334` |

**存档位（终）** = `/srv/fleet/_evidence/fade001-sg-misrun-20261206/`（**独立位·TriRMC 外**·12-06 11:29 会同判「先移存档至独立位」后移入·md5 同值复核·TriRMC 内残留=0）——中间位 `TriRMC/fade001-runs/_archive-sg-misrun-20261206/` 已移出（整检出退役不含证据件）。
**移后核**：原位 `fe2-ignite-*` 计数=**0**（清空）·archive 三笔齐。

## §二 · 安全红线核（三条全守）

| 红线 | 核 |
|---|---|
| 不触 M 面 duty 用途 | ✓（只动 `fade001-runs/fe2-ignite-*`·未触 duty 面任何件） |
| 不触 125008Z 真根 | ✓（真根在 `/var/lib/trirmc/cron/runs/shift-W48-20261130T125008Z/`·不同机位/路径·零动作） |
| 删前备份不裸删 | ✓（**mv 至 archive·非 rm**·md5 留证两条 journal） |

## §三 · 本席面旧注勘正（sg 面「产线=sg」类）

- **本席面卷族全扫**：`bigloop-interconnect-20261205/` 五卷 grep `sg`/`产线` = **零命中**（无机位表述·无需勘）。
- **他席面卷命中两处（会同定界·列清单交其面勘）**：①W47 `fsd-cast-batch-a-review-20261121.md` L17「用法示例（产线跑面 sg）」=FSD 面卷 ②W48 `cto-r12-batch1-final-and-progress-20261123.md` L10「三向推（github/sg bare/R-HY 产线同顶）」=CTO 面卷（后句「R-HY 产线」=正确向·sg bare=裸仓非产线·或仅表述混淆）。
- **正形口径**：**fade-001 loop 真跑面=河源**（TriRMC 河源矩阵）·sg=v7 历史面/裸仓位。

## §四 · ADR

- **ADR-1**：三笔已存档清除·三红线守·清单+md5 落本卷。
- **ADR-2（会同 CTO）**：CTO 面=ignite 入口阻断/移除+M 面 duty 不依赖确认（其面回执另行）·本席面卷勘正与全仓命中清单如上。

—— COO 小营（m-coo）·落款 2026-12-06T11:25:09+0800
