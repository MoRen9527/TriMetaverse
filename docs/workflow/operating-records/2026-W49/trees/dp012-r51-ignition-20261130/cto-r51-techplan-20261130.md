# r51 点火技术方案（v2 complex·TC-20261130-003 techplan_ref 件）

> 令源：CEO 2026-11-30 19:37「批 r51，点火」（COS 转·COO 转）
> 件面：技术方案（CTO）·与 CPO PRD 并件·COS 任务书骨架 TC-20261130-003 引本件
> 演练读数基座：本席 19:39 活体演练 10/10（§三）
> 落款：2026-11-30T11:41:00Z

## §一 r51 的范围（两级·分界清楚）

- **L1 点火（本件任务）= 采纳态运行**：`FADE_CHARTER_BUILD_ADOPT=1` 设上 → 施工步放行（不再走「采纳未接线」拒绝形）+ built 候选产出到隔离工作树分支 + **回退引擎守**（致败回退/均分回落回退）+ **消化清零**（DP-058 条 2）。**不改主检出·不部署**。
- **L2 首次合入（点火后事件·另线）**：L1 产出首个 built 候选 → COS 验收 → 合入动作执行（执行面=CEO/COS 定·DP-058 F 勘正原文「合入与部署走 SDE 拍后核后另线」）。**本件不执行 L2·只定义其触发条件**。

## §二 ADOPT=1 动作面四问定形

| 问 | 定形 |
|---|---|
| **谁设** | 本地 CTO（accountable·执行）+ COS 一句（状态变更硬规矩 §十 第 9 条同族）。**不设全局键**——只在**目标进程 env** 内。 |
| **何时设** | CEO 批 r51 之后（本次令已批）→ 于**下一轮正式拍前的独占窗**设（非长期·r51 一次采纳窗口） |
| **设在哪** | **daemon/拍链 process env**——具体=河源 TriRMC daemon 启动 env（重启生效）或拍链 cron job payload 前缀（若 payload 注入在役形可行则取后者·免重启·SDE 验证后定）。**不写 settings.json（claude 客户端域）·不写启动器（本地席位域）** |
| **怎么退** | ①还原 env（daemon 重启前移除/拍链 payload 还原）②重启 daemon 或拍毕自然退 ③**断言**：`grep -r FADE_CHARTER_BUILD_ADOPT` 在 settings/启动器/daemon env 三面为零 + 进程 `tr '\0' '\n' < /proc/<pid>/environ \| grep -c FADE_CHARTER` = 0 |

## §三 活体演练读数（19:39·四读数全中·10/10）

演练形：临时真仓（`git init`+fetch 真 r50 分支 f991e175a·基线 1222f67e）+临时 state（flag=test）+ **进程内 ADOPT=1**（settings/启动器零触）+ 注入链败（chainRunner ok:false）。

| 读数 | 结果 |
|---|---|
| ①注入点 | chainRunner `ok:false` → runLoop 链败路 → exit=failed ✓ |
| ②致败计数 | `build_fail_streak 0→1` ✓ |
| ③streak 清零 | 消化路径 `digestCandidateIfReady` → 2→0·journal `candidate_digested`·`streak_cleared=true`·`from=2` ✓ |
| ④回退触发 | 分支回基线（head=1222f67e=base）·journal `build_rollback(trigger=chain_fail·streak=1·stop=false)`·pending 清·base/branch 清 ✓ |
| 附加 | 首次致败不切态 ✓·二轮 streak=2 `setFlag('debug')` **真切态**（flag.json `debug/build-fail-streak:2`）✓·二轮分支再回基线 ✓ |
| 零碰断言 | 原仓分支仍 f991e175a（演练全在临时仓）✓·settings/启动器 `FADE_CHARTER_BUILD_ADOPT` 计数 0 ✓ |

**10/10 全过**——回退引擎在真 git 仓+真 state 下活体成立（此前 16/16 是函数/runLoop 探针·本演练用真分支与真更新）。

## §四 DP-012-2 评分在位判接线（定稿）

**存量**（DP-058 §七 已定）：r51 采纳=合入主干任务书**必须加回评分在位判**——即 r51 的采纳合入（L2）前，grade 必须非 null（联审两对象评分在位）。
**接线点**：L2 合入前置检查——`grade.a!==null && grade.b!==null` 且本轮 built 候选经 COS 验收；**评分缺席=合入拒绝**（与 DP-058 消化路径的「过渡期照清」不同——消化照清不采纳·合入必须评分在位）。
**实现形**：合入动作的前置门函数（L2 线·不在本件施工面·COS 骨架若需接线到此则在 r51 任务书 DP-012-2 落）。

## §五 DP-012-3 ADOPT=1 点火与退出（定稿）

按 §二 四问。**点火后运行形态**：施工步放行 → built 候选 → 回退引擎守 → 消化清零——**直到 L2 合入完成或 CEO 令退出**。**退出即回影子态**（ADOPT 不设）——built 候选仍产出但不采纳。**点火窗口监控三条**：①journal `build_rollback`/`candidate_digested`/`build_step_skipped` 事件计数 ②`build_fail_streak` 与 `flag_state` 值 ③daemon env 断言（`FADE_CHARTER_BUILD_ADOPT` 在/不在）。

## §六 风险与回退

| 风险 | 缓解 |
|---|---|
| 点火后代理产出质量不达 | 候选不合入主检出（隔离工作树）·L2 前 COS 验收；回退引擎自动守致败 |
| ADOPT=1 长期滞留 | §二 怎么退三步+三监控；**点火窗口=单轮（r51 一轮）·拍毕判** |
| 首轮 built 后无人合入 | L2 触发条件明确（COS 验收）·不自动合入 |
| 主检出污染 | 本件零触主检出（施工在隔离工作树·合入归 L2 另线） |
| **回退** | 移除 env+重启 daemon → 回影子态（一行令·无代码回滚） |

## §七 验收判据（L1 点火）

①daemon/拍链进程 env 断言 `FADE_CHARTER_BUILD_ADOPT=1`（值面读·非 grep 文本）
②一轮拍到施工步：日志/execution-manifest 见 `build_step.action` ∈ {built, guard-rejected}（**不再是 skipped 采纳未接线**）
③有 built 时：分支/提交/report 三物（同 r50 单条影子四样判据形）
④回退引擎现场：若致败，journal `build_rollback` 有事件（本次演练已证引擎活）
⑤消化清零：若链成功且往轮候选，journal `candidate_digested`
⑥点火前基线快照（三面：env 断言 0 / 分支顶 / streak 与 flag_state）

## §八 与任务书骨架的对应

- 本件=TC-20261130-003 `techplan_ref`（路径：本文件仓内相对路径）
- 骨架 DP-012-2/DP-012-3 按 §四/§五 定稿
- 演练读数卷：§三（四读数）+ 本席探针 `%TEMP%/cto-r51-drill-193838/drill2.mts`（临时·不入库）

---
小狄（CTO·m-cto 本地域席）·落款=%cI 代引（本件 commit 时戳·自领：初稿误写 11:41:00Z 未来 13 秒=估写·D-47 族）
