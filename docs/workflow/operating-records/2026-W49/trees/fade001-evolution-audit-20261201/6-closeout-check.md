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

**缺环（产品面五条·其中两条我在时序形审已提·此处正式入卷）**：

| # | 缺环 | 说明 | 级 |
|---|---|---|---|
| **a** | **`partial` 无处置规则** | 回执 status 有 `done|blocked|partial`，overall 只 `ready|blocked`——partial 条目谁裁、去哪未定义（不收口则静默变半成品进候选） | **高** |
| **b** | **closeout 与采纳接口断点** | 草案 schema `{task_id, receipts[], missing_seats[], conflicts[], overall}`——**无候选分支名/基 sha/run_id**；采纳动作（`charter_adopt --candidate`）拿不到候选指针=收口完还要人找 | **高**（与 R1/P1 同链） |
| **c** | **抽验形态未定** | ≥20% 抽验若不**实跑 verify 命令回放**、只读回执自述，则回执可编（self_test 读数无第三方效） | **高** |
| **d** | **回执齐的时点界缺** | 「齐」须有时间界（超时=incomplete 还是照等？）——与施工轮超时界（时序形审缺环一）同源 | **中高** |
| **e** | **收口≠采纳的边界未写** | `overall=ready` 只说明「可被采纳」（前置之一）；采纳仍由 CTO 显式发起（四问②）。若不写明=收口 ready 会被误读成「已采纳」 | **中**（文案级·但必写） |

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

**优先级**：**Q2/Q3（判据与 schema·纯文本可先行）＞Q1（实现·候 P4 回执形）＞Q4＞Q5**。

## §六 · 一句话结论

**环节 6 = 功能空缺确认成立；草案四判据方向正确（采认三项半），五缺环（partial 处置/采纳接口/抽验实跑/时点界/ready≠adopted 边界）须补。** 收口是进化链唯一的「批活能不能算完」的判官——**判官不能只有名字没有判据**（今晚 45 分的另一条教训：判官自己在草案里，判出来的分自然也是草案级的）。

## 使用依据

- ls 实证（cos_closeout 不存在）·COS 收口草案（时序形 §五之二）·形件 §三.4 骨架·时序形审（缺环一/四=时点界与采纳接口·本卷正式入）·环节 3/4/5 卷（R1 交接物/P4 回执形/S3 咬合）·采纳四问定谳（ready≠adopted 边界源）

—— CPO 小乔（m-cpo·环节 6 主查·预起）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
