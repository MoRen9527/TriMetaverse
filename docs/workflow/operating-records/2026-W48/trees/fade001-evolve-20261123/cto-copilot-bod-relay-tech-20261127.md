# CTO 技术卷·bod 换 Copilot 宿主的通信可达性（2026-11-27）

- sourceOfTruth: 本卷（trees/fade001-evolve-20261123/cto-copilot-bod-relay-tech-20261127.md·技术面）
- syncMode: write-time
- 承接: CEO 21:40 令（BOD 转 21:41）——bod 由 Claude Code 改 Copilot 宿主（加载 `.github/agents/board.agent.md`）的四问+实测项；产品面归 CPO。

## §一 · 实证读数（本机现查·2026-11-27 21:4x·只读探测）

| # | 事实 | 证据锚 |
|---|---|---|
| 1 | Copilot CLI 在位：`copilot --version`=**1.0.75**（shim=`AppData/Roaming/npm/copilot.cmd`）；VS Code=1.147.0 | 现查 |
| 2 | **Copilot CLI 包内 hook 事件枚举含 `UserPromptSubmit`**：`_vsCodeCompat: enum([SessionStart, SessionEnd, UserPromptSubmit, PreToolUse, PreMcpToolCall, PostToolUse, PostToolUseFailure, ErrorOccurred, Stop, SubagentStop, SubagentStart, PreCompact, PermissionRequest, Notification])` | 全局包 `@github/copilot` 1.0.51 `app.js`（与 shim 所报 1.0.75 非同一实装·事件面以 1.0.51 包为证） |
| 3 | `copilot --help` **不列 hook 字样**；列有 `--acp`（Agent Client Protocol server）·`--agent <agent>`·MCP 配置面 | 现查 |
| 4 | 仓内 Copilot hook 先例：`.github/hooks/ceo-chief-of-staff-workflow-sync.json`（**`PostToolUse`**→`ceo-chief-of-staff-workflow-sync.py`·输出=`systemMessage` JSON 形） | 件在仓 |
| 5 | **CC 侧信箱注入器=`~/.claude/settings.json` 的 `UserPromptSubmit`→`node D:/Code/ai/TriMLC/scripts/notify-inject.cjs`**（席位=cwd 推导·主树→`bod`·读信箱打印 `[M-SG NOTIFY]` 行·标读 token=`TRILC_INTERNAL_TOKEN` env·缺则跳过）——**仅 CC 宿主执行** | 用户级 settings（只核事件名与命令名·零值面）+注入器头注 |
| 6 | Board copilot 面 `.github/agents/board.agent.md` frontmatter=name/description/user-invocable·**无 `tools:` 行**（=继承默认工具面） | 件在仓 |
| 7 | 信箱写面=`/internal/v1/notify*`（本机 8713·`X-Internal-Token`=`TRILC_INTERNAL_TOKEN`·源=daemon env/.env·守**全部** `/internal/v1` 写面含 cron） | TriMLC 注入器头注+lg-026 设计卷+TriRMC runbook |

## §二 · 四问直答

1. **UserPromptSubmit 等价**：**Copilot CLI 面有**（§一#2 事件枚举实证）；**VS Code 聊天面会话是否执行 `.github/hooks`=未验·不得推定**。注入器可复用（逻辑宿主无关）但**输出契约须适配**：CC=stdout 文本即上下文；Copilot 先例=`systemMessage` JSON（§一#4）——Copilot 的 UserPromptSubmit 输出能否进模型上下文=**须实测**。
2. **SendMessage/ListAgents 等价**：**无**（CC 专有 uds 管道·Copilot 不参与）。候选程序化通道=`--acp`（外部控制器驱动会话·**未验**）。
3. **bod→信箱**：工具面——Board 无 `tools:` 限制→Copilot CLI 默认工具面含 shell→`curl` POST 可行（**未实跑**）；**鉴权=内部令牌·不建议交 bod**（令牌守全 `/internal/v1` 写面·与 lg-026「凭证边界」相悖）→建议 scoped 包装（端点白名单+600 文件内读 token）或 letter-store 文件落箱。
4. **回信闭环**：mailbox(target_seat=bod)→**须 UserPromptSubmit 注入才可见**·且注入只在 bod **下一次提交**时发生（CC/Copilot 同限：信到箱≠唤醒）。**闭环三条件**：①宿主执行该 hook ②注入器输出契约适配 ③CEO 下一次输入触发（与现 CC 形同）。**无 hook=不闭环**（只剩人贴原文=非闭环）。

## §三 · 实测项（CC→CC 窗间操作）——**未执行·理由**

- Windows 无 tmux 式定向通道：CC→CC 键入=**前台焦点自动化**（抢 CEO 桌面焦点·不可靠）；
- 更重：**目标会话无法区分「人打字」与「代理打字」**——「准删」是真实批准件·CAO 明示条件=**其会话直接用户一句**·代理键入=伪造用户通道（今日「peer 不能当用户批准」同族）→**不做**。
- CC→CC 的可审计窗间通道=**SendMessage**（今日在役·逐信 msg_id 可查）——这才是代理该用的「窗间操作」。
- Copilot 侧等效：ACP 控制器或 VS Code 输入自动化——同样的出处问题·**不建议作批准通道**。
- **建议**：CEO 在 CAO 窗**亲手**输入「准删」（人操作=出处完整）·或 CAO 自定「转达批准」受理形。

## §四 · 结论与建议

- **换宿主可行性**：Copilot **CLI 面=可闭环**（须先实测两件：UserPromptSubmit hook 实跑+注入器输出契约）；**VS Code 聊天面=未验**。
- **代价**：失 SendMessage（COS 代发代收=信量翻倍+时延）·失 ListAgents（路由须静态化）。
- **建议**：先实测两件再裁；**实测闭环前 CC 留为 bod 主位**。

## §五 · 勘正与实证（2026-11-28·CTO·bod-copilot 验收三红后读包+活体实测）

本卷 §一#4／§四 当时把输出契约写成 `systemMessage`（据仓内参照件形）——**勘正**：读 `@github/copilot` 1.0.51 `app.js` 并在临时项目实测，事实如下：

| # | 事实 | 依据 |
|---|---|---|
| 1 | 仓库钩子加载路径＝git 根下 `.github/hooks/**/*.json`（glob·逐个校验 `{version?, disableAllHooks?, hooks:{…}}`）；用户级钩子目录＝`~/.copilot/hooks/` | app.js `d$e`/`ILs`/`createSession`/`loadAllHooks` |
| 2 | 事件名 PascalCase（`UserPromptSubmit` 等）被归一化到 camelCase（`userPromptSubmitted`）并带 `_vsCodeCompat` 语义 | `u$e`/`HVr` |
| 3 | 命令字段 `command` 归一到 bash/powershell 两键；**Windows 下由 PowerShell 执行**（`-nop -nol -c`）；`timeout`→`timeoutSec`；hook 输入 JSON 写入子进程 stdin | `Noe`/`a$e` |
| 4 | **输出契约**：stdout 先 `JSON.parse`；`userPromptSubmitted` 只消费 `additionalContext`／`modifiedPrompt`／`suppressOutput`／`handled`／`responseContent`——`{"systemMessage":…}` 不在消费集＝静默丢弃（三红实锚） | `GR`/`HLs`/结果映射 |
| 5 | **文件夹受信前置**：仓库钩子仅在文件夹受信（`trustedFolders`·用户 settings.json）时加载；提示模式另可开关 `GITHUB_COPILOT_PROMPT_MODE_REPO_HOOKS=true` | 提示模式分支 `x7`/`rH.isFolderTrusted` |
| 6 | 实测（临时项目·`copilot -p`）：钩子输出 `{"additionalContext":"MARKER-ZQ7…"}`＋开关开 → 模型答 `ZQ7` ✓；开关关 → `NONE`（未加载） | `%TEMP%\cto-copilot-hook-proto` |

处置：注入器 copilot 分支改输出 `{"additionalContext": …}`（TriMLC `346729b`）；受信＝CEO/BOD 窗内一步；受信后重启 copilot bod 再验三读数。

## §六 · 勘正与 DP-054 定谳（2026-11-29·CTO·活体对照实测）

- **受信名单的文件**：§五#5 把 `trustedFolders` 记在 `~/.copilot/settings.json`，勘正为**自动管理的 `~/.copilot/config.json`**——读该键的存储对象带文件头注释「User settings belong in settings.json. This file is managed automatically.」，运行体警告原文亦指此路径。判定＝取双方真实路径后做「等于或位于其下」的包含判断，Windows 下不分大小写，正反斜杠经归一化后无差别。写进 settings.json 的 trustedFolders 不被读取。
- **运行体**：实际运行的是自更新的 copilot.exe（@github/copilot-win32-x64·现报 1.0.117）；app.js（1.0.51）是回落代码，二进制内脚本是压缩存放、静态串搜不可得——涉运行体行为一律以活体对照实测为准。
- **DP-054 定谳**：合成信箱（只含一封带标记假信·`TRIMC_NOTIFY_MAILBOX` 指向·`TRILC_PORT=1` 使标读不可达）→ CEO 同款命令仅带启动壳开关跑提示模式 → 模型逐字复述标记。链路通；CEO 两跑答「无系统通知」是 bod 未读为 0 时的正确答案。
- **「not trusted」警告**：原文为「因目录未受信，跳过工作区 MCP 服务器（.mcp.json）」，说的是 MCP 服务器而非钩子。`COPILOT_ALLOW_ALL=true` 与 `--trust-folder`（仅当次提示模式会话·不保存受信）均可消除，但与收信无关；前者属配置变更，须 CEO 直接确认。
- **结构性提醒**：CC 董事会会话与 Copilot 董事会同席（bod）同信箱，先提交者把信标已读；「复述最新通知」不是可靠的健康探针。
- **探针正形（零副作用）**：注入器读的信箱路径键名是 `TRIMC_NOTIFY_MAILBOX`（M 面拼写，不是 TRILC）。先让注入器单独跑验探针自身，再验整链。
- **闸误拦留痕**：脚本内含 cmd /c 字样时，末尾对 TEMP 自建文件的 Remove-Item 被路径保护闸按「系统路径 /c」拦下；未换道重试，改用无需删除的合成信箱。

---
—— CTO 小狄（m-cto）·写前现查 2026-11-27T13:42:32Z（+0800=21:42）
