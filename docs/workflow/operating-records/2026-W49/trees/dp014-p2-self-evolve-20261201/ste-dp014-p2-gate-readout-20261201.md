# DP-014 P2 全件门禁读数卷（STE）

- **席名**: m-duty-ste（STE 小柯）
- **对象**: TriRMC **6c48076**（=origin/dev 顶·含 dp014-1/2 b22e80f+dp014-4 两件必加+item4 接入）+ TriCompany **6df4579**（=origin/dev 线·现顶 61f8e65 含生成器原位运行 docstring 注）
- **令源**: BOD 转（COS 2026-12-01T10:11:35·P2 门禁段·CTO 10:11:35 判技术面全过）
- 时戳: 2026-12-01T02:18Z（10:18+08 现查）
- **锚差如实注**: 令面称「sg 裸仓 dp009 顶」——实勘两仓对象均在各自 **origin/dev** 线（TriRMC 6c48076=origin/dev 顶；origin/dp009 顶=b22e80f 为 6c48076 前一笔·6c48076∉dp009 分支）。以 commit 锚为准，跑面=TriRMC origin/dev@6c48076+TC dev@61f8e65（含 6df4579）。

## §一 执行环境先核（CTO 三次同形教训遵行）

- loop runner 进程零在途（ps 零命中·chain-journal 静默 10h+）；两仓工作树净（未跟踪产物零触碰）。
- **TC_ROOT 原位形遵行**：TriCompany 测试/生成器全在 `/srv/fleet/TriCompany` 原位跑（未复制 temp/worktree——docstring 61f8e65 教训）；TriRMC 以原仓跑（worktree 无 node_modules 面弃用——DP-013 先例同）。
- 挡核：TriCompany ff 时 untracked `scripts/ops/gate/pre-receive.dp032v4` 与目标 commit 版**内容逐字节一致**（diff -q 实锚）→安全替换后 ff 至 61f8e65 ✓。

## §二 全件白盒（独立复跑）

- **TriRMC fade001 白盒族**（test/fade001/*.test.ts·loader 直引形）：**148 tests/146 pass/2 fail**——FSD 报「142/142」差异面如实注（现顶含 dp014-4 +32 行新增案J 变体=案数演进 142→148；2 fail 见 §三）。
- 分文件：round_runner **78/78 ✓**；rollback_wiring 10 案 9/1（DP-057b 整族挂）；chain_marker 6 案 5/1（DP-032 R 形挂）；chain_runner/charter_generator 全绿。
- **TriCompany**：cognition 全量 **836 passed/15 failed**；test_charter_sign_c4b **11/11 ✓**（C4-b 九案+L2-1/L2-2 齐·案名逐核）；test_dce_steps 27 案（24/3·同族）。

## §三 全谱+既有失败逐族归因（独立验·禁转抄）

- **TriRMC 全谱**: **649 tests/638 pass/11 fail EXIT=1**。11 fail 逐族独立归因：
  1. node:sqlite 代际族（server/config-endpoints+internal-auth+config-sync app-sync-status+cron app-cron 文件级）——单跑深勘 **ERR_UNKNOWN_BUILTIN_MODULE: node:sqlite** 实锚（runner build 无该内建·环境代际非产码）；
  2. DP-032 R 形（chain_marker）=env 档依赖（DP-058 双定谳零因果承义+本席前笔对照：b22e80f 同挂实证）；
  3. **DP-057b（rollback_wiring 案G build_agent rc 透传 桩 exit 7）——前笔 b22e80f 对照同挂实证**（6c48076^ 面 9 案同 1 fail）→**预存非本批引入**；
  4. ctx.cwd TriMC×2/LG-017 pre-receive/registry v3 14 employees（形态差面）——同族预存。
- **TriCompany 15 fail 逐族独立归因**：
  1. **preflight 9 案（CheckGitHygiene 4+RunPreflightExitCodes 5）=git identity 环境面实证**——单案深勘 `git commit` exit 128 实锚；**注入 GIT_AUTHOR/COMMITTER env 后 test_preflight 71/71 全绿**（强实证：环境面非产码）；
  2. dce_steps 3（ExecuteGuard 2+Dp033 1）=subprocess shell 面（CalledProcessError 实锚）；同族预存（DP-003 门禁同 3 案）；
  3. score_engine H 采集 2（source missing）+tenstage green 1——预存家族。
- **归因小结**：26 fail 全数环境/预存/形态差面——**两仓本批引入零新增红**。

## §四 重点面六项（代码锚+测试锚+活体探针三重）

| 面 | 代码锚 | 测试锚 | 活体读数 | 判 |
|---|---|---|---|---|
| 1 evolve_attempts 状态机六形（含 build 后不越态） | round_runner L479：`+1` 仅 `bs.action==='built' && flag==='test'` 双条件·回 prod/debug 清零 L420/L634 | 案J 六断言（8 次转 debug/prod 优先/<8 不转/既有四规则零改）✓ | 探针案5：evolve=8+batch_no=8→「已达 8 次上限」拒+journal attempts_ge_8 ✓ | ✓ |
| 2 EXIT 双维+fallback 两 journal | L401 双维（a>95&&b>95）+L415 fallback 留痕（必加A） | round_runner F-2f/F-3a/F-3b 78/78 ✓ | — | ✓ |
| 3 停闸件 | L1314-1320：runDir/stop_gate.json 存在即停+journal evolve_stopped_gate | 无专案 | **探针案1**：stop_gate.json 在→skipped「进化停闸（BOD：裁停）」+journal=true ✓ | ✓(活体补) |
| 4 层2 三判+双写一真源 | L1323-1345：not_test 拒/batch_no≠evolve 拒/≥8 拒/journal 三事件+一致放行 charter_delegated_approved | 无专案 | **探针案2**：batch_no=1 vs evolve=2→「防绕过·双写一真源」+journal ✓；**案3**（flag=debug 对照轮）→「须 test 态施工」✓；**案6**：一致件→charter_delegated_approved journal 落 ✓ | ✓(活体补) |
| 5 C4-b 九案+L2-1 | charter_sign 内建分支 | test_charter_sign_c4b **11/11** ✓ | — | ✓ |
| 6 生成器 smoke（import 直调·staging 原位·原位注） | charter_draft_gen.py：TC_ROOT=parents[2]+61f8e65 docstring 原位运行注在位 | 无专案 | **smoke 双形**：TC_ROOT=/srv/fleet/TriCompany ✓；CLI 形（--evolve-attempts 1）EXIT=0 落盘 staging/<run-id>/charter-draft-*.json+COS 代批 authorization 形 ✓；import 直调 main([...]) rc=0「预检全过（C1-C6+C4-b+白名单+去重）」✓；负形（evolve 缺省 0）→C4-b「batch_no=0 ∉ [1,8]」拒 ✓ | ✓ |

- **覆盖缺口如实报**：面3/面4（dp014-2 停闸+层2 三判）**测试族零专案**（案J/K 仅覆状态机与门控）——本席以活体探针四案补证机制行为正确（tmp 面零改仓），专案补位候 FSD/CTO 定（复验席补位先例可循）。

## §五 边界遵守

- 只读测试零改仓（探针脚本 /tmp 面·零仓内写）；TC_ROOT 原位形照守；未跟踪产物零触碰；git identity 注入仅进程 env 瞬态（零配置改动）。

## 使用依据

令面（COS 10:11:35+0800）；CTO 设计卷 §五段二/§五之二（b22e80f/6c48076 diff）；本席活体探针 log（/tmp/probe-stopgate.mts·/tmp/probe-sg2.mts）；b22e80f 前笔对照跑；GIT env 注入对照跑；DP-003/DP-013 门禁卷（同族先例基线）。
