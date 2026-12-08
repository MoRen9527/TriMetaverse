# stage5 VERIFY-INTEGRATION checkpoint·挂起卷（近停工窗 14:00·COS 令「advance 毕若近窗即挂」）

- 执行: m-fsd；令面=007 段门 4→5 advance 执行令（COS·双签齐）
- 现查: journal 实锚 ipd_stage_enter/receipt 4→5 @ 2026-12-08T04:14:17Z（=12:14:17+08·段机原值）

## 毕面（advance 实锚）

- 段机 4→5 过门毕：assertions 五件（judge3_zero_exception/r8_paths_1to5_attested/jobs_json_structure_face/path6_suspended_claim/cao_finalized_ok）·signer=CTO+COO 双签形·artifacts 四卷（R8 manifest 正身 ba4427a23+CPO 清单+COO 签认+判据3 真跑卷 fsd-stage4-judge3-run-20261208.md）
- 判据3 真跑读数卷随入（新件 26/26 零例外+watcher 定性+legacy 分面+候选 R6 语义发现候 CAO 定稿勘形）

## 挂起面（stage5 VERIFY-INTEGRATION 作业·候窗/候令）

1. VERIFY 段作业=集成验证/回归面（030 契约 verify 段形·GC-06 同族退出码）——具体验证范围候 CTO 段令（stage5 段作业单）
2. 判据5 入册锚=CAO 入册落位线（D-16 附录选型联动裁输入包·设计 §一 线3）
3. 判据1/2 生效周读数=候规则生效周（挂起形照凌晨班）
4. duty-runner 面=候 CTO 设计面勘正（R8 manifest 勘正②）

## 使用依据

COS advance 执行令（双签齐）；ipd-state.json（history_n=4·current_stage=5）；ipd-journal.jsonl（4→5 实锚原值）；fsd-stage4-judge3-run-20261208.md。

—— m-fsd（小全）·stage5 挂起承办
