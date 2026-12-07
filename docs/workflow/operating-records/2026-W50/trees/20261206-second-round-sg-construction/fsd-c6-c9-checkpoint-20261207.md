# C6/C9 checkpoint·cost_preauth 闸实装+周迁移完美六面毕（r-duty-fsd 主刀·收尾波令四令五）

- 执行: r-duty-fsd（sg·第二轮 IPD 主码席）；令面=C6/C9 并行派工 kickoff（C5/C10 毕解锁）+COO 收尾波令四令五+任务书 C6/C9 行+PRD 卷 P9/P10（CFO 口径定稿）+CTO c9580c83b（M1–M7）+COO 054936079 §七
- 交付锚: **TriRMC dev 1c6a732**（推 sg bare 1868dcc..1c6a732 ✓）+**TriCompany dev 72c109a（C6）+7fa164f（C9）**（推 sg bare ae4bc13..72c109a..7fa164f ✓·ls-remote 对表 ✓·单笔 revert 一键形）
- 现查: 2026-12-07T02:34-03:5xZ（D-47）

## 一 · C6 门面读数（P10 CFO 口径·字段名统一 cap_cny 已落）

| 项 | 落地面 | 拒因（具名） |
| --- | --- | --- |
| ②点火闸实装（TriRMC） | checkCostPreauth（sg dev 铸形·v12 线有形未并版本差如实标）：四态+cap 三面（坏形/>10 clamp 不可放大/run 累计）+version_tier=prerelease 必填+嵌套解包+mock 双免；runLoop **test 态才闸**（preauth 件=prerelease 面·debug 研发面零闸）·红=拒点火 fail-closed·回退锚 env FADE_COST_PREAUTH_GATE=0 | cost_preauth_missing/cost_preauth_expired/cost_preauth_run_id_mismatch/**cost_cap_exceeded**/cap_field_mismatch/preauth_version_tier_missing |
| ②TC 闸三面修 | assert_cost_preauth：**真缺陷修**（run 累计原读 cost_cny/cost·产线行写 delta_cny=累计恒 0=cap_exceeded 永不触发→三键序 delta_cny→cost_cny→cost）+version_tier 必填+cap 坏形/超硬具名 | 同上谱 |
| ③TC 断言接线 | preflight.py 新 cost_preauth 读数（**链段 1 断言位**·红=exit 2 止链零花费前置·「≤10 CNY 单次上限」码面强制落位）+mock 三免同形（FADE_MOCK/devmock- 前缀/version-manifest.mock） | cost_preauth_mock_skipped |
| ④①记账轨=P10①⑤ | 三 spawn writer（plan/score/close）autofill **sha16_of_key**=sha256(DEEPSEEK_API_KEY)[:16]（行含 stage/seat/sha16·缺 key=null unavailable 面） | P10⑤ sha256_16 全仓统一 |

- 版本差如实（工作接手规则）：checkCostPreauth=v12-sessionid-resolve 线有形（d76de17·四态注释但 cap 同未实装+**双线零接线零调用**实证）未并 sg dev——本席照 kickoff spec 于 sg dev 铸形（并线低冲突）；红面报已发 COS（同检出并发线事件·COS 裁 UU resolution 收口）

## 二 · C9 门面读数（M2–M7·M1 现绿零触）

| 面 | 落地面 | 负路径案 |
| --- | --- | --- |
| M2 幂等 skip 留痕 | 重入判（from retired+to previousWeekRef）→零重迁+migration-pre-snapshot.json skip 段 {skipped:already_exists,week,at}+chain-journal weekly_plane_skip | 重入零重迁实证（不重复追加）+**skip 段不可作回滚源**（legacy 态→pre_image_manifest_not_found 具名） |
| M3 pre-image+rollback | <to_week>/.migration-pre-image/（三件+manifest）+`weekly_plane.py rollback --to-week W49 --run-id <RID>` 单命令（逐件 sha256_16 验+rollback-record） | pre-image 篡改一字节=**pre_image_sha_mismatch** 拒 |
| M4 execution_diff 纳 .shift-ade | dce_steps._execution_diff ade_dir 参（.shift-ade/.prev 轮转面入 diff·P9 断言面） | ade 缺席=skip 注零阻断 |
| M5 快照带 run_id/dest_sha256 | manifest 逐件 dest_sha256_16+run_id | 白盒逐件断言 |
| M6 OP 随迁移刷新 | to 侧 metadata.lastUpdated=迁移时点 | 白盒断言 |
| M7 W49 索引原地退休 | retired_at/retired_by 归因显式面 | 白盒断言（回滚后消隐） |

## 三 · 白盒读数（负路径案）

- **TC**：DpC6CostPreauthTest 6 例（**真缺陷修实证 12>10 拒**/version_tier/cap_field_mismatch/cap_over_hard_limit/嵌套形）+DpC6CostRowSha16Test 2 例+DpC6CostPreauthWiringTest 4 例（零 preauth 红 exit 2/mock 三免/devmock 前缀/有效件绿）+DpC9 白盒 7 例——close 套 **80/80**·preflight 红单 10=基线清单逐条全等·**全 cognition 15 红=基线稳态零新增**（本席净修 3 例后）
- **TriRMC**：C6 strict 族 5 例（test 态零件拒点火/有效件过/**cap_exceeded 具名**/cap_field_mismatch+mock 双免/debug 零闸面）——gates 21/21；legacy 两族套内回退锚关闸承录（机械面用例·生产缺省 strict）——round_runner 80/80·chain 31/31·fade001 全族零新增红
- 期望校正 2 处（CostPreauth 旧例补 version_tier=新必填面+Dp030 二次消费例=v1.5 后移随行）

## 四 · 技术债与候裁面（如实）

1. **TriRMC 点火闸=test 态才闸**（preauth 件 version_tier=prerelease 面语义推演）——debug 态零闸（研发面）·候 CTO 认形；rc.2 点火=值席 setFlag test 形·闸即活
2. retry/成本谱：TriRMC 闸与 TC preflight 闸=双位冗余（点火+链段 1）——同谱函数双铸（TS/Py 两形·既有跨语言形）
3. C9 验收=rc.2 首收敛+12-13 周拍同表两次全绿（CEO 完美标准）——本件=机械面落码·真跑验收候排工
4. M2 skip 段+migration-pre-snapshot.json 同卷共存形（skip 时零 pre-image 覆写——pre-image 归属首迁轮）
5. 版本差注：v12-sessionid-resolve 线（9 笔·cost_preauth/联锁/mock 隔离族）未并 sg dev——并线候 CTO 排窗（本席铸形与该线近同·低冲突）

## 五 · 使用依据

C6/C9 并行派工 kickoff+COO 收尾波令四令五+任务书 C6/C9 行+PRD 卷 P9/P10+CTO c9580c83b+COO 054936079 §七+四仓 diff（TriRMC 1c6a732/TC 72c109a+7fa164f）+测试读数+stash 基线对照+UU 事件 COS 裁示承录
