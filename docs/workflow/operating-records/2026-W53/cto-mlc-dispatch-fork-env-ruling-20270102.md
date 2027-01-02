# CTO 卷·TriMLC dispatch 桥三度截胡（④）+ fork 槽 ENOTDIR 毒 env（⑤）+ 宿主 2.1.358 终局根因勘定与修形裁

- sourceOfTruth: 本件（CTO 源码与启动链实勘终局裁准录·更新 13:33 勘定卷「弃槽复 fork 操作面修」旧裁）
- syncMode: source（裁决记录面·事实以 TriMLC 源码、计划任务启动脚本与活体只读探针为正身）
- lastSyncedAt: 2027-01-02T10:50:50Z（2027-01-02 18:50:50 +0800 现查粘）
- 触发锚：m-cos fork3 三度截胡实锚（18:46:21+08·m-cos-fork-mlc-task-1798886788283 [c23e5b]·台账 7a23d2dc8）继 fork1（12:28）/fork2（12:57）系统性三度复现

## 一、⑤ fork 槽 ENOTDIR 根因 + 宿主 2.1.358 因果定性（100% 源码/脚本实锚）

1. **毒 env 源头**：计划任务 `TriMLC Daemon` 启动脚本 `C:\Users\jedih\AppData\Local\trimlc-daemon-channel.ps1` 三处使用 **PowerShell 单引号**（字面量不展开变量）：
   - L15：`$env:NODE_EXTRA_CA_CERTS = '$env:LOCALAPPDATA\rhy-trimodel-leaf.pem'`
   - L46：`$env:TEMP = '$env:LOCALAPPDATA\Temp'`
   - L47：`$env:TMP = '$env:LOCALAPPDATA\Temp'`
2. **遗传链**：`TriMLC`（8713，pid 19744）整个进程树携带字面量 `TEMP`/`TMP`；派生 fork 时 `TriMLC/src/orchestration/session-bridge.ts:80-92` 通过 `execFileP(..., { env: process.env })` 原样遗传给每一个 fork 子进程。**因此只要仍从 8713 派生，fork1/fork2/fork3 100% 必复发，原「弃槽复 fork」操作面修无效（正式撤回旧裁）**。
3. **宿主 2.1.355→2.1.358 因果定性**：本机实测 `claude --version` = `2.1.358 (Claude Code)`。2.1.358 在 Bash/PowerShell 工具 spawn 前对 `TEMP`/`TMP` 预建临时目录调用 `mkdirSync`，Windows 遇未展开字面量 `$env:` 冒号即炸 `ENOTDIR: not a directory, mkdir '$env:LOCALAPPDATA'`（零命令执行，连 `Write-Output "shell-alive-probe"` 活检亦炸）。`m-cos` 正身（pid 24384）非 8713 启动、携带正常展开的 `TEMP`/`TMP`，故完好无损。
4. **⑤ 修形裁定（双保险）**：
   - **运维面（SDE）**：修正 `C:\Users\jedih\AppData\Local\trimlc-daemon-channel.ps1` L15/L46/L47 单引号为双引号（`"$env:LOCALAPPDATA\..."`），加启动前断言（`$env:TEMP -notmatch '\$env:'`）防再犯，重启 `TriMLC Daemon` 并验证进程内 `TEMP`/`TMP` 为展开后合法目录。
   - **码面防御闸 A（FSD·`TriMLC/src/orchestration/session-bridge.ts`）**：`sendMessage()` 在 `execFileP` 前对子进程 `env` 做卫生消毒——若 `TEMP`/`TMP` 含未展开 `$env:` 字面量，fail-closed 替换为经验证存在的合法目录或拒启，绝不让毒 env 遗传给子进程。

## 二、④ MLC dispatch 桥三度截胡根因（+严禁 D-125 双写红线预警）

1. **代码位置**：`D:\Code\ai\TriMLC\src\server\app.ts:2728-2825`（`POST /internal/v1/agents/:id/message`）：
   - L2730 生成 `taskId = mlc-task-${Date.now()}`；
   - L2761-2769 读 `%LOCALAPPDATA%\trimlc\seats-mresidents.json`，仅当 `row.mode === 'resident'` 时转发至本机 `127.0.0.1:18719/deliver`（`seat-resident-keeper.ts`，pid 30964 LISTENING）；
   - **实勘铁证**：`seats-mresidents.json`（Dec 13 21:43，878B）仅含 4 席（`m-cso`/`m-cmo`/`m-cho`/`m-cfo`）且 `mode` 全为 `"fork"`——**无 `m-cos`，零席为 `"resident"`**；
   - 于是 `residentRoute` 对 `m-cos` 恒返 `null`，100% 跌穿至 L2802 `sendClaudeMessage()` → `session-bridge.ts:77` 硬编码 **`claude -p --resume <sessionId> --fork-session -n m-cos-fork-mlc-task-...`**。
2. **深层架构事实与红线预警**：
   - 本机 `claude agents --json` 实测 15 席（含 `m-cos [cd9a74]` pid 24384，`cwd="D:\\Code\\ai\\TriMetaverse"`，`status="idle"`，`forks: []`）**全部以 `kind: "interactive"` 独立交互进程运行**，并非 `seat-resident-keeper.ts` 持有的 `stream-json` 子进程。
   - **D-125 红线预警**：**严禁通过把 `m-cos` 盲写入 `seats-mresidents.json` 设 `mode: "resident"` 来修分流**——`seat-resident-keeper.ts` 会再拉起第二个 headless `m-cos` 实例，与活体交互席 `m-cos [cd9a74]` 撞成同域双写（直接违反 D-125 同域实例唯一）！
3. **④ 修形裁定（防截胡闸 B + 架构分立）**：
   - **码面防御闸 B（FSD·`TriMLC/src/server/app.ts:2748-2808`）**：当 `session.state === 'interactive'` 且无对应 keeper resident 实例时，**默认 fail-closed 禁止静默 `--fork-session`**（仅显式传 `allowFork: true` 时允许 fork，缺省 `false` 守 D-125 消费面唯一），返回明确错误引导走交互唤醒通道或等待正式迁移。
   - **终态路径**：待 B8-3 `seat-resident-keeper` 按窗口平滑接管常驻席并清旧交互实例（满足 D-125「迁移即清旧」）后，`mode: "resident"` 方可启用，8713 → 18719 `/deliver` 直达正身且零 fork。
   - **续勘并入**：`TCOS_ESCALATED round=2` 直达正身通道核对（确保保留不被拆）及 `/tasks/:id/close` 404 端点族勘定随 ④ 完整方案定稿。

## 三、TriMLC 防御双闸门审：ACCEPTED（2027-01-02T11:19:41Z / 19:19:41+08 现查粘）

- **对象**：`TriMLC` dev `cc9fa7e`（base=`59ca47d`·祖先断言 OK·3 文件 `+706/−6`；TriMLC 惯例版本锚=commit hash）。
- **生产码面全读绿**：
  - 闸 A（`src/orchestration/session-bridge.ts`）：导出纯函数 `isPoisonedTempPath` / `sanitizeSpawnEnv`——拦未展开 `$env:`/`%VAR%`/`${}`/`$()`/`$VAR`/控制字符/相对路径/不存在目录，清 Windows 大小写变体 `/^te?mp$/i` 防 `CreateProcess` 覆盖且不误杀合法 POSIX `TMPDIR`；`sendMessage()` 强制消毒或 fail-closed 返回 `spawn_env_poisoned` 零 `execFileP`；`listAgents()` 尽力消毒不阻断只读列举；D-46 日志零敏感值。
  - 闸 B（`src/server/app.ts`）：导出纯函数 `evaluateInteractiveForkGate` + `POST /internal/v1/agents/:id/message` 接线，`session.state === 'interactive'` 且无 keeper resident 时默认 HTTP `409 interactive_seat_fork_denied` 禁静默 `--fork-session`，仅严格布尔 `allowFork: true` 放行；本席独立扫 `TriMetaverse/scripts` 零既有调用方受影响（blast radius=0）；零触碰 `seats-mresidents.json` 严守 D-125 双写红线。
- **并入件②实勘复核采认**：`/tasks/:id/close` 404 确因唯一正形路由带 `/v1/` 前缀（`TriCompany/src/os/server.ts:422`，精确行号勘正自呈报 L401，结论完全成立）；本机直达正身通道（`SendMessage` / `POST /notify` + `seat-wake-watcher`）零触碰完整保留。
- **轴③测试独立复核**：`npx tsc -p tsconfig.json --noEmit` 绿；定向 `test/dispatch-fork-env-defense-gates.test.ts` **12/12 绿**；全量 `npm test` 首轮 `837 pass / 8 fail`（多出 `#162 power-gate.test.ts` 单文件实跑 **32/0 绿**=并发 flaky）；余 7 fail 逐条独立归因验真既有（`auth-gate-rejection` e1 / `notify-inbox-endpoint` n3 源自 base `59ca47d` / `qa-json-runtime-stub` QA-B+D 既有 / `roster-gating-http` 既有 / `replay-flow` 既有——均与本工零交集；注：Windows worktree 缺 `node_modules` 假读数已主动弃用）。
- **readiness=ACCEPTED·放行 SDE 同窗双修闭环**：`TriMLC` rebuild + 重启 8713（pid 级对表）同窗修 `trimlc-daemon-channel.ps1` L15/L46/L47 单引号为双引号，重启后双探针终验（进程内 `TEMP`/`TMP` 展开 + `POST /internal/v1/agents/m-cos/message` 返回 409）。

## 使用依据

- `C:\Users\jedih\AppData\Local\trimlc-daemon-channel.ps1`（L15/L46/L47 单引号实锚·零含密行读取）
- `D:\Code\ai\TriMLC\src\server\app.ts:2725-2829`·`D:\Code\ai\TriMLC\src\orchestration\session-bridge.ts:71-95`·`seat-resident-keeper.ts:1-240`
- 活体只读探针：`claude --version`（2.1.358）·`claude agents --json`（15 席全 interactive 零 fork）·`netstat -ano`（8713 pid 19744 / 18719 pid 30964 LISTENING）·`seats-mresidents.json`（878B 四席全 fork）
- 纪律：D-125（同域实例唯一·禁双写）·D-46（值面零出）·D-47（现查原值）·D-94（五步形提交）·兜底三律
