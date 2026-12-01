# 环节 11 · 状态机（S7 转态 + pending 双面写）检查卷 — CPO 主查

- sourceOfTruth: 本件（环节 11 状态机三判+缺环+改造单）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: COS 工作组派（21:22·环节 10 核过即起）
- 取证面（真读·基线 commit 2e3e0ce0b）：`round_runner.ts` L59-120（规则集/`nextStateTransition`）·L567（journal `state_transition`）·台账 **1351**（转错对象+转早了·CEO 17:39 三令·修法 a/b/c）·台账 1354（loop-12 转态实走）·COS 21:22 给「pending 双面写 b 修在役」实锚（**本席基线 grep `pending_state_transition` 零命中·字段名待核**）

## §一 · 四问

| # | 问 | 答 |
|---|---|---|
| D1 | 谁跑 | `nextStateTransition` 纯函数（程序面·无席）——规则集五条见 L69 |
| D2 | 判什么 | 规则集：`S7-debug-to-test`／`S7-test-to-prod`／`S7-prod-to-test`／**`S7-test-to-debug-ab`**（L113-118·连续 N 轮未双>95→debug）／**`S7-test-to-debug-evolve`**（L107-111·8 次进化仍非 prod→debug）＋旧 `S7-test-to-debug`（failStreak 面·**已废用保留形** L120） |
| D3 | 怎么算对 | ①转态规则与 CEO 17:39/17:46 语义对表（见 §二①）②pending 应用点**双面同写**（`flag.json`＋`runner-state.flag_state`）③evolve_attempts/retry 线（P3-v2）④转错对象教训（1351）不复发 |
| D4 | 怎么证明 | journal `state_transition`（L567）+`state_transition_applied`（COS 给·待核）+双面 flag 读数对表 |

## §二 · 检查判

### ①转态规则 × CEO 17:39 语义对表（本卷核心）

- **教训已修一半（确认）**：旧 `S7-test-to-debug`（判据=`failStreak>=n` 施工失败次数·历史 8>=3）**已废用**（L113-114 注释引台账 1351·CTO 18:22 施工单②），新规则 `S7-test-to-debug-ab` 直取 joint-review **a/b**——「转错对象」的**对象已从 failStreak 换到 a/b**。
- **但对象可能仍非 CEO 所指（如实标·候 CTO 实核）→【实核结果：不成立·两线两对象】**（CTO 21:26 实核·dp009 顶 `5b2fedc` 行号）：S7-ab 判据=`testNoHighStreak >= _abN`（**L116-118**·basis [a,b]）；streak 维护 **L669**=`(grade.a>95&&grade.b>95)?0:+1`——**a/b=joint-review 双维·95=EXIT_GATE 既有口径（L32 常量／L143-159 dual-avg／L431-435 bothHighExit 同值同形）**；**迁移 retry=另一条线**：`score_cli.migration_verdict` 的 `total_score<=90→retry`（**L656-657** 注释锚·retry 动作只在 a/b 双>95 时触发）。**两线两对象分离有据=非「同一教训第二次」**——本席原「把 `!(a>95&&b>95)` 读成 score」系误读，**V1 判据对象终裁=a/b 双维（已闭）**。
- **轮数 N**：`_abN=FADE_STATE_AB_N ?? 8`（L116·缺省 8）；测试期临时 2 已由 env 形承载（1351「b 暂缓」→现 env 可调）——N 终值 CEO 定（缺省 8 与 CEO 令一致）。
- **本席自领（基线旧版·同 PM B1 族）**：首核 grep 用的 `2e3e0ce0b` 属 **dp017-loop 线**（b 修/pending 落在 `9a41bd6` 另一线·18:27），**当前权威基线=dp009 顶 `5b2fedc`（21:21·FSD 三单在施承）**——「两都对·对象不同」：线不同不是文件不同，**基线引用须指当前顶**。

### ②pending 双面写（b 修）

- COS 给实锚 → **CTO 实核落位（dp009 顶 5b2fedc）**：字段逐字 `pending_state_transition`——**声明 L209**（`{from,to,rule,basis}`）／**轮首应用 L403-412**／**写入 L452（S7-test-to-prod）与 L680（通用 _tr）**；journal 面 `state_transition`（应用后事件）；**双面写=flag.json＋runner-state.flag_state**。
- 本席首核 grep 零命中=`2e3e0ce0b` 旧线所致（见 §二① 自领）——**字段实核存在·待核关闭**。
- **产品面要求**：双面写在应用点必须有**机械一致性断言**（两面不等=拒/告警）——`flag.json` 是值守探读面（值席 SOP 判据）、`runner-state` 是程序面；**两面分叉=值席看到的与程序跑的不是一个态**（同「收口两套形对不上」族）。**V2 已裁·转 FSD 施工**。
- **命名分叉附注（真读·非缺陷但易错）**：状态字段=`test_no_high_streak`（snake·L211 声明/L669 写）／判定入参=`testNoHighStreak`（camel·L64 声明/L117 读）——**L675 有映射**（`testNoHighStreak: st.test_no_high_streak ?? 0`）＝两都对·对象不同（持久态 vs 纯函数入参）。建议加一行注释防误判（本席本轮差点误判为「streak 永不累积」）。

### ③evolve_attempts/retry 线（P3-v2）

- 在役（L107-111·DP-014-1·8 次进化仍非 prod→debug·先于 failStreak 判）；`evolve_attempts` 与 `failStreak` 已分字段（L59-61 注释「≠failStreak」）——**对象分野正确**。retry 线=P3-v2 候。

### ④治理观察

- 规则集五条并存+废用保留形（L120 `void failStreak; void n;`）——**向后兼容处置得当**，但字段保留形须有退役时点（防「废用保留」永久化）。

## §三 · 分工判

- 状态机设计/实现=CTO；语义定谳（N 值/score vs a-b 主体）=CEO；**CPO 面=判据对象语义对表（本卷）+转态可观测性要求**；值守探读=值席 SOP（COS 面）。

## §四 · 改造单（V1-V4·owner 列）

| 单 | owner | 内容 | 验收判据 |
|---|---|---|---|
| **V1** | **CTO 定判 + CPO 语义对表** | **S7 判据对象终裁＝已闭（CTO 21:26 实核）**：a/b 双维（L116-118/669）＋迁移 total_score≤90=retry 线（L656-657）**两线两对象分离有据**·本席「score 疑点」不成立 | 判据行号对表入卷·两线分离注释在位（已满足）；无需补 S7-test-to-debug-score |
| **V2** | **CTO + FSD** | **pending 双面写机械断言**：应用点断言 flag.json 与 runner-state.flag_state 一致（不等=拒+告警） | 单测：两面不等→拒；正常应用→双面同值 journal |
| **V3** | **CTO/FSD** | **转态 journal 三时点**：decided_at（判出）／applied_at（应用）／basis（读数）——审计可溯（今晚 pending 存到下轮应用之间有时间窗） | journal 三段在·可复算 |
| **V4** | **CTO（技术债）** | 废用保留形退役时点（`failStreak`/`n` void 形·防永久化）+P3-v2 幂等三形引（FSD P2 幂等已落 TC 15d2f01=PICKUP_RULES·与环节 5 S2 咬合） | 退役时点落卷·幂等三形在环节 5 卷引用 |

**优先级**：V1（判据对象=今晚 1351 教训的直接延续·最高）＞V2（双面分叉风险）＞V3＞V4。

## §五 · 一句话结论

**环节 11 = 1351「转错对象」教训已修一半（对象从 failStreak→a/b·规则废用干净），但 CEO 所指对象是 `score`（迁移总分）而非 a/b（进化分）——基线未见 score 面规则，须候 CTO 实核；pending 双面写有实锚但缺机械一致性断言。** 产品判语：**「对表要追到判据的主观对象」这条教训，本轮要追到底——不是换了个字段就算修好，是换成 CEO 说的那个字段。**

## 使用依据

- 基线代码实读（L59-120/L567）·台账 1351（三令/修法 a/b/c/自认）·台账 1354（转态实走）·COS 21:22 提示（S7-ab/pending b 修/幂等三形）

—— CPO 小乔（m-cpo·环节 11 主查）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
