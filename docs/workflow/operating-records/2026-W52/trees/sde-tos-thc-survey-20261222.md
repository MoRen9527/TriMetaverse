# SDE 实勘卷 · TOS 二项（①现成派工调用面 ②THC 工具面）

- sourceOfTruth: 本件=SDE 执 COS 转办 CEO 令实勘 TOS 二项（台账承录 18f01b20a · BOD 台账 §1060/§1061）；只读取数·零在役改动
- syncMode: 树协议落卷（回报 COS → BOD 承录转呈 CEO）
- lastSyncedAt: 2026-12-22T08:15:34Z（date 现查原值整串粘贴）

## 结论先行（二项一眼）

| 项 | 结论 |
|---|---|
| ① TOS 有否 trilc-executor/dispatchAsync 类现成调用面（打 TriRLC `/internal/v1/tasks/submit` 或 `/internal/v1/agent`） | **没有在役现成调用面**打这两个端点。TOS 在役的是另一族执行器 `DaemonDispatchExecutor` → **POST `/internal/v1/agents/{employeeId}/message`**（r- → TOS 8711 隧道口 → 目标机 TriRLC）；入口=TCOS 8708 `POST /v1/dispatch` + `/srv/fleet/bin/tcos-dispatch.mjs` + 库函数 `dispatchAsync` + `tcos-probe.mjs`。旧形 tasks/submit+SSE 只存于 TriMMC/TriOrchKit 只读仓源码副本（零导入方·非在役）。`/internal/v1/agent` 唯一调用方=preflight 模型供给探针（8710·非派工面）。 |
| ② TOS 上 THC 当前注册/可用工具面 | **现役只有 BOD 单席走 THC**：`/srv/fleet/bin/bod-chat` → `dist/cli.js chat --acp-ssh board@localhost` → ssh `dsh22 --profile acp-board`（dsh 0.3.0-rc.4）→ **该模式下 THC 是纯 TUI/ACP 客户端，不注册本地工具**；模型侧工具面=dsh 自有（dsh-base bundle），**不是 TriRLC 那套**。THC 自己的工具注册面在代码里存在（headless 13 名；daemon 14+plan+shell_exec+MCPTool条件+letter_*条件），但这两条路径在 TOS 非现役（无 TriRLC daemon 在 TOS·daemon 在目标机）。 |

## ① TOS 现成调用面 · 实勘读数（TOS 39.108.232.105 · fleet@ · 只读）

### ①-A 在役的现成调用面（TOS 现役链·真身）

- **执行器**：`DaemonDispatchExecutor` — `/srv/fleet/TriCompany/src/os/trilc-executor.ts`（dist `dist/src/os/trilc-executor.js`·部署 current 同步含）→ `execute()` 拼 `POST ${route.url}/internal/v1/agents/{employeeId}/message`（body `{message, timeoutMs}`·头 `x-internal-token` 取 `route.tokenEnv`）（trilc-executor.ts:131）。
- **路由表**（tcos.env·键/URL 读·无值面）：`r-duty-`→8710·`r-`→`http://127.0.0.1:8711`（tokenEnv TCOS_TOKEN_RLC）·`m-duty-`→8712·`m-`→8713。→ **r-* 席（r-cos 等）→ TOS 8711（legS 隧道口）→ 目标机 TriRLC 8711**；`/internal/v1/agents/{id}/message` 端点 TriRLC app.ts:2609 实存（seatManager.deliver·回 `{ok,reply,task}`）。
- **入口（四）**：
  1. TCOS 8708 `POST /v1/dispatch`（src/os/server.ts:386·caller 鉴权 requireCaller·routeDispatch→executor；8708 healthz `routes_loaded:true, auth.caller:true` 现查）
  2. `/srv/fleet/bin/tcos-dispatch.mjs`（独立 CLI：`--employee <id> --message <text>`·load tcos.env→`DaemonDispatchExecutor(routes)`→execute）
  3. 库函数 `dispatchAsync`（src/os/dispatch-proxy.ts:232·index.ts 导出·OS 派发管道 Step6；调用方示例=`scripts/ops/tcos-probe.mjs:112`）
  4. `scripts/ops/tcos-probe.mjs`（部署 current 含·探针脚本·另用 `POST /internal/v1/agents` spawn 形）
- 另：`DaemonDispatchExecutor` 有 DEM-054 acp 池增量分支（routes 未命中→roster 判别→spawn `TriCode/dist/r-ink-tui/acp/dispatch-bridge.js --profile acp-<seat>`；不涉 TriRLC 端点）。
- `clear-executor.py`：只读 8708 `GET /v1/dispatch/journal`（`x-tos-caller: ceo`）——读面·不调 TriRLC。bod-relay：零 TriRLC 引用。
- TOS 8711 隧道口现态：127.0.0.1:8711 LISTEN sshd（目标机 legS 反向）· `curl /healthz`=200 trirlc（昨夜 relay 施工口径照旧）。

### ①-B 点名二端点（tasks/submit · /internal/v1/agent）的 TOS 调用方

- **`/internal/v1/tasks/submit` 在役调用方 = 无**。全 TOS 搜（excl node_modules/.git/.npm/.cache）命中只在**只读仓源码副本**：
  - `/srv/fleet/TriMMC/src/orchestration/trilc-executor.ts`（`TriRLCDispatchExecutor`：POST `/internal/v1/tasks/submit` → GET `/internal/v1/sessions/{id}/stream` SSE）——**零导入方**（TriMMC src 内无 import 本件）；TriMMC 服务跑在 sg·非 TOS 在役。
  - `/srv/fleet/TriOrchKit/src/orchestration/trilc-executor.ts` 同件（零导入方·非在役）。
  - `/srv/fleet/TriMLC/src/company/init-selfcheck.ts`（TriMLC 自检内部 POST 127.0.0.1:<port>/internal/v1/tasks/submit）——TriMLC 在 dev 不在 TOS。
  - TriRLC `src/server/app.ts:3766` 为端点实现本身（非调用方）。
- **`/internal/v1/agent` 在役唯一调用方 = 模型供给探针**：`/srv/fleet/TriCompany/runtime/cognition/preflight.py:805` `TRICO_SUPPLY_AGENT_URL` 缺省 `http://127.0.0.1:8710/internal/v1/agent`（+ `agent_supply_check.py:29` 同缺省）——preflight `model_supply` 断言（maxTurns=1 活体探针）·打的是 **8710（河源 TriRMC）** 缺省·非 TriRLC 8711·非派工面。
- 结论：CEO 点名的「向 TriRLC /internal/v1/tasks/submit 派工 / 对 TriRLC daemon 调 /internal/v1/agent」的现成调用脚本/服务在 TOS **不存在**；TOS 现成派工面只有 ①-A 的 `/internal/v1/agents/{id}/message` 族。

## ② TOS 的 THC 工具面 · 实勘读数

### ②-A THC 是什么/在哪（TOS 现势）

- **THC 本体** = TriRLC 仓 CLI：`/srv/fleet/TriRLC/dist/cli.js`（package `trirlc` 0.9.1·branch `dem054-tui-ssh-entry`·top `87b73a3`·dist built 2026-12-19 21:25）+ TriCode TUI 库（`/srv/fleet/TriCode`·branch `tui-acp-ssh-relay`·top `96c86ee`·`@trimetaverse/tricode`）。
- **TOS 现役入口唯一**：`/srv/fleet/bin/bod-chat` → `exec node /srv/fleet/TriRLC/dist/cli.js chat --acp-ssh board@localhost`（BOD 单席·12-19 切换）。其余 14 席仍 dsh acp 形（不动）。
- **--acp-ssh 实际链路**（TriCode `src/r-ink-tui/acp/ssh-transport.ts`）：`ssh fleet@localhost "cd /srv/fleet && /srv/fleet/dsh22-current --profile acp-board"` → `dsh22` = `/srv/fleet/dsh-locked-0.3.0-rc.4/dsh22`（dsh 0.3.0-rc.4·`--version` 实读）。profile `acp-board` = dsh bundles `@deepseek-ai/dsh-base` + `@deepseek-ai/dsh-acp-app`（`~/.dsh/profiles/acp-board/package.json`）。
- 现查进程：`dsh --profile acp-board` pid 163714（2 天+ 在跑）；**无 TriRLC daemon / 无 cli.js 常驻进程在 TOS**（TOS 8711 是到目标机 TriRLC 的反向隧道口）。

### ②-B TOS 现役 BOD 会话（THC TUI → dsh acp-board）的工具面

- 该模式下 THC 进程只做 TUI + ACP 客户端（`cli.ts` acp-ssh 早出分支→`startChatTui`→`backend:'acp-ssh'`·**本地不注册任何工具**）。
- 模型侧工具面 = **dsh acp-board 自有**：`dsh-base/cordis.patch.yml` bundle 启用条目实读——tool-bash · tool-pwsh · tool-jobs · tool-fs · tool-fs-search · tool-skill · tool-agent-team · tool-subagent-control · tool-subagent · tool-subagent-fork · tool-workflow · tool-call-timeout-policy · tool-todo · tool-goal · tool-web · tool-registry-native · tool-registry-ptc · tools（dsh-tools）· user-questions · plan-mode · skill · mcp-resources 等（插件 id 级实锚·非模型可见工具名逐字表）。
- → **不是 TriRLC 那套**（Read/Write/Edit/… 名单是 TriRLC `src/tools/*` 注册表）。

### ②-C THC 自己的工具注册面（代码在 TOS 仓里·但非 TOS 现役路径）

两处注册面：

**headless 面**（`src/cli/chat-headless.ts:74-88`·`chat --headless`·stream-json 席位会话·TOS 无现役进程）toolRegistrars 11 项→13 名：
Read · Write · Edit · Glob · Grep · LS · TodoWrite · TaskCreate · TaskList · TaskUpdate · SendMessage · AgentTool · shell_exec
（seat policy 过滤：TOS 无 `seats-rlocal.json` → allowedTools=null 不过滤全注册·write 白名单未配=fail-closed 受控拒写。**无 SkillTool/ask_user_question/plan-mode/MCPTool/letter_\***）

**daemon 面**（`src/index.ts` main + `src/server/app.ts`·TOS 无 TriRLC daemon 运行）：
- 14 CC-equivalent：Read · Write · Edit · Glob · Grep · LS · TodoWrite · TaskCreate · TaskList · TaskUpdate · SendMessage · AgentTool · **skill**（SkillTool·skill-tool.ts:65·名 `skill`·含 `.claude/skills` + bundled skills）· **ask_user_question**（ask-user-question-tool.ts:44）
- **EnterPlanMode · ExitPlanMode**（plan-mode.ts·index.ts:94 异步注册）
- **shell_exec**（server/app.ts:1764·createTriRLCApp 内）
- **MCPTool**（仅当 MCP configs 非空·index.ts:118-124 条件注册）
- **letter_\* 五件**（仅 `TRILC_CHANNEL_MODE=1`：letter_list_pending · letter_deliver · letter_escalate · send_letter · ledger_read·app.ts:5198；TOS env 无此键）

### ②-D 对照 CEO 工具表（TriRLC 那套 → TOS 现状）

| 工具名 | THC headless（代码面） | THC daemon（代码面） | TOS 现役 BOD（acp-ssh→dsh） |
|---|---|---|---|
| Read / Write / Edit / Glob / Grep / LS | ✓（6 名） | ✓ | ✗ THC 不注册（dsh 自有） |
| TodoWrite / TaskCreate / TaskList / TaskUpdate | ✓ | ✓ | ✗ |
| SendMessage / AgentTool | ✓ | ✓ | ✗ |
| skill | ✗ | ✓ | ✗ |
| ask_user_question | ✗ | ✓ | ✗ |
| EnterPlanMode / ExitPlanMode | ✗ | ✓（异步） | ✗ |
| shell_exec | ✓ | ✓（app.ts） | ✗ |
| MCPTool | ✗ | 条件（MCP configs 非空才注册） | ✗ |
| letter_list_pending / letter_deliver / letter_escalate / send_letter / ledger_read | ✗ | 条件（TRILC_CHANNEL_MODE=1·TOS 未设） | ✗ |

（看板式附注：TOS 上 THC 唯一在役路径 acp-ssh 的模型工具面属 dsh；THC 自己的工具注册表只在 headless/daemon 两条非 TOS 现役路径里「代码可达」。）

## 使用依据

- TOS：/srv/fleet/TriCompany/src/os/trilc-executor.ts · dispatch-proxy.ts · server.ts · native-first-router.ts · runtime/cognition/preflight.py · agent_supply_check.py；/srv/fleet/bin/tcos-dispatch.mjs · bod-chat；/srv/fleet/TriRLC/src/{index.ts,cli.ts,cli/chat-headless.ts,tools/*.ts,orchestration/seat-policy.ts,letter-store/lead-tools.ts,server/app.ts}；/srv/fleet/TriCode/src/r-ink-tui/acp/ssh-transport.ts；/srv/fleet/TriMMC/src/orchestration/trilc-executor.ts；/srv/fleet/TriOrchKit/src/orchestration/trilc-executor.ts；~/.dsh/profiles/acp-board/*；dsh-base/cordis.patch.yml；tcos.env（键/URL 读·值面零印）；ss/ps/curl healthz 8708+8711 现查
- 承录：COS 转办 18f01b20a · BOD 台账 §1060/§1061；CEO 工具表（COS 转办原文照录）
- 纪律：只读取数零在役改动 · D-46 值面零印 · D-24 机位断言（TOS=39.108.232.105 fleet@iZwz9erami2mbz90ajxz2vZ）

## 附注（供 CEO 判读的边界）

- 本卷回答「有没有」；不含「要不要接/怎么接」裁面（属 CTO/CEO）。
- ① 的现役面 `/internal/v1/agents/{id}/message` 对 r-* 席（TriRLC）在路由表已配（route r- → 8711）；是否实际在用可由 dispatch-journal 判（最近一条 journal 记录 2026-12-14·其后零新增）。
