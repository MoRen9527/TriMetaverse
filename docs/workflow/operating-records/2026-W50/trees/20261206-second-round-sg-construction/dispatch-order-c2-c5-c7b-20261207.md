# 派工令·C2/C5/C7b 三件（第二轮 IPD 施工·补派第二波）

- sourceOfTruth: 本卷（COO 派工令·交 COS 投递 sg 值班 COS·树协议拾取）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源链: 任务书 v2.1（a6b749565 十二件）→ sg 施工树 20261206-second-round-sg-construction（85ef37440 拆/2838e176e 节点账/1a85ac18c 十点十七刷）→ COS 巡检断点实锚（C2/C5/C7b 可即派面）→ 本令

## 令一 · C2（score 双件）

- **条目**：`score_engine.py`+`score_rubric.py`（score/score-skill 同源对表·ab_columns 每席 a/b 必填 null=fail·**seven_seats 实到**〔本 run 真实 opinions 件计数派生·禁 prev-borrow 记 ok〕·两轴分立·refresh_log 终值同源）
- **owner**：r-duty-fsd（sg）
- **依赖**：C8 已毕（7466f3c）✓ → **即派**
- **verify**：断言原文=PRD 卷 P2+CTO 归并清单·负路径案必过（a/b 缺=null fail·seven_seats 不足=拒·prev-borrow=拒）
- **回执形**：TC sg dev 落卷→commit→COS 回执（树 node-status 改 in_progress/done）

## 令二 · C5（round_runner）

- **条目**：TriRMC `round_runner.ts`（charter_hook 首份成束分判〔首份照产·`--re-verify` 只 skip 第二份·判据=同 run_id 已有 charter〕·run_state 单源〔manifest/close/notify 三账同源〕·retry_seq/retry_of/failure_class）
- **owner**：r-duty-fsd（sg）
- **依赖**：C1 已毕 ✓ → **即派**
- **verify**：断言原文=PRD 卷 P5+归并清单·负路径案必过（第二份重产=拒·三账不同源=拒）
- **回执形**：同上；**C5 毕即放行 C10/C6**（COS 台账盯候件解锁）

## 令三 · C7b（router 3333 守护化）

- **条目**：TriModel router 3333 systemd unit 化（StartLimit 120/5+EnvironmentFile+cwd 照原 `/srv/fleet/TriModel`+三面勘照）
- **owner**：**m-sde**（运维件·本地 SDE 线·非 sg FSD 队列）
- **依赖**：无（即时）·**与前置⑨供给绿同窗**（C7c 已 GREEN·同机同面合做）
- **verify**：unit 化后 router 3333 常驻（Restart+StartLimit 生效）·EnvironmentFile 载入·cwd 照原·三面勘读数落卷+回滚形在册（unit 禁用回原起法）
- **回执形**：读数落卷→COS 回执

## 投递与催办

- **投递**：COS↔m-duty-cos 互备通道（跨面交互正形）·投 sg 值班 COS+唤醒值席拾取
- **催办锚**：三令落卷 commit（node-status 改 dispatched→in_progress）
- **后续解锁**：C5 毕→C10/C6 派工令即出（本席随段核派工令在途·节点账 dispatched 即在途）；C9 队尾候 C5/C10
- **rc.2 点火门**：供给绿（C7c GREEN✓=前置⑨已绿）∧C9 落码（候）∧CEO 批（候）

—— COO 小营（m-coo）·落款 2026-12-07T10:18:18+0800
