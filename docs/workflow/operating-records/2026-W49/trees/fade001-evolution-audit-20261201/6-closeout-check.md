# 环节 6 · 收口（cos_closeout）检查卷 — CPO 主查（预起·候 COO 核件放行）

- sourceOfTruth: 本件（环节 6 设计/实现/分工三判+缺环+改造单）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 20:56 大令→COS 工作组（21:07 预告：环节 5 核过即放行环节 6·现缺→功能空缺确认卷）
- 取证面：`cos_closeout.py` ls 不存在（环节 4 卷同证）·COS 收口判据草案（时序形 §五之二：回执三硬项/收口四判据/只有 overall=ready 才回给程序）·形件 §三.4 骨架（60 行估）·环节 3/4/5 卷（R1 交接物/P 单/S 单）

## §一 · 功能空缺确认（实证三件）

1. **代码零存在**：`cos_closeout.py` 不存在（ls 实证·与 charter_pickup 同批空缺）。
2. **消费面无**：无收口器=无 `closeout.json` 产出面；「回给程序」的接口（chore 拾取 `cos_closeout_ok`）无实现。
3. **判据有草案无落形**：COS 草案四判据（回执齐/verify 抽验/冲突列/overall）+三硬项（changed_files/self_test/git 状态）**方向正确**，但无代码、无 schema 定稿。

**判：功能空缺确认成立**——环节 4「没做」、环节 5「做错（机器 spawn）」，环节 6 = **「既没做、判据也只在草案里」**。

## §二 · 设计判（收口在产品流程里是什么）

**一句话语义：收口=把「各席零散回执」翻译成「这一批活能不能算完」的唯一判官。** 它是进化链的**质量闸**——上游（拾取/施工）有多乱，全靠这里兜；下游（回程序/采纳）有多可信，全靠这里给。

**COS 草案四判据=方向正确**（产品面采认三项半）：
- ①回执齐（缺=incomplete 不静默）✓
- ②verify 抽验≥20%（不逐字核码）✓ 但**形态须补**（见缺环 c）
- ③冲突列不自动解 ✓（与采纳四问「冲突即停」同族）
- ④**只有 overall=ready 才回给程序** ✓（唯一出口·好）

**缺环五条·其中 a/b/c 已由 COS r2 判据件吸收（`cos-closeout-criteria-r2-20261201.md`·三处补丁·真读）**——**两层分界注（COS 21:09 判·本席采认）**：a/b/c 的「已闭」仅限**判据层**；**实现层（`cos_closeout.py` 落地）仍候 Q1-Q5**——判据成稿≠代码在役，两层不混。

| # | 缺环 | 现状 | 级 |
|---|---|---|---|
| **a** | `partial` 无处置规则 | **r2 已补**：ready 前置加「partial 逐项必有处置（延后下轮/退回改造/接受并标注·写不出=blocked）」 | 已闭（判据层） |
| **b** | closeout 与采纳接口断点 | **r2 已补**：ready 前置加「候选可溯字段齐（候选分支名+基 sha+run_id·供 `charter_adopt --candidate` 直取）」 | 已闭（判据层） |
| **c** | 抽验形态未定 | **r2 已补**：抽验=**verify 命令实跑回放**（非只读回执）·比例 ≥20% | 已闭（判据层） |
| **d** | 回执齐的时点界缺 | **双面齐定形（COS 起草 21:11 + COO 节律面）**：**回执时点界=1 个工作日**（与 DP-013 AC 推远端时限同源）；**超时=incomplete 报 COO → COO 按督办读数单催办（24h 内催、48h 升级 COS/CTO）**；**督办读数并入既有台账督办字段**（不新立读数面）。另与形件 v2.2 §六 施工轮超时界三行（1 工作日催办/2 工作日 `stalled` 升级/stalled 期 loop 不入下轮）**同族不同面**：v2.2 管施工侧、本行管回执齐侧——两界同源（1 工作日）不重复立 | 已闭（双面齐） |
| **e** | 收口≠采纳的边界未写 | **硬话（本卷定形·采纳四问②源）**：**`ready` 不等于 `adopted`**——ready=可回程序（候选可被采纳的前置之一）；**采纳须经 `charter_adopt` 且 merge commit 带 `CTO-Signoff`+`COS-Acceptance` 双 trailer 后才算 adopted**。closeout schema/文案须原样写此句，防下游把 ready 误读为已采纳 | 已闭（文案硬话） |

### 必含项（COO 硬要求·两咬合点）

1. **closeout 四判据入卷（引 r2 准形·四硬项+三前置+实跑）**：
   - 回执**四硬项**齐（`changed_files`/`self_test`/`git 状态`/**`impact_scope`**）——缺失即 `incomplete` 不静默；
   - 每 item verify **抽验 ≥20% 且=命令实跑回放**（非只读回执）；
   - 同文件多席改→`conflict` 逐项列·不自动解；
   - **只有 `overall=ready` 才回给程序**·ready 前置三条（partial 全处置／候选可溯三字段／四硬项齐）。
2. **与 R1 交接物咬合（消费形）**：收口器**消费 `mount-manifest.json`（R1）**——
   - **「应有回执席×item」的核对基=manifest.items**（按 owner_seat 去重·缺席=incomplete 的对照面）；
   - **manifest 缺=回执齐判据不可判**→overall=blocked+报「R1 未落」（fail-closed·不以 charter json 猜·防两套权威）；
   - 候选可溯三字段（分支/基 sha/run_id）=**manifest 与 closeout 同源字段**（R1 定义·Q3 引用·禁各写各的）。

## §三 · 实现判

- **零实现**（红线）；**schema 未定稿**（缺 a/b 两环字段）；**抽验无实跑规程**（c）；**无时点界**（d）。
- 骨架（形件 §三.4）仅伪码：`collect_receipts→verify_receipts→write_closeout→journal`——四步方向对，但**"verify_receipts" 内部判据=本次审计的核心**，不能留空。

## §四 · 分工判

- 收口 owner=**COS**（COO 21:04 裁定：拾取+收口同属「一端进一端出」的 COS 收口面）；**代码实现=CTO 底座**（`TriCompany/runtime/cognition/cos_closeout.py`）；**判据定形=CPO（我面，本卷）**。三面清楚·无名义≠实现风险（本环节分工在草案阶段即已定）。
- 前提：**回执形须先随拾取（P4）定**——回执三硬项与任务卡同 schema 源，否则收口无米下锅。

## §五 · 改造单（Q1-Q5·owner 列）

| 单 | owner | 内容 | 验收判据 |
|---|---|---|---|
| **Q1** | **CTO 代码 + COS 设计** | **收口器最小实现**（`cos_closeout.py`）：collect_receipts→verify→write closeout→journal `cos_closeout_ok` | 一批回执：四判据跑出 overall·journal 可查·ready 才回程序 |
| **Q2** | **CPO 定判形 + COS 执行** | **partial 处置规则**：逐项三选一+理由（延后下轮任务书／退回改造／接受并标注）；写不出处置=blocked | 收口件内 partial 全有处置·无处置项=overall=blocked |
| **Q3** | **CPO + CTO** | **closeout schema 补三字段**：`candidate_branch`/`base_sha`/`run_id`（供 `charter_adopt --candidate` 直取） | 采纳侧从 closeout 直接取候选·零人工找件 |
| **Q4** | **CPO 规程 + COS 执行 + CTO 实现** | **抽验实跑规程**：≥20% 项须 `self_test.cmd` 实跑回放（非只读回执）·结果对表 | 抽验记录含实跑输出·回执自述与实跑不一致=该席回执判假 |
| **Q5** | **CPO 定判 + COS 执行** | **回执时点界**：回执齐 deadline（建议 1 个工作日·同施工轮超时界）；超时=incomplete 并报 COO | 超时即 incomplete·不静默等待 |

**优先级（更新）**：Q2/Q3/Q4 判据面**已由 COS r2 成稿**（三补丁全采我审意见）→ Q 单转「**实现与执行**」：Q1（收口器实现·候 P4 回执形与 R1 manifest 消费形）＞Q5（回执时点界·纯文本可先行）＞Q2/Q3/Q4 落码执行。

## §六 · 一句话结论

**环节 6 = 功能空缺确认成立；草案四判据方向正确（采认三项半），五缺环（partial 处置/采纳接口/抽验实跑/时点界/ready≠adopted 边界）须补。** 收口是进化链唯一的「批活能不能算完」的判官——**判官不能只有名字没有判据**（今晚 45 分的另一条教训：判官自己在草案里，判出来的分自然也是草案级的）。

## 使用依据

- ls 实证（cos_closeout 不存在）·COS 收口草案（时序形 §五之二）·形件 §三.4 骨架·时序形审（缺环一/四=时点界与采纳接口·本卷正式入）·环节 3/4/5 卷（R1 交接物/P4 回执形/S3 咬合）·采纳四问定谳（ready≠adopted 边界源）

—— CPO 小乔（m-cpo·环节 6 主查·预起）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
