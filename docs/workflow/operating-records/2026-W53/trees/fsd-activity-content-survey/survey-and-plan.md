# activity 思考/工具内容缺位——全链数据面实勘与跨仓方案（§1756 件②·独立勘定卷）

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W53/trees/fsd-activity-content-survey/survey-and-plan.md
> syncMode: 全链实勘定谳+跨仓方案（候 CTO 裁后另窗跨机落码·不阻 0.9.40 单仓呈现窗）
> lastSyncedAt: 2027-01-02T19:21:31+08:00（Hook 现查原样粘贴·写前核实）

## 一、现象与 CEO 诉求（§1756）

0.9.39 实窗验收：发信✓、双文消✓、`0.9.38` thinking 摘要展开代码已在装，但 CEO 实窗仍只看到：
- `∴ c-duty-cos 思考中…`（无思考过程文本）
- `● c-duty-cos bash`（无具体执行命令）
CEO 要求：「思考打印出思考过程，工具打印出工具命令，去参考下 claude code 和 r-ink-tui」。

## 二、全链数据面实勘铁证（dsh 0.3.0-rc.4 → council-acp → TriCompany server → TriRLC TUI）

**核心结论：不是上游模型/dsh 没发数据，也不是 TUI 没渲染——数据在链路第②站（TCOS `council-acp/acp-client.ts`）就被代码主动丢弃了，且第③④站硬截断 80 字过窄。**

| 链路站 | 运行位置 / 真源源码 | 现役实际行为（源码实锚） | 丢失内容 |
|---|---|---|---|
| ① dsh ACP 引擎 | TCOS `/srv/fleet/dsh-locked-0.3.0-rc.4/node_modules/@deepseek-ai/dsh-acp/lib/index.js` | **已完整下发真实数据**：<br>• 思考：`{ sessionUpdate: "agent_thought_chunk", content: { type: "text", text: block.text } }`<br>• 工具：`{ sessionUpdate: "tool_call", toolCallId, title: String(data?.name ?? "tool"), kind: "other", status: "in_progress", rawInput: data?.arguments }`<br>• 工具终态：`{ sessionUpdate: "tool_call_update", toolCallId, status: "completed" \| "failed" }` | **零丢失**（思考正文在 `content.text`，完整命令/参数在 `tool_call.rawInput`） |
| ② council-acp 桥 | TCOS pid 2726272/2726273（cwd `/srv/fleet/council-acp-tos`·源 `TriRLC/src/council-acp/acp-client.ts:118-130`） | • L118-123 `agent_thought_chunk`：取了 `upd.content` 却**完全未读 `content.text`**，硬编码发 `onActivity({ phase: 'thinking', summary: '思考中' })`！<br>• L124-129 `tool_call`：仅取 `String(upd.title ?? upd.kind ?? '工具调用').slice(0, 40)`（`title` 只是工具名如 `"bash"`），**完全未读 `upd.rawInput`**！<br>• **二次丢弃**：`prevPhase !== 'thinking'` / `prevPhase !== 'tool_use'` 相位节流导致整轮思考只发第一条占位词，**连续第 2 次起所有工具调用全部被静默吞掉**！ | **主丢弃点（100% 思考内容 + 100% 工具参数 + 第 2 个起全部后续工具调用）** |
| ③ daemon POST + TCOS server | `TriRLC/src/council-acp/daemon.ts:170-177` + TCOS `/srv/fleet/TriCompany/src/os/server.ts:949-964` | `summary = String(b.summary ?? '').slice(0, 80)`（80 字硬截断），经 `broadcastCouncil({ type: 'council_activity', seat, phase, summary })` 原样广播 | 命令/思考摘要超 80 字符即腰斩 |
| ④ TABLET TUI | `TriRLC/src/cli/thc-meeting-tui.ts:175,372` | 再次 `.slice(0, 80)`，经 `activityLabel` 仅拼 `${seat} ${summary}`（无 CC `● Bash(cmd)` 风格格式化），0.9.40 已走 `emitLine` 清行首 `❯ ` | 若中游给够内容，TUI 展示层只需放宽截断+CC 风格格式化 |

## 三、Claude Code / r-ink-tui 对标锚（卷 B 实读）

1. `TriCode/src/r-ink-tui/acp/session-mapping.ts:6-8,22,148-174`：
   - `agent_thought_chunk`：拼接 `content.text` 传给 `ThinkingLine`
   - `tool_call`：读 `update.rawInput`（string 或 `JSON.stringify(update.rawInput)`）作为 `toolCalls[].arguments`，**不做同相位吞并**（每个 `toolCallId` 独立一条）
2. `TriCode/src/r-ink-tui/components/ThinkingLine.tsx:7-16`：
   - 展开态印思考内容预览：`content.slice(0, 200) + (content.length > 200 ? '…' : '')`（dim）
3. `TriCode/src/r-ink-tui/components/ToolCallLine.tsx:36-80`：
   - 从 `argsJson` 提取核心参数：`Bash` → `obj.command`（截 50 字符）、`Read`/`Write`/`Edit` → `obj.file_path`、`Grep`/`Glob` → `obj.pattern`、通用 → 前 2 个 `k: v`
   - 格式：`● Bash(<cmd>)` / `● Read(<path>)`（单行可读、不刷整段 JSON）

## 四、跨仓/跨机改造方案（候 CTO 裁后另窗落码）

**拓扑判定**：涉及 **TCOS 机现役 `/srv/fleet/council-acp-tos`（pid 2726272/2726273）+ TCOS `TriCompany/src/os/server.ts`（pid 2719285）+ TABLET `TriRLC` TUI**——属跨机跨仓三端联动，严格依 CTO 19:10 排程裁**不并入 0.9.40 单仓呈现窗**，另窗协同推装。

### 建议改形（四点最小闭环）

1. **`TriRLC/src/council-acp/acp-client.ts`（核心修补·双落点：本机仓 + TCOS `/srv/fleet/council-acp-tos` rebuild 重启）**：
   - 新增纯函数 `summarizeThoughtText(text: string, maxLen = 120): string`：取首非空行（去 markdown 杂符/压空白）截 120 字（对标 `ThinkingLine` 预览）。
   - 新增纯函数 `summarizeToolCall(title: string, kind: string, rawInput: unknown): string`（对标 `ToolCallLine.extractArg`）：
     - 解析 `rawInput`（object 或 JSON string）：优先提取 `command`（Bash/shell，取首行截 90 字）、`file_path`/`path`（Read/Write/Edit）、`pattern`（Grep/Glob）、`query`/`url`；其余对象取前 2 个 `k=v`；无 `rawInput` 时兜底 `title || kind || '工具调用'`。
     - 输出形：`${toolName}(${argSummary})`（如 `Bash(cat >> /tmp/foo)`、`Read(src/app.ts)`），空参时输出 `${toolName}`。
   - **解除同相位吞并节流**（关键！）：
     - `agent_thought_chunk`：累积 `thoughtBuf += delta`；取首句稳定摘要（首达即 emit 一次，或满首行/40 字增量且与上次 emit 不同时再 emit，总限每轮最多 2~3 次防刷屏——具体节流粒度候 CTO 裁：建议「首句/达 60 字 emit 一次 + 换工具/消息前不再刷屏」，既出真实思考摘要又防逐 token 刷屏！）。
     - `tool_call`：**改按 `toolCallId` 去重（`seenToolCallIds = new Set<string>()`）替代 `prevPhase !== 'tool_use'`**——每个新 `toolCallId` 必 emit 一次真实 `Bash(cmd)` / `Read(path)`，连续多工具调用逐条可见零吞并！
     - `tool_call_update`：仅 `status === 'failed'` 时可选补发一条失败态（正常 completed 零噪声防双行）。
2. **`TriCompany/src/os/server.ts:960`（TCOS server·可选同窗或放宽上限）**：
   - `/v1/council/activity` 截断上限由 `.slice(0, 80)` 放宽至 `.slice(0, 180)`（与 `ThinkingLine` 200 字同档，足够容纳 `Bash(<完整常用命令>)` 与思考首句，保留上限防 DoS）。
   - 同时确认 `council-acp` 收到 `agent_thought_chunk` 与 `tool_call` 时，是否在 TCOS `/srv/fleet/council-acp-tos` 实测抓一帧真 wire 验证 `rawInput` 结构与 `dsh-acp/lib/index.js` 一致。
3. **`TriRLC/src/cli/thc-meeting-tui.ts:175,372`（TABLET TUI·下版 `0.9.41` 或随 IPD 窗）**：
   - L372 `.slice(0, 80)` 放宽至 `.slice(0, 180)` 与 server 对齐；
   - `activityLabel` 微调：若 `summary` 已是 `Bash(...)` 形则直显 `${seat} ${summary}`（零改既有 `TT-Yb` 契约），保留 `thinking` 摘要展示（无摘要才降级 `${seat} 思考中…`，有摘要显 `${seat} 思考：${summary}` 或 `${seat} 思考中… ${summary}`）。
4. **验收锚（候裁）**：
   - 白盒：`acp-client` 喂真实 `dsh 0.3.0-rc.4` wire 帧（`agent_thought_chunk` 含真实中文思考文本 + 连续 2 个不同 `toolCallId` 的 `tool_call` 带 `rawInput: { command: "ls -la /srv/fleet" }`）→ 断言发出 1 条含思考文本摘要 + **2 条**分别含 `ls -la` 与第二命令的 activity（零吞并）；
   - 真机：TCOS 重启 `council-acp-tos` + `os/server.js` + TABLET TUI 升级后，CEO 实窗见 `∴ c-duty-cos 思考中… <真实思考首句>` 与 `● c-duty-cos Bash(<真实命令>)`（连续多工具逐行可见）。

## 五、技术债 / 风险如实标记

- **TD-F14（部署面）**：TCOS `/srv/fleet/council-acp-tos`（pid 2726272/2726273）为独立部署目录（非 `/srv/fleet/TriRLC`），需在 SDE 推装窗核对源目录与 git lineage（防同源分叉覆写）。
- **TD-F15（脱敏红线 D-46）**：`tool_call.rawInput` 可能包含 token/密码环境变量（如 curl `-H "x-tos-caller-token: ..."`），`summarizeToolCall` 输出前须做基础敏感值掩码（`token=`/`authorization:`/`Bearer ` 后值段替 `[REDACTED]`），防进广播流与终端屏！

## 六、TD-F14 双前置实测闭合 + CTO 三点裁落码提交（2027-01-02 19:31+08）

1. **TD-F14① lineage 排雷（已销·本席与 SDE 双通道独立互证）**：
   - `/srv/fleet/council-acp-tos` 非 git 仓（overlay 部署目录，package.json 标称 `trirlc 0.9.19`）；逐文件 sha256 比对：`daemon.js`（`0d9fd279`）与 `main.js`（`540f0c09`）与本机 `TriRLC` **逐字节相同**；唯一差异 `acp-client.js`（`6246ab12` vs 本机 `1f9d0a12`）仅差 17 行 diff = 本机 0.9.39 刚加的 6 行 `bodyTrim===subjTrim` 同文去重。**零 TCOS 现场私改、零分叉覆写风险**。
   - 启动形：systemd 双 unit `council-acp-cos.service` + `council-acp-coo.service`，WorkingDirectory=`/srv/fleet/council-acp-tos`，ExecStart=`/opt/node22/bin/node dist/council-acp/main.js`。
2. **TD-F14② `dsh 0.3.0-rc.4` 真 wire 36 会话实测闭合**：
   - 多帧 zstd 解压全部 36 个持久化会话，实抓 958 条真实 `tool/call`：`{"bash":876,"read":34,"grep":15,"list_agents":13,"job_kill":9,"glob":7,"job_list":2,"job_output":2}`；
   - 键形实证：`bash`→`['description','command']`（`arguments` 为 JSON string，dsh-acp 经 `parseToolArguments` 转对象入 `rawInput`），`read`→`['file_path']`，`grep`/`glob`→`['pattern']`，`assistant/message` 含 `{type:"reasoning",text:"..."}` → `agent_thought_chunk.content.text`。
3. **双仓落码提交（全回流源仓构建，严禁只改运行目录）**：
   - `TriRLC dev e54068a`（暂占 `0.9.41`，IPD 骨架窗顺延 `0.9.42` 候 CTO 裁）：`redactSensitiveText`（D-46 全族先脱敏后截断硬门）+ `summarizeThoughtText`(120 字) + `summarizeToolCall` + 裁②精细节流（`toolCallId` 去重 / `tool_call` 重置 `thoughtBuf` / 每轮思考上限 4 次 / `tool_call_update` 仅 `failed` 补发）+ TUI `.slice(0, 180)` & `activityLabel` 卫生；定向 119/0 + `npm test` 1031/5 精确。
   - `TriCompany dev efc7215`（base `814b4ed`）：`/v1/council/activity` 截断放宽 80→180（零增删 wire 字段）+ `WS-7b`；`ws.test` 9/9 + `os/*.test.mjs` 213/1（唯 M1 既有）。
4. **TD-F14 状态**：**已销**（TD-F15 已落码实现+白盒 AC-1 覆全，待门审放行后一并销项）。
