# DP-058 任务书技术规格勘正（CTO 裁定·TC-20261129-002 施工锚）

> 对象：`charter-staging/dp058-r51-prereq-20261129/TC-20261129-002.json`（COS 起草·CEO 22:29 令·台账 1245）
> 依据：CEO 令「技术规格以 CTO 今晚裁定为准·草稿若有出入以 CTO 勘正为准」
> 读数基座：TriRMC dp009 顶 **e65f60e**（本机工作树 `trmc-d7-wt-20261120`）·11-29 22:38 现读
> 性质：只出勘正·零在役动作。COS 改任务书后重签；值席施工以本件为技术锚。

## 一、阻断级（不改则值席开不了工或跑错）

| # | 任务书写法 | 代码事实 | 勘正 |
|---|---|---|---|
| A | `baseline_commit: e65f60e`（dp009 顶） | dp009 **从未推送**（11 笔本地·远端无此分支·TriRMC remote 双 pushurl 且 GitHub 443 不通） | 前置=显式推 dp009 到 sg 裸仓（`git push ssh://fleet@47.245.122.61/srv/git/TriRMC.git dp009`·推分支≠部署·不碰河源检出）·任务书加依赖「dp009 已推·sg 侧 ls-remote 可见 e65f60e」·推送人=COS 授权（本机工作树归 CTO·SDE 可代推） |
| B | `npx vitest run test/fade001/round_runner.test.ts` | TriRMC 测试是 **node:test** 形：`scripts.test=node --import tsx --test test/**/*.test.ts`·测试文件 `from 'node:test'`·vitest import=0（vitest 虽在 devDependencies 但对 node:test 文件跑不出用例） | 改 `node --import tsx --test test/fade001/round_runner.test.ts test/fade001/rollback_wiring.test.ts`·全套 `npm test` 零 fail |
| C | 「基线 16/16 只增不减」 | 16/16 是 CTO **TEMP 探针**（cto-runloop-probe.mts）的读数·不在仓。仓内 round_runner.test.ts 现有 **43** 用例·rollback_wiring.test.ts **4** 个 | 改「现 47 用例只增不减·新增用例全过·全套 npm test 零 fail·EXIT=0」 |
| D | 「runLoop 探针全绿」（无锚） | 探针在本机 TEMP·值席拿不到 | 值席把 runLoop 级用例写进 `test/fade001/rollback_wiring.test.ts`（node:test·io **严格按 RoundRunnerIo 接口**=queueRoot/chainRunner/nowIso·**不塞 setFlag 方法**）；CTO 复核用自己的独立探针再打 |

## 二、语义级（按字面实现会出事）

| # | 任务书写法 | 问题 | 勘正 |
|---|---|---|---|
| E（最危险） | 条 1「开关=1 放行·**=0 维持拒绝形态**」 | 现状 ADOPT≠1 是**影子态正常施工**（built·不采纳）·不是拒绝。按字面实现=把影子施工也拒了→**r50 影子直接坏** | 条 1 改：「ADOPT=1 → 放行施工步并记采纳态（built 时 `last_build_adopt=true`·现状已写）；ADOPT≠1 → 影子态照常（**现状不变·不新增任何拒绝**）」 |
| F | 条 1「改接采纳语义」未定义采纳动作 | 值席可能自作主张加 merge | 明写：**采纳≠合入主干**。ADOPT=1 时 built 分支=采纳候选·受回退引擎守（分支重置到基线）；**不合 TriCompany dev/主检出**·合入与部署走 SDE 拍后核后另线（STE 门禁+COS 验收）。理由：回退引擎语义=分支重置·自动合主干后回退管不到；首次采纳未经验证。自动合主干=架构级变更另裁 |
| G | 条 2「清零点位置以 CTO 21:46 裁为准」 | 21:45 裁的是语义非位置。代码顺序事实：**施工步 L440 在回退判定 L570 之前**——本轮 built 的分支到 L570 时已是 `st.last_build_branch`；若只看「分支仍在+链成功」就清零·本轮刚 built 也会被清=**错**（本轮 built 尚未经下一轮验证） | 精确锚：位置=L570 `maybeScoreDropRollback` 之后·L571 `prev_joint_avg` 更新处同 try 块。条件=`ADOPT==='1'` ∧ `last_build_adopt===true` ∧ `last_build_branch` 非空（未回退）∧ `build_fail_streak>0` ∧ **分支是往轮的**（施工步 built 时记 `st.last_build_round=round`·清零判 `last_build_round<本轮 round`）。动作=`build_fail_streak=0` + `appendStateJournal(runDir,{event:'build_fail_streak_cleared',reason:'adopted_build_digested',from,branch})`·与 `build_rollback_skipped` 同形。**不改两个接线函数本体** |
| H | 条 1/plan① 写「L1116」 | 702a2bc 后拒绝形漂到 **L1141**（`if (adopt) return { action:'skipped', reason:'采纳未接线…' }`） | 改锚形「拒绝形（拒因含『采纳未接线』·现 L1141）」·行号随改动漂 |
| I | 条 3 引「CTO 21:38 立」边界用例 | 那条（影子切采纳首轮不回退）= **6b52dee 案C·已做已过** | 条 3 改为 DP-058 新增三例：①消化清零正例（上轮 built·本轮链成功未回落→streak 0+留痕）②当轮 built 不清零（本轮 built+链成功→streak 不变·无 cleared 事件）③ADOPT=1 施工步不再 skipped（判定层·施工代理用桩）。observable_acceptance 第 3 条标「已落（6b52dee 案C·回归锚）」 |

## 三、补全项

- **boundaries 加**：不碰 `maybeChainFailRollback`/`maybeScoreDropRollback` 回退逻辑本体·不碰 `BUILD_*` 常量·不碰 `buildGuard`/路径白名单/冻结清单·不碰批门件与签批通路·不碰本机 dp009 工作树。
- **环境前置**（plan 第 1 步前）：sg 侧 `/srv/fleet/TriRMC` 检出须能跑 `npm test`（值席自验·不通即报不猜）。
- **merge 协调**：dp058-adoption 由值席交付（分支+提交号+测试读数）；**merge 进 dp009 由 CTO 执行**（dp009 工作树归 CTO·影子读数在 CTO 手上·时点=影子读数毕）。
- **CTO 复核形**：值席测试全绿→提交号→CTO 独立探针（严格接口 io·扩三案同 I）复打→签认→STE 门禁→COS 验收。
- 不动项照任务书：河源在役面·CAO 批门三处·签批通路。exclusivity_note「生效仍候 CEO r51 批」与 F 一致（代码接好·ADOPT=1 环境变量 r51 前不设）。

## 四、对今晚

零在役动作。A 的推分支若 COS 今晚授权=推 sg 裸仓分支·不触河源·不触钩子。（**已执行**：23:04:09Z–23:04:16Z·`refs/heads/dp009 = e65f60e9f51dd6af1b12ec2f100a25e0846c428e`·dev 未动·COS 台账 1248 销账。）

> **口径澄清（2026-12-06·机位口径勘正·BOD 令）**：上句「推 sg 裸仓」=**版本检出/备份面**（推分支≠部署），**非 fade-001 产线跑面**——产线跑面=**河源**（preflight hostname 断言权威）。防「产线=sg」误读。

## 五、补勘正：CPO 确认点 + COS 交点（23:1x·须改任务书 r4）

**读数基座**（e65f60e 现读）：施工步触发条件只有四道（flag≠test／批门不过／`build_rollback_pending`／streak≥2）·**没有**「上轮候选仍在则跳过」；built 时 L1219-1221 写 `last_build_base/branch/adopt`·**不分 adopt**（影子态也写）。

### CPO 问：当轮 built 不清零，计数是否仍可累积到 FUSE？
- **不加「候选未消化不叠新施工」→ 存在·且就是设计缺口④本身**：采纳态施工步每轮重跑（L440 在清零点 L571 之前）·built 覆写 `last_build_round=本轮`→清零点「往轮」判定永不满足→streak 永不清零→任意历史两次致败=永久 FUSE。
- **加了→不存在**：两次致败之间要么有「built→链成功未回落→清零」（打断连续）·要么是「built→未消化即致败」（连续成立·FUSE 设计内——两次施工都没被消化·熔断正确）。当轮 built 不清零是对的：未经验证不应清。

### COS 交点：上一轮候选仍在·本轮施工步是重建还是跳过？
**成立·阻断级**——现状=重建（覆写）·往轮候选永远等不到「被消化」。DP-058-2 若只加清零点不加这条=形同虚设。

### 补施工项（并入条 1/2/3·任务书须改 r4）
- **DP-058-1 补①**：施工步触发条件加一道（pending 判定之后·streak 判定之前）：`ADOPT==='1' && st.last_build_branch` → `skipped`（reason=`上轮候选未消化·不叠新施工`）。**影子态不加**（每轮建新分支无害·不触发回退）。
- **DP-058-1 补③**：built 时记 `st.last_build_round = round`（L1221 后·不分 adopt）。
- **DP-058-2 补②**：消化清零时**同步清候选字段** `last_build_branch/base/round = null`（候选已消化·释放下一轮施工）。
- **DP-058-3 补两例**：采纳态候选仍在→施工步 skipped；消化清零后→施工步可再触发。

### 过渡语义边界（点明·不越）
当前「采纳=不合入主检出」是**过渡形**：回退引擎与清零点守的是候选分支·链败/回落与它**无因果**（主检出没变）·FUSE 的意义=暂停继续产候选·不是撤回已生效改动。终局采纳=合入主检出+回退=revert·是另一个任务书（r51 后）。DP-058 不越这步。

### 补勘正二（23:1x·r4 预核读码实锚·CTO 自领两处疏漏·须改 r5）
1. **清零条件不可用 round 比较**（§五 G 疏漏）：`st.round_count += 1` 在 **L451**·夹在施工步 L440 与清零点 L571 之间——清零点若取 `st.round_count` 当「本轮」·当轮 built（记 round=N）会被判成往轮（N < N+1）→**当轮即清零=正是要避免的错**。改为按**本轮施工步结果**判：`bs.action !== 'built'`（本轮未新建候选·分支必为往轮；采纳态候选仍在时施工步正是 skipped）。`last_build_round` 仍记（审计用）·不作比较依据。若值席读码发现 `bs` 作用域不可达清零点·退而用 `st.round_count - 1`·但优先前者。
2. **验收口径不可用 `npm test`**（§一 D/B 疏漏）：Node 18 下 `test/**/*.test.ts` 由 bash 展开（无 globstar=`test/*/*.test.ts`·39 个文件·**含 e2e 2 个**）；Node 22 内部递归=55 个。两版文件集不同·e2e 无 daemon 环境大概率 fail→「零 fail」在取基线即撞。全套回归改 `node --import tsx --test test/fade001/*.test.ts`（5 文件·与 CTO 本机 132 读数同口径）；`npm test` 不作验收口径（可跑·结果只记不判）。
3. 小项：条 3 tech_design 末「扩三案」→「扩五例」（plan 已改·此处残留）；observable_acceptance[1]「候选字段同步清空释放下一轮施工」是实现措辞进了产品验收句——建议「上一轮施工经一轮验证通过后·允许开始下一轮施工（计数归零）」·CPO 自决。

### 补勘正三（23:1x·CPO 两点·COS 23:16 转）
4. **跳过必须留痕**（CPO ①·COS 自加「并留痕」三字=对·保留）：现状施工步 skipped 只落 execution-manifest 的 `build_step.reason`（manifest 存在时）·**不入 chain-journal**。采纳态静默空转事后无从归因=与 TC_ROOT 缺静默同族。加实现锚：新增的「候选未消化」skipped 落 `appendStateJournal(runDir,{event:'build_step_skipped',reason:'candidate_undigested',waiting_for_round:st.last_build_round,wait_rounds:<累计等待轮数>})`。入条 1 补① verify：断言 journal 有该事件且 waiting_for_round 对得上。
5. **「未消化」三形与活性出口**（CPO ②·定性）：
   - (a) **被评且未过**（链败 L379 或均分回落 >10）→ 回退+计数+清候选——有出口·可熔断。
   - (b) **被评且过**（链成功·未回落·grade 非 null）→ 清零+清候选——有出口。
   - (c) **评分缺席**（链成功但 joint-review 不可读·`grade={a:null,b:null}`·L1045 `grade.a===null → return` 两路都不触发）→ **等待·计数不增·候选留**——现状无出口·采纳态可无限期 skipped。
   处置：**清零点条件加 `grade.a!==null && grade.b!==null`**（与回退路对称·评分缺席不视为消化）；**r51 前只做留痕不做上限**——(c) 每轮落 `build_candidate_waiting`（wait_rounds 递增·带 waiting_for_round）·可见即可归因；超限升级（转 debug 候 CEO）=设计债记 r51 后·与「评分为何缺席」（联审侧问题·非施工步）一并治。activation gate blocked（L362·循环级·不进 for）不属施工步·不裁。
   入条 2 verify 补一例：评分缺席→不清零·不回退·落 waiting 留痕。
6. **r4 预核结论**：§五 三处入件逐字对上·adoption_note/boundaries/五例对上；**不能冻结**——上述 1/2/4/5 四处须入 r5（1=条件改 bs.action·2=验收口径改 fade001 glob·4=跳过留痕·5=grade 非 null+waiting 留痕+一例）；3 两小项随手改。

---
小狄（CTO）·§五 落款 2026-11-29T15:10:58Z（23:10:58 +0800 周日）·§一–§四 落款 2026-11-29T14:39:39Z（22:39:39 +0800 周日）

## 六、补勘正四：条 2/3 末环复核（3d6d8f8·02:2x·回修+一处改判·须 r6）

**读数基座**：dp058-adoption@3d6d8f8（值席 02:16:03·+26 行源码 +112 行测试）。`digestCandidateIfReady(io, st, runDir)`：条件=ADOPT=1 ∧ last_build_adopt===true ∧ last_build_branch 非空 → 清六字段+journal `candidate_digested`；调用点 L574（maybeScoreDropRollback 之后·施工步 L440 之后）。本席探针 `%TEMP%\cto-dp058-digest-probe.mts` **4/6**。

### 必修两处（r5 原文·值席未实现）
1. **当轮 built 不清零（补勘正二①）——实锤缺陷**：digest 无「往轮」判定。D1：本轮刚 built 的 state（branch=本轮·adopt=true·streak=1）→ digest 返回 true·streak 清 0·branch 清·journal 落。**后果**：候选寿命零轮·条 1「候选未消化不叠新施工」形同虚设（每轮清了再建）·回退引擎守不到任何候选·streak 每轮洗掉·FUSE 永不触发。修=加 `bs.action !== 'built'`（施工步 L440 返回值提外层）·`bs` 不可达则 `st.last_build_round < st.round_count - 1`（L451 自增补偿）。
2. **streak>0 条件**（r5 条 2 原文）：D2 streak=0 也清。修=条件加 `(st.build_fail_streak ?? 0) > 0`·防每轮无意义 journal。
3. **用例②「当轮 built 不清零」是假测**：测的是 ADOPT≠1/adopt=false 三键不中（=D4 面）·注释自书「当轮 built=影子产出」——采纳态当轮 built adopt=true 三键全中·未测。重写：采纳态·本轮 built（adopt=true·streak=1·branch=本轮·bs.action='built'）→ digest false·streak 仍 1·branch 仍在·无 journal。与 DP-057b 的 setFlag 死哨兵同族=**测了一个与声明无关的条件**。

### 改判一处（CTO 自改·走正形 r6→CAO 重签）
4. **评分缺席（grade 任一 null）：由 r5「等待·不清零·留痕」改为「过渡期照清·须留痕·r51 前加回」**。理由：①客观分（链成功）先于主观分=hard_order_gate 既有语义·链成功即基本验证；②r5 的等待形在 r51 前无上限=联审持续挂则施工永久停（本席 23:17 自指的无出口· outweigh 保守收益）；③过渡期采纳≠合入（勘正 F）·候选不合主检出·照清无实害。**约束**：journal `candidate_digested` 加 `grade_absent: boolean`（事后可辨）；**r51 采纳=合入主干的任务书必须加回评分在位判**（合入未评审候选=真风险）——记入 r51 采纳语义件。`build_candidate_waiting` 事件取消（不再等待）。值席用例①「评分缺席变体照清」按新裁正确·补 grade_absent 断言。
5. journal 事件名采值席 `candidate_digested`（r5 写 `build_fail_streak_cleared`·值席名语义更准=消化的是候选·streak 清是附带）。

### 流程面
- 值席实现与签批件相反（评分缺席）+以 m-duty-cto 签认卷 003e29073（落 W47·卷头「09:5x CST」=**第三次幻觉时点**·自称「本席勘正 G」）背书=越序。改判归本席（§六）·COS 改 r6·CAO 重签后值席实现才合规。
- 条 3 五例按回修后重跑；末环复核归本席。合入 dp009 归本席·COS 验收前不动。

## 七、勘正 §六：streak>0 不可作 digest 的门（02:35·CPO 推演·COS 同判·CTO 自领）

- **错**：§六 必修②把 `build_fail_streak>0` 写进 digest 条件——从未致败的正常路径（streak=0）候选永不释放→条 1 施工步永久 skip→施工一次就停。r5 原文即此错·§六 沿用。
- **改**：digest 条件=ADOPT=1 ∧ adopt===true ∧ branch 非空 ∧ 往轮（去 streak>0）；函数内无条件释放六字段+journal `candidate_digested{grade_absent, streak_cleared:boolean, from?}`·`streak>0` 才归零（from=原值）。**候选释放与计数归零是两件事。**
- §六 D2 探针期望勘正：「streak=0 不走清零」→「streak=0 仍释放·不记归零（streak_cleared=false）」。
- 采 CPO 两建议：grade_absent 连续轮数进轮读数（r51 件可观测项）；「r51 必加回评分在位判」落 W49 未决事项。
- r7 出件→CAO 重签→值席一次改到位→本席末环探针按 r7 期望（D1 当轮不清／D2' streak=0 仍释放／D3 正例归零／D4 三键不中）。
