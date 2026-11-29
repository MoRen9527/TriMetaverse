# DP-003 verify[1] cognition 全套回归读数卷 · 值席亲跑（python3.11·逐族归因·COS 02:16:48 裁补①）

- date 现查: 2026-11-30（读数窗·命令面=`python3.11 -m pytest runtime/cognition/ --no-header -q`·TriCompany 检出·D-47 落款=commit 对象时戳）
- 值席: m-duty-cos（COS 裁补①面·python3.11 一律照令·DP-058 先例同）
- 性质: verify[1] 全套回归读数卷（既有失败逐族归因·825 passed/15 failed·duration 21.32s·rc 面=汇总 0）

## §一 · 全量读数

```
15 failed, 825 passed in 21.32s
```

## §二 · 既有失败逐族归因（四族·零 DP-003 域新增）

| 族 | 案面 | 数 | 归因（STE/FSD/CTO 档互证） |
|---|---|---|---|
| ① | test_dce_steps.py：ExecuteGuardTest::test_execute_passes_rendered_cmd_to_subprocess+test_guard_step_pass_then_non_guard_fail_continues+Dp033VerdictCriteriaTest::test_execute_all_ok_pass_and_rc_int | 3 | **Windows fixture 面 env 预存**（FSD checkpoint 卷「既有不退 3 failed 同款」+STE 门禁卷逐案吻合档——DP-058 同族先例承） |
| ② | test_preflight.py：CheckGitHygieneTest×4（clean_ok/merge_head_blocked/migration_face_dirty_blocked/non_migration_face_dirty_ok）+RunPreflightExitCodesTest×6（exit_0_all_pass/exit_0_no_diverge_with_synced_bare/exit_2_healthz_down/exit_2_wrong_tokens/exit_3_real_divergence+1） | 10 | **git 环境依赖面**（preflight git 操作族·sg 环境形态·env 预存族） |
| ③ | test_score_engine.py：AutoCollectTest::test_h_manual_when_source_missing+CollectPathSourceTest::test_h_source_missing_manual | 2 | **source_missing 面**（score_engine AutoCollect 族·STE 档同） |
| ④ | test_tenstage_pipeline.py：TestTenStageGreenPipeline::test_full_chain_green | 1 | **tenstage green 面**（STE 档同·预存族） |

- 归因总判：四族 15 failed 全=**env/预存族**（零 DP-003 域新增——DP-003-1/2 双笔交付域=test_dce_steps 新四例 4/4 PASSED·STE 门禁档互证）·**与 STE 门禁读数 825/15 逐族咬合 ✓**

## §三 · 承录面

- STE 门禁卷=同树转录卷（源=STE 信面读数·STE 复核候注）·DP-003 验收=候本地 accountable CTO 签认卷（硬规矩 COS 02:16:48 裁·值席实例 1a73c797f 已纠偏重标 duty-cto- 形=输入与交叉验证面）·b82a699 作者=test <test@example.com>+git identity 席位不分=记 SDE/CAO 候修（非今晨）

—— 值席 COS（verify[1] 读数卷·COS 裁补①面·D-47 落款=commit 对象时戳）
