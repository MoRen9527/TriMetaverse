# C3 checkpoint·joint prev 排 mock+refill 取真意见书+改进率门改形毕（r-duty-fsd 主刀·并行第二件）

- 执行: r-duty-fsd（sg·第二轮 IPD 主码席）；令面=C1/C3/C4 并行派工单+任务书 C3 行+PRD 卷 P3+preflight 0b3bd91 同形对照（git show 0b3bd91 实勘）
- 交付锚: **TriCompany dev b5d53f9**（推 sg bare 985a1eb..b5d53f9 ✓·ls-remote 对表 b5d53f993be9 ✓·单笔 revert 一键形）
- 现查: 2026-12-07T01:2xZ（D-47）

## 一 · 门面读数（P3 断言源）

| 项 | 落地面 | 拒因/留痕 |
| --- | --- | --- |
| P3① joint prev 排 mock 轮 | `_c3_is_mock_run`（devmock- 前缀+version-manifest.mock=true——**与 preflight 0b3bd91 同形**）三处排除：comparability prev 候选／refill prev 候选／score_engine 改进率 prev 候选 | mock_prev_skipped 留痕不静默（成功路径两 return 形+空缺省路径三形全载）；全 mock=prev_run None+note 具名 |
| P3③ refill.prev_run 禁指 devmock | `_c3_mock_refill_gate` 防御门（选择面排除后·refill 装配尾再判一道） | **mock_refill_source**（命中=prev_run/prev_total/ok/items 全归零·基线弃用） |
| P3② refill 基线取真意见书 | refill.baseline={source:"opinions.json", prev_run, ok, reason}——prev 真意见书件缺/不可解析=基线不可用如实注（零合成零静默） | baseline.ok=False+reason 具名 |
| C3④ 改进率门改形 | min_rate 缺省 **1.0→0.8**（恒红形废止=改进可表达·env IMPROVE_MIN_RATE 可覆不变）+threshold.note 同步 | below 判语义不变（repair_rate<阈值即 RED） |

- joint_review_trigger.py **零触点实锚**（全 264 行无 prev/refill/mock 面——改面收敛 loop spawn+score engine·checkpoint 如实载）

## 二 · 白盒读数（负路径案）

- **DpC3MockIsolationTest 4 例**（loop spawn）：判面三形（前缀/manifest.mock/真轮）/拒因具名（mock_refill_source 正反三形）/**mock prev mtime 更新仍禁入选**（real 入选+skipped 留痕）/全 mock prev_run None+注
- **DpC3ImprovementGateTest 6 例**（score engine）：mock prev 排除（checked False+注）vs 真轮对照（checked True delta 10）/0.8 缺省/repair 0.875≥0.8 达线（**1.0 恒红形下此态必红=改进不可表达的实证反差**）/0.75<0.8 仍红/env 0.7 覆后 0.75 达线
- 三测试文件 163 绿（H 族 2 红=HEAD 预存基线同款·零外溢）

## 三 · 既有不退与兼容面

- RepairRateTest 四例全兼容零改（1.0≥0.8 绿/0.667<0.8 红语义保持）；S2ImprovementBlockTest 全绿（env 显式设值形不受缺省改形影响）
- score_engine 改进率 prev 选择同步排 mock——C2 seven_seats 面（3d48199）零接触

## 四 · 技术债与候裁面（如实）

1. **0.8 缺省值=C3④「可表达改进」的实现取值**（任务书未定具体值——0.8=CEO 原「修复率 100% 门」档位下的可达形·env 可覆即运维可调；候 STE/CTO 复评认形）
2. refill 装配在 run() 主流程内（重函数）——门与判面全走模块级可测函数（_c3_is_mock_run/_c3_mock_refill_gate）·流程级 case 以判面函数全覆盖代行（e2e 候 rc.2 真跑）
3. `_c3_is_mock_run` 在 loop spawn 与 score_engine 双落（同形小函数）——**有意不抽公共件**（loop spawn import score_engine 成环·反向 import 不可行；preflight 0b3bd91 本形即内联先例）

## 五 · 使用依据

C1/C3/C4 并行派工单+任务书 C3 行+PRD 卷 P3 条目+preflight 0b3bd91 diff（git show 实勘·同形对照）+loop_joint_review_spawn/score_engine b5d53f9 diff+三测试文件读数
