# 时序改造形（呈审·不经实施·CEO 20:40 令）

> 令源：CEO 2026-12-01 20:39/20:40（「批完任务书就先施工，这个地方走挂任务书·自动拾取的工作流，各员工按任务书分工配合改完，COS 收口，回给程序，再点火跑十段」）
> 性质：**出形呈审·CEO 审后才落·不自动实施**
> 落款：%cI 代引

## §一 新旧时序对照

### 1.1 现行（`round_runner.ts` 主循环）

```
runLoop 一轮：
  十段链（chainRunner.run·L391）
  → 轮末联审（runJointReviewHook·L400）
  → 状态机判（L585·b 修后存 pending）
  → debug 块（L457·awaitCeoRuling→tryCharterMount·挂任务书）
  → 施工步（runCharterBuild·L474·**机器 spawn 施工·轮末**）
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

## §二 改动清单（三处+两新件）

| # | 位置 | 现形 | 新形 | 行数估 |
|---|---|---|---|---|
| **1** | `round_runner.ts` **L472-480**（`runCharterBuild` 调用块） | loop 内·链后·**机器 spawn** | **移除**（施工移 loop 外）·**留 `runCharterBuild` 为独立入口**（供席位/COS 调用） | **-25/+5**（删除调用·保留函数） |
| **2** | `round_runner.ts` **L455-470**（debug 块·`tryCharterMount`） | debug 态才挂 | **移到「批后」动作**（独立函数 `mountAndDispatch`·不依赖 debug 态） | **±15**（提取函数·保留 debug 块调它） |
| **3** | `round_runner.ts` **L471**（`maybeAutogenDraft`） | test 态生成草稿 | **保留**（生成器=M2-1·仍产草稿）·**批后`mountAndDispatch` 消费它** | **0**（不改） |
| **新件 A** | `runtime/cognition/charter_pickup.py`（~120 行） | — | **自动拾取工作流**：读已签任务书→按 `owner_seat` 拆条目→生成"各员工任务卡"→投递（M-004 SendMessage 形→实际按 daemon 通道） | **新增 120** |
| **新件 B** | `runtime/cognition/cos_closeout.py`（~60 行） | — | **COS 收口**：汇总各席完成回执→验收→写 `closeout.json`→**回给程序**（触发 `runCharterBuild` 或直接产候选） | **新增 60** |

**总计**：`round_runner.ts` **~-20 行净**·**新件 ~180 行**·**改造量=1.5 人日（FSD）**。

## §三 关键代码段 diff（呈审形·示意非终稿）

### 3.1 `round_runner.ts` L472-480（施工步移除）

```diff
-    // ── DP-057b：任务书执行接线（链外独立步·COS 代裁·L431/L434 之间）——三态逐轮落目录·fail-open ──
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

**不改函数本体**（L1309 起）·**只改调用方**（loop 内移除·外部可调）。

### 3.3 新件 A `charter_pickup.py`（骨架）

```python
# 读已签任务书 → 按 owner_seat 分组 → 生成各席任务卡 → 投递
signed = load_signed_charter(staging_dir)   # charterGateCheck PASS 件
for seat, items in group_by_owner_seat(signed).items():
    card = render_task_card(seat, items)     # 任务卡（条目+target+verify）
    deliver(card)                            # 走 daemon 通道/M-004 形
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
```

## §四 改造说明（时序图）

### 4.1 现行（Mermaid）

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

### 4.2 新（Mermaid）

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
| **形定稿（本件）** | 改动清单+diff 段+时序图 | **已完成（20:44）** |
| **CEO 审** | 读本件·批/改 | **CEO 决定** |
| **FSD 施工** | `round_runner.ts` ~-20 行+新件 A/B ~180 行 | **1.5 人日**（**今晚不够**·明日） |
| **我复核** | 形对+白盒 | **2 小时** |
| **联调** | 本机 mock 席位通道 | **半天** |

**结论**：**今晚不做**（CEO 审后才落·1.5 人日+复核+联调=明日/后日）。

## §五之二 COS 收口判据草案（COS 面·2026-12-01 20:43·候 CEO 审）

> 来源：COS 小贾 2026-12-01T20:43:35 供件（**COS 面草案·本席并入呈审·标注候审**）

### A. 回执形（每席交）

```json
{
  "seat": "cos",
  "task_id": "TC-20261201-002",
  "item_ids": ["coo-0", "cos-1"],
  "status": "done|blocked|partial",
  "changed_files": ["runtime/cognition/xxx.py"],
  "self_test": {"cmd": "python -m unittest ...", "result": "N tests OK"},
  "blocked_reason": null,
  "receipt_at": "<ISO8601>"
}
```

**三硬项**：`changed_files`（改了什么）+`self_test`（跑了什么+读数）+git 状态（worktree 干净/未提交说明）。

### B. 收口判据（`cos_closeout.py` 核）

1. **回执齐**：应有席（按 `owner_seat` 去重）×实收 → **缺失即 `incomplete`**（不静默）
2. **每 item verify 面过**：任务书 `verify` 字段·**COS 抽验不逐字核码**
3. **冲突面**：同文件被多席改 → 标记 `conflict` 逐项列（**不自动解**）
4. **总体 `closeout.json`**：`{task_id, receipts[], missing_seats[], conflicts[], overall: ready|blocked, closeout_at}`——**只有 `overall=ready` 才「回给程序」**

### C. COS 面执行形

抓回执（读各席落卷/信）+抽验 verify（**≥20% 项**）+closeout 落卷+「回给程序」=把 `closeout.json` 交给 chore/点火面——**新件 B（`cos_closeout.py`）的接口面由 CTO 定形**（本席补：`cos_closeout.py` 的 `--out closeout.json` + 成功时 journal `cos_closeout_ok` 供 chore 拾取·与 `§3.4` 骨架一致）。

### D. 首版形态（本席与 COS 同）

**人工协作+脚本辅助**（先手工验证协作序·再上自动拾取）。

## §六 风险与前置

| 级 | 风险 | 缓解 |
|---|---|---|
| **高** | **席位协作=人工门**（"各员工按任务书分工配合改完"要真席位真改·不是 mock） | 首版可"人工协作+脚本辅助"（先手工验证协作序·再机械化） |
| **高** | **COS 收口的判据**（完成度怎么判·各席回执怎么验） | 需 CPO/COS 定（**收口语义=产品面**） |
| 中 | **自动拾取的投递通道**（M-004 SendMessage vs daemon API） | 待核（daemon 有无命令投递 API） |
| 中 | **`build_pending_external` 悬挂语义**（谁消费、超时怎么办） | 需定（COS 面） |

---
小狄（CTO）·落款=%cI 代引（本件 commit 时戳）
