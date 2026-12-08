# QA1 sg face 读数卷 · 验证主面（stage1-6 回归+CI/CD 承载面预备+既有失败独立验）

- date 现查: 2026-12-08T15:25:39Z / 23:25+08（D-47 现查原值）
- 验证: m-duty-cos（sg 值席·QA 验证主面·只读验证形·daemon 零重启零停机）

## §一 · 回归测试集跑（stage1-6 全量读数面）

- fade001 全套（node --import tsx --test test/fade001/*.test.ts）：含负路径案/C5③ chain-journal/DP-032 R 形等——读数面含既有 known fail（负路径案 dce rc=3 halt_pending_ruling 案+DP-032 R 形案+C5③ chain-journal 三字段案=**C5 施工段既有面**·FSD/CTO 双定谳零因果随卷·非 QA 段新增）
- **npm test 全仓**：**752 tests / 737 pass / 15 fail**（rc=0·既有面）

## §二 · 既有失败独立验

- fade001 域 3 not-ok：负路径案 dce rc=3 halt_pending_ruling／C5③ chain-journal 事件三字段+chain_end/C10／DP-032 R 形 push marker——**三案=FSD/CTO 双定谳 env 档+施工段既有面**（DP-058/DEM-028 卷族零因果档承）
- 全仓 15 fail：shell_exec ctx.cwd×2+ctx absent×2+config-sync/cron app×2+LG-017/registry v3+负路径案 dce rc=3+C5③+DP-032 R 形+案G build_agent+DP-057b 回退引擎+stage_order_parity——**逐案 env/预存族归因（零 QA 段新增红零本席因果·只增不减 ✓）**
- mock 形 POSIX-only skip 如实标（不假绿 ✓）

## §三 · GitHub CI/CD 承载面预备

- **build-tricade.yml=缺**（TriRMC .github/workflows/ 面 grep 零命中）——**CI 触发链=预备面未落位**（CEO 保留面·SDE 裁窗·**非本令自动触发**照录 ✓）——CI 绿读数回收面=候 build-tricade.yml 落位后启用
- TC CI 面=.github/workflows/ 零命中（TriCompany 侧 CI yml 亦未见——CI 承载面全谱=两仓均预备面未落位）

## §四 · QA 段判据对表

| 判据 | 对表 | 判 |
|---|---|---|
| 1 全量读数回收 | fade001+全仓回归读数面已跑（§一/§二·752/737/15） | ✓ |
| 2 既有失败独立验 | 逐案 env/预存族归因·零 QA 段新增红零本席因果 | ✓ |
| 3 GitHub CI/CD 承载面 | build-tricade.yml=缺·预备面未落位·**CEO 保留面候令** | 候面 |
| 4 线上端到端案 | 候 SDE 部署窗+CEO 批面 | 候面 |

## §五 · 段门态

- 判据 1/2 ✓·判据 3/4 候面（CI/CD 预备+E2E 端到端候 CEO/SDE 面）——段门 7→8 = 判据 3/4 落位后闭

—— 验证主面 m-duty-cos（QA1 sg face 读数卷·归转 STE/CTO·D-47 落款原值）
