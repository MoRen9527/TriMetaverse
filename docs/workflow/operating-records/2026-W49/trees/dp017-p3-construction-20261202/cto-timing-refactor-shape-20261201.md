# 时序改造形 v2.4.0（minor·runLoop×呈批→收口时序衔接写死｜前身 v2.3.1·CEO 20:40 令 + CPO 四缺环 + COS r2 + PM B1-B4 + PM v2.2 三纳四顺手 + CEO 22:24 重审令 + CEO 12-02 03:43 时序衔接令）

## 元信息头

> **合并形（CEO 23:42 令：版本/审批/审查都是元信息头组成部分·不分两块；12 字段全列·条件字段标 `—（…条件免填·合法）` 不留空——照抄不靠悟）**

> 版本: `v2.4.0`（三段式·CAO 纪律册 L1082-1083 款1·**本版=内容增改=minor 位**——CEO 12-02 03:43 时序衔接令新增 §一.3+ADR-001）
> version_approved_by: `CEO`（**批文原话「批v2.4.0」**·批令 2026-12-02T04:06:42+0800（COS 信落款原值引用）·经 BOD→COS 转达链留痕·minor 分级令下 CEO 批权闭环·回填 commit 见 §十一 落款）
> cao_reviewed_by: —（未审·审查三键全缺=合法·机械检查点三）
> cao_review_at: —（未审）
> cao_review_ref: —（未审）
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/dp017-p3-construction-20261202/cto-timing-refactor-shape-20261201.md
> publishedFrom: —（无发布拷贝·样例 A 条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: 2026-12-02T03:44:35+0800（date 现查原值·写前跑·D-47 正形）

> **首案沿革注**：CEO 23:31 令「文件标准的元信息头怎么还没看见」→本件首案（原两行+`## 文档同步元信息`节）；CEO 23:42 合并令→单节 `## 元信息头` 12 字段形（本形）。

## §零 形件依据基线（**下游引用必先对表本段**）

> **行号重算终（v2.2 最终·2026-12-01 两次合入后）**：全文行号已按 **`dev@b776977`** 实算（`git -C TriRMC rev-parse dev` 现查=`b77697736cce543d270cae491aa94edac2aec19f`·dp013 合入后顶；dp009 合入时为 8ef5d05·**round_runner.ts 两次合入间未动·六符号行号不变·已复跑实测**）。旧 v2.1 行号（dp009@2e3e0ce0b）与 v2 行号（dp016-loop2@297f767）全部经两轮替换。**新实锚（六符号×新旧行号表见下方 v2.2 变更段）**。

> **v2.3 重审修订（CEO 22:24 令·与 CPO 共办·CTO 面·2026-12-01 22:2x）**：基于 **`dev@b776977`** 重审更新——①§零基线=dev@b776977（现查复验✓）②六符号行号复跑**不变**（验据成立）③**§一/§二/§三/§七 全部行号引用逐条对表 dev 实码更新**（旧 dp009@2e3e0ce 行号→dev 实锚·逐条差异见 §九 重审对表）④**新件 A 状态实质更新**：`TriCompany/runtime/cognition/charter_pickup.py` **已存在**（129 行+白盒 83 行·`PICKUP_RULES` 三形拒因守卫·state 四键记账 {picked/last/retries/alarms}）——v2.2「新增 120 行」表述过时·改造面=**语义扩非新增**。CPO 面 §七 四缺环由其主核并入。**呈 CEO 审以本版为齐**（v1/v2/v2.1/v2.2 留痕不撤）。

> **v2.3.1 订正段（CEO 22:37 抓 §零表格自相矛盾·CTO 自领；CEO 22:49 令段位勘正——表内订正属勘误微修·patch 位 v2.3.1 非 v2.4）**：CEO 原话「我的意思你基线是 dev@b776977，v2.3 的首个表格中commit那行写8ef5d05对么？」——**答：不对，表内不自洽**（运行基线行=b776977 vs commit 行=8ef5d05·我 v2.3 更新基线时**漏改 commit 行**）。**订正三件**：①commit 行→**`b776977`**（`git -C TriRMC rev-parse dev` 现查=`b77697736cce543d270cae491aa94edac2aec19f` 复验）②拆出**行号基准 commit=`8ef5d05`** 独立行（round_runner.ts 两次合入间未动·b776977 上六符号复跑同值=不变即验据·「行号按 8ef5d05 实算与 b776977 等价」一句话写死）③表格逐行自查（仓/运行基线/历史锚/commit/行号基准/反例六行**现与运行基线行自洽**）。**自领**：更新基线时改运行基线行漏改 commit 行=「同表双值未联动」——**「表格自洽核」入我面呈审前自查**（与 COS 呈审三关同形：值正确/对表齐/**内部自洽**）。

| 项 | 值 |
|---|---|
| 仓 | **TriRMC** |
| **运行基线（合入后·优先）** | **`dev@e766766`**——**四次审批合入后** dev 主基线（dp009→`8ef5d05`；dp013→`b776977`；dp017-timing→`c60c801`；**dp017-returnpoint→`e766766`·债① 2 files +64-0**） |
| 历史运行锚（loop-12/13 实跑时） | `dp017-loop@2e3e0ce0b` = `dp009@2e3e0ce0b`（同 commit·已随 dp009 合入 dev·`runCharterBuild` 命中 2·BOD 20:53 实跑） |
| **commit（当前基线）** | **`e766766`**（=dev 顶·`git rev-parse dev` 现查=`e76676643183b10f07dc005a6b75d192d9dfa46e`·dp009 全部施工 + dp013 三件 + v2.4.0 五件 + 债①回给程序点段） |
| **行号基准 commit** | **`e766766`**（round_runner 本轮再变（+34 全域偏移）→行号全表重测·六符号新值见 §十二：定义 L97/L614/L1101/L1449/L1515/L1758＋mountAndDispatch L1070＋回给程序点段 L410-445 区） |
| 反例（勿用） | `dev@153b137ac`（11-27 旧顶·**已被 e766766 取代**·历史归档面）——**不含上述全部**·`runCharterBuild`/`maybeAutogenDraft`/`charter_build`/`DP-057` 零命中（PM B1 核过·BOD 20:53 三基线实锚）。**以 153b137 为引的件一律重引本表基线** |

> **v2.2 变更段（2026-12-01 合入后·BOD 令收尾四步之 d）**：**基线随 dp009→dev 合入更新**——运行基线 `dp009@2e3e0ce0b`→**`dev@8ef5d05`**（`git -C TriRMC rev-parse dev` 现查=`8ef5d05a000eb50c517fa318eed71455a2bfa70f`）。六符号×新旧行号**实测对表**（dev@8ef5d05 工作区 `grep -n` 实算·合并偏移以实测为准·正文其余行号引用按本表对表换算）：

| 符号 | 旧（dp009@2e3e0ce） | 新（dev@8ef5d05） | Δ |
|---|---|---|---|
| `nextStateTransition` 定义 | L93 | **L97** | +4 |
| `awaitCeoRuling` 调用 | L498 | **L533** | +35 |
| `tryCharterMount` 调用 | L506 | **L541** | +35 |
| `maybeAutogenDraft` 调用 | L510 | **L545** | +35 |
| `runCharterBuild` 调用 | L513 | **L548** | +35 |
| `computeJointGrade` 调用 | —（旧未锚） | **L682** | — |
| `nextStateTransition` 调用 | L671 | **L706** | +35 |
| `computeJointGrade` 定义 | L551 | **L586** | +35 |
| `tryCharterMount` 定义 | L991 | **L1041** | +50 |
| `maybeAutogenDraft` 定义 | L1285 | **L1389** | +104 |
| `runCharterBuild` 定义 | L1351 | **L1455** | +104 |
| `awaitCeoRuling` 定义 | L1594 | **L1698** | +104 |

> **基线二次更新（dp013 合入后·BOD 四步照前单形）**：`git -C TriRMC rev-parse dev` 现查=`b77697736cce543d270cae491aa94edac2aec19f`——dp013 合入（b776977）只增 3 个新文件（charter_adopt 三件），**round_runner.ts 未动**·六符号行号复跑实测**不变**（L97/L586/L1041/L1389/L1455/L1698 与上表同）。

> **v2.1 修订**：并入 CPO 四缺环（`cpo-timing-refactor-product-review-20261201.md`）+COS 收口 r2（`a65ca83f2`）+**PM B1-B4**（`76e6c40bb`·B1 基线差异核清·B2/B3/B4 全认）+**行号重算**。**呈 CEO 终态件以 v2.1 为齐**（v1/v2 留痕不撤）。

> **v2 修订**：并入 CPO 产品审四条缺环（`cpo-timing-refactor-product-review-20261201.md`）+COS 收口 r2（`cos-closeout-criteria-r2-20261201.md`·`a65ca83f2`）。**呈 CEO 终态件以 v2 为齐**（v1 呈审留痕不撤）。

> 令源：CEO 2026-12-01 20:39/20:40（「批完任务书就先施工，这个地方走挂任务书·自动拾取的工作流，各员工按任务书分工配合改完，COS 收口，回给程序，再点火跑十段」）
> 性质：**出形呈审·CEO 审后才落·不自动实施**
> 落款：%cI 代引

## §一 新旧时序对照

### 1.1 现行（`round_runner.ts` 主循环）

```
runLoop 一轮：
  十段链（chainRunner.run·L451）
  → 轮末联审（runJointReviewHook·L460）
  → 状态机判（L706·b 修后存 pending）
  → debug 块（L531 起·awaitCeoRuling L533→tryCharterMount L541·挂任务书）
  → 施工步（runCharterBuild·L548·**机器 spawn 施工·轮末**）
  → 下一轮
```

**问题**：施工步=**机器 spawn**（一个 agent 串行做全部）·**不是"各员工按任务书分工配合"**；且施工在**轮末**（批后不能立即施工）。

### 1.2 新时序（CEO 20:39 原话）

```
任务书呈批（CAO/CEO 签）
→ 挂任务书（tryCharterMount·自动拾取工作流）
→ 各员工按任务书分工配合改完（席位协作·owner_seat 分工）
→ COS 收口（汇总+验收）
→ 回给程序（候选落分支）
→ fade-001 点火跑十段（链）
→ 轮末七席联审
→ 生成下一轮任务书
```

**核心变化**：**施工从「loop 内机器 spawn」→「loop 外席位协作」**——**批后即可施工·不占 loop 轮**。

**⚠ 表述精化（v2.3·对表 dev@b776977）**：**施工步在 dev 是存在的**（`runCharterBuild` L548 调用·L1455 定义）——改造**不是「移除不存在物」**，而是 **① 把它移出 loop（改为外部席位协作面）② 补挂载/派发/收口三件外部面 ③ debug 态挂载解耦（tryCharterMount 从 debug 块提出）**。

### 1.3 runLoop × 呈批→收口 时序衔接（CEO 12-02 03:43 令·**写死形**）

**交接语义三板（写死）**：
1. **交出点**：mountAndDispatch（批后钩·runJointReviewHook 返回后·debug 块前·每轮无条件）→ 派工即交——**runLoop 此刻状态=并行继续下一轮**（不等待·「不占 loop 轮」=施工不消耗轮次计数）。
2. **防重复派工（穷尽语义）**：**两本账**——①picked 账（charter_pickup.py·charter-id 主键·同键在账→拒·幂等零副作用）②在途账（charter_dispatched journal·已派未收口→不重派）；**任一命中=不重复派工**；收口 ready 后关闭在途账。
3. **回给程序点**：COS 收口 overall=ready + **候选三件齐**（候选分支字段／基线 sha／运行 id）→ **下一轮起跑前断言三件齐**（缺=拒点火 fail-closed+journal）→ 重入 runLoop（新候选为基线）。
4. **串行例外（唯一）**：stalled 态（回执超时·§7.1）→ loop 挂起 fail-closed。

```mermaid
flowchart TD
  subgraph LOOP["runLoop（fade-001 点火循环·每轮）"]
    A[十段链 chainRunner.run] --> B[轮末七席联审 runJointReviewHook<br/>态机判在 hook 体内]
    B --> C[批后钩 mountAndDispatch<br/>hook 返回后·debug 块前]
    C --> D{有未拾取新件?<br/>两账幂等判定}
    D -->|无| N[下一轮]
    D -->|有| E[派工·交出点<br/>按 owner_seat 拆卡+投递+唤醒]
    E --> N
    N --> A
  end
  subgraph SIDE["外部席位分工施工（loop 外·与 runLoop 并行）"]
    F[各席施工] --> G[COS 收口<br/>四硬项+抽验]
    G --> H{overall=ready?}
    H -->|否| H2[partial 三选一处置/<br/>退回/延后]
    H2 --> F
    H -->|是| I[候选三件齐<br/>候选分支+基线 sha+运行 id]
  end
  E --> F
  I --> J{下一轮起跑前断言<br/>三件齐?}
  J -->|齐| A
  J -->|缺| K[拒点火 fail-closed+journal]
  G -.stalled 超时.-> S[loop 挂起 fail-closed<br/>closeout_stalled]
```

**并行性总则（写死）**：外部施工链与 runLoop **并行跑**（默认）；无新件的轮次照跑十段链（保持 loop 活性·成本由 FUSE 8 轮熔断兜底 §六）；重复派工由本节第 2 条两账封死；超时由 stalled 兜底。

## §二 改动清单（三处+两新件）

| # | 位置 | 现形 | 新形 | 行数估 |
|---|---|---|---|---|
| **1** | `round_runner.ts` **L547-566**（`runCharterBuild` 调用块·dev@b776977 实测） | loop 内·链后·**机器 spawn** | **移除**（施工移 loop 外）·**留 `runCharterBuild` 为独立入口**（供席位/COS 调用） | **-25/+5**（删除调用·保留函数） |
| **2** | `round_runner.ts` **L531 起**（debug 块·`tryCharterMount` 调用 L541） | debug 态才挂 | **移到「批后」动作**（独立函数 `mountAndDispatch`·不依赖 debug 态） | **±15**（提取函数·保留 debug 块调它） |
| **3** | `round_runner.ts` **L545**（`maybeAutogenDraft`） | test 态生成草稿 | **保留**（生成器=M2-1·仍产草稿）·**批后`mountAndDispatch` 消费它** | **0**（不改） |
| **新件 A** | **`TriCompany/runtime/cognition/charter_pickup.py`**（**已存在·129 行+白盒 83 行**（v2.3 实测）·`TRICO_COGNITION_DIR` 真消费位·`PICKUP_RULES` 三形拒因守卫·state 四键记账） | **已落**（v2.2 曾记「新增 120 行」=过时表述） | **自动拾取工作流**（读已签任务书→按 `owner_seat` 拆条目→生成"各员工任务卡"→投递/唤醒）：**语义扩面**（唤醒层/幂等键对表·按 §三 骨架） | **扩 ~40-60**（非新增） |
| **新件 B** | **`TriCompany/runtime/cognition/cos_closeout.py`**（~60 行·同上·PM B2） | — | **COS 收口**：汇总各席完成回执→验收→写 `closeout.json`→**回给程序**（触发 `runCharterBuild` 或直接产候选） | **新增 60** |

**总计**：`round_runner.ts` **~-20 行净**·**新件 ~180 行**·**改造量=1.5 人日（FSD）**。

## §三 关键代码段 diff（呈审形·示意非终稿）

### 3.1 `round_runner.ts` L548（施工步调用移除·dev@b776977 实际行号·调用块 L547-566）

```diff
-    // ── DP-057b：任务书执行接线（链外独立步·COS 代裁·L431/L434 之间·**代码注释原文如此·实际 DP-057b 段在 L511**）——三态逐轮落目录·fail-open ──
-    try {
-      const bs = await runCharterBuild(io, st, params, String(params.runDir ?? ''));
-      appendStateJournal(String(params.runDir ?? ''), { event: 'charter_build', action: bs.action, reason: bs.reason, branch: bs.branch ?? null });
-      // DP-014-1（P2 §六.4）：test 态 built=进化一次——evolve_attempts+1+journal evolve_attempt
-      if (bs.action === 'built' && readFlag(io).flag === 'test') { ... }
+    // DP-017 时序改造（CEO 20:39 令）：施工移 loop 外（席位协作·COS 收口）——
+    // 本块只记录"待施工"语义（悬挂标记·供外部拾取），不再机器 spawn。
+    if (readFlag(io).flag === 'test') {
+      appendStateJournal(String(params.runDir ?? ''), { event: 'build_pending_external', run_id: String(params.run_id ?? '') });
+    }
```

### 3.2 `runCharterBuild` 保留为独立入口（不变·供外部调用）

**不改函数本体**（L1455 起·dev@b776977 实际行号）·**只改调用方**（loop 内移除·外部可调）。

### 3.3 新件 A `charter_pickup.py`（骨架）

```python
# 读已签任务书 → 按 owner_seat 分组 → 生成各席任务卡 → 投递
signed = load_signed_charter(staging_dir)   # charterGateCheck PASS 件
for seat, items in group_by_owner_seat(signed).items():
    card = render_task_card(seat, items)     # 任务卡（条目+target+verify）
    deliver(card)                            # 走 daemon 通道/M-004 形
    # PM B3：letter-store=SQLite·deliver 只 DB 状态变更**不唤醒收件进程**
    #   → notify 后必跟唤醒（daemon API/组长通道）·pickup 不得直写 SQLite
    wake(seat)                                # 唤醒层（必跟·否则通知=死信）
    journal({"event": "charter_dispatched", "seat": seat, "items": len(items)})
```

### 3.4 新件 B `cos_closeout.py`（骨架）

```python
# 汇总各席回执 → 验收 → 写 closeout → 回给程序
receipts = collect_receipts(run_id)
verdict = verify_receipts(receipts)         # 各席 selftest+diff 对表
write_closeout(run_id, verdict)
if verdict.ok:
    journal({"event": "cos_closeout_ok", "run_id": run_id})   # 程序可拾取
    # W-3 钉死（PM 21:05 裁·v2.2）：回给程序 = **产候选分支 + bind 三字段**（candidate_branch/base_sha/run_id）
    #   runCharterBuild 仅作兜底入口（席位协作主路·不双轨）
```

## §四 改造说明（时序图）

### 4.1 现行（Mermaid）

> **W-6 标注（v2.2）**：下列时序图为**逻辑序非墙钟序**（并行/异步环节在图中串行呈现）

```mermaid
flowchart LR
  A[十段链] --> B[轮末联审]
  B --> C[状态机判]
  C --> D{debug?}
  D -->|是| E[awaitCeoRuling+mount]
  D -->|否| F[施工步·机器spawn]
  E --> F
  F --> A
```

### 4.2 新（Mermaid·v2.4.0 补注：本节图=改造后主链拓扑；**runLoop 与呈批→收口链的并行衔接与两账防重见 §一.3**）

```mermaid
flowchart LR
  P[任务书呈批] --> M[挂任务书·自动拾取]
  M --> S[各员工按owner_seat分工改]
  S --> C[COS收口·验收]
  C --> R[回给程序·候选落分支]
  R --> L[点火跑十段]
  L --> J[轮末七席联审]
  J --> G[生成下一轮任务书]
  G --> P
```

## §五 改造形 ETA（分钟级·呈审阶段）

| 步 | 内容 | ETA |
|---|---|---|
| **形定稿（本件）** | 改动清单+diff 段+时序图 | **已完成（20:44·v2.2 纳 PM 三+四=21:06）** |
| **CEO 审** | 读本件·批/改 | **CEO 决定** |
| **FSD 施工** | `round_runner.ts` ~-20 行+新件 A/B ~180 行 | **1.5 人日**（**今晚不够**·明日） |
| **我复核** | 形对+白盒 | **2 小时** |
| **联调** | 本机 mock 席位通道 | **半天** |

**结论**：**今晚不做**（CEO 审后才落·1.5 人日+复核+联调=明日/后日）。

## §五之二 COS 收口判据 r2（COS 面·2026-12-01 20:50 修订·`a65ca83f2`·替 r1）

> 来源：COS 小贾 2026-12-01T20:50 r2（`cos-closeout-criteria-r2-20261201.md`·`a65ca83f2`）——**CPO ③三处补丁 COS 面径裁接受**：回执三硬项→**四硬项**（+`impact_scope`）／ready 前置加 **partial 全有处置+候选可溯字段齐**／抽验=**verify 命令实跑回放**（非只读）。

### A. 回执形（每席交）

```json
{
  "seat": "cos",
  "task_id": "TC-20261201-002",
  "item_ids": ["coo-0", "cos-1"],
  "status": "done|blocked|partial",
  "changed_files": ["runtime/cognition/xxx.py"],
  "self_test": {"cmd": "python -m unittest ...", "result": "N tests OK"},
  "impact_scope": "改 runtime/cognition 模块·下游 close_skill 依赖",   // 四硬项④（r2）
  "git_status": "clean|dirty: <未提交说明>",                        // 四硬项③（r2）
  "blocked_reason": null,
  "receipt_at": "<ISO8601>"
}
```

**四硬项（r2）**：`changed_files`（改了什么）+`self_test`（跑了什么+读数）+git 状态（worktree 干净/未提交说明）+**`impact_scope`**（影响面：改的模块/依赖下游）。

### B. 收口判据（`cos_closeout.py` 核）

1. **回执齐**：应有席（按 `owner_seat` 去重）×实收 → **缺失即 `incomplete`**（不静默）
2. **每 item verify 面过**：任务书 `verify` 字段·**COS 抽验不逐字核码**
3. **冲突面**：同文件被多席改 → 标记 `conflict` 逐项列（**不自动解**）
4. **总体 `closeout.json`**：`{task_id, run_id, candidate_branch, base_sha, receipts[], missing_seats[], conflicts[], partial_dispositions[], overall: ready|blocked, closeout_at}`——**只有 `overall=ready` 才「回给程序」**；**r2 前置加两条**：**partial 全有处置**（缺环三）+**候选可溯字段齐**（`candidate_branch`/`base_sha`/`run_id`·缺环四）

### C. COS 面执行形

抓回执（读各席落卷/信）+抽验 verify（**≥20% 项**）+closeout 落卷+「回给程序」=把 `closeout.json` 交给 chore/点火面——**新件 B（`cos_closeout.py`）的接口面由 CTO 定形**（本席补：`cos_closeout.py` 的 `--out closeout.json` + 成功时 journal `cos_closeout_ok` 供 chore 拾取·与 `§3.4` 骨架一致）。

### D. 首版形态（本席与 COS 同）

**人工协作+脚本辅助**（先手工验证协作序·再上自动拾取）。

## §六 风险与前置

| 级 | 风险 | 缓解 |
|---|---|---|
| **高** | **席位协作=人工门**（"各员工按任务书分工配合改完"要真席位真改·不是 mock） | 首版可"人工协作+脚本辅助"（先手工验证协作序·再机械化） |
| **高** | **COS 收口的判据**（完成度怎么判·各席回执怎么验） | 需 CPO/COS 定（**收口语义=产品面**） |
| 中 | **自动拾取的投递通道**（**B3 实测：letter-store=SQLite·deliver 不唤醒·须 notify 后必跟唤醒+禁直写 DB**·见 §七之二 #2） | 唤醒层接口待定（daemon 命令投递 API 待核） |
| 中 | **`build_pending_external` 悬挂语义**（谁消费、超时怎么办） | 需定（COS 面） |
| 中 | **fail-open 可见性**（施工步 catch fail-open·L555-566） | **前提=journal 三态（built/skipped/failed）+原因五分类（S5）完整**；否则 fail-open 退化为静默 skipped 同族——复核按 journal 三态核（CPO 22:27 提·v2.3 补） |

---

> **v2.2 变更（PM 21:05 走查）**：W-1 §六 真补超时界行（非仅措辞）／W-2 回执形补 `impact_scope`+`git_status`／W-3 回给程序钉死产候选+bind 三字段·runCharterBuild 仅兜底／W-4 `mountAndDispatch` 触发源定义（runJointReviewHook 后·L506⁻位）／W-5 §六 row3 回写 B3 实测／W-6 时序图标逻辑序／W-7 ETA 更新。

小狄（CTO）·落款=%cI 代引（本件 commit 时戳）

## §七 CPO 产品审四缺环回应（2026-12-01 20:51·CPO 审卷 `cpo-timing-refactor-product-review-20261201.md`）

### 7.1 缺环一·施工轮超时界（最要紧·入 §六 风险表处置列）

| 情形 | 处置 | 责任 |
|---|---|---|
| **首席回执未齐超 1 个工作日** | **COS 催办+报 COO** | COS（催办段·COS 面认） |
| **连续 2 个工作日不齐·或 blocked 未解除** | **标 `stalled`+升级 BOD/CEO** | COS→BOD→CEO |
| **`stalled` 期** | **loop 不入下一轮**（挂起·fail-closed） | 程序（`runLoop` 检查 stalled 标记即停） |

**技术实现点**（本席定形·v2.3 标新增件）：`stalled` 态=新 journal 事件 `closeout_stalled{reason, missing_seats, at}` + RunnerState 新字段 `closeout_stalled: boolean`（**新增件**——b776977 零命中=设计面·实施时新增·CPO 22:27 核）;`runLoop` 轮首判 `if (st.closeout_stalled) return 挂起`（同 `awaitCeoRuling absent` 形）。

### 7.2 缺环二·审后才动须双门（动工前三件齐）

| # | 门 | 判据 | 谁验 |
|---|---|---|---|
| ① | **任务书批** | `charterGateCheck` PASS | 程序（批门） |
| ② | **改造形批** | **经 CEO 审**（形件 v2 批准记录·如 CEO 一句「批」落卷） | COS 落卷+CEO 签 |
| ③ | **基线确认** | 动工前该仓 `HEAD == 形件依据基线`（`git rev-parse HEAD` 对表形件 §一 依据 commit） | 程序（动工前断言） |

**技术实现点**：`mountAndDispatch` 入口断言三件齐（缺一=拒绝+journal `refactor_gate_missing{which}`）。

**★W-4 触发源定义（PM 21:05 补·v2.2 / v2.3 行号+表述订正·CPO 22:27 核）**：`mountAndDispatch` 由 **`runLoop` 的"批后钩"** 触发——具体=**`runJointReviewHook` 返回后（态机判已在其内完成——`nextStateTransition` L706 在 hook 体内 L650-778）、debug 块前（L531 起）**。**与 `tryCharterMount`（L541·debug 态裁决批准后挂载）钩位不同**：批后钩=每轮无条件；debug 挂载=批准后条件——施工时防混（CPO 22:27 订正采纳·v2.3 实核成立）。**外部席位协作完成不回调 loop**（CO、COS 收口 → 产候选 → 下轮点火前由 `mountAndDispatch` 断言三件齐重入）。

### 7.3 缺环三·`partial` 逐项处置规则（回执形/收口判据补）

**收口时 `partial` 条目必须逐项给处置（三选一+理由）**：
- **延后到下一轮任务书**（`deferred_to: <next_task_id>`）
- **退回改造**（`rework`·原因）
- **接受并标注**（`accepted_with_note`·风险说明）

**写不出处置=该条转 `blocked`**（不能静默留 partial）。`partial_dispositions[]` 入 `closeout.json`（§五之二 B.4 已加）。

### 7.4 缺环四·收口-采纳接口断点（两处·§五之二 B.4 已补字段）

- **①`closeout.json` 带 `candidate_branch`+`base_sha`**——供 `charter_adopt --candidate <branch>` 直接对接（不再人找候选）
- **②施工产物绑 `run_id`**（`closeout.json` 的 `run_id` 字段·`task_id` 之外）——采纳时能说清「这条候选哪轮产出」（与 TC-20261202-002 AC 对齐）

## §七之二 待定项（候 CPO/CAO 裁）

| # | 项 | 说明 | 来源 |
|---|---|---|---|
| 1 | **owner_seat 定名规则——已裁毕·v2.3 关闭** | CAO v1.2 C4-c 裁毕·按裁执行（细节引 CAO 卷） | PM B4→CAO |
| 2 | **pickup 通道形** | 不得直写 SQLite·须经组长/daemon API·唤醒层接口面待定（daemon 有无命令投递 API 待核） | PM B3 |

## §八 v2.1 变更清单

| 处 | 变更 | 来源 |
|---|---|---|
| 标题/头注 | v2 修订说明 | 本席 |
| §五之二 | 换 r2（四硬项/ready 两前置/抽验实跑回放） | COS `a65ca83f2` |
| §五之二 B.4 | `closeout.json` 加 `run_id`/`candidate_branch`/`base_sha`/`partial_dispositions[]` | CPO 缺环三/四 |
| **§七（新）** | CPO 四缺环回应（超时界/双门/partial/接口） | CPO 审卷 |
| §六 风险表 | 超时界处置列入（缺环一） | CPO |

## §九 v2.3 重审对表（CEO 22:24 令·基于 dev@b776977 逐条对表·CTO 面）

| # | 节 | 原表述（v2.2） | 对表结果（dev@b776977 实码实测） | 处置 |
|---|---|---|---|---|
| 1 | §零 基线 | dp009@2e3e0ce0b（v2.2 曾更新 dev@8ef5d05） | `rev-parse dev`=`b77697736cce543d270cae491aa94edac2aec19f` | **已更新**（两次合入·round_runner 未动） |
| 2 | §零 六符号 | 旧行号表 | 复跑实测**不变**：定义 L97/L586/L1041/L1389/L1455/L1698+调用点 L533/L541/L545/L548/L682/L706 | **验据成立** |
| 3 | §一 1.1 | L421/L430/L671/L498/L513 | **L451/L460/L706/L533/L548**·debug 块 **L531 起** | **已更新** |
| 4 | §一 1.2 | runCharterBuild L513 调用/L1351 定义 | **L548 调用/L1455 定义** | **已更新** |
| 5 | §二 行1 | 调用块 L511-514 | **L547-566** | **已更新** |
| 6 | §二 行2 | debug 块 L496 起 | **L531 起**（tryCharterMount 调用 L541） | **已更新** |
| 7 | §二 行3 | maybeAutogenDraft L510 | **L545** | **已更新** |
| 8 | **§二 新件 A** | charter_pickup.py「新增 120 行」 | **已存在**（129 行+白盒 83 行·`PICKUP_RULES` 三形+state 四键·`TriCompany/runtime/cognition/`） | **状态实质更新**（改造面=语义扩·非新增） |
| 9 | §二 新件 B | cos_closeout.py 新增 60 行 | `ls` 未见（未落） | **维持新增** |
| 10 | §三 3.1/3.2 | L513/L1351（dp009 行号） | **L548/L1455** | **已更新** |
| 11 | §四 时序图 | 「机器 spawn·轮末」描述 | 与实码相符（runCharterBuild L548 仍在 loop 内轮末）| **属实无改** |
| 12 | §七 7.2 W-4 | tryCharterMount 现行位 L506 | **L541** | **已更新** |
| 13 | §七 7.1 | stalled 技术实现点（新字段+journal） | 与现码无冲突（新增面） | **维持** |

> **v2.3 变更清单**：标题/头注升版（本段）／§零 基线+重审段／§一 行号 5 处／§二 表三行+新件 A 状态／§三 3.1+3.2 行号／§七 7.2 行号／§九（新）=重审对表。CPO 面 §七 四缺环主核结果并入后合卷呈 CEO。

> **v2.3 合卷（CPO 22:27 重审货 `cpo-v22-recheck-20261201.md`·`528a7c76f`·CTO 面核后并入 4 条）**：①**W-4 表述订正**（「hook 返回后态机判前」不成立——`nextStateTransition` L706 在 `runJointReviewHook` 体内 L650-778·实核成立→改「hook 返回后（态机判已内完成）、debug 块前」+与 `tryCharterMount` L541 钩位区分）②**fail-open 可见性行**（§六 风险表补·前提=journal 三态+原因五分类 S5）③**§七之二 #1 owner_seat 关闭**（CAO v1.2 C4-c 已裁）④**`closeout_stalled` 标新增件**（b776977 零命中=设计面）。CPO A 块（行号对表）=其读版晚于我 22:27 行号更新·现已全表一致。

> **★CPO 逐节签毕（`dc293120a`·§十 签段·2026-12-01 22:31）**：§九 对表 13 条逐条签认（#3/#4/#10 经 CPO 实读 b776977 独立复核一致；#8 `charter_pickup.py` 已存在件签认+注「已存在件=规则/状态基座·与 P1 adapter 客户端重定义不冲突」；#9 cos_closeout 维持新增；#13 无冲突）；合卷段 4 条全签。**v2.3=呈 CEO 版**；施工实施清单以「四缺环+`closeout_stalled` 新增件+`cos_closeout` 新增件」为准。→ **呈 CEO 审**。

## §十 CPO 逐节签（2026-12-01·联审面·逐条对表后签认）

**§九 对表 13 条=逐条签**：1-13 全签**认**——其中 #3/#4/#10（行号 L451/L460/L706/L533/L548/L1455）经我实读 b776977 独立复核一致；#8 **`charter_pickup.py` 已存在**（129 行+白盒 83 行·PICKUP_RULES 三形+state 四键）签认，并注咬合一句：**已存在件=规则/状态基座，与我 P1「adapter 客户端」重定义不冲突**（adapter 只加调用/回执/幂等面·不重建拾取逻辑）；#9 cos_closeout 未落=维持新增签认；#13 stalled=新增面无冲突签认。
**v2.3 合卷段 4 条=全签**：①W-4 订正（采纳形与我核一致·钩位区分句好——「批后钩=每轮无条件/debug 挂载=批准后条件」防施工混）②fail-open 可见性行（三态+五分类前提=我来文要求·落实签认）③owner_seat 关闭签认 ④closeout_stalled 新增件签认。
**口径确认**：v2.3=呈 CEO 版；四缺环在新基线全成立（我 §七 判定）录本卷持；施工实施清单以「四缺环+`closeout_stalled` 新增件+cos_closeout 新增件」为准。

—— CPO 小乔（m-cpo·逐节签·联审面）·写前现查 2026-12-01T22:31:05+0800（date 现查原值·D-47 正形）

## §十一 ADR-001 时序衔接语义（runLoop × 呈批→收口）

- **状态**: proposed（随 v2.4.0 报 CEO 批·minor 级）
- **上下文**: CEO 2026-12-02 03:43 令「v2.3.1 在时序上再明确一下（图中也要画出）runLoop 和任务书呈批到 COS 收口的时序衔接关系」。v2.2/v2.3 链图只覆盖「挂任务书→席位施工→COS 收口→回给程序」工作流段，**与 runLoop 的交界（交出点/回给程序点/并行性）未写死**——下游无法机械判定 loop 在施工期间的状态。
- **决策**: ①交出点=mountAndDispatch 派工即交·runLoop 并行继续跑轮；②防重复派工=两本账（picked 幂等账 + dispatched 在途账·任一命中不重派·收口关闭）；③回给程序=收口 ready+三件齐→下轮起跑前断言（缺拒点火）；④串行唯一例外=stalled 挂起 fail-closed；⑤无新件轮次照跑（FUSE 兜底）。
- **后果**: loop 与施工链并行（默认）；幂等账封重派；超时由 stalled 兜底；现行规则正身=§一.3，本节为决策留痕（ADR C 形·正文留指针）。
- **锚**: 本文档 §一.3；CEO 03:43 令；§七 7.1/7.2（W-4 钩位）；charter_pickup.py PICKUP_RULES（幂等）；fade-008 §3 三校验②（幂等键 charter-id）。

---
小狄（CTO）·ADR-001 落款=%cI 代引（本件 commit 时戳）

## §十二 v2.4.0 施工合入后行号复跑表（dp017-timing→dev `c60c801` 合入后·2026-12-02 合入序）

> `git -C TriRMC rev-parse dev` 现查=`e76676643183b10f07dc005a6b75d192d9dfa46e`——**债①合入（dp017-returnpoint·round_runner +34）后全域偏移 +34**（L410 前不变·回给程序点段插入引起）→**六符号全表重测如下**（Δ 相对 c60c801 时代值）：

| 符号 | c60c801 时代 | **e766766 实测（最新）** | Δ |
|---|---|---|---|
| `nextStateTransition` 定义 | L97 | **L97** | 0 |
| `nextStateTransition` 调用 | L700 | **L734** | +34 |
| `computeJointGrade` 定义 | L580 | **L614** | +34 |
| `computeJointGrade` 调用 | L676 | **L710** | +34 |
| `awaitCeoRuling` 定义 | L1724 | **L1758** | +34 |
| `awaitCeoRuling` 调用 | L536 | **L570** | +34 |
| `tryCharterMount` 定义 | L1067 | **L1101** | +34 |
| `tryCharterMount` 调用 | L1037（mountAndDispatch 内） | **L1071** | +34 |
| `maybeAutogenDraft` 定义 | L1415 | **L1449** | +34 |
| `maybeAutogenDraft` 调用 | L548 | **L582** | +34 |
| `runCharterBuild` 定义 | L1481 | **L1515** | +34 |
| `runCharterBuild` 调用（loop 内） | 已移除（build_pending_external） | **已移除** | — |
| `mountAndDispatch` 定义 | L1036 | **L1070** | +34 |
| 批后钩调用 | L463 | **L497** | +34 |
| `runJointReviewHook` 调用 | L460 | **L494** | +34 |
| **回给程序点段（新·债①）** | — | **L410-445 区**（`_returnConsumed` L410／断言 L417-428／`candidate_three_missing` L427-428／catch 尾~L445） | 新段 |

> **§零 表格自洽核（三关：值正确/对表齐/内部自洽）**：运行基线行=c60c801／commit 行=c60c801／行号基准 commit 行=c60c801——三行同值自洽；六符号表（本 §十二）实测自证；「以 153b137 为引」反例注保持。

