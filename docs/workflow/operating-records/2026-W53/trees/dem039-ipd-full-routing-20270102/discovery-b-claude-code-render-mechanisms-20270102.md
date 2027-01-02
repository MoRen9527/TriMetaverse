# DEM-039 discovery 卷 B · claude code 2.1.88 TUI 渲染机制拆解（实读卷）

- sourceOfTruth: 本件（discovery B 面拆解卷·对标源=`reference/claude-code-2.1.88/` 快照 src 实读）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 2027-01-02 09:55 裁（BOD 转·池登记 `dda4c7275`）·PM 任务书 v0.1 §一 B 面
- 验收锚: **D2**——渲染机制四件（刷新策略/差量渲染/markdown 管道/终端兼容层）各一段实读级描述
- 执行席: RDT 小吴（源码实读面·非外网检索面）

## §0 · 对标源与渲染栈总图

对标源=`reference/claude-code-2.1.88/`（package.json `name=claude-code-source-repo` `version=2.1.88`，还原源码树，`src/` 2057 文件；保真度见 §5）。渲染核心=`src/ink/`（自维护 Ink fork，52 文件 13306 行）+ `src/components/` + `src/screens/REPL.tsx`（5005 行）。

渲染管线六段（全链实读锚）：

```
React 组件树 (screens/REPL.tsx, components/*)
  ↓ react-reconciler 提交（reconciler.ts，resetAfterCommit 触发 onRender）
Yoga 布局计算（ink/layout/，calculateLayout 在 resetAfterCommit 内完成）
  ↓
DOMElement 树（dom.ts，节点持有 yogaNode）
  ↓ renderer.ts：DOM→Screen 单元格缓冲（render-node-to-output.ts 逐节点写屏）
Screen 双缓冲（screen.ts：Int32Array packed cell + CharPool/StylePool/HyperlinkPool interning）
  ↓ log-update.ts LogUpdate.render()：prev Screen vs next Screen 逐 cell diff → Patch[]
optimizer.ts：patch 合并去重
  ↓ terminal.ts writeDiffToTerminal()：Patch[] 序列化 ANSI，BSU/ESU 包裹，单次 stdout.write
```

每帧各段耗时可通过 onFrame 仪表观测（frame.ts:38-71 `FrameEvent.phases`：renderer/diff/optimize/write/yoga/commit 各毫秒数+patch 数）。

## §一 · 刷新策略（实读级）

**事件驱动 + 16ms 节流**。刷新不由定时器驱动，而由 React 提交事件驱动：reconciler 在 `resetAfterCommit` 里调 `rootNode.onRender`（ink.tsx:203 注释），onRender 绑定的是 lodash throttle 包装的 deferredRender：`this.scheduleRender = throttle(deferredRender, FRAME_INTERVAL_MS, …)`（ink.tsx:213），`FRAME_INTERVAL_MS = 16`（constants.ts:2，≈60fps 上限）。同一提交周期内的多次状态变更合并为一帧。

**滚动加速通道**。ScrollBox 还有未排干的 `pendingScrollDelta` 时（Frame.scrollDrainPending，frame.ts:18-19），排干续帧走 4ms 定时（`FRAME_INTERVAL_MS >> 2`，ink.tsx:755-758 注释「quarter interval (~250fps, setTimeout practical floor) for max scroll speed」），常规帧仍 16ms——快速滚动不丢帧跟手，静置时不空转。

**模式分型**。主聊天面 = AlternateScreen + ScrollBox 虚拟滚动（REPL.tsx:284/288 导入，`virtualScrollActive = isFullscreenEnvEnabled() && !disableVirtualScroll`，REPL.tsx:4197，feature 门控）：内容树恒等于终端行数（`<AlternateScreen>` 包 `<Box height={rows}>`，renderer.ts:86-97），滚动用 ScrollBox imperative handle 直驱（「ScrollBox directly so per-frame scroll never re-renders REPL」，REPL.tsx:1237）——滚动不触发 React 重渲。翻到顶/底触发 `maybeLoadOlder` 增量载入更早消息（REPL.tsx:1292-1309）。非全屏 env 回退主屏生长模型（见 §二 viewportY）。

**测试/卸载特例**。测试环境用 onImmediateRender 直渲无节流（ink.tsx:210-212）；unmount 与 Yoga 节点释放前 `scheduleRender.cancel()` 防悬挂帧（ink.tsx:934/1511）。

## §二 · 差量渲染（实读级）

**双缓冲屏幕模型**。每帧产出 `Frame = { screen, viewport, cursor, scrollHint?, scrollDrainPending? }`（frame.ts:12-20）；frontFrame=上一帧 backFrame=本帧（renderer.ts:39-46）。Screen 是 packed 单元格缓冲（Int32Array，`packWord1` 打包，screen.ts:342），字符/样式/超链接三者 **intern 对象池化**：CharPool/StylePool/HyperlinkPool 把重复字符与样式序列收敛成整数 id（screen.ts:21-170）；`StylePool.transition(fromId, toId)` 把「样式 A→B 的 ANSI 切换串」按 (fromId,toId) 预序列化缓存（screen.ts:153），暖机后 diff 写出零分配。

**渲染快路径 blit**。renderer 复用跨帧 Output 实例（charCache 持久化，renderer.ts:35-37）；renderNodeToOutput 写屏时传 prevScreen（干净时），逐节点把未变区域从上帧缓冲 blit 拷贝（`blitRegion`，screen.ts:858）——稳态帧（spinner 跳动/流式文本增量）走 O(unchanged) 快路径（renderer.ts:118-135 注释）。三种污染态弃 blit：selection 覆盖改过缓冲、alt 重置/forceRedraw 清零（`prevFrameContaminated`）、绝对定位节点移除可能跨子树涂改（`consumeAbsoluteRemovedFlag`，renderer.ts:124-129）。

**cell 级 diff → Patch[]**。`LogUpdate.render(prev, next)` 对两帧 Screen 逐格比对，产出最小 Patch 序列（`Patch = stdout/clear/clearTerminal/cursorMove/cursorTo/carriageReturn/hyperlink/styleStr`，frame.ts:73-94）；内部 VirtualScreen 维护虚拟光标模型，只发相对移动（log-update.ts:693/752）。diff 循环感知 scrollback：内容高于视口时光标回位 LF 造成终端滚动，viewportY 记录滚出可视区的行数——只有变更落在 scrollback 行才触发全重置（log-update.ts:190-202 注释）。

**DECSTBM 硬件滚动优化**。alt-screen 下 ScrollBox scrollTop 变化时，不重写滚动区，改发硬件滚动序列 `CSI top;bot r + CSI n S/T`（scrollPatch，log-update.ts:165-185），同时 `shiftRows(prev.screen)` 模拟滚动，使后续 diff 只发现「滚入行」。`decstbmSafe=false` 时（无 DEC 2026/BSU/ESU 无法保证原子性）退回 diff 全写——「more bytes, no intermediate state」，防每帧可见纵向跳动（log-update.ts:158-164）。

**全重置与闪烁治理**。仅两类情况全重置：viewport 尺寸变化（resize）、内容/上帧高度溢出视口（offscreen）——`shouldClearScreen`（frame.ts:105-124）；全重置序列本身命名即自警 `fullResetSequence_CAUSES_FLICKER`（log-update.ts:503）。alt-screen 用 viewport.height=rows+1 的 hack 防「内容恰好满屏」被误判溢出（renderer.ts:151-161 注释）。发生 clearTerminal 时带 debug.triggerY，ink 用 `findOwnerChainAtRow` 把闪烁归因到具体 React 组件（frame.ts:76-83）。

**写出收敛**。全部 patch 拼进单个 buffer，一次 `stdout.write`（terminal.ts:205-247）——避免多次 write 造成的撕裂。

## §三 · markdown 管道（实读级）

**解析器 = marked**（GFM lexer，Markdown.tsx:2）。管道分五层：

1. **零解析快路径**：`MD_SYNTAX_RE` 单遍正则（含 md 标记符与有序列表起始）采样前 500 字符，无 markdown 语法直接构造单段落 token 返回，跳过 ~3ms 的全量 GFM 解析（Markdown.tsx:29-42）——覆盖大多数短回复与用户输入。
2. **LRU token 缓存**：有语法的内容按 `hashContent` 键缓存 lexer 结果，容量 500，命中即 MRU 提升（delete+set，防 FIFO 误逐当前查看项），键用 hash 避免持有全文串（turn50→turn99 RSS 回归教训 #24180）（Markdown.tsx:19-71）。缓存存在理由：useMemo 不跨 unmount→remount，虚拟滚动回滚到旧消息会重挂载。
3. **混合渲染**：token 流中 table token 走 `<MarkdownTable>` React 组件（真 flexbox 布局，MarkdownTable.tsx 321 行）；其余 token 经 `formatToken(token, theme, …)`（utils/markdown.ts:49）累积成 ANSI 字符串，整段交给 `<Ansi>` 组件（Markdown.tsx:143-151）。主题色由 useTheme 注入，解析前 stripPromptXMLTags。
4. **语法高亮异步接入**：cli-highlight + highlight.js 动态 import（后者蹭前者模块缓存零额外字节，cliHighlight.ts:16-27），React `<Suspense>` 包裹，首渲 ~50ms 内 fallback 无高亮纯 markdown；设置 `syntaxHighlightingDisabled` 一键关（Markdown.tsx:81-94）。
5. **流式增量 StreamingMarkdown**（Markdown.tsx:186-235）：按「最后一个 top-level block 边界」把流式文本切成稳定前缀+生长尾块——稳定前缀经 `<Markdown>` 的 useMemo 永不重解析，每个 delta 只重解析尾块；marked.lexer 对未闭合 code fence 产出单 token，保证 block 边界始终安全。边界单调推进（ref 写于 render 期，`'use no memo'` 显式豁免 React Compiler），lexing 复杂度 O(不稳定尾长) 非 O(全文)。

全组件经 React Compiler（`react-compiler-runtime` 的 `_c` memo 缓存）优化。旁路工具 `staticRender.tsx` 用 PassThrough 非 TTY 捕获把 React 节点渲成 ANSI 字符串（取首个完整帧，staticRender.tsx:62-107），供导出/文件转储复用同一渲染栈。

## §四 · 终端兼容层（实读级）

**双面探测：env 快查 + pty 查询**。

- env 面（同步零成本）：TERM_PROGRAM/TERM/WT_SESSION/KITTY_WINDOW_ID/VTE_VERSION/ZED_TERM/TMUX/ConEmu* 逐能力 allowlist+版本门（terminal.ts 全文）。
- pty 查询面（穿 SSH）：XTVERSION 探测（`CSI > 0 q` → `DCS > | name ST`）——env 不跨 SSH 转发，查询走 pty 达真终端（terminal.ts:120-128 注释）；App 启用 raw mode 时发出，回包 `setXtversionName` 记录，`isXtermJs()` 惰性读取（terminal.ts:132-146）。通用查询框架 terminal-querier.ts（oscColor/kittyKeyboard 等带 match+timeout 的 query/reply 协议）。

**能力开关逐项（均带反例注释）**：

| 能力 | 门 | 排除项及原因 |
|---|---|---|
| DEC 2026 同步输出（BSU/ESU 防闪烁） | iTerm/WezTerm/Warp/ghostty/contour/vscode/alacritty/kitty/foot/Zed/WT_SESSION/VTE≥0.68（terminal.ts:70-118） | tmux——逐字节代理但不实现 2026，chunking 破原子性，跳过省 16 字节/帧+解析开销 |
| OSC 9;4 进度上报 | ConEmu 全版/Ghostty≥1.2.0/iTerm2≥3.6.6（版本门 semver coerce，terminal.ts:25-64） | Windows Terminal——把 9;4 解释为通知非进度 |
| 扩展键（kitty keyboard CSI>1u / modifyOtherKeys CSI>4;2m） | EXTENDED_KEYS_TERMINALS 白名单（terminal.ts:156-169） | 曾无条件启用（#23350）——部分终端 honor enable 后发出输入解析器不识别的 codepoint（SSH/VS Code 场景） |
| conhost 光标上移 viewport 拖拽 bug | platform win32 或 WT_SESSION（terminal.ts:171-179） | microsoft/terminal#14774——SetConsoleCursorPosition 跟进 scrollback 把用户拽到缓冲顶 |

`SYNC_OUTPUT_SUPPORTED` 模块加载时算一次（终端能力会话期不变，terminal.ts:181-183）。写出面统一收敛：writeDiffToTerminal 全 patch 单 buffer 一次 write，BSU/ESU 默认包裹、`skipSyncMarkers` 显式豁免（terminal.ts:190-248）。底层 termio/ 是结构化序列族（csi/dec/esc/osc/sgr/tokenize/parser 八件），输入面 parse-keypress.ts（801 行）解析 kitty keyboard/modifyOtherKeys/XTVERSION 响应与按键流；辅助面 bidi（双向文）、stringWidth（宽字符）、tabstops、selection（选区反显）、focus（终端焦点事件）各为独立件。

## §五 · 保真度与负路径

- 快照为**还原源码树**（非官方仓库全量）：MISSING_INTERNALS.md 记录 missing-internal-imports 已清零（count=0，构建干净通过），但部分非渲染域文件为占位实现（services/contextCollapse、proactive、tools/MonitorTool 等）。本卷所引渲染栈四件（src/ink/*、components/Markdown.tsx、MarkdownTable.tsx、screens/REPL.tsx 滚动组装面、utils/cliHighlight.ts、utils/staticRender.tsx）**均不在占位清单内，且本卷全部机制描述出自逐文件实读**。
- 本卷为快照源码实读卷，未做外网检索（B 面性质如此；A 面外网检索归 M-SG 席组并行）。
- 行号锚基于当前快照工作区文件，后续若快照更新需随版复核。

## §六 · 可搬运件速查（衔接卷 C）

| 件 | 载体 | 搬运形态预估 |
|---|---|---|
| 渲染引擎本体 | src/ink/（52 文件） | r-ink-tui 已 vendor 同代件（见卷 C §0）——**无需再搬** |
| StreamingMarkdown 稳定前缀 | components/Markdown.tsx:186-235 | 单组件级移植（依赖 marked） |
| MD 快路径+LRU token 缓存 | components/Markdown.tsx:29-71 | 单文件级移植 |
| formatToken ANSI 累积管道 | utils/markdown.ts | 单文件级移植（含主题色适配） |
| MarkdownTable flexbox | components/MarkdownTable.tsx | 组件级移植（依赖 Box） |
| cli-highlight 高亮链 | utils/cliHighlight.ts + Suspense | 依赖引入级（highlight.js 体积代价） |
| 终端查询发出面 | terminal.ts + terminal-querier.ts + App raw-mode 接线 | 接线级（引擎件已在） |
| 虚拟滚动组装形 | screens/REPL.tsx:4197/1237/1292（virtualScroll/imperative scroll/maybeLoadOlder） | 架构组装级（最高工程量档） |

—— RDT 小吴（r-ink-tui 对标 B 面拆解卷·验收锚 D2 四件齐）·写前现查 2027-01-02T02:16:51Z（+8=10:16）
