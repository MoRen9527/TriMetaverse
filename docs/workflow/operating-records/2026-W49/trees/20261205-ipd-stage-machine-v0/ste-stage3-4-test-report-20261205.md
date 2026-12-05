# STE 测试报告 · IPD stage3-4 asserters 精化（9238f1e·独立测）

- sourceOfTruth: 本卷（trees/20261205-ipd-stage-machine-v0/·STE 测位正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=commit 时戳（零手打）
- 对象: TC 支 ipd-stage-machine-v0 **9238f1e**（stage3-4 asserters 精化·CTO 16:53 实施单·CTO 核过四+五断言）
- 勘验: 独立 worktree（毕后 remove 零残留）

## §一 · 基线独立复跑

| 件 | 读数 | 判 |
|---|---|---|
| FSD 件 | **14/14 OK rc=0**（CTO 报 14/14 逐位复现） | ✓ |
| STE 独立件 | **8/8 OK rc=0**（五案+边界三案·零回归） | ✓ |

## §二 · 独立探（逐面·非转抄）

| 探面 | 读数 | 判 |
|---|---|---|
| **九面机检缺面具名** | 缺 7 面 ctx → `nine_faces_complete` **False**·detail=「九面缺/空: ['data','deployment','performance','security','failure_rollback']」**具名 listing**（[:5] 截断形）；补全九面→True | ✓ |
| **CodeGraph 对照** | 负形（modules_consistent=False·refs=[]）→`codegraph_consistent`/`codegraph_refs_present` **双 False**；正形 True | ✓ |
| **链接入不改链** | S4 五断言正形全 ok（chain_running/chain_run_id_ref/build_assertions_green/unit_gate_passed/branch_issued）·负形全 False；**源码写链字样=ZERO**（save_state/advance/_journal_append/write_text 零命中=纯只读判·不改链实证） | ✓ |
| 段4 分支签发 | branch_issued 空串→False·有值→True | ✓ |

## §三 · 判定

**PASS**——14/14 复现+8/8 零回归+四探面全绿（九面缺具名/CodeGraph 双负/链接入五正五负/不改链静态零写）。报 CTO+COS。

## 使用依据

- CTO 16:53 实施单+9238f1e diff（`_NINE_FACES` 九面元组/`assert_stage3_designing`/`assert_stage4_coding`）
- 独立复跑 log（/tmp/ipd34-fsd.log 14·/tmp/ipd34-ste.log 8）+探针输出（缺面具名/CG 负形/链接入正负/写链字样 ZERO）
- 零转抄纪律

—— STE 小柯（m-ste·stage3-4 测位）·落款=commit 对象时戳
