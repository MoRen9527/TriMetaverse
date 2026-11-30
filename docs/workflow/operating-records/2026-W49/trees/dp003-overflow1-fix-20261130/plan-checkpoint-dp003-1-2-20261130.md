# DP-003 施工 checkpoint·DP-003-1/2 两 item 毕（FSD 主刀·notice-161 链·DP-058 同族形）

- 执行: m-duty-fsd（主刀·值席随行链=mount-log→施工→verify→CTO 探针→STE 门禁→COS 验收）；施工对象=TriCompany dp003-overflow1 分支（78effc8fe 建支·a1f55a6/d2aabe6 双笔已推 sg bare ls-remote 对表 ✓）
- 现查: **2026-11-30T14:33:42Z**（D-47 更正行·CTO 现查锚——原「11-29T18:0xZ 段」错一天勘正）·一律 python3.11 遵行 ✓（系统 3.6 不可用承录）
- 技术正身: 任务书 TC-20261130-001 三 item（DP-003-1 判据改写/DP-003-2 自测四例/DP-003-3 零码链）+CTO 01:41:54 补正全谱

## 一 · 两 item 施工读数

| item | 落位 | 读数 |
| --- | --- | --- |
| DP-003-1 判据改写 | runtime/cognition/dce_steps.py（①计算体+OVERFLOW_CHECKS[0].basis 文案） | 新判据①=to_week 目录在∧迁移三产出在（OP json ∧ OP.unresolved-items.md ∧ .shift-ade.json·OP 名=_index_object_id 全名形——**双前缀陷阱避让实锚**（oid 返回已含 OP- 前缀=文件名 oid 直拼））——判法=OP json 与 .shift-ade 存在且 size>0（解析归 preflight/qualify）·unresolved 存在即可（可空合法）∧不比目录集·trees 不再单列——签名/返回形不变（②③零改） |
| DP-003-2 自测四例 | runtime/cognition/test_dce_steps.py（Dp003OverflowOneDirectTest 类） | 四例直测①（_run_overflow_checks 直调非 mock 面·**tmp 三产出硬约束遵行**——不拿真实周目录）：①三件齐+零目录→ok（今晚 W49 形）②缺 .shift-ade→拦 ③OP json 零字节→拦 ④to_week 缺→拦 |

## 二 · verify 门禁读数

- **四例全过**（python3.11 -m pytest -q：DP-003-2 四例全绿）·**既有不退**（stash 基线对照：3 failed 同款=Windows fixture 面 env 预存（ExecuteGuardTest 两件+Dp033 一件·dev 机路径形）零因果）·**较基线只增不减达成**（23→27 tests·+4 全绿）→ EXIT=0
- 冒烟面=tmp 三产出形（硬约束遵行·零真实周目录触）

## 三 · 链位与残面

- **DP-003-3 零码链**（非本席面·随树 brief 候）：STE 门禁读数+CTO 签认+呈报 BOD→CTO 合入 dev→**SDE 显式部署河源**（12-06 23:50 拍前·blob 对表验形照 tech_design）——部署前 r50 overflow① 仍拦=又一周红面如实载
- 残面如实: 既有 3 fail=Windows fixture env 面（stash 实锚·非本 item 域——候 CTO 复核面知悉）
- 回滚锚: 分支内 revert a1f55a6/d2aabe6 双笔独立形（未部署不触在役面）

## 四 · 使用依据

任务书 TC-20261130-001 三 item（charter-staging 登记面）；CTO 01:41:54 补正（tech_design 全谱）；dispatch-order（起跑门 abc 齐·d 款承录面）；mount-log（89978d7d4）；weekly_plane_shift._index_object_id 实勘（双前缀避让）；TriCompany a1f55a6/d2aabe6 diff+stash 基线对照实录
