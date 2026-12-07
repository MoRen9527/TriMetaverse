# C5/C10 checkpoint·round_runner 六面+chain_runner retry/tri-source/派发卷+v1.5 消费戳后移毕（r-duty-fsd 主刀）

- 执行: r-duty-fsd（sg·第二轮 IPD 主码席）；令面=C5/C10 派工 kickoff（m-duty-cos 补发·树 85ef37440 线）+任务书 v1.4 C5/C10 行+v1.5 增补（CTO 2026-12-07 裁修向·周拍 shift-W49-20261206T155001Z 实锚）+PRD 卷 P7（审批链/D-91 面）/P9（retry 字段面）
- 交付锚: **TriRMC dev 1868dcc**（推 sg bare 7466f3c..1868dcc ✓·ls-remote 1868dccc7917 ✓·单笔 revert 一键形）+**TriCompany dev ae4bc13**（推 sg bare eca1e39..ae4bc13 ✓·v1.5 消费戳后移件）
- 现查: 2026-12-07T02:2x-03:0xZ（D-47）

## 一 · 门面读数

| 项 | 落地面 | 断言/拒因 |
| --- | --- | --- |
| C5① charter_hook 首份成束分判 | 判据=**同 run_id 已有 charter 才 skip**（charter-skip.json 零计）——首份照产不受批态影响；--re-verify 只 skip 第二份（approved 绕过幂等守卫的重入形=新门拦） | charter_skip_second 留痕（existing 计数） |
| C5② run_state 单源 | runStateTriSource（close 权威/manifest/notify 三账同源判·succeeded→ok 归一·缺席=skipped 合法形） | run_state_tri_source_divergent 具名 |
| C5③ retry_seq/retry_of/failure_class | round_fail（loop 侧·classifyRoundFailure 五级：partial/门拒/候裁/超时/段败）+stage_fail/gate_fail（chain 侧·retry_seq=prior 计数+1） | P9 断言面·拒因具名 |
| C5④ 审批链事件落 chain-journal | **真缺陷修**：approval_chain 原读点在 redirect 写前=preflight.json 未落=事件恒缺（P7 断言生产必落空·白盒捕获）——移至落卷后；+mountAndDispatch approval_chain_signed（签批落地形） | chain-journal 含 approval 事件（P7 断言复活） |
| C5⑤ D-91 marker 落证 | chain_start/chain_end 携带=既有面复核确认（d816de1 谱系·零新增实锚·白盒正案钉） | 白盒 start/end 两携断言 |
| C5⑥ runner-state 归零（前置⑧） | resetRunnerState（熔断/续跑/连败/施工回退/进化计数/pending 转态/消费戳 ref 归零；**round_count 统计域永不重置**（A 件）·pending_charter_ref 候裁件保全）+runLoop wire（reset_runner_state 一次性·用毕清键）·独立 queue-root=io 注入面既有 | runner_state_reset journal（zeroed/round_count_kept） |
| C10① chain_end 补 retry/failure_class | chain_end 载 run_state_tri_source+retry_seq/retry_of/failure_class（与 C5 run_state 同源） | 白盒绿案（retry_seq=0/failure_class=null）+divergent 案 |
| C10② ipd_bridge_signal 派发面 | run_dir/ipd-bridge-signal.json 消费卷（contract v0.2·bridge 五信号+tri-source+retry 面·落卷败零阻断） | 白盒派发卷断言 |
| **v1.5 消费戳后移**（TC preflight） | check_ceo_ruling 只判+挂 pending_consumption（dry_run 探针只读面不变）·run_preflight 收口位 **exit_code==0 全断言绿才落戳**；任一断言红=不落（候裁件保全·下窗复用）·落戳失败=保守拦改判 exit 4（原形同语义） | consumption 载荷（deferred_to/committed/preserved_reason） |

## 二 · 白盒读数（负路径案）

- **TriRMC c5-c10-gates.test.ts 16/16 绿**：tri-source 三案（归一绿/divergent 具名/权威缺根拒）/classifyRoundFailure 六判/resetRunnerState 两案（归零+round_count 保持+候裁件保全+one-shot 清键）/round_fail 两案（retry_seq/failure_class 具名+resume retry_of 形）/charter 分判两案（approved 重入拦+零 charter 照产）/chain 侧五案（dce rc=3 halt_pending_ruling 具名/chain_end tri 绿/divergent/派发卷/approval_chain 事件+D-91 双携）
- **fade001 全族 198 绿+案G 1 红**（rollback_wiring HEAD 基线同款·stash 实锚零外溢）；round_runner 80/80·chain_runner 31/31·charter_generator 23/23
- **TC preflight**：V15RulingConsumptionDeferralTest 3 例（全绿落戳 committed_after 锚/**负路径案 supply 红=戳不落件保全**/pending 溯源）+Dp030 校准 1 例（函数内零落戳=后移语义·期望校正留痕）——preflight 红单 10=HEAD 基线清单逐条全等（stash 对照）零外溢
- tsc：TriRMC 本席零新增（基线 8 错预存实锚）

## 三 · 技术债与候裁面（如实）

1. **C5④ 真缺陷修系白盒捕获**（原读点序=P7 断言自 rc.1 起生产从未落过 approval_chain 事件）——修序后 rc.2 真跑首拍即复活该断言
2. retry_seq 语义=本 run journal 内同段/同轮 prior 计数（跨 run 链=resume-stage-N ref 形）——跨 run retry 谱（父 run id 传递）零现役参数面·候 CTO 判域
3. C5① 分判门与 DP-021 达标轮 grade-skip 并存（grade-skip=无 charter 产生·本门=有 charter 防重复）——两门语义正交零冲突
4. node_modules 本席 npm install 补装（TriRMC 检出缺依赖·120 包·package-lock 面零变更）
5. dce rc=3 候裁形 stub 链=早停路径（chain_end 缺席=原形语义·候裁链终态随 C6 件对表）

## 四 · 使用依据

C5/C10 派工 kickoff（补发形·m-duty-cos）+任务书 v1.4 C5/C10 行+v1.5 增补注记+PRD 卷 P7/P9+round_runner/chain_runner/preflight diff+五测试文件读数+stash 基线对照
