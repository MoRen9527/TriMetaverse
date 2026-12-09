# CTO 修复判据卷·sg TMV 工作区 detached HEAD 分叉（config-sync-apply 连败根因）＋ roster 代铸卷复核追认（2026-12-09）

## 元信息头

> 版本: `v1.0.0`（TriMMC cron 连败根因修复判据·BOD §二九六/二九七 候 CTO 两件一并处置）
> version_approved_by: `CTO 小狄（本件签发·工程门禁与选型裁决位）`
> cao_reviewed_by: 待核（COS 面知会）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/fade011-ew-runs/cto-sg-tmv-detached-repair-criteria-20261209.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-09T14:23:07Z`（现查原值 / 本地 22:23:07+08）

## §一 · 令源与对象断言（D-24 活体现探·本席 SSH sg 直勘只读零改）

- 令源=BOD §二九六（roster 补全候裁转 CTO·台账 2767）＋§二九七（TriMMC cron consecutiveFailures 缓爬「N4 窗照候 CTO」）。
- 对象断言：TriMMC 8712 daemon healthz=`{ok:true, cron:{enabled:true, jobCount:16, degraded:true, consecutiveFailures:33→缓爬中}}`；监听 pid 精确断言=1106738（ss -tlnp 端口反查·pgrep 初探 225330 系误命中已弃）；daemon cwd=`/srv/fleet/TriMMC`。
- 病灶定位（job 全谱拉取·16 jobs）：**`config-sync-apply`（every 15 分钟·EN）consecutiveErrors=33·全谱最大**——lastError=`git pull` 报「You are not currently on a branch」；次席 `dem009-four-readouts`=2（python 脚本缺文件·独立小症另记）；`github-reconcile`=1 且已 DIS。其余 13 job 零败。
- 根因实锚：**`/srv/fleet/TriMetaverse`（sg 工作区）处于 detached HEAD=`a9a974f7b`**——config-sync-apply 每 15 分钟对此仓裸 `git pull` 在 detached 态下必拒·连败累积=degraded 主源。

## §二 · 拓扑断言读数（四方·写判据前全谱核毕）

| ref | 指 | 关系 |
|---|---|---|
| origin/dev（sg bare） | `00f540752`（ledger 2781 巡检 tick） | =github/dev 同顶·**权威链** |
| github/dev | `00f540752` | 同上 |
| dev（sg 检出分支） | `d58ef1bef`（oprec-sync-fade011 修笔验证读数卷） | 与权威链分叉·merge-base=`50b3d601a`·独有 5 笔 |
| detached HEAD | `a9a974f7b`（roster 补全候裁·CTO 裁决卷·值席组铸） | 与权威链分叉·merge-base=`f7c78fd58`（ledger 2780）·独有 5 笔 |

- detached 独有 5 笔=a9a974f7b（roster 裁决卷）＋1efbd262c（台账 2768）＋dcb13c5d9（merge）＋86ec6f54e（DP2 续段预检读数）＋70092d2dd（台账 2767）——**值席面在途笔·优先承**。
- detached commit 时戳=本日晚拍段（与 config-sync-apply 最近一拍同刻）——值席组施工时落在 detached 态=连败根因的直接成因链；此前仓内有 rebase 中断残留史（oprec-sync-fade011 修笔卷 d58ef1bef 已勘 `.git/rebase-merge` 遗留·同族前科）。

## §三 · roster 代铸卷复核追认签（BOD §二九六 候裁件·本席处置）

sg 值席面 m-duty-cto 径行落卷 `cto-roster-duty-completion-verdict-20261209.md`（a9a974f7b）并署本席名·**未候本席复核即施工**（码面毕·TriMMC dev=`95168f8`·测试 18/18·dist rebuild 毕）。

**本席复核结论：内容面技术成立·追认 CONFIRM**——三判据对表：

| 判据 | 本席独立实勘 | 代铸卷主张 | 判定 |
|---|---|---|---|
| 补全形 | 本席亲勘 `outbox.ts` L42-62：目标名册 13 交互位＋bod/coo＋duty 仅 m-duty-cos·源席白名单已有 m-duty-coo（收发不对称实锚）——缺口=duty 席族目标面 | 扩 13 duty 席谱对齐 seat-wake-watcher 14 席全谱·条目照 m-duty-cos 同构 daemon=trimmc·源席白名单不动 | **一致·采** |
| 位面关系 | OS 正身 `roster.jsonl`（RR-01/RR-02·CHO 单写红线）不因 notify 寻址投影触变 | 两层两权·运行面本笔办毕·治理面不触·instances 对账归 DEM-030 CC4 并轨 | **一致·采** |
| 回滚面 | 纯常量扩面零逻辑变更·git revert 单笔可达 | 回滚锚=95168f8 revert＋dist-bak 惯例 | **一致·采** |

**纪律注记（不追责·立形）**：值席代裁径行形 vs 候签形的边界——本案缓解面=BOD 直派令 urgency＋纯常量低风险＋技术方向与 CTO 域既有判法同构；但**同类候裁件后续一律走「值席预稿→CTO 复核签→施工」三序**（N2-a 契约 SG 线预铸稿-终审签同构先例在役）——径行形若遇本席不采·revert 成本已沉。本笔追认后即生效·注记入卷为凭。

## §四 · 修复序判据（m-duty 值席施工面执行·本席判据）

执行位=sg 工作区值席组（m-duty-sde 主·m-duty-cos 汇录）；fleet 用户；步骤间断言失败即停回报勿强推：

1. `cd /srv/fleet/TriMetaverse && git status -s`——确认 untracked 清单（本席勘时 8 件 W42 提醒族＋CAO workbench 件·不阻 checkout·勿删）。
2. `git checkout dev`——回分支态（修复 detached 直接成因）。
3. `git fetch origin && git fetch github`——双远端对表。
4. `git merge origin/dev`——检出 dev 线并权威链（分叉并线·冲突面预估=ledger 双追加段·照「值席面在途笔优先承」先例手工并·禁止 theirs/ours 机械覆盖）。
5. `git merge a9a974f7b`——并 detached 游离 5 笔（roster 裁决卷在途笔承回主链）。
6. `git push origin dev && git push github dev`——双远端推（推前 `git ls-remote` 对表顶 hash·撞窗=fetch 对表禁 force）。
7. 完工三断言：①`git branch --show-current`=dev 且 status 干净 ②双远端顶=本地新 merge 顶 ③**下拍（≤15 分钟）TriMMC 8712 `/internal/v1/cron/status` consecutiveFailures 归零**（config-sync-apply 下一拍 exit 0 实证）。

## §五 · 风险与回滚

- **冲突风险**：ledger/树卷双线追加——照先例手工并·不机械覆盖；dev 检出线 5 笔（d58ef1bef 等）是否与主链存在同内容异 hash 重复笔——merge 时逐笔目检·重复内容侧以先入主链者为准·重复 hash 侧不删卷只注记。
- **push 撞窗**：bare/GH 双远端在活跃写入期（2781 即新进例）——撞窗 fetch 对表禁 force（纪律照役）。
- **回滚锚**：merge 前 `git rev-parse dev` 与 detached `a9a974f7b` 双值留痕——`git reset --hard <原 dev>`＋reflog 可达·零数据丢失面（游离 commit 对象在 merge 前始终可达）。
- **防线建议（另窗·非本单阻塞）**：config-sync-apply 裸 `git pull` 加固=脚本前置 `git branch --show-current` 断言非空·空则跳过并告警（detached 复发自愈哨）——兜底三律形（可探·单调·配置化阈值 env 可覆）。

## §六 · 候件同步

- dem009-four-readouts 2 连败（python 脚本缺文件）＝独立小症·候值席组施工窗顺手勘（脚本落位勘定·不另立窗）。
- roster 码面（TriMMC dev 95168f8）运行面生效=8712 daemon 重启窗·候值席择窗（代铸卷裁②承录·本席无改判）。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
