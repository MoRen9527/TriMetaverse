# IPD stage1→10 全链实通试跑记录（FSD 主+STE 读数面·树 20261205-ipd-stage-machine-v0 / ipd510-3）

- sourceOfTruth: 本件（trees/20261205-ipd-stage-machine-v0/stage1-10-run-log.md）
- syncMode: write-time
- lastSyncedAt: 2026-12-05T08:58:41Z（写前现查）
- 令源: COS 16:58（STE ipd510-2 PASS 26/26→ipd510-3 开干）

## 试跑读数（全链 PASS）

**负形（拒）**：
1. 跳段 1→3 = **stage_jump_rejected**（只允许 2）✓
2. 倒退 1→0 = **stage_jump_rejected**（只允许 2）✓

**正形（2..10 顺序穿行·每段门断言→核签→推进）**：

| 段 | 断言数 | 核签 | 结果 |
|---|---|---|---|
| 2 INTELLIGENCE | 2 | CTO | ok |
| 3 DESIGNING | 4 | CTO | ok（九面+codegraph+doc） |
| 4 CODING | 5 | FSD | ok（链在跑+build 六族+单测+分支） |
| 5 VERIFY | 4 | STE | ok |
| 6 REDTEAM | 2 | 裁判席 | ok（critical=0） |
| 7 QA | 2 | QA 席 | ok（86≥80） |
| 8 DEPLOYMENT | 3 | SDE | ok（tag+资产+SLO 观测启动） |
| 9 ASSURANCE | 3 | 运行席 | ok（窗内 check） |
| 10 DELIVERY | 3 | CEO-COS | ok（回执 1-9 齐） |

**终态**：final_stage=**10**·journal **29 行**·**六字段超集齐**（ts/stage_from/stage_to/assertions/signer/artifacts_ref 逐行全中）。

## 命令形（可复现）

init → 负形 advance(3)/(0) 各拒 → advance 2..10（assertions=run_stage_asserters(段, ctx) 生成·signer 按段席）→ status=10。

## 注

- 试跑目录=本机 temp（状态机可重置·零副作用）
- STE 读数面=其件 67067b847 卷链（26/26+43/43）；本卷=全链端到端面
- 候 CTO 门禁→COS 验收（树 c42066747 第三件收口）
