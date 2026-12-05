# OS 模块定名方案 v0.2（CEO 三裁收口·改名窗工作单）

- sourceOfTruth: 本件（OS 定名方案 v0.2·CEO 三裁收口版·PM 主笔）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 三裁（COS 2026-12-05T15:11:00 转）：①正名 TriCompany-OS 确认（TCOS）②归属先放 `TriCompany/src/os/`（A 档定形）③env 过渡交 CTO 裁
- 前身: v0.1（7a53d648c·五 facet 方案·已呈 CEO）

## §一 · 三裁记录（定谳）

| # | 裁项 | 定谳 |
|---|---|---|
| ① | 正名 | **TriCompany-OS** 确认·短形 **TCOS**·禁形 trirmc-os/TriRMC-os |
| ② | 归属 | **A 档定形=先放 `TriCompany/src/os/`**（v0.1 推荐的 B 档独立仓**未采·留史**）；迁移窗候 CTO 估排+**单独任务书** |
| ③ | env 过渡 | **交 CTO 定**（双读 `TCOS_X ?? TRIRMC_OS_X` vs 直改）——候裁后补本卷 §三 |

## §二 · 改名窗工作单（不大动码·SDE 执行面·已转）

| 项 | 内容 | 落点 | 前置 |
|---|---|---|---|
| R1 | healthz `trirmc-os` → **`tri-company-os`** + 一期 `legacy_service:'trirmc-os'` 兼容字段 | `TriRMC/src/os/server.ts` L10/L78 | 无（可直接开） |
| R2 | env 前缀改名 | 5 键 `TRIRMC_OS_*`→`TCOS_*` | **候 CTO 裁（§一③）** |
| R3 | 模块 README/头注身份文档化（本模块=TriCompany-OS·独立模块·TriRMC 仅宿主仓） | `TriRMC/src/os/`（README 或 server.ts 头注补段） | 无 |
| R4 | 消费面清点（healthz service 名引用方·env 持有位=启动器/daemon env） | 全仓 grep+SDE 面 | 与 R1/R2 同批 |

- 本窗**零行为变更**（R1 加 legacy 字段兼容）；R2 按 CTO 裁后随。

## §三 · env 过渡补位（候 CTO 裁）

（待 CTO 裁双读 vs 直改后，本席补入定形与执行注意（双读=防启动器持有位漏改教训族；直改=须清点部署面持有位全量）。）

## §四 · 迁移窗（另件·不在本窗）

- 目标形=**`TriCompany/src/os/`**（A 档）——import 面/构建/部署全改，**候 CTO 估排+单独任务书**。
- 边界与端口矩阵（8714）不变；模块独立性靠 §二 R3 文档化在一期先立。

—— PM 小案（m-pm·OS 定名方案 v0.2·CEO 三裁收口）·写前现查 2026-12-05T15:11:00 +0800（date 现查原值·D-47 正形）
