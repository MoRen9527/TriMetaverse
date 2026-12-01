# P2 自演化任务书·令链与三套引件（TC-20261201-001）

- sourceOfTruth: 本件（COS 落件·令链+三引件逐字要点·供 tri_source_assertion.doc 引用）
- syncMode: write-time
- lastSyncedAt: 2026-12-01T09:40:40+0800（写前现查·D-47 正形）
- 令源: CEO 2026-12-01 09:39「P2 任务书催一下进度」（BOD 09:39:50 转）；上游=CEO 2026-11-30 21:47「P2批，批权限原来就按大于95，prod态不进化，小于等于95先进test态自动进化8次，cos代批任务书，不能回到大于95就降级debug，每轮CEO手动批」+21:59 两答「对，但是要做7席联审，不然没有分数。产出意见不产任务书」「两维都要>95」

## 一 · 引件 ①：CTO 三阶段方案（df0434e40·§四 P2 详）

- P2=loop 自挂/自施工：技术面=生成器（模板+范围约束+去重）；治理面=签批门（最终定谳见引件②③）。

## 二 · 引件 ②：CEO 状态机裁（21:47+21:59·最终规则）

- **prod（a>95 且 b>95）=不进化·不需批**·但**七席联审照跑**（每轮出分数/意见——联审产出=意见·不产任务书·否则无分数无法判状态）
- **≤95 → test 态**：自动进化 ≤8 次·任务书 **COS 代批**
- **8 次内双维>95 → 回 prod**；**8 次仍不达 → debug 态**：每轮任务书 CEO 手动批
- 阈值=**双维**（a、b 各自>95）；`evolve_attempts`（8 次）与 `failStreak` 两退出路径并存（CTO v3 定：新规则 S7-test-to-debug-evolve 先于 FUSE·转 debug 后 test_consecutive_rounds 清零）

## 三 · 引件 ③：C4-b 设计与用例

- 治理制正身=4a152a0/4e4b0388c（TC/TMV）·规范 v1.2=caa8f71（TC·C4-b 条文层）
- CTO 三提醒（防绕过）：①`mode` 不进五必填（存量件零变更）②`batch_cap` 非 8 必拒（防件写 999 绕过）③`state`=生成时态留痕≠施工时态判据（层 2 归 RunnerState.flag_state）
- 九案+L2-1 用例矩阵=`taskcharter-c4b-cases.md`（TC 5b0ec32 时立）
- 实现锚：`charter_sign.py` `_c4_schema`（L101 起）末尾加条件分支·接入=纯新增分支

## 四 · 起草核注（COS）

- 任务号 TC-20261201-001／DP-20261201-001；form=inline（三件皆代码面·单仓 TriRMC·C2 不要求 refs）；complexity=simple→**候 CTO 预核可改判 complex**（若判跨面多则补 PRD 走 index 形）
- 授权=CEO 21:47「P2批」+21:59 两答（逐字在件 authorization.approver_quote）·D-39 域径裁补细目
- 责任席=cto（accountable·技术定形）/执行候 CHO 三键/product_change+pricing_impact 候 CPO/cost_gate 候 CFO

—— COS 小贾（m-cos·DS 轨）·写前现查 2026-12-01T09:40:40+0800（D-47 原值）
