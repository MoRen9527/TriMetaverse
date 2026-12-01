# 环节 7 · 收口对象形（closeout.json schema）检查卷 — CPO 主查

- sourceOfTruth: 本件（环节 7 收口对象形定义+三判+改造单）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: COS 工作组派（21:11·环节 6 核过即起·COO 硬对齐：候选三元与环节 6 b 条 r2 补丁同源）
- 取证面：**全仓无 closeout schema 文件**（find 实证=空）；COS r2 判据件（ready 三前置含候选可溯三字段）；环节 6 卷 b 条（manifest 与 closeout 同源字段·R1 定义·Q3 引用）；PM 前审「候选三元待定形」项（落本卷）

## §一 · 对象形定义（本环节产出=唯一真源草案）

**closeout.json v0.1（候 CTO/COS 会签·CTO 的 FSD 实现与 COS 的收口器按此产/按此核）**：

```json
{
  "closeout_version": "0.1",
  "task_id": "<TC-YYYYMMDD-NNN>",
  "run_id": "<shift-Wxx-...>",              // 候选三元①
  "candidate": {
    "branch": "<fade001/evolve/...>",       // 候选三元②
    "base_sha": "<40-hex>"                  // 候选三元③
  },
  "charter_ref": "<mount-manifest 或 staging 路径>",
  "receipts": [
    {"seat": "<seat>", "item_ids": ["..."], "status": "done|blocked|partial",
     "changed_files": ["..."], "self_test": {"cmd": "...", "result": "..."},
     "git_status": "<clean|dirty+说明>", "impact_scope": "<一句话影响面>",
     "receipt_at": "<ISO8601>"}
  ],
  "missing_seats": ["<应到未到席>"],
  "conflicts": [{"file": "<path>", "seats": ["..."], "note": "<不自动解>"}],
  "partial_dispositions": [{"seat": "...", "item_id": "...", "disposition": "defer_next|return_rework|accept_annotated", "reason": "<非空>"}],
  "integrity": {
    "ready_gates": {"partial_all_disposed": true, "candidate_traceable": true, "four_hard_items": true},
    "deadline": "<ISO8601·回执齐时点界=1 工作日>",
    "overdue": false
  },
  "overall": "ready|blocked",
  "boundary": "ready 不等于 adopted —— 采纳须经 charter_adopt 且 merge commit 带 CTO-Signoff + COS-Acceptance 双 trailer 后成立",
  "closeout_at": "<ISO8601>"
}
```

## §二 · 设计判（对象形是否够表达）

**够/缺三处**：
1. **候选三元（run_id/candidate.branch/candidate.base_sha）= 定形于本卷·但真源=R1 `mount-manifest.json`**——本 schema **引用**（同字段名同类型），R1 定义、closeout 复制值；**同源字段不得两处各定**（COO 硬对齐）。判=成立（引用形）。
2. **`integrity.ready_gates` 三布尔**=r2 ready 三前置的机械落形（partial 全处置/候选可溯/四硬项齐）——把「前置」变成可机判字段。判=成立。
3. **缺一处**：`receipts[]` 的「应到席×item」核对基未在 schema 内自证——须靠 R1 manifest（关联合法）；若 manifest 缺，本 schema 无法自证完整性（已在环节 6 卷写 fail-closed 处置）。**判=可接受（引用 manifest 为前提），但须在 schema 注里写明**。

## §三 · 实现判

- **schema 文件零存在**（find 实证）→ 本卷 §一 即首版定义草案（红线：无 schema=实现面无从谈起·FSD 无法落码）。
- 与 r2 判据对表：四硬项 ✓（changed_files/self_test/git_status/impact_scope）／partial 处置 ✓（partial_dispositions）／候选可溯 ✓（candidate 三字段）／ready 三前置 ✓（ready_gates）／时点界 ✓（deadline+overdue）／ready≠adopted ✓（boundary 硬话原句）。

## §四 · 分工判

- **对象形定义 owner=CPO（本卷）**；**消费/生产实现=CTO 代码（charter_adopt 读 candidate）+COS 收口器（cos_closeout.py 产 closeout）**；**字段真源=R1 manifest（CTO 定义）**——三方各就位·本卷只定对象形。

## §五 · 改造单（Z1-Z4·owner 列）

| 单 | owner | 内容 | 验收判据 |
|---|---|---|---|
| **Z1** | **CPO 定形 + CTO 会签** | 本卷 §一 schema 定为 v0.1 真源（落 `docs/` 或 runtime 常量·候 CTO 选位） | schema 文件在库·字段与 r2 判据逐项对表 |
| **Z2** | **CTO** | 候选三元与 R1 manifest **同源对表**（字段名/类型一致·manifest 定义 closeout 引用） | 两件字段 diff=零·单测覆盖 |
| **Z3** | **CPO + COS** | `boundary` 硬话 + `deadline/overdue` 落地（收口器产件必含·文案原句） | closeout 实件含两字段·文案逐字 |
| **Z4** | **CTO + FSD** | `integrity.ready_gates` 三布尔机判实现（缺一=overall=blocked） | 三前置任一 false→blocked·单测覆盖 |

**优先级**：Z1（对象形立卷·本卷即成）＞Z2（同源对表·防两处各定）＞Z3＞Z4（随收口器 Q1 落码）。

## §六 · 一句话结论

**环节 7 = 对象形此前零定义（红线）；本卷给首版 v0.1（候选三元定形·ready 三前置布尔化·ready≠adopted 硬话·时点界字段）；候选三元真源=R1 manifest·closeout 只引用不另定。** PM 前审「候选三元待定形」项=本卷闭合（定形完成·候 CTO/COS 会签）。

## 使用依据

- find 实证（无 closeout schema）·COS r2（ready 三前置）·环节 6 卷（b 条同源对表/负环 d/e 定形）·PM 前审项（候选三元待定形）·采纳四问②（ready≠adopted）

—— CPO 小乔（m-cpo·环节 7 主查）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
