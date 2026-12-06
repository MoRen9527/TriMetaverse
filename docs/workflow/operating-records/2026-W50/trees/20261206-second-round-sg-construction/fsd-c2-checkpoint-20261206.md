# C2 checkpoint·P2/P3 fail-closed 门落码毕（r-duty-fsd 主刀·C8 放行后续）

- 执行: r-duty-fsd（sg·第二轮 IPD 主码席）；令面=C2 树协议件（tree-op 85ef37440·C8 放行）·判据源=PRD 卷 P2/P3+归并清单
- 交付锚: **TriCompany dev 3d48199**（推 sg bare 6df28c3..3d48199 ✓·ls-remote 对表·单笔 revert 一键形）
- 现查: **2026-12-06T14:1xZ**（D-47）

## 一 · 门面读数（score_engine 判定面·run_score verdict 装配前）

| 门 | 拒因（具名） | 数据源 |
| --- | --- | --- |
| ①ab_columns 每席 a/b 必填 | ab_column_null:<seat>（逐席具名） | joint-review.json#ab_columns（卷缺席=非联审 run·门不判零造拒因） |
| ②seven_seats | prev_borrow_seats（prev 借记席=版本分层红线落码 P3②）/ degraded（七席降级=verdict≠pass P2） | close.json#seven_seats（close_skill_spawn 同键·卷缺席=门不判） |
| ③score/score-skill 双账 | dual_ledger_score:score=X/score-skill=Y（同源一账派生·两卷都在才判） | score.json+score-skill.json total 面 |

- 门面=模块级 _c2_p2_p3_gates 抽函数（可测形）·run_score verdict 装配前调用·**非零拒因传染 verdict=fail**（fail-closed）·out.p2_p3_gates 拒因具名全录（可查面）

## 二 · 白盒读数（DpC2P2P3GatesTest 六例）

全席齐零拒因/拒因具名到席（cto b null）/prev_borrow 拒/degraded 拒/dual_ledger 拒/卷缺席零造拒因——**6/6 绿**

## 三 · 既有不退与基线对照

- test_score_engine **90 tests：84 passed/2 failed**——2 fail=H 族两例（**sg dev 6df28c3 首见基线面 stash 双态同款实锚零因果**·与本门零交：H 面无 joint-review/close 卷涉）
- C8 运行态门槛输入面就绪：score 侧 verdict/total 面由本门 fail-closed 把守（flag 态 70/95 读面=TriRMC 7466f3c C8 落地面·score 消费对表随 C2 验收判读）

## 四 · 残面与链位

1. H 族两例=sg dev 新基线预存面（**候 CTO 复核窗判**：非本席域·如实报）
2. 树协议链位：C8 毕 ✓→**C2 毕 ✓**→C1/C3/C4 并行（候排工令面）→C5/C10→C6→C9
3. refresh_log.final==score.total 断言（P2⑤）=score_cli 面（refresh_log 装配位在 score_cli 非引擎）——候 CTO 判归属（score_cli 面=候令随附面）

## 五 · 使用依据

任务书 v1.4（703dd9990）C2 行；PRD 卷 P2/P3（拒因四件+seven_seats 断言形）；归并清单 C2 行；close_skill_spawn._check_seven_seats 同键实锚；score_engine 3d48199 diff
