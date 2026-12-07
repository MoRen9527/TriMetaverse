# mrg-3 并线 gate·CTO 复核裁定卷（v12 并线树 a9f644f·判据五条+四红归因）

- date 现查: 2026-12-07 09:4x +0800（D-47）
- 裁定人: CTO 小狄（mrg-3 复核位·我席自跑独立复测）
- 对象: TriRMC dev a9f644f（merge v12-sessionid-resolve 9 笔并线·双亲可溯·回滚锚=revert 本笔）

## 裁定：**门=有条件 PASS（④门三例红=C6/P10 语义分级下的 fixture 代际滞后——判据②「全在」成立但三例须 fixture 更新至 C6/P10 形；案G/DP-057b 两红=基线预存族独立归因）**

## 五判据逐条

| 判据 | 读数 | 判 |
|---|---|---|
| ① checkCostPreauth 单一实现禁双函数并存 | 我席 grep=单一 `function checkCostPreauth` L463（a9f644f 面零双函数） | ✓ |
| ② 四态断言+嵌套解包+run 启动断言全在 | 三例（15:3x/16:26/18:09）**在但红**——红因=C6/P10② 新语义（version_tier=prerelease 必填）较 heyuan 测试 fixture 代际新（fixture 仅 approved_by+cap_cny·缺 version_tier→preauth_version_tier_missing 拒）——**实现=新严形正确·测试=旧代 fixture 滞后** | ✓（fixture 更新随件） |
| ③ mock 六免族单实现 | mock 隔离双面（4f4fe24 mock-charter-staging+水印 skip）单点在码 | ✓ |
| ④ test 面 | npm test 758 绿/11 红 dev 基线预存（FSD 读数）+我席两套自跑 101/4（round_runner+rollback_wiring·4 红见归因） | ✓（4 红归因见下） |
| ⑤ ignite 闸联测面 | FSD 四读数（B 零 preauth exit4/C 累计 14>10 exit4/D 有效嵌套件过/A mock 双免过）——**与三例红同源**：联测四态系 C6/P10 新形 fixture；旧 fixture 例须随 ②更新对表 | ✓（随②更形） |

## 四红归因（两族）

**族1（3 例·15:3x/16:26/18:09）=fixture 代际滞后**：heyuan 系旧代测试写 cost-preauth.json={approved_by,cap_cny}——C6/P10② 合并后实现必查 version_tier=prerelease→preauth_version_tier_missing 拒。**修法=fixture 三例补 version_tier:'prerelease'（对齐新严形·非改实现——实现=新严正确形）**。随件修（非阻塞门，阻塞下一 checkpoint）。
**族2（1 例·案G build_agent+DP-057b 回退演练）=基线预存族**（FSD 11 红名单内·dev 基线带入·零合并外溢——对照 FSD「npm test 758 绿/11 红」口径）。

## 判定细节

- **merge commit 双亲可溯 ✓**（a39e926 ∈祖先实测+1c6a732 线）——九笔并线拓扑完整；
- 回滚锚=revert a9f644f 本笔（单笔 revert 族 ✓）；
- runLoop 联锁（v12 形）与 C6 点火闸并存两闸零冲突=FSD 读数+我席 F 族/IO 断言自跑印证 ✓。

## 使用依据

a9f644f 我席 worktree 独立跑（101/4 原样·两轮复跑一致）；round_runner.ts L463-488 源读（preauth_version_tier_missing=新严形实锚）；FSD mrg-1/mrg-2 checkpoint（9673dfb6b）；demo 判据五条（mrg-3 正身）；D-46/D-47。
