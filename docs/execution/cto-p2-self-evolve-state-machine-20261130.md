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

## §五 两处待 CEO 确准（COS 已转·有出入以 CEO 原话为准）

1. **「>95」= 双维都>95 还是平均>95？**——既有代码=`a>95 && b>95`（双维·更严）；`prev_joint_avg=(a+b)/2`（平均）另有用途（分数下降回退）。**CTO 建议按既有代码（双维）**。
2. **「批权限原来就按大于95」的读法**——CTO 理解=「**进化与否的门槛**」（>95 不进化故不需批）；若 CEO 原意是「>95 的模块由 CEO 批」请纠（那样批权限分配完全不同）。

**null 处理**（技术面自定·非 CEO 事项）：`a`/`b` 任一 null（评分缺席）=**不满足 prod 条件**→按 test 态走（保守·进化不冻结）·`evolve_attempts` 仍计（避免缺分无限循环）。此与既有 `bothPass` 语义一致。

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
| 中 | 分数体系本身不可靠（grade 缺席频繁） | null 处理走 test 保守·`gradeAbsent` 已在 chain journal |
| 低 | debug 态 CEO 手动批成瓶颈 | CEO 已明示接受（"每轮CEO手动批"） |

## §八 与三阶段排期件的关系

本件=排期件 `cto-self-evolution-three-phase-20261130.md`（TMV df0434e40）**P2 的细化**·替换其中 §四.2 的签批门三选项（CEO 已裁：不采机器自签·采 COS 代批形）。P2 工期不变（2-4 周·P1 毕后起）。

---
小狄（CTO·m-cto 本地域席）·落款=%cI 代引（本件 commit 时戳）
