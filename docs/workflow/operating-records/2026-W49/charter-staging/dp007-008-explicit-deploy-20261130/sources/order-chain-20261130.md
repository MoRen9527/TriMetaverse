# DP-007+008 令链与技术锚留痕（显式部署机制+pre-receive 签认门·TC-20261130-002）

- sourceOfTruth: 本件（COS 落件·令链与裁定要点留痕·供任务书 tri_source_assertion.doc 引用）
- syncMode: write-time
- lastSyncedAt: 2026-11-30T06:35:43+0800（写前现查·D-47 正形）
- 令链: CEO 2026-11-30 02:53 裁（董事会 02:53:28 转·**转述层·不作逐字引文**）：模式题取案二（显式部署为目标态）·兼收案一 DP-007 签认门作过渡·TC dev 合入暂冻结照旧·周日拍前兼容确认·tricompany-pull 停用/改造时点=机制建成验过后 CTO 定 → COS 取号 DP-20261130-008（台账 1269）→ CTO 06:31 评估件（TMV b8fd5de2a·三节）→ 本任务书
- 授权形: D-39 域径裁（COS·三类外）·引文真源=台账 1269 连续子串·事后呈报 CEO 知情

## 一 · CEO 02:53 裁五点（董事会转述）

①目标态=停 `tricompany-pull` 自动拉取·部署=显式步（归本地 SDE）·回滚=checkout 旧 sha 即时；②过渡防线=DP-007 pre-receive 签认门（本周内评估件·sg 裸仓拒无签认标记的值席身份直推）；③过渡期 TC dev 合入暂冻结照旧（例外=本地 CTO 合入+COS 一句）——显式部署机制建成并验过前不解；④周日 23:50 正式拍前确认新机制下部署路径与拍链兼容；⑤tricompany-pull 停用/改造时点=机制建成验过后由 CTO 定·停用前保持现职。

## 二 · CTO 评估件要点（TMV b8fd5de2a·实读）

- **DP-007**：叠现有 dp032 v4 R 形 pre-receive（不另起脚本）；判序=dp032 链跑期门→签认门（新）→（候）裁决件门；三验=message 含 trailer `CTO-Signoff: <sha>`／该 sha 在 TMV 裸仓可达（cat-file -e）／该 TMV commit 变更路径落 `docs/workflow/operating-records/*/trees/*` 且文件名含 cto 与 signoff；触发 ref ∈ {dev, deploy}·hotfix/* 例外·值席施工分支不守；mode 文件 `/srv/git/TriCompany.git/hooks/dp007.mode`（observe｜enforce）；observe 日志 `/var/log/trirmc/dp007.log`；切换门=observe 跑满一周·CTO 裁+CAO 误伤评估+呈报 BOD；八例自测；施工 SDE·部署 sg 裸仓 hooks 目录（非河源）。
- **DP-008**：CTO 推荐形=受保护 `deploy` 分支·拉取器改跟 deploy（改向不停）——**与 CEO 裁①两处出入（自动落 vs SDE 显式步／部署动作人 CTO vs SDE）**·COS 06:32 已请 CEO 一句定形；**本任务书默认按裁①原形（裸停+SDE 显式部署）起草**·CTO 件留切换口（步 3 改 enabled:false 余不变）；`deploy` 分支在本形下作**部署记录分支**（SDE 每次显式部署后推已部署 sha·不自动拉·给拍前核第六件机械锚）；trailer 键 `CTO-Signoff` 采（DP-007/008 共用）；日志路径归 SDE 技术面。
- **DP-005**：另张任务书（下周非拍窗）。
- **排期**：DP-007+008 合一张（同钩子同施工席 SDE·本周 observe）；TC dev 冻结至 DP-007 enforce 或 CEO 解。

## 三 · COO 06:32:37 两句（入件）

①裁①原形下河源 TC 检出不再自动对齐——正式拍会跑旧码而无人知：**拍前核加第六件「河源 TC 检出 HEAD=预期提交（rev-parse 对表）」·入 SDE 拍前核清单与迁周 runbook**；②**部署步留痕**（部署提交号+对表读数入周平面）。两形皆适用。

## 四 · 本级现读锚（2026-11-30T06:32–06:33·只读）

- sg 裸仓 TriCompany：hooks/pre-receive（dp032 v4·3275B·sha256 前 16=fb88ef0900fba867）=**仓内无源**（TriCompany scripts/ops/gate 仅 d100/d101/d47）→施工步 0 须先回收入库；`dp007.mode`／`dp007.log` 尚不存在；分支现势：dev=b2e8b9b（无 deploy 分支·另见 dp003-overflow1 等值席分支）。
- 河源 TC 检出 HEAD=b2e8b9ba1（dev）；TriRMC 内部 cron `tricompany-pull`（jobs.json id fba9d2c7·*/15·Asia/Shanghai·enabled·runCount 8418）=唯一自动拉取腿（SDE 02:40 盘点）；河源 TriRMC 检出零自拉 job（18 job 全扫）。
- TriRMC cron 代码面（impl 锚）：src/cron/service.ts／routes.ts／command-handler.ts 现存。

—— COS 小贾（m-cos）·写前现查 2026-11-30T06:35:43+0800（D-47 原值）
