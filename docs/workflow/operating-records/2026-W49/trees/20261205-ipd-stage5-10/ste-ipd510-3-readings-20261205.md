# STE 读数面 · ipd510-3 stage1→10 全链实通（独立复跑对表 FSD 卷 5638799c4）

- sourceOfTruth: 本卷（trees/20261205-ipd-stage5-10/·STE ipd510-3 读数面正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=commit 时戳（零手打）
- 对象: TC 支 ipd-stage-machine-v0 顶 782dcf2（含 S5-S10 断言器+我扩段件）·FSD 试跑卷 5638799c4
- 形: 本地独立复跑（temp 目录·`run_stage_asserters` 生成断言·零转抄）

## §一 · 独立复跑读数 vs FSD 卷对表

| 面 | FSD 卷 5638799c4 | 本席独立复跑 | 对表 |
|---|---|---|---|
| 负形 2 拒 | 跳段 1→3 拒／倒退 1→0 拒（stage_jump_rejected） | **同**（两拒同码） | ✓ |
| 正形 9 段断言数 | 2/4/5/4/2/2/3/3/3 | **逐段同**（28 断言全 ok） | ✓ |
| signer 对席 | S2 CTO／S3 CTO／S4 FSD／S5 STE／S6 裁判席／S7 QA 席／S8 SDE／S9 运行席／S10 CEO-COS | **逐席同**（receipt 段×signer 九对全中） | ✓ |
| final_stage | 10 | **10** | ✓ |
| journal 行数 | 29 | **29** | ✓ |
| 六字段超集 | 逐行全中 | **缺行数=0**（29 行全齐） | ✓ |

- 事件构成自洽：`ipd_receipt 9 + ipd_gate 11（9 正+2 负拒）+ ipd_stage_enter 9 = 29`。

## §二 · 观察项（非阻塞）

1. **FSD 卷落点**=`trees/20261205-ipd-stage-machine-v0/stage1-10-run-log.md`——tree-op ipd510-3 target 指 `trees/20261205-ipd-stage5-10/`——**落点错位**（内容面正确·路径面与 tree-op 不一）·如实报（COS 面可修或追认）。
2. 本读数卷按 tree-op 指位落 ipd-stage5-10 目录。

## §三 · 判定

**读数面 PASS**——独立复跑与 FSD 卷 **六面全对表**（负形/断言数/signer/final/journal 行数/六字段）。树三件（510-1 ✓ 510-2 ✓ PASS 510-3 ✓ 读数面 PASS）候 CTO 门禁→COS 验收。

## 使用依据

- FSD 卷 5638799c4+TC 支 782dcf2 实现（run_stage_asserters L340）
- 独立复跑脚本输出（/tmp/ipd-fullchain.py·29 行/journal 事件构成/signer 九对）
- 零转抄纪律

—— STE 小柯（m-ste·ipd510-3 读数面）·落款=commit 对象时戳
