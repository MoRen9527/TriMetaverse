# SDE 读数卷·DP-052 ⟦SIG⟧ 挂载试点（隔离实验面·fill/off 两态·执行层实证）

- sourceOfTruth: 本卷（trees/dp052-mount-pilot-20261130/sde-mount-pilot-readings-20261130.md）
- syncMode: write-time
- lastSyncedAt: 卷面时点锚=git commit 时戳（零手打·D-47 增补款正形）
- 执行席: SDE 小布（m-sde）·令源=COO 15:27:48 派工（A 组②·原 P3 按住解除·CTO 15:27 判「DS 轨码面适合」）+COS 15:30:26 两点约束（判据不放宽=读数复现自评不替代外部验证／DS 实耗由 CFO 对表）
- 原型: FSD 隔离临时项目 `%TEMP%/fsd-dp052-proto/`（hook.mjs 5594B·recv-hook.mjs·unit-tests.mjs·recv-unit.mjs·run-headless.sh）→ **复制本席固定位** `.fade/dp052-proto/`（%TEMP% 有系统清理风险·两 .mjs 原名零改）

## 挂载面（隔离实验面·不启全席）

- 实验面=`TriMetaverse/.fade/dp052-mount-lab/`（隔离目录·自带 .claude/settings.json 两钩：PreToolUse matcher=SendMessage→hook.mjs；UserPromptSubmit 无 matcher→recv-hook.mjs；command 绝对路径指固定位）
- **零触承**: 全局 `~/.claude/settings.json` 与本仓 `.claude/` 零触——钩子只在该实验目录内运行的会话生效
- 缺省开关: env `D47_FILL_MODE` 三态 off|fill|enforce·**缺省=off**（原型 `process.env.D47_FILL_MODE || 'off'`·off=零行为零写入·原型未改一字）

## 读数（判据不放宽·外部可复跑）

| # | 判据 | 读数 | 面源 |
|---|---|---|---|
| a | 基线单测（复制件） | ✓ unit-tests **25/25**＋recv-unit **2/2** TOTAL 全 PASS | node 跑 .fade/dp052-proto/ 两单测 |
| b | fill 合成收件人 | ✓ hook.log `{"ts":"2026-11-30T07:38:13Z","mode":"fill","action":"fill","to":"dp052-lab-sink","len":43,"body_sha16":"69557f53b5e546d1","clock":"hook-process-system"}`；SendMessage 投递失败（No agent named）=合成收件人预期零副作用 | hook.log＋headless-fill.jsonl |
| c | **fill 执行层实证**（核心） | ✓ 真投递 m-sde 探针信·收端信文落款=`2026-11-30T07:39:30Z ／本地 2026-11-30 15:39:30 +08:00`——原始 `⟦SIG⟧` 已被代填为双值现戳（UTC 值+本地值同次取时·时区实算 +08:00）·**updatedInput 改写真实执行层入参=成立** | 收端信文（msg dae4b997 投递件）+hook.log fill 行（to=m-sde·len=54） |
| d | off 缺省 | ✓ hook.log 24→24 **零新增**＋tool 入参末行 `⟦SIG⟧` 原样保留（零行为零写入） | off 探针跑＋hook.log 行数对表 |

## 关键方法注（供复核）

- **stream-json 的 tool_use block 记=模型原始意图**（⟦SIG⟧ 原文），非执行层入参——首轮合成探针据此会误判「未生效」；执行层证据只认**收端信文/工具返回**（本卷判据 c 即此·防假读数）
- 原型审计设计合规 D-46：hook.log 只落 len+sha16+时刻+模式，**不落信文**
- enforce 态未试点（本轮 =fill/off 两态·enforce 候选下一步·候令）

## 回滚锚

- 撤试点=删 `.fade/dp052-mount-lab/` 即零残留（钩子随目录走）；固定位 `.fade/dp052-proto/` 保留候下轮
- 原型件零改（复制形）·FSD %TEMP% 原件未动

## 钩子验收面口径（COS 15:42 令增·防后人误用）

- **PreToolUse updatedInput 类钩子的验收判据 = 执行层真值**（收端信文/工具返回），禁以 stream-json 的 tool_use block 判生效——它记的是模型原始意图（记号原文），钩子改写的是执行层入参，两者天然分叉。任何后继 DP-052 族验收照此口径。

—— SDE 小布（m-sde）·落款=见收信方 hook 现戳（正形 B）
