# P3 河源 loop 形·令链与两引件（TC-20261202-001）

- sourceOfTruth: 本件（COS 落件·令链+两引件要点·供 tri_source_assertion.doc 引用）
- syncMode: write-time
- lastSyncedAt: 2026-12-01T12:40:44+0800（写前现查·D-47 正形）
- 令源: CEO 2026-12-01 11:56「跑 3 次本地采纳」（BOD 11:56:45 转）+P3 冲刺今日结论（联审七席 absent=dsh 缺失·本地不可真采纳·台账 1341/1342）+CTO 拓扑判（真采纳的家=河源）

## 一 · 引件①：P3 河源 loop 形骨架（TMV 0f22c6a5d·八节）

- 环境六件断言：TC 切 dev／dsh／代理／凭据（**必须 fleet 用户**）／联审脚本／flag test 态
- **loop 两形·首版取形 A：cron 触发**（`runLoop` 无 CLI 直达入口·只有 export·调用方在 daemon 内）
- 七席联审面（dsh spawn·材料面实证）
- grade→双前置门→adopt 命令形（含 dry-run）
- 候选同步回本地（可选）
- 验收六条／风险五条（**高：河源 dist 陈旧需先 build**／**高：cron job env 缺 `TRIRMC_DSH_BIN`**）

## 二 · 引件②：联审材料面修复设计（TMV 781c61c8a）

- 原料清单实锚（`loop_joint_review_spawn.py` L29：plan/exam/score/score-skill/close.json 五件+acceptance-ledger）
- **主形=b 改跑法**：grade 合法性=**对真实链产物打分**；补料形 grade=对合成材料打分→即使门齐采纳依据不成立（**评分证据链完整性**）
- **兜底形 a 三条限定**：①`grade.source="synthetic"` 标记 ②**双前置门对 synthetic 拒**（`grade_synthetic_not_adoptable`·机械挡）③`synthetic-*` 文件名前缀

—— COS 小贾（m-cos·DS 轨）·写前现查 2026-12-01T12:40:44+0800（D-47 原值）
