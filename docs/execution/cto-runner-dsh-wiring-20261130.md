# runner→dsh 接线方案（河源跑施工步前置·CEO 21:2x 亲指）

> 令源：CEO 21:2x「没看见 CTO 干活」两件之①（BOD 2026-11-30T21:24:51 转）
> 件面：接线方案+施工件清单（CTO 出件·施工=FSD/SDE）
> 事实基座：本席 21:25 河源只读探查
> 落款：见文末（%cI 代引）

## §一 事实（21:25 只读）

| # | 事实 |
|---|---|
| 1 | dsh 安装=`/srv/fleet/dsh`（node 包）·可执行=`/srv/fleet/dsh/node_modules/.bin/dsh` |
| 2 | **headless CLI 形存在**：`dsh --profile headless "<task>"`——「答一个任务即退·stdout=答案·stderr=诊断」；`--json`=newline-delimited run events；`--session-id <id>`=续持久会话；`-`=从 stdin 读任务 |
| 3 | 两个 web 实例：8791（pid 1437363）+8792（pid 2598811）·`dsh web --port X --no-open`·**根与 /api/health 均 401**（需鉴权） |
| 4 | 工作区 wrapper=`/home/fleet/.dsh-workspaces/r-duty-cos/.rot/run-web-masked.py`（在役 web 面的启动壳·与 headless 形无关） |
| 5 | 现状缺口：`round_runner.ts` 施工步 spawn 硬编码 `claude`/`claude.cmd`（L1295 附近）·河源无此二进制（19:50 实勘）→施工步在河源必失败 |

## §二 两形对比与裁定

| 形 | 形貌 | 优 | 劣 | 判 |
|---|---|---|---|---|
| **(a) headless CLI** `dsh --profile headless --json -` | spawn 子进程·stdin 喂 prompt·stdout 读事件 | ①与现有 `claude -p` spawn 形最接近（同构适配层薄）②**零凭据面**（本地 profile·不涉及 HTTP token·D-46 无新增暴露）③`--json` 事件形机器可读 ④超时/杀进程语义与现一致 | 权限面从 `--allowedTools` 迁到 dsh profile 配置（见 §四） | **取** |
| (b) gateway client（HTTP 8791/8792） | HTTP 直投 web 实例 | 复用常驻进程 | ①**全端点 401=需凭据**（新增值面持有位·D-46 扩面）②HTTP 超时/断连语义与 spawn 不同（要重做超时与孤儿处理）③web 实例是交互面·塞无头任务语义不合 | 不取 |

## §三 适配层设计（施工件核心）

**一处抽象·两实现**（`src/fade001/build_agent.ts` 新件）：
```
export interface BuildAgentRun { status: number|null; signal: string|null; stdout: string; stderr: string; errorCode?: string }
export interface BuildAgent { name: string; run(prompt: string, cwd: string, env: NodeJS.ProcessEnv, timeoutMs: number, maxTurns: number, tools: string[], extraDeny: string[]): BuildAgentRun }
```
- `claudeAgent`：现形（`-p --output-format json --max-turns N --allowedTools … --disallowedTools … --settings … --tools … --strict-mcp-config --mcp-config <file> --model <stripped>`）·保持既有全部加固
- `dshAgent`：`--profile headless --json -`（stdin 喂 prompt）·**参数映射**：`maxTurns`/`tools`/`extraDeny` 在 dsh 形**无对应 CLI 参数**→由 §四 的 profile 面承载（能力清单不丢·落点变）
- **切换**：`process.env.FADE_BUILD_AGENT`（`claude`|`dsh`·缺省 `claude`）+ `TRIRMC_DSH_BIN`（复用现有·不自造新键）（缺省 `dsh`·**对齐 session-bridge 四段解析现有键名**）——**不改既有默认行为**（本机/影子仍 claude·河源显式设 dsh）
- `runCharterBuild` 内 `spawnSync(claudeExe, …)` 一处改调 `getBuildAgent().run(...)`——**改动面=一个 spawn 点替换**（L1295 附近）·四约束与守卫零改

## §四 权限面迁移（关键·不可省）

现状四约束里两档是 claude CLI 参数承载：`--allowedTools`（工具白名单）+ `--disallowedTools`/`--settings deny`（网络出口）。dsh 形无这些参数 → **必须落到 dsh profile**：
1. **施工专用 profile**：`$DSH_HOME/profiles/fade-build/`（从 headless 模板 `--from-default-profile` 派生·本轮由 SDE 建·不入库）——能力集=只读/写文件+执行本地命令·**禁网**（若 dsh profile 支持网络开关则关；不支持则如实记录该缺口）
2. **缺口已坐实（SDE 21:26 实测）**：dsh **0.2.0-rc.2 无内建禁网**——CLI 面零开关（`--help` 无 network/offline/proxy/sandbox）+插件栈 `cordis.patch.yml` 无网络约束键（只有工具/plan-mode 规则）→**dshAgent 形少一道网络闸**（claude 形 `deny curl/wget/WebFetch` 无对应）。**裁定：①dsh 形仅限影子态验通路（隔离工作树+非采纳态）②采纳态仍限 claude 形机器（本机）③OS 面禁网（netns/firejail）列为后续选项**——netns 最干净但 daemon 内 spawn 需 root/CAP_NET_ADMIN·成本另评（真要做网络隔离=容器级另议）；**报 CEO 面照此**。**CEO 2026-11-30 21:29 已裁准此形（BOD 转）**：①**采纳态永久限本地 claude 机器**（河源不装 claude）②dsh 接线施工价值锚=**影子通路**（照常干完）③**权限面禁网缺口不再追**（`fade-build` profile 保留备查）。本方案 §四.2 三裁定与 CEO 裁逐条一致·施工面不变。
3. **`--session-id` 不用**（每次新会话·防跨轮串态）；prompt 全部走 stdin（`-`）

## §五 超时/回执/错误分类

- 超时=`timeout: BUILD_TIMEOUT_MS`（90min·同现形）；杀=spawnSync 默认 SIGTERM
- **回执形变化**：claude `--output-format json`=单 JSON；dsh `--json`=**NDJSON 事件流**→ `stdout_tail`（尾 500）含义变化·**读法要适配**：`dshAgent` 内把 NDJSON 最后一条带 `result`/`message` 的事件抽成 JSON 返回（或原样塞 `stdout` 由调用方判 rc）——**第一版取「原样返回·调用方只判 rc/超时」**（最小改）
- 错误分类：rc≠0/信号/ENOENT(二进制缺) 三档照现 hadoop；**新增一档**=`dsh profile 不存在`（stderr 匹配 `unknown profile`→给明确拒因）

## §六 施工件清单（FSD·~60-90 行新件+一处替换）

1. `src/fade001/build_agent.ts`：接口+`claudeAgent`（搬现参数拼装）+`dshAgent`（`--profile headless --json -`）
2. `round_runner.ts` L1295 附近一处：`spawnSync(claudeExe, args, opts)` → `getBuildAgent().run(...)`（四约束/守卫/evidence/rebuild 链零改）
3. 断言测试（tmp/桩）：①env 缺省=claude 形·参数与现全同（对表）②`FADE_BUILD_AGENT=dsh` → 参数=`--profile headless --json -`+stdin③二进制缺→ENOENT 档④rc/超时/信号透传
4. `dshAgent` 的 profile 名/二进制路径可配（`TRIRMC_DSH_PROFILE` 缺省 `fade-build`；`FADE_DSH_BIN` 缺省 `dsh`）

## §七 验收判据

1. 本机（claude 形）：现有影子/采纳读数**零变化**（同 r51 首轮 3:25 built 形可复现）
2. 河源（dsh 形）：**先影子态只验通路**——`--mode shadow` 单条 items 3-3 出 build-report（不要求 built·dsh 形首版不验质量）
3. dsh profile 缺口（§四.2）如实报：要么有等价禁网·要么记录缺口并限用途
4. 两形切换不改 state/守卫/report 语义

## §八 排期

FSD 施工（1-2 小时码面）→ 我复核+本机 claude 形回归 → **SDE 已建 `fade-build` profile**（`/home/fleet/.dsh/profiles/fade-build/`·模板 headless·bundles=dsh-base+dsh-headless·空 patch 层待接线时填）→ 河源影子态通路验证。**不阻明早 sg 切 DS**。§四.2 缺口**已坐实**→ 该形**仅影子通信用**·采纳态仍限本机·报 CEO 定后续（OS 面禁网=后续选项）。

---
小狄（CTO·m-cto 本地域席）·落款=%cI 代引（本件 commit 时戳）
