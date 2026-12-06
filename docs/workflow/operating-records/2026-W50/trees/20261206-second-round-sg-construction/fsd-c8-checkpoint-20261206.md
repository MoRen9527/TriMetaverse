# C8 checkpoint·version_tier_gate+nextStateTransition 两轴分离落码毕（r-duty-fsd 主刀）

- 执行: r-duty-fsd（sg·第二轮 IPD 主码席）；令面=C8 先行派工单（tree-op 85ef37440·authorization 核毕）+任务书 v1.4（703dd9990·CEO 批 3382n282）+CTO 勘正卷 a5fe2a86b（替 1b ec8686e0f 档值表）
- 交付锚: **TriRMC dev 7466f3c**（推 sg bare 160dcda..7466f3c ✓·ls-remote 对表 ✓·单笔 revert 一键形）
- 现查: **2026-12-06T13:54Z 起**（D-47）

## 一 · 两轴分离落地读数（对表勘正卷修正形表）

| 轴 | 落地面 |
| --- | --- |
| 版本层轴（R→P→prod） | **不在此改动面**——version_tier_gate 四断门（assert_version_tier：门一 stable_count_ok/mock_zero_real_cost/ceo_approval/version_form_ok；门二 qualified_run/ceo_review/verify_pass/version_form_ok）=**1c32b8d 正式门已落 dev**（祖先链实锚 ✓）·四断**不含分**（R 层 mock 分不作晋级依据·P 层「合格 run」=真跑出分〔score 类〕非 A/B 门槛）·C8 零重复铸 |
| 运行态轴（flag debug→test→prod） | nextStateTransition debug→test 门槛 95→**双>70**（真跑联审「账面可信线」·仅真跑分·mock 参考分不作晋级依据=CEO 红线照守）；test→prod 双>95 照旧 |

## 二 · 改动面（最小侵入·单一函数）

- `nextStateTransition` debug→test 边：95→双>70（注释载两轴分离定形+勘正卷锚+CEO 批确认）
- **撤面核录（如实）**：dev 50／rc 85／tier 档值表**不在本检出码面**（1b v1.0.0 旧形未落 dev——零删需求实锚·grep 全 src 零命中 version_tier_gate/tier 档）
- 白盒 +1（DP-C8 六断言：正路径双>70/边界 70 不含/mock 双 50 零转〔CEO 红线〕/单侧未达/test→prod 照旧/prod 单侧未达）——round_runner **80/80 绿**（含既有 S7 五案/rollback_wiring 六案全兼容零改）

## 三 · 依赖序与验收面

- version_tier_gate 模块=1c32b8d 已在 dev（C8 依赖面**零新施工**·四断正形现役）——C2「读 C8 运行态门槛（flag 态 70/95）」输入面即此
- 负路径案：双<70 零转/单侧未达零转/边界 70 不含（>70 严）——**拒因面=未达线非 mock 依据**（负路径案必过照令）
- **门槛值变更（95→70）候 CEO 确认**=任务书 v1.4 已载 CEO 批 3382n282 确认 ✓（任务书正身承录·零悬置）

## 四 · 使用依据

任务书 v1.4（cos-second-round-construction-charter-20261206.md·703dd9990·CEO 批 3382n282）；CTO 勘正卷 a5fe2a86b（1b v1.1.0 两轴分离修正形）；C8 派工单（cos-派工单-C8先行-20261206.md）；PRD 卷 P8 断言源（索引形）；TriRMC 7466f3c diff
