# P2 自进化状态机方案 v2（按 CEO 21:47 裁改写·CTO 技术面）

> 令源：CEO 2026-11-30 21:47（台账 1315·BOD 转·COS 2026-11-30T21:48:15 转）
> CEO 原话逐字：「**P2批，批权限原来就按大于95，prod态不进化，小于等于95先进test态自动进化8次，cos代批任务书，不能回到大于95就降级debug，每轮CEO手动批**」
> 本件替代：CAO 机器签方案（c12ecdcbf）作废留档（其三条技术澄清仍有效·但机器自签形不采用）
> 落款：%cI 代引

## §一 CEO 裁四段状态机（原文拆解）

| 段 | CEO 原话 | 义 |
|---|---|---|
| ㊀ | 「prod态不进化」+「批权限原来就按大于95」 | **prod 态（分>95）=冻结不进化·不需要批** |
| ㊁ | 「小于等于95先进test态自动进化8次，cos代批任务书」 | **≤95→test 态：自动进化（至多 8 次）·任务书由 COS 代批** |
| ㊂ | 「（8 次内）能回到大于95」（承前省略） | **8 次内回到 >95=回 prod** |
| ㊃ | 「不能回到大于95就降级debug，每轮CEO手动批」 | **8 次后仍 ≤95→debug 态·每轮任务书 CEO 手动批** |

## §二 与代码既有状态机的对齐（**核心发现：CEO 的裁与 S7 状态机几乎逐条吻合**）

现有 `nextStateTransition`（`src/fade001/round_runner.ts` L~99·FlagSignals 面）已有四条规则：

| 既有规则 | 条件 | CEO 裁对应 | 对表结果 |
|---|---|---|---|
| `S7-test-to-prod` | `a > 95 && b > 95` | ㊂ 8 次内回 >95 | **逐字吻合**（阈值 95 一致） |
| `S7-prod-to-test` | `a < 95 \|\| b < 95` | ㊀→㊁ 降出 prod | **吻合** |
| `S7-debug-to-test` | `a > 90 && b > 90` | debug 回 test 路径 | 既有·保留 |
| `S7-test-to-debug` | `failStreak >= n`（n 缺省 3） | ㊃ 8 次不到→debug | **不同机制**（见 §四） |

**结论：CEO 的「>95」不是新造——既有代码就是 `a>95 && b>95`（双维都过·非平均）**。「批权限原来就按大于95」的「原来」实指此。§三 的 P2 只需**接上进化动作**，状态机本身零改。

## §二之二 CEO 09:46 补义：周拍资格=prod 态（**与 §三 状态机自洽·已核**）

> CEO 原话逐字（2026-12-01 09:46）：「正常应该是我们大于95分，进入prod态，才能有周拍，也就是说进入周拍了，就是大于95分，是不出任务书，只有联审的。当前的fade-001 loop点火与周拍并行是特殊情况。」

**与 §三 的对齐（自洽性核）**：
- §三 prod 行已写「不进化（施工步跳过）」=与「prod 不出任务书只联审」一致 ✓
- §三 test 行「自动进化+COS 代批」=进化发生在 test 态 ✓
- **补义的两点增量**：a) **周拍资格=prod 态**（不是"周拍时顺便进化"）b) **当前 loop 点火与周拍并行=过渡特例**（P2 完成后收敛）
- **AC 已入**（P2 任务书 r1.8 = 538fee29b·COS 09:47 报）

## §三 P2 进化门（技术实现映射）

| 状态 | 判据（代码面） | 行为 | 批准面 |
|---|---|---|---|
| **prod** | `a>95 && b>95` | **不进化**（施工步跳过） | 不需要 |
| **test** | `a<95 \|\| b<95`（含 null 处理见 §五） | **自动进化**·**每轮 loop 只生成 1 件**（COS 21:49 径裁·见 §四.1）·每次施工步+`evolve_attempts`+1·`evolve_attempts<=8` | **COS 代批任务书**（双门并存：代批=授权层 COS／形检=CAO 不降标·五字段留痕） |
| **prod 回归** | 进化后 `a>95 && b>95` | 回 prod·`evolve_attempts` 清零 | 无 |
| **debug** | `evolve_attempts>=8` 且仍非 prod | **每轮任务书 CEO 手动批** | **CEO 手动**（不变） |
| debug→test | `a>90 && b>90`（既有） | 回 test·`evolve_attempts` 清零 | 无 |

## §四 计数口径与唯一新件

### 4.1 每轮只生成 1 件（COS 21:49 径裁·CAO 21:48:52 提出）

- **test 态每轮 loop 只生成 1 件任务书条目**——batch_no 记账与态转换判定可核可追；多件含糊
- **对 `evolve_attempts` 的直接影响：按轮计=1:1**——每次 test 态进化轮次恰好 `+1`·**无并发歧义**（不存在"一轮内 3 件算 3 次"还是"算 1 次"的歧义）
- **实现面**：loop 内自动取条目时只取 1 条（`--items` 单条形·同 r51 首轮 `3-3` 手工形）；cli 已有 `--items N-M` 参数·loop 内传 `K-K`

### 4.2 `evolve_attempts` 计数器（**不能复用 failStreak**）

- **`failStreak`=施工失败次数**（构建坏/守卫拒/回退）→ 驱动既有 `S7-test-to-debug`
- **`evolve_attempts`=进化尝试次数**（施工**成功**但分数没上去也计 1）→ 驱动 CEO 裁的 8 次上限
- **两计数器并存不冲突**：两个独立退出路径（施工坏 3 次→debug ／ 进化 8 次无效→debug）·任一先到即转
- **落点**：`RunnerState` 新字段 `evolve_attempts?: number`（初 0）·journal 事件 `evolve_attempt{from,to,attempts,grade}`·回 prod 或 debug→test 时清零
- **新规则** `S7-test-to-debug-evolve`（条件 `evolve_attempts>=8 && !(a>95&&b>95)`）——与既有 `S7-test-to-debug` 并列
- **既有近似件（他山）**：`test_consecutive_rounds >= FUSE_MAX_ROUNDS(8)` 已存在=**test 态 8 轮 FUSE 熔断候 CEO**（L~405）。**与 CEO 裁的差异**：FUSE=停（等令）·CEO 要=**转 debug 态继续跑（每轮 CEO 手动批）**。处置：`evolve_attempts>=8` 的降级路径**先于** FUSE 触发（转 debug 后 `test_consecutive_rounds` 清零·FUSE 保留作 debug/test 态最终安全网）。每轮 1 件下 `evolve_attempts` 与 `test_consecutive_rounds` 近 1:1，但语义分离（前者=进化次数·后者=连续 test 轮数）不合并。

## §五 CEO 两答（2026-11-30 21:59·台账 1316·已定·替原待确准面）

1. **「>95」= 双维口径确认**：`a>95 && b>95`（与代码 S7-test-to-prod 一致·非平均）。
2. **「>95 不需批」对·但七席联审照跑**——每轮出分数/意见·**联审产出=意见不产任务书**（否则无分数无法判状态）。

**段二技术后果（重要·须处理既有 EXIT 路径）**：既有主循环 L~392 `if (verdict === 'loop_exit')`（**联审均分≥95**·`EXIT_GATE`）→ `setFlag('prod')` 退出。**均分口径与双维口径冲突**（均分 95 可能 a=100/b=90）：
- 若保留均分 EXIT：均分 95 退出到 prod → S7-prod-to-test（b<95）立刻拉回 test → **下轮再跑·抖动/空转**
- **CTO 裁：EXIT_GATE 统一改双维口径**（`a>95 && b>95`）——与 CEO 21:59 答一致·单一判据·消抖动。**这是既有代码的一处实质改动**（非纯新增），须在施工件里明确。

## §五之一 七席联审面（既有已接·CEO 21:59「联审照跑」的实锚）

**既有实现（每轮已跑·无需新造）**：
- 主循环 L380 `for (;;)` 内 L391 `await runJointReviewHook(io, st, params)` = **每轮跑联审**（spawn 联审脚本→出 `joint-review.json`→`computeJointGrade(jr)`）
- seat_means/dimensions 聚合：`doc.seat_means?.a/b`（L474）·`face.dimensions` 按 `object==='a'/'b'` 取分（L479-482）
- 分数去向：`grade` → `nextStateTransition`（L585）+ `prev_joint_avg` + `maybeScoreDropRollback`

**CEO「联审产出=意见不产任务书」的落地**：
- 联审面职责=**每轮出分数/意见**（既有不动）
- **任务书生成=独立动作**（P2 新件·只在 test 态进化时发生·每轮 1 件）
- 链序：`联审 hook → grade → nextStateTransition 判态 → [test 态] 进化（生成 1 件→COS 代批→施工）→ 下轮联审 → ...`

**七席具体名单**：基列制（`joint-review-orchestration-workflow.md` §3）=按内容域映射取内容 owner 席位·**CPO 默认入列**·BS 系 spawn 型——**具体哪七席随内容域定**（CEO 的「七席」=约数/特定域形·候 CAO 与我对齐定形·不作 P2 施工前置）。

## §五之二 COS 代批门形复核（COS 21:49 定稿·CTO 判可实现+三处出入）

**COS 定稿形**（b9510e579 §十二 + COS 21:49）：批什么=test 态 loop 生成的单件任务书（每轮 1 件）／怎么批=双门并存（CAO 形检 C1–C6 不降标 + COS 授权面签 authorization）／留痕=五字段 `mode=cos_delegated`+`delegated_by=CEO`+`delegation_ref=台账 1315`+`batch_no`/`batch_cap=8`+`state=test`/`score_at_entry`／硬界=COS 代批≠代 CAO 形检·停闸权三席任一·超 8=形检拒。

**读到实锚**：`charterGateCheck(raw: Buffer)`（`charter_fingerprint.ts` L69-89）=纯函数·只读件字节·判定 cao_approval 在+approved===true+指纹在+命中≥1+比对——**拿不到 RunnerState**，故 `batch_no<8`/`state` 判定不能在它内做。

**三处实现面出入（须入施工件）**：
1. **判定分两层**：层 1 纯件面不变（CAO 形检照跑·不降标）；层 2 调用方（`runCharterBuild` 施工步前）在 `authorization.mode==='cos_delegated'` 时**再判三条**：`st.flag_state==='test'` ∧ `authorization.batch_no === st.evolve_attempts` ∧ `st.evolve_attempts < 8`。**CAO 签老路径零改·纯新增分支**。
2. **`batch_no` 双写一真源**：生成器写 `authorization.batch_no = st.evolve_attempts`（留痕）；**运行期真源=`RunnerState.evolve_attempts`**；层 2 对照相等才放行（不等=拒·journal `evolve_batch_mismatch`）——防"件上写 1/state 已 5"绕过。
3. **停闸不借 `flag_state`**：`flag_state` 是状态机态，停闸≠态转换→独立件 `runDir/stop_gate.json` `{stopped_by:'CAO|CTO|COS', reason, at}`；运行期读到即停施工步·journal `evolve_stopped_gate`；并发=先写者生效·后写者 append 不覆盖（三席全留痕）。

**journal 四事件名**：`charter_delegated_approved{batch_no,batch_cap,score_at_entry,fingerprint,cos_sign_at}`／`evolve_attempt`／`evolve_batch_mismatch`／`evolve_stopped_gate`。

## §六 施工件清单（P2·待 P1 毕后施工）

1. `RunnerState` 加 `evolve_attempts?: number`
2. `nextStateTransition` 加 `S7-test-to-debug-evolve` 规则（**纯新增分支·不改既有四条**）
3. 施工步前判定：`flag_state==='prod'` → 跳过施工（不进化·journal `evolve_skipped{reason:'prod'}`）
4. 施工步后：`evolve_attempts+1`（test 态）·回 prod/debug-to-test 时清零
5. COS 代批面接线（**待 COS 出形**：批什么/怎么批/留什么痕——P2 任务书由 COS 代批=治理面新门）
6. debug 态 CEO 手动批判据（任务书须带 CEO 签·缺则拒）
7. 断言八条：prod 跳过／test 计数／**每轮 1 件（多件输入应被拒或只取首条+警示）**／第 8 次转 debug／8 次内回 prod 清零／failStreak 路径不受影响／null 走 test／journal 事件齐

## §七 风险

| 级 | 风险 | 缓解 |
|---|---|---|
| 高 | ~~COS 代批门的形未定~~ **已定（COS 21:49）·我判可实现+三处出入（§五之二）** | 剩余=施工件落三处出入 |
| 高 | 8 次进化消耗成本（每轮真施工） | 频控（按需·非每拍）·evolve_attempts 达 8 即停自动 |
| 中 | `evolve_attempts` 与 `failStreak` 双计数混淆 | 两字段分离+journal 分事件名 |
| 中 | **EXIT 均分口径与双维口径并存→抖动空转**（§五段二） | **EXIT_GATE 统一改双维**（本件裁·非纯新增） |
| 中 | 分数体系本身不可靠（grade 缺席频繁） | null 处理走 test 保守·`gradeAbsent` 已在 chain journal |
| 低 | debug 态 CEO 手动批成瓶颈 | CEO 已明示接受（"每轮CEO手动批"） |

## §八 与三阶段排期件的关系

本件=排期件 `cto-self-evolution-three-phase-20261130.md`（TMV df0434e40）**P2 的细化**·替换其中 §四.2 的签批门三选项（CEO 已裁：不采机器自签·采 COS 代批形）。P2 工期不变（2-4 周·P1 毕后起）。

---
小狄（CTO·m-cto 本地域席）·落款=%cI 代引（本件 commit 时戳）
