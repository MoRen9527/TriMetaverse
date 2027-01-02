# DEM-039 discovery 卷 C · r-ink-tui 现役 vs 方案族 vs claude code 三栏差对照卷

- sourceOfTruth: 本件（discovery C 面差距对照卷·r-ink-tui 现役=`../TriCode/src/r-ink-tui/` 实读·claude code 栏=B 卷共享实读）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 2027-01-02 09:55 裁（BOD 转·池登记 `dda4c7275`）·PM 任务书 v0.1 §一 C 面
- 验收锚: **D3**——三栏差表齐（r-ink-tui 现役 vs 方案族 vs claude code）
- 执行席: RDT 小吴（源码实读面·与 B 卷共享对标快照检索面）

## §0 · r-ink-tui 现役速写（对照基准）

**仓位**：`../TriCode/src/r-ink-tui/`（TriCode 仓 dev 检出·源侧真源；消费面=TriRLC `src/cli.ts:810` `import('@trimetaverse/tricode/r-ink-tui/render.js')`）。本卷读源侧，部署副本（sg/TOS 运行位）未活体现探——源侧优先级口径。

**关键事实（本卷判定链的基石）**：r-ink-tui 的渲染引擎 **就是 vendored 的 claude code ink fork 同代件**——`ink/ink/` 52 文件与 CC `src/ink/` 逐文件同族（screen.js/log-update.js/renderer.js/frame.js/termio 全套；`decstbmSafe` 标记 3 处、`FRAME_INTERVAL_MS=16`、ink.js 内 throttle/scheduleRender 接线 21 处均在），组件族含 AlternateScreen.js/ScrollBox.js 全量。引擎约 10,255 行（CC 同区 13,306 行，有裁剪）。磨锐分诊卷②引 CEO 原话「r-ink-tui 本身参考 claude code 2.1.88」与本勘互证。

**推论**：引擎级四件（16ms 节流/cell diff/DECSTBM/BSU-ESU 写出）**现役已具备，不是差距源**。差距集中在**接线度与上层组装**——引擎性能红利用没用上、上层组件是简版、探测链只备了半边。

**App 层形态**（app.tsx 725 行）：
- 入口 `render.tsx startTUI`：五后端 transport——`daemon`（8711 Anthropic SSE 面·useChat）/`acp`（dsh --profile acp 子进程）/`bod`（loopback WebSocket 中继+token 门）/`daemon-attach`（daemon 唯一会话持有者·TUI 纯渲染输入）/`acp-ssh`（ssh 直跑传输）（render.tsx:29）。WebSocket 落点：acp/ssh-transport.ts、daemon-attach-client.ts、hooks/useDaemonAttach.ts、app.tsx、render.tsx。
- **整会话动态区全量重渲**：每帧把 `displayMsgs.forEach` 全量 build messageElements + streaming 尾块 + banner + TodoPanel + AgentPanel + InputBox + StatusLine 装进一棵 `<Box flexDirection="column" height="100%">`（app.tsx:686-719）——无 Static/scrollback 追加、无虚拟滚动、无增量载旧（app.tsx 无 AlternateScreen/ScrollBox import）。
- 输入层 InputPipeline（自 CC App.tsx 摘取）：**移除了** mouse/selection/hyperlinks、terminal querier、focus events、Ctrl+Z SUSPEND、DOM dispatch、bracketed paste（termio/InputPipeline.ts 头注）；kittyKeyboard/XTVERSION **响应解析面已备、探测发出面为零**（InputPipeline.ts:47 注释+parse-keypress.ts:55-166）。
- 远端会话配套：acp/ 四件（replay-rejoin 断线重连重放/display-history 远端历史拉取/session-mapping/dispatch-bridge）——CC 无此面（CC 为进程本地 pty 单态）。

## §一 · 四大件三栏差表（D3 主表）

> 中栏（方案族）负路径声明：A 面方案盘点卷由 m-cmo/sg 并行产出，**本卷收稿时树目录尚未落卷**（本树现仅 charter+磨锐分诊+B/C 两卷）。中栏只列任务书 §一 点名族框架，**不编造各族渲染架构细节**，待 A 面卷落树后回填本表中栏。

| 件 | r-ink-tui 现役 | 方案族（待 A 面卷回填） | claude code 2.1.88 |
|---|---|---|---|
| **刷新策略** | 引擎级同代件在（16ms throttle+4ms scrollDrain 接线在 vendored ink.js）；但 App 无虚拟滚动：滚动=整棵会话树随 React 状态重渲，无 imperative 直驱滚动、无 maybeLoadOlder 增量载旧 | 任务书点名族：irc 系/WeeChat 系/slack-term 系/云端 TUI 聊天客户端族（渲染法与消息总线形待 A 面卷） | 事件驱动+16ms 节流+滚动 4ms 排干通道；AlternateScreen+ScrollBox 虚拟滚动（feature 门控）；imperative handle 滚动零重渲；翻顶/底增量载旧（B 卷 §一） |
| **差量渲染** | 引擎级全在（双缓冲 Screen+三池 interning+blit 快路径+cell diff+DECSTBM+decstbmSafe）；但 App 层每帧 diff 面积=整会话动态树——全量 React commit+Yoga 布局跑遍所有消息，blit 与 DECSTBM 红利被上层吃掉；无 scrollback 追加面 | 同上待回填 | 同引擎+App 层面积控制：虚拟滚动只渲可见窗、稳定前缀不重解析、scrollback 感知 diff 只在变更落 scrollback 行才全重置（B 卷 §二） |
| **markdown 管道** | marked.lexer→递归 token 树→Ink Text/Box 元件（components/Markdown.tsx 248 行）：无 MD 语法快路径、无 token 缓存、无语法高亮、无流式稳定前缀（流式=整段重 lex 重渲）；表格=padEnd/padStart 字符串行（无 wrap/居中/单元格组件）；**自带 unified diff 渲染+200 行截断**（CC 无此专件，反超项）；解析失败回退原文 | 同上待回填 | 五层管道：语法快路径→LRU token 缓存（hash 键防 RSS）→formatToken ANSI 累积+MarkdownTable flexbox→cli-highlight Suspense 高亮→StreamingMarkdown 稳定前缀流式增量（B 卷 §三） |
| **终端兼容层** | 引擎级探测家族在（terminal.js env 门+writeDiffToTerminal BSU/ESU 单写）；响应解析半边在（parse-keypress 可解 XTVERSION/kitty）；**查询发出面为零**（InputPipeline 摘取时裁除 terminal querier）→isXtermJs 类穿 SSH 探测实际不可用；mouse/selection/hyperlink/focus/bracketed paste 输入面缺；env 门仍生效（WT_SESSION 等零成本保留） | 同上待回填 | env+pty 双面探测全接线（XTVERSION 过 SSH）；DEC 2026/OSC 9;4/扩展键逐能力 allowlist+版本门+反例注释；conhost bug workaround 在册（B 卷 §四） |
| **transport·会话面**（附加行·差距反转） | **r-ink-tui 反超面**：五后端 transport（SSE/子进程/WebSocket 中继/attach/ssh 直跑）+断线重连重放（replay-rejoin）+远端历史拉取（display-history）+token 门注入 | 同上待回填（irc 系等的总线形恰在此维，A 面卷可反哺） | 进程本地 pty 单态——无远程会话/重连/重放面 |

## §二 · 差距分级（架构定型输入）

**P0 · 接线级（引擎件已在盘，只差接线，工程量最小档）**：
1. AlternateScreen+ScrollBox 虚拟滚动接入会话区（AlternateScreen.js/ScrollBox.js 在 vendored components 全量在盘）——消息流模型从「整会话动态树」改为「可见窗+增量载旧」，一揽子解决长会话帧面积膨胀。
2. 终端查询发出面：InputPipeline 恢复 XTVERSION/terminal-querier 发出（解析面已备）——acp-ssh 场景 isXtermJs 类探测生效的前提。

**P1 · 组件级（单组件/单文件移植）**：
3. **markdown 管道换型**（五反馈①④的架构级消灭点）：marked+formatToken ANSI 累积管道+MD 快路径+LRU 缓存+MarkdownTable 表格组件化——现管道把控制符/表格语法漏渲是缺陷根因（磨锐分诊卷①④实锚），属**必换件**非可选项。
4. StreamingMarkdown 稳定前缀——流式增量渲染（会议室高频流式场景最大收益件）。
5. r-ink-tui 的 unified diff 渲染+截断**保留**（对标面反超项，CC 也无）。

**P2 · 大件（依赖/架构级）**：
6. cli-highlight 依赖链（highlight.js 体积代价+Suspense 接线）。
7. 输入面恢复：mouse/selection/hyperlink/focus/bracketed paste（InputPipeline 裁除面回补）。
8. DECSTBM 滚动深接线：ScrollBox 接 scrollHint（引擎在，组装形照 B 卷 §一）。
9. maybeLoadOlder 历史存储面：与 display-history 远端拉取对接的分页载入。

## §三 · 对 IPD full 架构定型的三条输入

1. **渲染管道整型不是补丁**（照磨锐分诊卷 §一 边界）：①④（● 前缀/表格 raw/粗体未渲）在现 markdown 管道下逐条补会再犯——差表定谳根因=管道形差（简版 token 树 vs CC 五层管道），P1-3 换型一次消灭。
2. **消息重复③与渲染四件正交**：输入行回显+消息流去重属 transport/display-history 层（会话面），建议架构定型时与会话 transport 面同批裁决，不混入渲染件。
3. **最高价值两件=虚拟滚动（P0-1）+稳定前缀（P1-4）**：会议室=长会话×高频流式，恰是这两件的目标工况；终端兼容层查询面（P0-2）价值在 acp-ssh 场景显化，可随批不阻塞。

## §四 · 依据与负路径

- r-ink-tui 现役：`../TriCode/src/r-ink-tui/`（render.tsx/app.tsx/components/Markdown.tsx/termio/InputPipeline.ts/acp/* 实读；ink/ink/ 引擎代际以 decstbmSafe×3、FRAME_INTERVAL_MS=16、throttle×21、组件清单 1:1 判定）；消费面锚=TriRLC `src/cli.ts:810`、`src/cli/thc-meeting-tui.ts:373`（ThinkingLine 形引用）。
- claude code 栏：共享 B 卷实读面（`reference/claude-code-2.1.88/` 快照）。
- **负路径如实录**：①A 面方案盘点卷未落树（m-cmo/sg 并行在途），中栏方案族细节未编造、标待回填；②本卷未做外网检索（C 面性质=现役实读+对标对照）；③r-ink-tui 部署副本（sg/TOS 运行位）未活体现探，本卷以源侧为基准（源侧优先口径）；④引擎 vendor 的确切批次/代际未深勘（技术设计卷 tech-design.md 记载 T1 MVP 为 npm-ink 子集方案，现引擎已为 CC fork vendor——批次沿革非本卷对照所需，未追）。

—— RDT 小吴（r-ink-tui 差距对照卷·验收锚 D3 三栏齐·中栏待 A 面卷回填）·写前现查 2027-01-02T02:17:32Z（+8=10:17）
