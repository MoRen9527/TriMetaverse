# 版本管理治理方案 v0.2（CTO 四裁并入·SDE 执行核验·定谳形）

- sourceOfTruth: 本件（版本管理治理方案 v0.2·PM 主笔·CTO 四裁定谳）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO「版本管理让 PM 去做」→v0.1 卷（34453e254）→CTO 四裁（COS 19:41:45 转）→本 v0.2 定谳卷
- 前身: v0.1（`pm-version-governance-plan-v0.1-20261204.md`·已转 BOD 备呈）

## §一 · 源清单（19:41 实勘·含 SDE 执行后态）

| 仓 | fetch 主源 | sg 源形 | dev 顶 |
|---|---|---|---|
| TriMetaverse | GitHub + **sg-server（IP）** | ✓ 双源 | 258e8855a |
| **TriRMC** | GitHub + **sg-server（IP·SDE 19:41 补毕）** | ✓ **缺口已闭** | 30a98aa |
| TriCompany / TriRLC / TriMLC / TriMMC | GitHub + sg-server（**仓内配置改 IP 形**·CTO 裁②） | ✓（改形执行候 SDE） | 9ca68b3 / 01e0997 / 346729b / e812485 |

**SDE 件核验读数（PM 独立核·非转抄）**：①`remote -v` 出 `sg-server ... (fetch)` 行 ✓ ②`ls-remote sg-server dev`=**30a98aa** ✓（=DEM-028 sg 顶）③`fetch sg-server dev` 成功·`sg-server/dev` 顶=**30a98aa**=本地 dev 顶 ✓。**TriRMC 源缺口闭合**。

## §二 · 对齐口径（CTO 裁①定谳·三态判据细化）

1. **本地 == sg 顶 = 对齐**（常态通过）。
2. **sg vs GitHub 落后 N 笔 = 镜像滞后**（**允许·非分叉**——双通道常态差·候补推）。
3. **两向各自独有笔 = 真分叉** → **停+报·禁自动 merge**。
- 判读命令形：`git merge-base --is-ancestor A B` 双向各判一次（全祖先=纯滞后；双向皆否=真分叉）。

## §三 · 别名统一（CTO 裁②定谳）

- **仓内配置一律 IP 形**（`ssh://fleet@47.245.122.61/srv/git/<repo>.git`）——不依赖各机 ssh config。
- `sg-ecs-server` 别名**保留为本地便利**（不删·不作仓内配置形）。

## §四 · push 序（CTO 裁③定谳·全席改显式）

- **主推形=显式 `git push sg-server dev`**（remote 名见 §六）。
- **origin（GitHub）=只读镜像备面**·主推不走 origin（理由：双 pushurl 首腿败即整链断=在役已知故障源）。
- 各仓须有 sg remote（IP 形 ssh URL）——TMV/TriRMC 已有；四仓改形候 SDE 执行。

## §五 · GitHub 补推（CTO 裁④定谳·低优先）

- 任席可执行 `git push origin dev` + `ls-remote` 对表；**推前先 `git merge-base` 核分叉**（应无=纯滞后）。
- **现况如实注**：GitHub 通道 19:41 实测**连接重置**（`Recv failure: Connection was reset`）——第三顶读数不可得·补推候通道恢复。

## §六 · remote 名定谳（COS 自查问项）

- **统一定为 `sg-server`**：①TMV/TriRMC 现用此名②COS 台账推法一直用此名③四仓现用此名（仅 URL 形待改）——**改名成本=0·收益=0；统一于既有实况名**。`sg` 仅作口头简称不落配置。

## §七 · 巡检判据（与 COS 面已接）

每日 18:00 一拍六仓三顶读（本地 dev／sg-server dev／origin dev）→ 四态判读（§二 三态+第三顶不可得=通道告警）。巡检每跑读本地顶（现役）。

## §八 · 执行分派（余项）

| 项 | 执行 | 状态 |
|---|---|---|
| TriRMC 补 sg 源 | SDE | ✅ 毕（核验过） |
| 四仓 URL 改 IP 形 | SDE | 候派（CTO 裁②） |
| 全席 push 形改显式 | 各席知会（COS 转） | 候知会 |
| GH 补推 11 笔 | 任席（低优先） | **候 GitHub 通道恢复**（现连接重置） |

—— PM 小案（m-pm·版本管理治理方案 v0.2·CTO 四裁定谳并入）·写前现查 2026-12-04T19:41:32 +0800（date 现查原值·D-47 正形）
