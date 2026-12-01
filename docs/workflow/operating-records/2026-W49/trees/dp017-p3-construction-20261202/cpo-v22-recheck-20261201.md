# CPO 卷 · 时序改造形 v2.2 重审表（基于 dev@b776977·CEO 22:24 令·与 CTO 共办）

- sourceOfTruth: 本件（v2.2 重审·CPO 主核节：§零/§一/§四/§七/§七之二·逐符号行号对表）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 22:24「让 CPO、CTO 基于 dev@b776977 重审和更新 V2.2」（COS 转·主核分工：CPO=§七 四缺环回应+§一/§四 时序对照）
- 取证面（真读）：形件 `cto-timing-refactor-shape-20261201.md`（节 3/43/137/233/271/278）·**TriRMC `dev@b776977`**（`22:22:29` merge dp013-adopt→dev·实读 `round_runner.ts`）·对表参照 `8ef5d05`（dp009 合入）与 `2e3e0ce0b`（dp017-loop 旧代）

## §一 · 逐符号行号对表（形件 §一/§四 引用 vs b776977 实况）

| 符号 | 形件所引（旧代＝`2e3e0ce0b`） | **b776977 实况** | 漂移 | 判 |
|---|---|---|---|---|
| `chainRunner.run` | L421 | **L451** | +30 | 行号需重算 |
| `runJointReviewHook` 调用 | L430 | **L460** | +30 | 同上 |
| 状态机判（`nextStateTransition` 调用） | L671 | **L706** | +35 | 同上 |
| `awaitCeoRuling` | L498 | **L533** | +35 | 同上 |
| `tryCharterMount` 调用 | （未引调用行） | **L541**（debug 块内·批准后挂载） | — | 结构属实 |
| `runCharterBuild` 调用 | L513 | **L548** | +35 | 行号需重算 |
| `runCharterBuild` 定义 | L1351 | **L1455** | +104 | 同上 |

**结论**：形件 §零 声称「全文行号已按 `dev@b776977` 实算」——**与 §一/§四 实际不符**（所引行号全部是 `2e3e0ce0b` 旧代·dp009/dp013 合入后漂移 +30~+104）。**需补①：§一/§四 行号按 b776977 重算**（或 §零 收窄声称范围）。

## §二 · §一/§四「现行」描述成立性（结构判）

| 断言（形件 §一.1/§四.1） | b776977 实况 | 判 |
|---|---|---|
| 主循环序=十段链→轮末联审→状态机判→debug 块→施工步→下一轮 | **属实**：L451 chain→L460 hook（**态机判 L706 在 hook 函数体内**）→L533 awaitCeoRuling→L541 tryCharterMount→L548 runCharterBuild→下轮 | **成立** |
| 施工步=机器 spawn·轮末（一个 agent 串行做全部） | **属实**（`runCharterBuild` 单函数机器 spawn） | **成立** |
| §四.1 图「debug? 是→E→F；否→F」=施工步两路都到 | **属实**（runCharterBuild 在 debug 块外每轮跑·test 直进下轮也跑） | **成立** |

**新发现·需补②（W-4 时序表述自相矛盾）**：§7.2「★W-4 触发源定义：`mountAndDispatch` 由 `runLoop` 的『批后钩』触发——具体=**`runJointReviewHook` 返回后、状态机判前**」——**态机判在 `runJointReviewHook` 函数体内（L706·同函数 L650 起）**，「返回后」态机判已完成，「返回后、状态机判前」在时间上不存在。**应改为**：「hook 返回后（态机判已在 hook 内完成）、debug 块前」——且须与现状 `tryCharterMount`（debug 块内 L541·批准后挂载）**显式区分**（现状挂载≠新 mountAndDispatch 钩位）。

**新发现·需补③（施工步 fail-open 可见性）**：b776977 实读 comment——「任务书执行接线（**链外独立步·COS 代裁**）——三态逐轮落目录·**fail-open**」。fail-open=施工失败不阻断 loop——**产品面必须配可见性**：`charter_build` journal 三态（built/skipped/blocked）+原因五分类（S5 单）**一个不能少**，否则 fail-open 会滑向「静默 skipped 更贵」（今晚主题句一）。建议 v2.3 风险表补一行。

## §三 · §七 四缺环回应·新基线成立性判定（我主核面）

| 缺环 | v2.2 回应 | b776977 上 | 判 |
|---|---|---|---|
| **①施工轮超时界** | 7.1 三档处置（1 工作日 COS 催办→2 工作日 stalled→stalled 期 loop 不入下一轮）+技术点 `closeout_stalled` journal+RunnerState 字段 | **grep `closeout_stalled`/`stalled` 零命中=未落码**（形件=设计面·正常） | **设计成立·实现候施工**（实施清单须标「新增件」） |
| **②双门三件齐** | 7.2 任务书批（`charterGateCheck`）+改造形批（CEO 批落卷）+基线确认（HEAD==形件依据基线） | `charterGateCheck` 在役（L1060 调用面）；`mountAndDispatch` 未落码（未来件） | **成立**（W-4 表述订正见需补②） |
| **③partial 逐项处置** | 7.3 三选一（deferred/rework/accepted_with_note）+写不出=blocked+`partial_dispositions[]` 入 closeout.json | 设计面·实现随 closeout 施工 | **成立** |
| **④收口-采纳接口** | 7.4 closeout.json 带 `candidate_branch`+`base_sha`+`run_id` | 设计面 | **成立**；与 **dp013 adopt 已闭环**（b776977=合入点·双 trailer）实况咬合——接口字段名须与 adopt 实际参数对表（施工时核） |

**§七之二 待定项更新**：
- **#1 owner_seat 定名规则=已裁毕**（CPO/CAO 三点裁·CAO `taskcharter-check-spec-v1.2` C4-c 落条文·硬门时点候 COO 节律）→ **本待定项关闭**，形件 §七之二 可删/标已闭。
- **#2 pickup 通道形=仍开**（不得直写 SQLite·须经组长/daemon API·唤醒层接口面待核）——候 P1/adapter 面。

## §四 · 对更新版口径确认（呈 CEO 用）

1. **更新版命名**：CTO 定（v2.3 或 v2.2-rev）——我面无偏好；若采纳本表「需补①②③+§七之二关闭」=**实质节体变更·建议 v2.3**；若仅行号重算= v2.2-rev 亦可。
2. **口径确认（CPO 面）**：①四缺环在新基线**全部仍成立**（设计层·实现候施工）；②§一/§四 现行结构描述**属实**、唯行号旧代；③W-4 表述须订正；④fail-open 须配可见性；⑤owner_seat 待定项关闭。
3. **与 CTO 合卷**：本表 §一/§二 为他面节供料（逐符号）；§三 为我主核结论；合卷后逐节签。
**回执判**：v2.2 设计本体**站得住**——需补三处均为「表述/对表」级（非设计推翻），施工实施清单以 §三 四缺环+`closeout_stalled` 新增件为准。

## 使用依据

- 形件 v2.2 节 3/43/137/233/271 真读 · TriRMC b776977 `round_runner.ts` 实读（L451/L460/L533/L541/L548/L706/L1455/L1060）· 8ef5d05/2e3e0ce0b 对表 · dp013 闭环实锚（COS 台账 1423）· CPO 审卷（四缺环源）· CAO check-spec v1.2（owner_seat 裁定）

—— CPO 小乔（m-cpo·v2.2 重审·主核节）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
