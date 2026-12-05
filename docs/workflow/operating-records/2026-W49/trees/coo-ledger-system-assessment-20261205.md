# COO 执行面输入·台账/表体系治理评估（CEO 令·先评估未批不动码）

- sourceOfTruth: 本卷（COO 执行面评估·交 COS 汇总联审卷）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源: CEO 令（BOD 15:2x 转）「台账/表体系治理·先评估」·四件输入

## §一 · task-inventory（任务进度大表）与 charter（任务书）现行关系

| 面 | task-inventory | charter（TC json） |
|---|---|---|
| **内容** | 周级大表·7 列（ID/标题/owner/状态/证据/优先级/来源周）·承前周未完成+本周新增 | 单任务书·完整 schema（items/verify/owner/授权/成本门/边界） |
| **触发** | **周迁移时新建**（W49 版=11-30 补建·46 行）·迁移器**不覆盖**（首跑缺·人补） | 需求立项时起草→CAO 签→COO 联署→挂周平面→派工→收口 |
| **真源性** | **视图/索引**（每行应指 charter 或 carry 来源·现状未强制指针） | **唯一执行真源**（有签批/verify/授权链） |
| **现状问题** | ①首跑缺靠人补（W48/W49 均如此）②行与 charter 无强制指针（脱节风险）③状态列与 charter 收口账可能不同步 | — |

## §二 · todo-list 派生形（DEM-014）实际落地情况

- **现状**：W49 `todo-list-20261123.md`（28 行）与 W48 版**逐字节相同**（未随周刷新·无 W49 内容）→**派生形实际未落地**（复制形存续）。
- **派生关系（DEM-014 设计应有）**：todo-list 应=**task-inventory 的日粒度视图**（按 owner/due 切）——现无派生器·人抄不刷新=空转。

## §三 · 三者边界与冗余处置建议

| 对象 | 应然边界 | 处置建议 |
|---|---|---|
| **charter** | 执行单元（签批/verify/授权链） | **保持=唯一真源·不并** |
| **task-inventory** | charter 的**周级索引**（每行=1 charter 或 1 carry 指针+状态投影） | **指针化**：行必带 `charter_ref`（或 carry 来源周）；状态列=charter 收口账的投影（禁双写）；迁移器族补覆盖（活件族同款修法） |
| **todo-list** | task-inventory 的**日视图**（派工清单） | **派生化**：由 task-inventory（含 priority/due）自动切出（脚本日跑）；停人工维护；若无派生器则**停用**（避免空转副本） |
| **周平面（OP json）** | 周承载面（activeTrees/todo） | 保持·引 task-inventory/todo-list 指针 |

**总建议**：**一真源（charter）+两视图（inventory 周视图/todo 日视图）+派生脚本**——合并=把两视图并进周平面？不建议（周平面已重·视图独立便于切）；**停用=todo-list 若无派生器暂停（避免空转）**。

## §四 · 排工面真源口径（本席裁·供联审）

**排工真源三件（本席面实际使用的顺序）**：
1. **charter**（执行单元：verify/依赖/owner/授权——派工依据）
2. **周平面 OP json**（周承载：activeTrees/nextActions——周级归属）
3. **树 tree-op**（拆分：节点/依赖/收口——拆树依据）
**视图两件（非真源·只读消费）**：task-inventory（周概览·给 CEO/COS 看）/ todo-list（日清单·给 BOD 派工看）。
**口径判**：**视图与真源冲突→以真源为准**（charter>周平面>树>视图）；视图禁双写状态（状态只在 charter 收口账/树 closeout）。

## §四之五 · 对账键实际形态（三者↔主账 LG 挂账↔树协议）

| 键 | 实际形态 | 强制？ |
|---|---|---|
| **charter↔树** | 树 `tree-op.parent_charter` 字段载任务书名（本席两棵树均如此）+ 树目录名含日期 | ✓ 有（树侧强制） |
| **charter↔主账（LG 挂账台账）** | 挂账条目（台账 row 号）·**销账必附树指针**（既有纪律）·charter ID 在台账证据列 | ✓ 有（销账侧强制） |
| **task-inventory↔charter** | **无强制键**（行只写标题/ID 习惯形·无 `charter_ref` 列） | ✗ **缺口**（应加列） |
| **todo-list↔task-inventory** | **无对账键**（历史复制形·无来源周/派生标识） | ✗ **缺口**（应加派生标识或停用） |
| **树↔台账** | 销账附树指针（trees/<id>/） | ✓ 有 |

**判**：链条已强制的两节=**charter↔树↔台账**（执行主链闭环）；**视图两节（inventory/todo）零强制键**——这正是 §一/§二 所述「视图脱节」的机械根因：**没键就没法对账·没对账就靠人记**。

## §五 · 使用依据

本席面实勘：W49 task-inventory-20261130.md（46 行·补建）·W49 todo-list-20261123.md（28 行·与 W48 逐字节同）·charter 链（TC json+签批+挂载）·树协议（tree-op/closeout）·迁移器族修卷（migration-must-migrate-families.md）。

—— COO 小营（m-coo）·落款 2026-12-05T15:31:51+0800
