---
sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-lp01-watcher-v2-20261226.md
syncMode: 随卷快照
lastSyncedAt: 2026-12-26T08:51:53Z
executor: SDE（小布）
order: CTO 007 watcher 判据修订裁语（+08 16:42 两件均准+三补强·gate-script-change 纪律施工随本席）
对象: TABLET 在役执行本 .fade/os-probes/liveness-probes.ps1 LP-01 段
---

# LP-01 判据 v2 施工卷（007 watcher 判据修订·裁准两件+三补强全落）

## 一、改动面（在役执行本·备份回滚形）

- 备份：liveness-probes.ps1.bak-v1-20261226（换回即回滚）
- 置换：LP-01 段 43-80 行块→v2 判据块（81 行）
- 双语法门：PSParser PARSE-OK + AST Parser AST-OK（施工后即验）
- 镜像面同步：TriCompany/scripts/ops/liveness-probes.ps1 ← 在役 v3 本（TriCompany 仓 commit 4ae2d79·diff 全文件形=EOL 归一翻面注记·功能零差）

## 二、判据 v2 形（裁语逐条对照）

| 裁语项 | 落形 |
|---|---|
| ①red 双拍去抖 | 连续两 tick red 才 WAKE·**补强 a=时窗有界**：与上一红拍间隔>900s（3×5min tick）不算连续（lp01_red_streak/lp01_lastred_epoch 状态对）·去抖不弱化为永静 |
| ②hold 读失败 fail-safe | holdJoined 空→`$holdReadFail`→**不进红判**；标 expected-inconclusive |
| 补强 b 显式落 log | 每次失败落 `LP01_INCONCLUSIVE streak=N (hold-probe read fail; fail-safe no-wake)` 行 |
| 补强 c 升级真告警 | 连续 ≥3 拍 inconclusive→`LP01_INCONCLUSIVE_ESCALATED WAKE_DISPATCHED (probe-dead guard)`（独立 flagged 位 lp01_007_inconcl_alerted·防重发） |
| streak 复位面 | HOLD_SKIP→红/inconcl streak 双清零；stall 成功读→inconcl 清零；green→红 streak 清零+原 RECOVER 逻辑保持 |

## 三、观察窗读数（回填·裁语要求项）

- 16:45:01 +08 tick：**LP01_HOLD_SKIP** ✓（新码首拍·正常）
- 16:50:01 +08 tick：**LP01_HOLD_SKIP** ✓
- 计划任务态：LastTaskResult=**0**（无运行错误）
- 判读：v2 在役运转正常·HOLD_SKIP 路径无回归；inconclusive/去抖路径待自然瞬态或注入验证（T4 形后续观察·不在本窗强制）

## 四、呈报与知会链

- BOD 呈报：本信已发（3f1b5302）→BOD 承录（台账 §1257 补线 006061cb6）
- CTO 裁语收录：本卷 §二 对照表；CTO 回执随发
- 误报根因链与定性：2688db9e3（前置卷）

## 五、残留

- TriMEM/007 树本体：挂账态照役（CEO B 停·候 dem030 契约 v1 续建）——watcher 面自此挂账免疫（HOLD skip）+误报免疫（去抖+fail-safe）+死探免疫（escalation）三防齐。
- repo 镜像 EOL 归一翻面已注记（功能零差·后续 diff 基线=本次 commit）。
