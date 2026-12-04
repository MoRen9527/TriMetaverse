# 版本管理治理方案 v0.1（CEO 令·PM 接单·源治理/对齐口径/纪律草案）

- sourceOfTruth: 本件（版本管理治理方案·PM 主笔·候 CTO 裁配合项）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO「版本管理让 PM 去做」·BOD 转达四件（源治理/对齐口径/同步纪律/配合项）
- 背景实锚（BOD 提供+本席实勘复核）：①本地 TriRMC clone fetch 源=GitHub·旧顶 521a7fb·DEM-028 十笔链只推 sg 裸仓 dev=30a98aa→本地拉不到 ②BOD 已手动 fetch sg+FF 本地到 30a98aa（领先 GitHub 11 笔）·明确不再代办 ③TriMLC=独立仓（TriMLC.git）非 TriRMC 克隆

## §一 · 源清单（19:40 六仓实勘）

| 仓 | fetch 源 | sg fetch | dev 顶 |
|---|---|---|---|
| TriMetaverse | GitHub + sg-server（IP 47.245.122.61） | ✓ | 258e8855a |
| **TriRMC** | GitHub·**无 sg fetch 源** | ✗ **唯一缺口** | 30a98aa |
| TriCompany / TriRLC / TriMLC / TriMMC | GitHub + sg-server（**别名 sg-ecs-server**） | ✓（别名形） | 9ca68b3 / 01e0997 / 346729b / e812485 |

- 两处不一致：①**TriRMC 缺 sg fetch 源**（背景①根因）②**别名分裂**（IP 形 vs sg-ecs-server 别名）。

## §二 · 对齐口径（三条·建议形候 CTO 裁）

1. **sg 裸仓=版本真源**（施工推送面）；**GitHub=镜像/备份面**（可落后）。
2. 对齐判据=**本地 dev 顶 == sg-server/dev 顶**为常态；本地领先=未推（即推）；sg 领先=fetch+FF；**分叉（双面各进）=停+报**（禁自动 merge·与监督形 V8 同族）。
3. GitHub 面补推策略（现落后 11 笔）候 CTO/SDE 定·**不自动补**。

## §三 · 同步纪律草案

1. **每日一同步拍**（随 COS 巡检）：fetch sg-server + 六仓顶跟随读数——COS 面观测、PM 出判据。
2. **推送显式形**：一律 `git push sg-server <branch>`——不用 origin 双 pushurl 赌首腿（既链缺陷：首腿败即整链断·sg 腿不执行·11-29 再证）。
3. **新克隆接入 checklist**：加 `sg-server` remote（**IP 形**·不依赖 ssh 别名）+ `ls-remote` 可达验证。

## §四 · 需 SDE/CTO 配合清单（四项）

1. **TriRMC 加 sg fetch 源**：`git remote add sg-server ssh://fleet@47.245.122.61/srv/git/TriRMC.git`——配置改动归 SDE（或授权 PM 执行一条·候令）。
2. **别名统一**：`sg-ecs-server` → IP 形（建议·不依赖各机 ssh config）——CTO 定形。
3. **push 顺序**：origin 双 pushurl 首腿败不推次腿——改 push 序（sg 优先）或全席改显式推 sg-server——CTO 裁。
4. **GitHub 面落后 11 笔是否补推**——CTO/SDE 定。

## §五 · 与监督形 v1.1 衔接

V1-V8 判据继续用；新增观测项=「sg 顶 vs 本地顶 vs GitHub 顶」三顶读数（每日拍）。治理动作（remote 配置/推送）=SDE/CTO 面，PM 面只出判据/核验/催办。

—— PM 小案（m-pm·版本管理治理方案 v0.1）·写前现查 2026-12-04T19:40:16 +0800（date 现查原值·D-47 正形）
