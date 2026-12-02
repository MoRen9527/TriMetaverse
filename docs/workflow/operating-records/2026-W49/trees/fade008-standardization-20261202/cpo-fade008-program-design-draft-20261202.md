# fade-008 标准化实现 · 设计草案 v0.2（CPO 牵头设计·DEM-027·CEO 两处纠正后·呈 BOD 转 CEO 审）

- sourceOfTruth: 本件（fade-008 程序化执行器设计草案：盘点+工作流+状态机+门禁+§1-§4 映射+分期）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 2026-12-02T23:56 定调（BOD 转）：「**没有程序化的控制，智能执行就是随机的**……fade-008 是挂任务拆树的实例，把它按 fade 协议和树协议标准化实现——**fade-001 的自进化任务书直接挂到 fade-008 标准化执行**」
- 时限：设计草案 12-03 内呈 BOD 转 CEO 审；技术方案 CTO 出（设计定稿后评审）；不影响 119 条收尾与点火主线。
- **v0.2 纠正令源（CEO 00:0x 原话）**：「fade-001 进化轮末的任务书——**轮末个屁，现在是挂在点火前的**。而且 **fade-008 一样要包在自进化 loop 里，一样要有十段和主客观分，一样要有七席联审和评分，一样要有进化改进任务书**（但是这里要区分，进化任务书是改进自己的，本身 fade-008 又是执行其他任务书的）」

## §一 · 现状盘点（如实标：哪些段已程序化·哪些纯纸面）

**判定法**：在役码面实读（TriCompany/runtime/cognition·TriRMC/src/fade001·TriMMC/src）vs fade-008 文档 §1-§4/§8+树协议 §8。

| PACE 段 / 机制 | 文档要求（纸面） | 程序现状 | 判定 |
|---|---|---|---|
| **P·Plan**（铸计划/任务书起草） | 料源三路/G0 初判三看/工单化/时长预估 | `charter_generator.ts`（opinions→五字段·pending_approval 零效力）/`charter_draft_gen.py`/`charter_merge.py`/`charter_sign.py` | **半程序**：生成/合并/签有码；备料三路与 G0 初判未程序 |
| **A·Attach**（登记挂平面） | 三锚齐=备料毕/五素信封/禁攒批 | `tryCharterMount`（round_runner.ts L1041·复制 trees/）；登记面=周平面 OP json（半自动）；**环节 3 实锚=有产无消（全仓零读取）** | **缺口**：mount 写出无人读·双路分裂 |
| **C·Commission**（拾取派工） | 拾取三校验/四面路由/拆树权执行域/分野/幂等 charter-id/SLA≤1h | `charter_pickup.py`（**PICKUP_RULES 三形+state 四键·纯状态机**·未接 daemon 自动拾取）；TriMMC `employee-scheduler.ts`（5 态机）；四面路由矩阵未码 | **半程序**：判据机在·自动拾取未接 |
| **E·Echo**（树执行回声） | 树协议六节点/回声双锚（树毕报+台账销账附树指针）/收口四件（brief/checkpoint/artifactCommit/resumePoint） | 树目录+brief/checkpoint=**人工约定**；`cos_closeout.py`（收口面半）；**`node-status.jsonl` 全仓零命中** | **主要纸面**：六节点零机器记账 |
| **树协议 §8 六节点**（铸单/流转/拆派/执行回报/汇录/验收销账） | 每节点落收口件+状态账+超时催办 | **零程序**（无 node-status 记账·催办靠席记忆） | **纯纸面** |
| **§8 候批-催办-审批环自动化** | 轮询器自动催办+信件模板+状态文件 | 部分 duty 轮询/notify 散件·无统一状态机 | **散件** |

**一句话**：**fade-008 现在是「文档完整的纸面协议+散落的半程序件」——零机器状态账（node-status 不存在）是根本缺口**（CEO 判语「协议不靠记性靠程序」正中）。

## §二 · 设计总形（治理环 runner）

**新件一个（零新基础设施·复用现役件）**：`governance_loop`（程序化执行器·面域待 CTO 判：建议 TC cognition 面·部署面候 CTO 定）。

```
fade-001 **点火前**任务书 charter-*.json（v2.4.0 时序：施工在 loop 外→COS 收口出信号→信号进 runLoop 点火·全程无「轮末任务书」·或人工铸单）
  │
  ▼ 入口校验（A 门·三锚齐：任务书在+登记面行+台账挂行·缺=fail-closed 拒入）
[governance_loop]
  ├─ ① 登记（Attach）：写 plan-index 面 + tree-op.json 骨架（tree_id 授号）
  ├─ ② 拾取（Commission）：复用 charter_pickup 三形（dup/out_of_order/missing_retry）
  │     + **拆树：按条目不按人**（items→nodes·owner_seat 定承接席·不按席打包）
  ├─ ③ 派工：按 node.owner_seat 发派工单（notify 后必跟唤醒·投递面沿用现行）
  ├─ ④ 执行回报（每个 node）：node-status.jsonl 机器记（六节点每笔一行·不可跳）
  ├─ ⑤ 汇录+门禁：六节点缺任一 → 拒收口/告警（fail-closed·不静默）
  ├─ ⑥ 收口（Echo）：复用 cos_closeout 四判据 + 树指针销账 + 回声双锚
  └─ ⑦ 超时催办：SLA≤1h 拾取/K 节点超时 → 机器发催办（模板零 LLM·频次与 token 解耦）
```

## §三 · 状态机（tree 级·六节点映射）

```
drafted(铸单) → mounted(挂载三锚) → picked(拾取三校验) → dispatched(拆派)
   → executing(执行回报·逐 node) → echoed(汇录) → closed(验收销账)
任一环超时 → urged(催办态·可回原态) · 缺节点收口 → blocked(拒·告警)
```

- **每态转换=node-status.jsonl 一行**（`{ts, tree_id, node, from, to, actor, evidence_ref}`）——**状态账即审计链**（树协议 §8 要求的机器形）。
- **幂等**：charter-id（登记面主键）——重复进环=dup 拒（charter_pickup 现成）。
- **防「席包当树」**：拆树按 items→nodes·**树节点≠席打包**（node.owner_seat 是承接位·不是任务容器）。

## §四 · 门禁（fail-closed 四条）

1. **入口三锚**（任务书在+登记行+台账挂行）缺一=拒入。
2. **六节点收口检查**：缺任一 node 账 → 拒 closed+告警（禁跳节点）。
3. **runtime 码限界**（b 卷同向）：条目触 runtime 面→该 node 强制候选型（闸 dp022 既成）。
4. **落件可见性**：每节点 evidence_ref 非空（回执/commit/树内件）——空证不 closed。

## §五 · 与 fade-008 文档 §1-§4 映射

| 文档段 | 本设计落点 |
|---|---|
| §1 Plan（备料/筛选/G0） | 入口前段=保持纸面+人工（G0 初判留席）；生成器复用 charter_generator |
| §2 Attach（三锚/五素） | §二①登记 + 入口三锚门（程序化） |
| §3 Commission（三校验/路由/拆树/分野/SLA） | §二②拾取（charter_pickup 复用）+拆树按条目+SL A 催办 |
| §4 Echo（回声双锚） | §二⑥收口（cos_closeout 复用）+销账附树指针 |
| §8 六节点+§8.2 信件 | §三状态机逐行记账+§四催办模板复用 notify 面 |
| 树协议 §8.1 六节点表 | §三状态机七态映射（铸单/挂载并入 drafted→mounted） |

## §五之二 · 面 B 自进化面设计（CEO 纠正②·v0.2 补·设计缺口）

**fade-008＝双面体**：**面 A 执行面**（§二-§四 现内容）=执行**他人委托**的任务书；**面 B 自进化面**=fade-008 自身也是 fade 实例——自己的 loop 同样要**十段链、主客观分、七席联审、评分、进化改进任务书**。

### 两账分界图（入口/链路/收口分开画·禁混装）

```
┌─ 面 A 执行环（快环·事件驱动）──────────────┐   ┌─ 面 B 自进化环（慢环·周期/阈值驱动）──────┐
│ 入口: fade-001 点火前 charter / 人工铸单    │   │ 入口: fade-008 自身指标读数(执行面吞吐/    │
│ 链路: governance_loop（挂/拆/派/收·§二）    │   │  拒收/催办/回执率)+七席联审低分暴露        │
│ 账本: node-status.execution.<tree>.jsonl    │   │ 链路: 进化任务书(改进 fade-008 自身)→      │
│ 收口: cos_closeout 四判据→销账(§四)         │   │  同走面 A 引擎(改自身=候选型)→十段+联审+   │
│                                             │   │  评分→再出进化任务书(幂等收敛)             │
└─────────────────────────────────────────────┘   │ 账本: node-status.evolution.<iter>.jsonl  │
                                                  └───────────────────────────────────────────┘
         共同引擎 governance_loop（同一状态机/门禁）·两本账分账分入口·**进化任务书禁混进执行树账**
```

### 三问回答（CEO 点名必答）

1. **fade-008 自己的进化任务书由谁执行**：**其自身执行面执行自己**（self-hosted）——进化任务书=target 指向 fade-008 **自身系统**（代码/协议/配置）的普通任务书，进同一 governance_loop（拆树/派工/收口同形），**但型别强制候选型**（改自身=runtime 码·b 卷限界同向）。
2. **走什么链**：**复用 fade-001 进化链的精神**——十段链+七席联审+主客观分+评分；fade-008 自进化=「把自身当作被审对象」跑同链（实现可复用 fade-001 管线或独立·CTO 判）。**自证防线**：进化任务书的验收=**外层（七席联审/评分/BOD 复核）**非自身执行面自判——执行面只产 evidence。
3. **进化 loop 与执行 loop 的调度关系**：**快慢双环**——面 A 事件驱动（任务书进出即跑）；面 B 周期/阈值驱动（自身指标+联审暴露低分→铸进化任务书）。两环**共用引擎、分账（两 jsonl）、分入口**；禁混装。

## §六 · 分期实施建议

- **一期（骨架·零新基础设施）**：`node-status.jsonl` 记账 v0 + tree 状态机七态 + 入口三锚门 + charter_pickup 接线。复用全部现役件；一树试点（我树 dp021 或下轮）。
- **二期（自动化）**：自动拾取接 daemon（分野：服务域自动/本地域值守）+ 超时催办机器发 + 六节点拒收口门强化。
- **三期（闭环）**：fade-001 **点火前** charter 直挂入口全自动＋双环协同（面 A 执行环×面 B 自进化环·见 §五之二）——先跑通一/二期再议。

## §七 · 待 CTO 判项（技术方案输入）

1. `governance_loop` 落点仓/面（TC cognition vs TriRMC vs TriMMC daemon）与部署形态；
2. node-status.jsonl 的树目录位置与并发写安全（多 node 并行）；
3. 自动拾取 trigger（轮询/事件）与 daemon 归属（v0.2 分野：服务域自动/本地域值守）；
4. 与 dp022 闸、closeout、charter_pickup 三现役件的接口签名；
5. **面 B 实现形**：自进化链复用 fade-001 管线 vs 独立实现 + 自证防线落点（外层验收接口）。

## §八 · 状态

- 本稿 **v0.2**＝设计草案（CEO 两处纠正已改：①时序=点火前〔全卷「轮末」已清〕②自进化面补齐〔§五之二·两账分界图+三问回答〕）；12-03 内呈 BOD 转 CEO 审；需求池登记 DEM-027（待审·批前零动工·只读勘已做=本盘点）。
- 技术方案候设计定稿后 CTO 出；实现候评审。

—— CPO 小乔（m-cpo·fade-008 标准化设计牵头）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
