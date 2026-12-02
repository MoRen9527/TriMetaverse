# cho-0 交付·OP 四表并集化（OP 侧可做部分·sg 侧候数据面）

- sourceOfTruth: 本卷（2026-W49/trees/20261202-dp021-charter-m-cho/cho0-delivery-20261202.md）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令锚: 树令 20261202-dp021-charter-m-cho（SLA 2026-12-03T12:00+0800·16 条）·派工令 167ebf8c7
- 写前现查: 2026-12-02 22:33 +0800

## §一 · cho-0 实勘（OP 侧·两处真发现）

1. **W49 OP 缺 `topLevelSupplement` 键**（W48 OP 有 9 项载體+conveneDir+missing_declared·W49 无）——**隔周断档**：W48 由 CPO 11-23 补铸的四表载體在 W49 未承接。本席供料件即补件提案（8 项实盘+conveneDir）。
2. **activeTrees 现势=1**（`dp058-adoption-wiring-20261129`）——卡面「activeTrees 18」系 resume48 时点 plan 面计数·非当前 OP 值（期差如实注·勿混）。
3. **根实盘 8 件**：OP json／OP unresolved／cfo-quota-daily-w49／company-demand-pool／daily-progress／scoring-ledger-w49／task-inventory-20261130／todo-list-20261123（+convene/ 目录）。

## §二 · 供料件（COS 收口应用·patch 形）

`cho0-op-union-20261202.json`（同目录）：
- `proposed_topLevelSupplement`：supplementedAt/authority/items(8)/conveneDir/missing_declared/note——可直接并入 W49 OP；
- `assert_script`：卡面 verify 的并集断言形（set(activeTrees)∪set(topLevelSupplement.items) == plan counts 三集合·差集空）；
- `followup`：①sg 侧 plan.json 落笔候数据面/值席 ②**W50 OP 生成时须带 topLevelSupplement**（防再断档·候 COS/COO 采纳——与本席「卡面生成即带 completed_at」同族建议）。

## §三 · 剩余面

- **sg 侧 plan.json 落笔**（target=R-HY·本机不可达）：候数据面导出或值席执行——**非本席 ETA·如实报**；
- D 族改 W49 名+2 trees md 补主责：随 sg 侧数据面同窗落。

## §四 · 四硬项（cho-0 可做部分）

1. **changed_files**：新增 2 件（本卷+并集 json·树目录内）；零代码零既有件改动。
2. **self_test**：并集清单对 W49 根实盘 8 件逐件核（os.listdir 直读）；activeTrees 实值 1；断言脚本形与卡面 verify 对齐（未跑 plan 侧=R-HY 不可达·如实）。
3. **git 状态**：两件 commit+推 sg（D-94 五步形·卷末锚）。
4. **impact_scope**：供料级（OP 补件提案+断言形）；运行面零影响。

## 使用依据

- 树 tree-op.json（16 条实读）·W49 OP 实读（activeTrees=1/topLevelSupplement ABSENT）·W48 OP 实读（9 项载體对照）
- 卡面 cho-0 verify·派工令 167ebf8c7·D-94 五步形

—— CHO 小源（m-cho）·写前现查 2026-12-02 22:33 +0800（date 现查原值·D-47 正形）
