# 树收口·第二轮 IPD sg 施工树（20261206-second-round-sg-construction）

- sourceOfTruth: 本卷（树 20261206-second-round-sg-construction 收口记录·COO 收口票）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源链: CEO 批任务书 v1.4→v1.7（3382n282 等）→ COO 拆树 85ef37440 → 五波派工令（C1/C3/C4·C2/C5/C7b·C6/C9）→ COS 投递 sg 值班 COS → sg 值席施工 → 本卷

## §一 · done 对表（11/11 全 done）

| 条目 | 证据 | 形 |
|---|---|---|
| C8 两轴分离落码 | TriRMC 7466f3c·白盒 80/80 | done |
| C2 score 双件 | 3d48199+checkpoint 1e051539a | done |
| C1 close_skill | sg dev（r-duty-fsd 主刀） | done |
| C3 joint_review | sg dev 同批 | done |
| C4 plan_enricher+dce | eca1e39ac 08:58 | done |
| C7 overlay 配置件 | SDE 双轨演练一次过（三层新知识六落件） | done |
| C7b router 3333 守护化 | 5fc870b91 两面账（四项全过+供给绿复验零伤） | done |
| C5 round_runner | TriRMC 1868dcc+TC ae4bc13（白盒 16/16·C5④ 顺手修真缺陷 approval_chain 事件生产从未落·白盒捕获） | done |
| C10 chain_runner | 同批（与 C5 run_state 同源） | done |
| C6 cost_preauth | TC 72c109a（三面修+接线入链·**TC 真缺陷修：cap_exceeded 原永不触发**） | done |
| C9 完美迁移六面 | TC 7fa164f（M2–M7 毕+M1 零触·白盒全绿零外溢） | done |

## §二 · COO 收口票（门禁形照 CTO 会签：读 sg 卷核可复算锚+随机抽验一件·不复跑全量）

**随机抽验一件=C9（队尾·最重面）**，本席独立四读（读码断言+独立跑·非转抄）：
1. **skip 段与留痕在码**：`already_exists→skipped` summary+`migration-pre-snapshot.json` skip 段（{skipped,week,at}）+chain-journal `weekly_plane_skip` 一行（码 L166-168/L302-306/L440-456 亲读）
2. **pre-image 独立目录+单命令回滚在码**：`_pre_image_dir`=<to_week>/.migration-pre-image/（L296-320）·`rollback_weekly_plane`+CLI subparser `rollback`（L341-343/L633-634·与 CTO 定形逐字对）
3. **C6 cap_cny 在码**：close_skill_spawn L141-205（cap_exceeded 真触发修+坏形具名 cap_field_mismatch）
4. **独立跑**：`py -3.12 -m pytest runtime/cognition/test_weekly_plane_shift.py -q` → **16 passed in 0.24s**（本机独立跑·非 sg 转抄读数）
**可复算锚核**：TC sg 顶 7fa164fce（10:51:26）·C6=72c109a·C9=7fa164f·commit 链 hash 级可复算 ✓
**判**：抽验件四读全过·可复算锚齐 → **收口票=签出**。

## §三 · 树现势

- **done 11/11**（C1–C10+C7b）·dispensed_items=[]（十件全码面）·节点账 node-status.jsonl 全 done
- FUZZY-TS 闸有效实录 1 笔（值席模糊注被拦·现查重落·台账 2411）
- 断点两段如实档（续派第一段 00:16/第二段 10:16·节点账补建 2838e176e·处置即补派 6af68b5af/d1dda95a1）

## §四 · rc.2 点火门三前置（对表·候齐呈批）

| 前置 | 现势 |
|---|---|
| 供给绿（前置⑨） | ✓（C7c GREEN·C7b 复验零伤） |
| spawn model 实证（点火前探针） | 候（CTO 面·maxTurns=1 探针 loop_end=done ∧ delta_len>0） |
| CFO 预授权件 | 候（CFO·cap_cny 预授权） |
| CEO 批 | 候（点火=CEO 保留） |

### §四之二 · rc.2 点火链 checklist 九项（原八项+CTO 令增步·CTO 三件判 2418）

1. 供给绿（⑨·C7c/C7b 复验零伤）✓
2. spawn model 实证（点火前探针·maxTurns=1 → loop_end=done ∧ delta_len>0）——候
3. CFO 预授权件（cap_cny）——候
4. **★setFlag test（CTO 令增步·防漏闸）：SDE/值席 setFlag test 明列 checklist 一步——点火闸 test 态才闸认（机制本意）·漏 setFlag→闸不活→preauth 不验=假跑**
5. 树收口票 ✓（本卷 §二）
6. 树全清 ✓（11/11）
7. C9 验收双跑（rc.2 首收敛+12-13 周拍两次全绿）——rc.2 后续面
8. 版本差并线（9 笔 diff 对表·CTO 对表单→COS 排窗〔域径裁〕→FSD 并线→CTO 复核）——候单挂账
9. CEO 批（点火=CEO 保留）——候

## §五 · ADR

- **ADR-1（状态=树收口）**：11/11 全 done·COO 收口票签出（抽验 C9 四读过）→余 rc.2 点火门三前置。
- **ADR-2（沿革）**：12-06 拆树（85ef37440）→续派断点两段如实档（00:16/10:16·节点账 2838e176e）→五波派工（3ec8d70a0 首波 COS/6af68b5af 补派/d1dda95a1 收尾）→sg 值席施工（C8 7466f3c 起·C9 7fa164f 止）→COS 归账 1c5f7117e（台账 2417）→本卷收口（10:57）。

—— COO 小营（m-coo）·落款 2026-12-07T10:58:10+0800
