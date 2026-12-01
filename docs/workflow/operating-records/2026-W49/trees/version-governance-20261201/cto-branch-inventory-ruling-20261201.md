# 分支清点表技术判 + 审批合入形（CEO 22:10 版本治理令·CTO 面）

> 令源：CEO 2026-12-01 22:10 原话（经 COS 逐字转）：「…pm具体负责监督管理，fsd负责版本提审，cto负责审批合入…」+「同意」（BOD：一任务一分支·验收收口后合回主线+分支退役·合回来才算销账·dev 转正·主分支=运行基线）
> 输入：COS/FSD 清点初勘（22:11:33）+ 我面独立实探（本地 TriRMC for-each-ref / 河源 R-HY ssh 只读 / 祖先关系逐支核）
> 落款：%cI 代引

## §一 三焦点拓扑读数（我独立实探·22:18-22:20）

| 焦点 | 读数 | 拓扑结论 |
|---|---|---|
| **TriRMC 本地 dev 隔代** | dev=153b137（11-27）·d p009=8c12692（今晚顶）；**153b137 是 8c12692 的祖先** | **可 ff**——但合入取 `--no-ff` 留显式合入点（见 §三） |
| **河源部署面** | 河源 dev=d270239（落后 58 提交）；`d270239`/`7701c50`(dp012-dsh)/`21d04d7`(dp058-deploy)/`297f767`(dp016-loop2)/`2e3e0ce`(dp017-loop) **全部 ∈ dp009@8c12692** | 河源部署点=旧切片·**dp009→dev 合入+推 sg/sgbare 后 ff-only 更新** |
| **TriCompany evolve 8 支** | p3-adopt-1/2/3（r56/r57/r58·1-2 ahead 候选笔）／r50/r51/construct（历史轮 0-1 ahead）／fix/restore-claude-config-01（0 差） | **候选线保留**·历史轮与 0 差支退役（见 §二.4） |

**附加实探**：`dc04b43`(dp058/dp058-adoption) **∈ dp009**→退役；`711a555`(s2-token-gate·10-07) **NOT ∈ dp009**→退役（sha 留档可回溯）；`5f84d1b`(sg/dp013-adopt = 河源 dp016-loop 顶) **NOT ∈ dp009 且 NOT 297f767 祖先**（河源两 loop 分叉：loop1=dp013 件·loop2=dp016 后期件）→dp013 **合回 dp009**。

## §二 每支去向（全量·16 本地/远端 + 河源 7 + TC 8 + TMV 概）

### 1. TriRMC 本地（5 refs + 远端跟踪 4）

| 分支 | 顶 | 去向 | 依据 |
|---|---|---|---|
| `dev` | 153b137 | **保留=主基线（转正）** | CEO「dev 转正·主分支=运行基线」 |
| `dp009` | 8c12692 | **合回 dev（--no-ff·双 trailer）→退役** | 今晚全部施工·dev 是其祖先 |
| `dp058/dp058-adoption` | dc04b43 | **退役** | 已 ∈ dp009（内容在主线上） |
| `sg/dp013-adopt` | 5f84d1b | **合回 dp009（提审件）→随后退役** | 唯一未合 DP-013 件·与河源 dp016-loop 同 sha |
| `original/sgbare` s2-token-gate-failclosed | 711a555 | **退役（sha 留档）** | 10-07 旧支·NOT ∈ dp009·无活动 2 月 |
| `origin/dev` / `sgbare/dev` | 153b137 | 远端面·随推送对齐 | 推 dev 后 ff |
| `sg/dp009` | b22e80f | 远端跟踪·随 `push sg dp009` 更新 | 更新后=8c12692 |

### 2. 河源 TriRMC（7 支·部署锚）

| 分支 | 顶 | 去向 |
|---|---|---|
| `dev` | d270239 | 部署基线·合入后 **ff-only 到新 dev**（部署动作归 SDE） |
| `dp058-deploy` / `dp016-loop2` / `dp017-loop` / `dp012-dsh` | 21d04d7 / 297f767 / 2e3e0ce / 7701c50 | **部署锚·保留标注**（均 ∈ dp009·部署时点切片非任务分支） |
| `dp016-loop` | 5f84d1b | **部署锚·保留**（=dp013 件·dp013 合入后标注同锚） |
| `s2-token-gate-failclosed` | 711a555 | 退役（同本地） |

### 3. TriCompany 本地（evolve 8 支 + dev）

| 分支 | 顶 | 去向 |
|---|---|---|
| `dev` | cae0580 | **保留·主基线**（github 23 ahead 待网窗推） |
| `p3-adopt-1/2/3`（r56/r57/r58） | 78324e3 / 7272586 / eb803de | **保留·自演化候选线**（等 charter_adopt 采纳判定·我批=签认卷值源） |
| `r50` / `r51` | — | **退役**（历史轮·已验证 built/终验通过·内容在主线） |
| `construct` | — | **退役候选·待核 0-1 ahead 内容**（0 差即退役） |
| `fix/restore-claude-config-01` | f887b27 | **退役**（9-25 老支·0 差） |

### 4. TMV 本地

| 分支 | 去向 |
|---|---|
| `dev`（b5b2746f6 活跃） | **保留·主基线** |
| `main`（8-01 冻结） | **保留**（历史冻结位·不删） |
| `phase-b-pilot` / `project-trimetaverse` / `dev-with-backfill` | 待核（未给 ahead 数·PM 监督面补读数后我判） |
| `wt/*`（12 席） | **保留**（worktree 载体·非任务分支） |

## §三 合并策略（三焦点裁定）

1. **TriRMC dev 隔代= `--no-ff` 合入**（非 reset 非 ff-only）：dev 虽是 dp009 祖先（可 ff），但取 `--no-ff` 显式合入点+双 trailer——合入点可审计、分支退役后历史可追、与 charter_adopt 同形。**不取 reset**（ref 移动无审计面·违反「合回来才算销账」的留痕要求）。
2. **河源部署面= 合入后 ff-only**：dp009→dev 合入→推 sg bare/GitHub（网窗）→河源 `git merge --ff-only <新 dev>`（部署动作归 SDE·我定形）。**部署锚分支不删**（标注「部署锚」）。
3. **TriCompany evolve= 候选线保留/历史轮退役**：p3-adopt-1/2/3 保留给 charter_adopt 采纳面（六字段提审+双前置）；r50/r51/construct/fix 支退役（内容主线在案）。

## §四 审批合入形（CEO 令③·与 charter_adopt 双 trailer 面关系）

**批什么件**：FSD 提审请求包六字段（分支名/顶 commit/基 commit/diffstat/自测读数/journal 摘要）经 COS 收口→PM 监督（监督意见入包）→**我审批合入**。

**判据四条**：
1. 一任务一分支（分支名对 charter/task 号）
2. 验收收口（自测读数+STE 门+COS 销账/PM 监督意见齐）
3. diffstat 与声明范围对表·`git log 基..顶` 清单无夹带
4. 基 commit ∈ 当前主线（顶或其祖先·防隔代合入）

**merge 形**：`git merge --no-ff` + merge commit **双 trailer `CTO-Signoff` + `COS-Acceptance`** → 合回即分支退役（本地+远端删·sha 留档）→「合回来才算销账」。

**与 charter_adopt 关系**（`sg/dp013-adopt:src/fade001/charter_adopt.ts` L12-14 实读）：
- charter_adopt=**自演化候选线的程序化执行体**：pre-adopt tag→`git merge --no-ff` 候选→冲突即停不自动解→adopted tag→journal；merge commit 构造即带 CTO-Signoff+COS-Acceptance 双 trailer（DP-007 门交互·缺=dual_gate_missing fail-closed）。
- **审批合入=全链（含自演化线）的人环审批位**：自演化线我批=**CTO-Signoff trailer 值源**（签认卷 sha）；人环施工线我批=提审包批文。**同 merge 形、同 trailer 形、同一审计面**——两线不分叉。

---
小狄（CTO）·落款=%cI 代引（本件 commit 时戳）
