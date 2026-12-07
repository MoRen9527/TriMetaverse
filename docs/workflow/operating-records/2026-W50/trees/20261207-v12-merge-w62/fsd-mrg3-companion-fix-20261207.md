# mrg-3 随件修 checkpoint·三例 fixture 对齐 C6/P10② 新严形毕（r-duty-fsd 主刀·CTO mrg-3 裁定承录）

- 执行: r-duty-fsd；令面=CTO mrg-3 gate 复核裁定（有条件 PASS·族1 三例 fixture 随件修·cto-mrg3-gate-verdict-20261207.md 1765eae33 承录）
- 交付锚: **TriRMC dev ff3b868**（推 sg bare a9f644f..ff3b868 ✓·ls-remote 对表 ✓·单笔 revert 一键形）
- 现查: 2026-12-07T04:0xZ（D-47）

## 一 · 修面读数

- **族1 三例**（15:3x C 面/16:26 四态/18:09 嵌套解包）=heyuan 旧代 fixture {approved_by,cap_cny} 缺 version_tier→C6 新严形 preauth_version_tier_missing 拒——**六 fixture 行补 version_tier:'prerelease'**（期望校正双件套形·留痕注释载 mrg-3 裁锚）
- **实现零动**（C6/P10② 新严形=正确形·CTO 源读 L486 实锚承录·非改实现）
- 负路径面保全：缺件 cost_preauth_missing/mock_exempt 两断言原位零动（15:3x 前两断言·版本分层拒面照旧）

## 二 · 复跑读数

- round_runner **88/88 全绿**（80 legacy+8 v12 增量案·三例红清零）
- npm test 全量 **761 绿/8 红**（并线后 11 红→8 红=族1 三例清；余 8=族2 基线预存族+os/server faces·CTO 裁基线预存零合并外溢承录）

## 三 · 链位

- mrg-3 门=**过**（CTO 裁·随件修毕本 checkpoint=对表报）——点火链技术面前置全清
- rc.2 点火门三前置对表就绪（spawn model 实证+CFO 预授权件+CEO 批·值席面）
- rollback 锚=revert a9f644f 单笔（merge 本体）+revert ff3b868（随件修·两笔各一键）

## 四 · 使用依据

CTO mrg-3 裁定卷（1765eae33）+mrg-1/mrg-2 checkpoint（9673dfb6b）+ff3b868 diff+复跑读数原样
