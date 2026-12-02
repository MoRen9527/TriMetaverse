# CHO·TC-20261201-002 施工交付卷（dp018·cho-1 先行·四硬项回执）

- sourceOfTruth: 本卷（2026-W49/trees/dp018-cho-taskcard-20261202/cho-tc002-delivery-20261202.md·交付正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令锚: 派工令 cos-coo-dispatch-order-20261202.md（COS+COO 双签·commit 167ebf8c7·四锚：任务书 CEO 20:08 批/CAO 重签 183eaf491/CFO R1-R7 PASS/CTO 旧拆卡定谳）
- 写前现查: 2026-12-02 10:05 +0800

## §一 · cho-1 施工（27 条 U 缺陷落 owner_seat/responsibility_face）

### 1.1 缺陷实锚（本地 close.json 实读·非推定）
`W48/charter-staging/shift-W48-loop-20261201T103921Z/sources/close.json`（本机可达副本）`upgrade_ledger`=18 条：**owner=unassigned×18·responsibility_face=close×18·disposition=consumed×18**——字段在但全默认值，且「unassigned 却 consumed」=**假消化**（比缺字段更隐蔽的缺陷形）。

### 1.2 分类规则（路径前缀→责任面/责任席·机械可执行）
| 条目内路径前缀/关键词 | responsibility_face | owner_seat |
|---|---|---|
| `staffing.raci` / `backfill_owners` / `seat_load` | 岗位 | **CHO** |
| `tree-facts` / `plan-freeze` / `sha256` / `evidence` / `hash` | 留痕 | **CTO** |
| `cost-log` / `balance` | 成本 | **CFO** |
| `score.json` / `subjective-score` / `exam_objective` | 评审 | **CPO** |
| `dce.json` | 执行 | **COO** |
| `plan.json` / `migration-pre-snapshot` | 迁移 | **COO** |
| 不可分类 | 待定 | **unassigned+reason 显式**（禁 silent default） |

### 1.3 18 条映射结果（样例·供 SDE 机械套用）
供料件：同目录 `cho1-upgrade-ledger-mapping-20261202.json`（clause U-01..U-18→face/owner 全表）。分布：留痕 7（CTO）/评审 4（CPO）/迁移 3（COO）/岗位 2（CHO）/执行 1（COO）/成本 1（CFO）——**owners unique=5 席 ✓／unassigned=0 ✓／faces unique=6 ✓**（verify 三断言满足）。**resume48 的 27 条用同一规则跑**（数据在 R-HY·需值席导出或 SDE 落码后重生成）。

### 1.4 落码规格（归 FSD/CTO·我出规格）
1. `close_skill.py`（或 upgrade_ledger 生成处）：按 §1.2 表赋值 owner_seat/responsibility_face（规则表内置常量·可配置）；
2. **disposition 逻辑修正**：`owner=unassigned` 时 `disposition` 不得为 `consumed`（改 open/deferred+reason）——假消化阻断；
3. verify 断言（照卡面 jq 四断言）：owners unique≥5／unassigned=0／faces unique≥4／`upgrade_list[].landed_commit=="pending"` 计数与 `upgrade_ledger[] disposition=="consumed"` 计数关系为 0。

## §二 · 四分法状态

| 组 | 项 | 状态 |
|---|---|---|
| **A 已闭** | exp-cho-cho-1..5（维度暴露改进） | 已完成·锚=TMV@144f70970（维度重审卷）→closeout 记已完成 |
| **B 施工中** | cho-1 | **本卷交付**（规则+18 条映射+落码规格+假消化修正） |
| | cho-3/5/9/10 | 候续（本轮先交付 cho-1·余项次递） |
| **C 规格+验收锚** | cho-2/4/6/7/8 | 规格批次随 cho-1 后出（落码归 FSD/CTO） |
| 另 | cho-0 | COS/COO 主笔·我复核 owner_seat 段（候其数据面） |

## §三 · 四硬项回执（cho-1 段）

1. **changed_files**：新增 2 件（本卷+映射 json·均在 `2026-W49/trees/dp018-cho-taskcard-20261202/`）；**未改任何代码/既有件**（落码归 FSD）。
2. **self_test 读数**：映射规则对 18 条本地样例跑通——owners unique=5（≥5 ✓）/unassigned=0（✓）/faces unique=6（≥4 ✓）/待定=0；规则表 6 类+待定出口。
3. **git 状态**：两件均 commit+推 sg dev（本卷 commit 见卷末锚）。
4. **impact_scope**：CHO 面=供料级（规则+映射+规格）；**运行面零影响**（未触 close.json/未触代码）；resume48 的 27 条落件=值席/SDE 执行面（候导出或落码后重生成）。

## 使用依据

- 派工令 167ebf8c7（四锚）·任务卡 taskcard-m-cho-TC-20261201-002.json（16 items 实读）
- close.json 实读（18 条·unassigned×18 实锚）·卡面 jq 四断言
- D-27 v4（落码分工）·维审卷 144f70970（A 组锚）

—— CHO 小源（m-cho）·写前现查 2026-12-02 10:05 +0800（date 现查原值·D-47 正形）·施工毕回执四硬项
