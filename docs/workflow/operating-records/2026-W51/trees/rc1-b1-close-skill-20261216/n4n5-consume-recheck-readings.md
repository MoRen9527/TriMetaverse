# n4+n5 消解读数卷·consumed 互斥/notify 双拒形/recheck 全量（rc1-B1 树·零码面触）

- 树: rc1-b1-close-skill-20261216·charter: rc1-B1·节点: n4-partial-interlock+n5-recheck（勘定结论=消读形·COO 连跑裁 11:35 承）
- 落卷时点锚=git commit 时戳（D-47）

## n4 消读（joint partial 禁发/consumed 互斥/D-91/notify 面）

- **joint partial 禁发**（cfo-4·dp018 item#7 L426-436）：joint 未生成/不完整→run_state=partial+禁发 ✓ 已落——rc.1 消读：cfo-72/75（closure 假闭合族）闭位=dp018 两段式
- **consumed 互斥**（cto-10·L490-516）：报告形已落（items_consumed_vs_ledger=mismatch/consistent 显式标注不静默+三计数同源 cfo-2 对表 L499-514）——**拒形升级=超映射语义候裁如实注**（映射表「互斥」=检测冲突语义已闭·机械拒形=行为变更候 COO/CTO 裁·本笔零擅动）
- **D-91 落证**（cfo-5）：round_count 生成 L1290-1293 ✓+approval_link（chain-journal approval_chain 回链）L1405 ✓
- **notify 双拒形**（G4·notify_done.py L73-88）：to 空=notify_empty_recipient（P4 断言 1）+partial=skipped_partial（P4 断言 2）✓ 已落（12-07 kickoff 批）——rc.1 消读：cos-1（to/cc 空却 sent）闭位=P4-1·cho-60（partial 仍发空收件）闭位=P4-2·cos-0（迁移落点与 handoff 收据同源回填）闭位=handoff_items=_build_handoff L562+closure_chain.handoff receipt_ref L1367-1373
- rc.1 逐条消读：coo-11/16/18/20（upgrade_ledger 消费面）→cto-10 报告形+cfo-2 三计数闭·cho-54/58/62/66/67（三绑/时点族）→n3 两 gate（9ca5ee1）+三绑五字段闭·cpo-41→P4 断言族闭

## n5 消读（recheck 全量/64hex/run_id/排除 close 语义）

- **evidence_hashes 扩全卷**（cho-8/cos-4G5·L1294-1320）：run dir 全 JSON 件逐件 sha256_16+sha256（64hex·coo-6）+size+run_id_match+evidence_ref ✓
- **recheck 全量复算**（cfo-3·L1321-1344）：逐件重算对表+missing/mismatch 清单+size 同比（P5 扩）✓——rc.1 消读：cos-5/coo-15/16（仅查 2 件）闭位=全卷逐件形·cao-26/cho-56/63（size 13575≠14187 失真）闭位=size 同比+破环排除·cpo-36/37（哈希面）闭位=64hex+evidence_ref
- **排除 close 语义勘正**（映射表「recheck 排除 close」缺陷正解）：现役排除面=close.json 破环正当项（P1① 去字段破环定义——自哈希不入自卷·终写后 _post_close_evidence_audit 含 self 复算 L792-806 fail-closed）——**排除语义已勘正**（非「排除 close 漏检」·破环+终写后含 self 复算=闭环）
- rc.1 消读总判：G5 行复现证据列全条闭（码面对表）·四面读数复验（close/score/recheck/notify）=码面闭位齐·活体复跑=候下轮 run 窗（同维不涨归因条款照映射表 §三）

## 触面如实注

- n4/n5 本两节点**零码面触**（勘定结论=消读形·COO 11:35 裁承）——码面触=n3 一笔（9ca5ee1 两 gate）+n6 白盒件候
- consumed 拒形升级候裁+三绑源侧（preflight/plan 域）B1 范围外链知会——两候裁/知会项入毕报

## 使用依据

- n1-recon-readings.md·close_skill_spawn.py/notify_done.py 现役活体读数（HEAD 4728b92 面）·映射表 G1/G4/G5 行·COO 连跑裁 11:35
