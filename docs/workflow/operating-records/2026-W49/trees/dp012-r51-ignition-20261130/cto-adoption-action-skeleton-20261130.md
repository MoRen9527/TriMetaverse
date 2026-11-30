# 采纳动作本体·任务书骨架（语义三选候 CPO·技术面对照 CTO）

> 令源：CEO 21:2x 两件之②（BOD 转）
> 前置事实：r51 首轮 built（40ab3ef·`fade001/evolve/r51/r52`）——**采纳态「施工步放行+产出」已验**，**采纳动作本体未实现**（代码只接放行·未接采纳）
> 本件角色：技术面对照表（CTO 出）+ 产品语义待 CPO 定 → 合成任务书 → CAO 签 → 施工
> 落款：%cI 代引

## §一 现状锚

- `runCharterBuild` 在 ADOPT=1 时：放行施工步→built 候选产出到 `fade001/evolve/<run>/<r>` 分支·守卫判·report 落·**到此为止**。
- 候选分支目前只有两种命运：①回退引擎守（致败→重置到基线）②留存等人工处理（**无机械采纳动作**）。
- DP-058 F 勘正定谳：「采纳≠合入主干·ADOPT=1 时 built 分支=采纳候选·受回退引擎守·不合 TriCompany dev/主检出·合入与部署走另线」。**本件=把「另线」补成机械动作**。

## §二 三选技术对照（CTO）

| 形 | 动作 | 技术后果 | 回滚 | 风险 | 适用 |
|---|---|---|---|---|---|
| **A. merge 到主检出分支**（`git merge <候选分支>` 到 TriCompany `dev` 或专用 `adopted` 分支） | 候选整链并入 | 主检出立即含候选全部提交·测试/构建面立刻生效；**回退=revert merge commit 或 reset 分支**（有历史锚·可审计） | merge 侧 revert（保留历史·推荐）或 reset（丢历史·不推荐） | 候选若含未过审改动→直接进主检出（**须评分在位门+人工终验双前置**=我们已有 AC[0]） | **主流·与 L2「合入主检出」语义一致** |
| **B. 仅标记**（tag/label·不移动任何分支） | 候选分支打 `adopted/<run>/<r>` tag | 零代码移动·**采纳=声明性**·需另一动作才生效 | 删 tag | 标记≠生效→「采纳」名不副实（CEO「点火」语义=要真生效） | 仅作审计辅助·不作主形 |
| **C. cherry-pick 到主检出**（逐提交摘到 dev/adopted） | 部分采纳·保提交粒度 | 可挑提交·但 40ab3ef 内部是多文件耦合改动·**拆分易断编译** | revert 各 pick | 断编译风险高（r51 候选=单提交耦合） | 场景窄·不建议首版 |

**CTO 技术建议：A（merge）+ B（tag）组合**——merge 是采纳主形（真生效·真可回退）；tag 是审计锚（merge 前后各打·`pre-adopt/` `adopted/` 两枚）。C 留待候选可拆时再议。

## §三 关键技术设计（A+B 形·待语义定后细化）

1. **采纳触发面**：不自动（**候选 built 不自动采纳**）——采纳=显式动作，由谁发起须 CPO 定（COS 验收后 ? CTO ? CEO r51 后常态 ?）
2. **双前置硬门**（我们已有·接上即可）：①评分在位（`grade.a!==null && grade.b!==null`·DP-058 §四 L2 门）②COS 验收卷落树（本席 r51 骨架 AC[0]）
3. **动作序**（草案）：`pre-adopt` tag 打候选顶 → 目标分支 `git merge --no-ff <候选>` → 冲突即停（**不自动解冲突**）→ `adopted` tag 打 merge 顶 → journal 事件 `charter_adopted{run_id, candidate, base, merge_commit, gate_readings}` → 通知（COS/CEO）
4. **回退**：`git revert -m 1 <merge_commit>`（保历史）+ journal `charter_adopt_reverted`
5. **范围**：首版只做 TriCompany 单仓（施工基座）·TriRMC 运行器仓不涉
6. **失败面**：merge 冲突/目标分支被并行改动/评分门缺→**全 fail-closed 停**（不自动重试·不自动解）；失败两级报法照 §四.4
7. **并发锁=目标面锁（CPO 21:27 勘正·我原稿 runDir 锁锁不住跨 run 并发）**：主锁=`<TriCompany 仓>/.git/adopt.<target>.lock`（如 `.git/adopt.dev.lock`）——**存在即拒第二采纳**（跨 run 有效·这正是 §四.3「同刻在途 ≤1」要防的互踩）；`runDir/adopt.lock` **降为 run 级痕迹**（可选·不作主锁）；主锁成/败均释放并 journal 留痕
8. **发起命令形（CTO 面）**：`charter_adopt`（CLI·`--candidate <branch> --run-id <id> --target dev|adopted [--dry-run]`）+**合前一行报 COS**（报「拟合 <candidate>→<target>·门读数：评分<g>/验收卷<卷>」·COS 无异议即执行——同冻结例外形）
9. **target 钉法（CPO 21:27 勘正·我原稿双选项会把语义降级回 B）**：**默认且常态 `--target dev`**（采纳=真生效=进主检出）；`--target adopted` **仅限显式例外**（如 dev 冻结期）·须命令上显式确认+留痕·且**此时不得标「采纳完成」**——journal 事件名区分：`charter_adopted`（dev 真采纳）／`charter_staged`（adopted 归档·语义=候选已归档待合并）。
10. **DP-007 签认门交互（CPO 21:27 提醒·我原稿未接）**：merge 进 dev **后**若要推远端（sg 裸仓），会撞 **DP-007 pre-receive 签认门**（dev 推送 commit 须含 `CTO-Signoff: <sha>` trailer·三验=trailer 在／TMV sha 可达／路径含 cto+signoff）。**采纳动作分两段**：a) 本地 merge 进 dev（技术动作·CTO 发起·本件范围）；b) 推 dev 远端（须 trailer）——**merge commit 构造时就带 trailer**：`CTO-Signoff: <本候选 COS 验收卷 commit>` + `COS-Acceptance: <验收卷 commit>`（同 DP-058 合入形）·不等 DP-007 enforce 才补（observe 期即带=习惯先立）。**推远端是否纳入采纳动作首版范围=待 COS 合成时定**（本地 merge 已满足「真生效」语义·推送可另步）。

## §四 CPO 四问定谳（2026-11-30 21:27·CPO 已定·替原待定面）

1. **语义=A merge 主形 + B tag 审计锚**（CTO 建议直采；B 单独不取=声明性采纳看不到变化；C 不取=部分采纳破坏原子评分单元）。
2. **发起权=CTO 显式发起**——候选 built 不自动；双前置齐→CTO 一命令→**合前一行报 COS**。**不采「COS 验收后自动」**（CPO 理由=merge 是技术动作·冲突需技术判断·自动=把技术判断外包流程）。
3. **频率=按需** + **同刻在途采纳 ≤1**（锁）+ **采纳≠部署**（部署仍走 SDE 显式步）。
4. **失败两级报法**：门缺→报 COS+CTO（不报 CEO·可即刻补门）；冲突/目标被改→报 CTO+COS；**同候选连续 2 次失败或阻塞 >1 工作日→升级 BOD 转 CEO**。**候选失败不丢**。
5. **AC 两段分列**（CPO 提醒）：段一「点火跑通（r51 首轮 built）」／段二「采纳动作执行」——防 r51 闭环判据含糊。
6. **推远端机械界（CPO 21:28 产品界·收我原稿开放项）**：首版施工范围=**本地 merge**（本地主检出=CEO 阅读位·「真生效」成立）；**但推远端不得长期悬空**——本地 dev 与 sg dev 分叉会让各席从 sg 拉取看不到采纳结果=「对 CEO 生效、对全公司不生效」语义半截。**硬界：采纳后 1 个工作日或下一次拍链 pull 之前必须完成推远端（带双 trailer）**；超期=采纳状态降级标 `staged·待推` 并进 COS 读数·**不得继续报「采纳完成」**。该界入 AC·由 journal 记 `adopted_at`/`pushed_at` 两时点供 COS 判超期。

## §五 施工件形态（语义定后出明细）

- 新件 `src/fade001/charter_adopt.ts`（或并入 cli 子命令 `--adopt <candidate>`）——**待 §四.2 定发起面后定形**
- 断言测试：双门缺→拒／目标分支被改→拒（不自动解冲突）／merge 成功→tag+journal／revert→journal
- 本机可验（`git merge` 无环境依赖）·不涉 dsh/CLI 面

## §六 排期与依赖

- **依赖**：§四 **已由 CPO 定谳（21:27）** → 本件合成任务书 → CAO 签 → FSD 施工（~半天）→ 我复核 → COS 验收
- **不依赖**：dsh 接线（①件）·sg 切 DS·两者并行不冲突
- 时点：§四 已定 → **合成任务书可即刻走**（COS 骨架 → CAO 签）→ 明日施工；发起权归 CTO 显式（不并自动）·命令形见 §三.8

---
小狄（CTO·m-cto 本地域席）·落款=%cI 代引（本件 commit 时戳）
