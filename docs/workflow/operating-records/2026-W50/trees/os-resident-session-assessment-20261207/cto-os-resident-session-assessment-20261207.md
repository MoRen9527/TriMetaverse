# 常驻会话实勘论证卷（CEO 23:43 三令之三·BOD 转呈·CTO 面）

## 元信息头

> 版本: `v1.0.0`（常驻会话三形态实勘论证）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/os-resident-session-assessment-20261207/cto-os-resident-session-assessment-20261207.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-07T23:53:02+0800`（现查原值·同日）

## §〇 · 背景与 CEO 问

CEO 原意：OS 经桥 TriRMC 驱动 dsh=无头模式；对应 TriMMC 位亦无头，但 TriMMC 现役=常驻会话（14 席 tmux）。dsh 无头可用同一 uuid 重入=间接常驻（session-bridge 现形）；未来过渡 dsh-sdk-client。**CEO 问：常驻会话是否考虑用 claude code agent sdk 方式实现？claude code 能不能（实勘）；将来若不用 claude code，copilot cli、codex cli 等支不支持会话连续性——先论证。**

实勘方法（真值禁凭记忆·三取一 fulfilled）：本机 CLI 实测（claude 2.1.337·现役轨 glm-5.3-flash·隔离目录 cto-probe·暗号植入-退出-重入-断言法）＋ npm/pip 在册现版查证 ＋ 官方文档语义（web 检索·来源见 §尾）。DS 面 MCP 禁令全程有效——实测走 CLI+原生 web 工具。

## §一 · 实勘① claude code headless 同 uuid 重入（本机实测·四发全过）

**环境**：claude CLI 2.1.337（本机）·provider 现役轨=glm-5.3-flash·`-p --output-format json` 形·隔离空目录（避免大 CLAUDE.md 上下文）。

| # | 实测 | 命令形 | 读数 | 判 |
|---|---|---|---|---|
| a | spawn（自动 id） | `claude -p "<植入暗号 TMV-7742>" --output-format json` | init 事件 `session_id=2d65c2e4-2539-4a16-b1ba-5ef707829927`·RESULT=OK | ✓ |
| b | **resume 重入**（新进程） | `claude -p "暗号是什么" --resume 2d65c2e4-…` | EXIT=0·**result="TMV-7742"**（暗号跨进程答出）·session_id 三处=同 id（不 fork） | ✓ **上下文保留实证** |
| c | **显式预指派 id** | `claude -p "<暗号 TMV-8888>" --session-id aaaabbbb-cccc-4ddd-8eee-ffff00001111` | 合法 UUID 接受·spawn 成·session_id=预指派值；非法形（非 UUID 串）`Error: Invalid session ID. Must be a valid UUID.`=**fail-closed 校验** | ✓ **OS 侧可预指派** |
| d | 预指派 id 重入 | `claude -p "第二个暗号是什么" --resume aaaabbbb-…` | EXIT=0·**result="TMV-8888"**·同 id 延续 | ✓ |

**结论（①）**：claude code headless `-p` + `--resume <uuid>` 同 id 重入=**可行·本机四发实证**；`--session-id` 支持预指派（UUID 格式强制=fail-closed）；重入延续同 id 不 fork；上下文跨进程保留（transcript 重入）。bod-quota-wake 通道现用 `-p` 形与此一致。

## §二 · 实勘② Agent SDK session resume/常驻 loop

**在册现版**：npm `@anthropic-ai/claude-agent-sdk` **0.3.337**（latest）·PyPI `claude-agent-sdk` **0.2.190**。本机最小实测=npm 形（Py 形在册未实测·如实标）。

| # | 实测 | 形 | 读数 | 判 |
|---|---|---|---|---|
| a | SDK spawn | `query({prompt, options:{maxTurns:5}})`（node ESM·AsyncGenerator 消费） | `SID=c199eddf-ccf6-475f-9160-cb35ef929f27`·`RESULT=OK` | ✓ |
| b | **SDK resume** | `query({prompt, options:{resume: <sid>, maxTurns:5}})` | `GOT_SID=`同 id·**`RESULT=TMV-9999`**（暗号答出） | ✓ **SDK resume 实证** |
| c | **跨形互操作** | CLI spawn 的会话（2d65c2e4·§一.a/b）用 SDK resume | **`RESULT=TMV-7742`**·同 id | ✓ **CLI↔SDK 同 transcript 底座互操作成立** |

**常驻 loop 支持面**：SDK `query()` 返回 AsyncGenerator·宿主进程内嵌驱动 Claude Code harness（非每次 spawn 独立 CLI 进程）；SDK 双向会话控制面在（实测错误栈可见 `session_state`（idle/requires_action）·`interrupt`·`stop_task`·`cancel_async_message`·streaming input 多轮 enqueue）——**SDK 形=宿主进程常驻+进程内多轮驱动**，比 dsh 无头重入更近「真常驻」（省每拍进程冷启+transcript 全量重建）。maxTurns 过紧报 `Reached maximum number of turns`（error_result·非能力缺陷·调参即解）。

**结论（②）**：SDK resume 支持=**实证**；常驻 loop 形态=宿主进程内嵌 SDK 长驻+双向控制（SDK 文档 `resume`/fork 语义与实测一致·来源：官方 sessions 页 code.claude.com/docs/en/agent-sdk/sessions 经检索面）。

## §三 · 实勘③ codex cli 会话连续性（二手语义·本机未装·如实标）

- **resume 面（web 检索·多来源一致）**：v0.36.0+ 原生 `codex resume`（无参=列表选择／`--last`／`<session-id>` 指定）·`codex continue`（最近会话）；**非交互形=`codex exec resume <session-id> "<prompt>"`**（scripted continuation——headless 连续性支持）。
- 会话按 git repo 目录 scope；fork 支持（`codex fork`·rollout/checkpoint 形）。
- 边缘缺陷：side terminal 续接无可恢复 continuation（issue 23472）。
- **判**：codex cli 会话连续性=**支持（含非交互 resume 形）**；本机未装未实测·语义为二手检索面·引入前须本机实勘一发（与本次同法）。

## §四 · 实勘④ copilot cli 会话连续性（官方语义+实机 spawn 实证·重入受阻本机凭据）

- **实机**：copilot CLI **1.0.117** 本机在役。`copilot -p "<暗号 TMV-5555>"` spawn 成·完成后直接输出 **`Resume copilot --resume=147d8878-9ec9-498c-a8ef-cc1c15d58f3d`**（会话 id+resume 命令形一手实证·UUID 形）。
- **语义面（实机 help+官方文档一致）**：`--resume`（含 `--resume=<sessionId>` 显式形·关联 session working directory）·`--continue`（最近关闭会话）·`sessions` 子命令（管理 saved sessions）·`--connect [<sessionId>]`（remote session）·in-session `/resume` `/continue` picker。
- **Copilot SDK 另有 session persistence**（docs.github.com copilot-sdk/features/session-persistence——程序化 pause/resume 生产形）。
- **端到端重入实测受阻**：`--resume=<id> -p` 重入时 provider 401（`https://api.deepseek.com/anthropic`·本机 `COPILOT_PROVIDER_API_KEY` 键存在但值对 DS 端点失效——凭据值面失准·**非 CLI 能力缺陷**·换有效 key 即通）。
- **判**：copilot cli 会话连续性=**支持（显式 id resume 形在·官方文档+实机 spawn 双证）**；端到端暗号断言因本机凭据未完成·如实标注。

## §五 · 常驻会话三形态对比表（×四维）

| 维度 | A. tmux 交互常驻（现役·TriMMC 14 席） | B. dsh 无头+uuid 重入（间接常驻·TCOS 现形） | C. Agent SDK 常驻 loop（候选） |
|---|---|---|---|
| **上下文保留** | 进程活=上下文真连续（含 live 态·最全） | 重入读 transcript 全量重建（§一 实证跨进程保留）·无进程内存活态；长会话受 compaction 边界影响 | 同 B 底座（transcript）＋**进程内多轮双向**（宿主进程活则 session 连续·省冷启重建） |
| **并发驱动面** | 一 tmux 窗一会话·驱动靠 send-keys（脆：bracketed paste/Enter 吞·tmux 陷阱族在案） | HTTP API 驱动（`POST /internal/v1/agents/{id}/message`·OS 桥现役形）——程序化净·可远程 | SDK 函数调用驱动（宿主进程内嵌）——最净·双向控制面全（interrupt/stop_task/session_state）·但驱动方须与 SDK 同进程（本地宿主） |
| **供应商可换性** | CLI 走 settings env（GLM/DS 切换现役已证） | 同 CLI（dsh 包装 claude·同 settings 面） | 同（SDK options/env·同 provider 面·§二 实测即跑在 glm 轨） |
| **迁移成本** | 现役零 | 低（已实证·session-bridge 现形·TriRMC app.ts 端点在） | 中（executor 从 spawn dsh 改嵌 SDK=宿主进程改造+npm 依赖版本管理；SDK 与 CLI 同 transcript 底座·§二.c 跨形互操作实证=数据面零迁移） |

## §六 · dsh-sdk-client 过渡路线兼容判读（⑥）

- **同底座实锚**：CLI／SDK spawn 的会话同落 `~/.claude/projects/<dir>/<sid>.jsonl` transcript 仓；**跨形 resume 实证**（§二.c：CLI 造·SDK 续·暗号保留·同 id）——**dsh（包装 CLI）↔ SDK 会话互转零数据迁移**。
- **过渡序判读**：阶段一（现役 dsh 重入=间接常驻）已实证可用·不须动；阶段二（dsh-sdk-client=executor 嵌 SDK）可**按席渐进**（每席切换点=一次 `--resume` 语义切换·session id 不变·上下文连续）——**过渡兼容成立**（互操作实锚）。
- 风险面：SDK 版本迭代快（0.3.x）——嵌 SDK=宿主进程依赖管理成本（锁版+升级窗）；SDK 双向控制面（idle/interrupt）与 OS 派工面的状态机对表=阶段二设计件（候 030 卷收口）。

## §七 · CTO 技术判断（大白话给 CEO）

1. **「claude code 能不能」——能，已实测**：headless 下同一会话 id 反复重入、上下文不忘（暗号两次全对）、还能预先指定 id（OS 好管）；SDK 更进一步——能在咱们自己的常驻进程里直接驱动会话，不用每次冷启动，且跟命令行造的会话互相认（同一个存储底座）。
2. **「常驻会话要不要用 SDK」——方向对，分两步走**：现在 dsh 重入这层已经够用且在役（TCOS 四锚已过），不用急动；下一步把 executor 从「每次拉起 dsh」改成「常驻进程里嵌 SDK」，好处是省冷启动、驱动面更干净、还有打断/停任务这类控制手柄。两步之间会话无缝（实测互认），随时可切、可回。
3. **「将来不用 claude code 行不行」——备胎在**：codex cli 有原生 resume（含非交互形），copilot cli 有显式 id 的 resume（本机实测到 spawn 给 id 这步，重入那步卡在本机 DS 凭据过期，跟工具能力无关）。但两家本机都还没做完整暗号实测，真要切过去之前得照今天同法各勘一轮。
4. **建议**：三形态不是三选一——A（tmux）管交互值守、B（dsh 重入）管 OS 无头派工（现役）、C（SDK）作为 B 的升级态排进 030 论证卷候裁；copilot/codex 作供应商备份面记档不投入。

## §八 · 实测记录底账

- 隔离实测目录：`C:/Users/jedih/AppData/Local/Temp/cto-probe/`（q1.mjs/q2.mjs/resume-test.json/sid-test.json/sid-resume.json 在档·探针产物不进生产位）。
- 模型轨读数：CLI spawn 头部 `[claude-code:unrecognized_model] {"model":"glm-5.3-flash","query_source":"sdk"}`（警告不影响运行）。
- session id 值面（非密钥·可落卷）：2d65c2e4-2539-4a16-b1ba-5ef707829927（TMV-7742）／aaaabbbb-cccc-4ddd-8eee-ffff00001111（TMV-8888）／c199eddf-ccf6-475f-9160-cb35ef929f27（TMV-9999）／147d8878-9ec9-498c-a8ef-cc1c15d58f3d（TMV-5555·copilot）。
- 语义来源（二手面）：官方 headless/sessions 页（code.claude.com·域验证挡直拉·经检索面多来源交叉）；codex：verdent.ai/AgentGit/github issue 23472/discussion 1076；copilot：docs.github.com（cli-command-reference/session-persistence/chronicle）。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
