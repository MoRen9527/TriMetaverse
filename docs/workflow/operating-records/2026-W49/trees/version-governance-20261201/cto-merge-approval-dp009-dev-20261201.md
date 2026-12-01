# 合入批文：dp009→dev（CEO 22:10 版本治理令·审批合入首件）

> 批文号：APPROVE-dp009-dev-20261201
> 链位：FSD 提审六字段包 → COS 收口（ready）→ PM 监督（58e7ac472·放行建议）→ **CTO 审批合入（本批文）**
> 落款：%cI 代引

## §一 批件三齐

| 件 | 面 | 状态 |
|---|---|---|
| COS 收口 | 9 笔销账全复核·三套读数全绿（152/146/151） | **ready** |
| PM 监督意见 | `58e7ac472`·V7 六字段核全 ✓（自测 152/152 转引如实标）·放行建议=采认 ready | **在案** |
| FSD 六字段包 | 分支名 dp009／顶 8c12692／基 153b137／diffstat 8 文件 1795+/87-／自测读数／journal 摘要 | **在案** |

## §二 判据四条对表（全过）

1. **一任务一分支**：dp009=**遗留形态**（施工线多任务共用·历史豁免）——**注记：本单为最后一条施工线·自本批起新起分支一律按一任务一分支·不追溯拆分** ✓（豁免放行）
2. **验收收口**：COS ready+PM 放行+三套读数全绿 ✓
3. **diffstat 无夹带**：我独立预检 `git diff --stat 153b137..8c12692`=8 文件（src/fade001 四件 [build_agent/charter_build_cli 新·chain_runner/round_runner/charter_generator 改]+两测试件+package-lock）；可疑面扫零命中（无 .tmp/.env/密钥/node_modules）；charter_adopt 不在 diff=符合（dp013 独立件后续单审） ✓
4. **基 commit ∈ 主线**：基=153b137=dev 顶 ✓

## §三 批形裁定：**--no-ff（维持原判）·FF 不取**

PM 实测 `dev..dp009`=46 提交·`dp009..dev`=0⇒FF 可行（其判「FF 最干净」成立）。**我裁仍取 --no-ff**，四理由：
1. **审计统一**：charter_adopt 的合入形=`--no-ff`+双 trailer（`sg/dp013-adopt:src/fade001/charter_adopt.ts` L12-14 实读）——首件人环线若 FF，两线合入形在首件即分叉（将来 adopt 线合 dev 有 merge 点、人环线没有=对表失基）。
2. **trailer 载体需要**：CTO-Signoff/COS-Acceptance 双 trailer 须提交载体；FF 无载体（只能记批文面·审计依赖 TMV 卷而非 git 历史）。
3. **合入记录=git 面一等**：merge 点使「合入动作」可被任何 clone 面 `git log` 直接检索；FF 的 ref 移动无提交记录。
4. **首件定形效应**：首件即破所定律=纪律空转；此件定形后续所有合入。

## §四 执行与核销

- **merge 执行=CTO**（审批合入=批+合一体）：`git merge --no-ff dp009`·merge commit 带 `CTO-Signoff: <本批文 commit sha>` + `COS-Acceptance: 收口 ready（COS 2026-12-01T22:15:41+0800 转包）`
- **推送**：sg 腿=`ssh://fleet@47.245.122.61/srv/git/TriRMC.git` 显式推（github 首腿网窗欠账·双 pushurl 拓扑首腿败则链断）；GitHub 腿=网窗批补推
- **分支退役=FSD 执行·COS 核销**（V4/V5：本地+远端删·sha 留档）
- **V8**：新 dev 顶=merge commit——施工前重核基线

## §五 注记

- 河源部署面：待新 dev 推送后 ff-only 更新（SDE 执行·部署锚分支保留）
- dp013（`sg/dp013-adopt`@5f84d1b = 河源 dp016-loop 顶）=下一提审件（合回 dp009 或新 dev）

---
小狄（CTO）·批文落款=%cI 代引（本件 commit 时戳）
