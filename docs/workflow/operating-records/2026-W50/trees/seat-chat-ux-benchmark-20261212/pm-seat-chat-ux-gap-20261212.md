# trirlc chat 常驻席交互台 vs claude code 常驻会话 · 产品体验对标评估（PM·CEO 直令转派）

- sourceOfTruth: 本件（对标差距清单+优化方案+排期建议·PM 产品执行层）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 原话「你问问 pm，看看你这和 claude code 的常驻会话有多少产品体验上的差距，再做优化」（BOD 2026-12-12 09:2x 转派）
- 方法: **实读三件源码后判**（非纯观感走查）——①现役瘦客户端 `seat-chat.py` v2（96 行）②桥协议 `TriRLC/src/cli/chat-headless.ts`（273 行）③现役协议流样例 `seat-r-cos.log`（[proto] 行）④对标锚=claude code 2.x 交互会话（本席日常形态·熟知）。

## §一 · 协议面现状（判「可达层」的依据）

- **已有可挖**：①`assistant` 协议行**已含 `tool_calls`**（chat-headless.ts L185）——工具调用信息协议面已存在，只是 daemon seat manager 只回传最终 reply、客户端拿不到；②**interrupt 控制已实现**（L233-242 `control_request subtype=interrupt` → abort 当前回合）——协议面中断已通，缺 HTTP 暴露面；③`system/init` 行已含 model/session_id/tools（L127-138）——状态栏数据源已有；④busy 拒绝（L256-258）、keep_alive、回合 300s 硬超时。
- **缺口**：流式 token（`assistant_message` 事件为整段内容·agent-core 无 token 级增量出协议）；daemon 无 SSE/流式端点；瘦客户端 `deliver()` 为同步 POST 等完整回复（seat-chat.py L42 timeout=320s）。
- **关键体验缺陷（实读发现）**：seat-chat.py L82-84——**Ctrl+C（KeyboardInterrupt）= 直接退出整个会话**（不是中断当前回合）；长回复等待中误按 Ctrl+C 即断会话。

## §二 · 差距清单（体验维度→CC 形→现役形〔引源码行〕→定级）

| # | 体验维度 | claude code 形 | 现役形（源码锚） | 定级 |
|---|---|---|---|---|
| G1 | 回复排版连贯性 | 回复直接流入对话流·无框堆叠 | 每回复一个绿框 Panel（seat-chat.py L93）·一屏框叠不连贯（CEO 点名） | **P0** |
| G2 | 对话史渲染 | 连贯滚动·与实时区同形 | 启动渲染挤单个「最近对话」Panel·与主循环样式不一致（L74-76）·截断 160/400 字（L65/67） | **P0** |
| G3 | 流式输出 | token 级打字机流 | 同步 POST 等完整回复（L42·最长 320s 空窗）·spinner 唯一活信号（L89） | **P0**（协议增强；一期可降级缓解） |
| G4 | 工具调用/思考可见 | 工具卡片折叠展开+thinking 块 | 零展示（协议已有 tool_calls 但被 daemon 吞·客户端只收最终 reply） | **P1**（透传后瘦客户端渲染） |
| G5 | 输入行 | 多行粘贴/↑↓历史//命令补全/@文件 | `con.input` 裸一行（L81）·无历史无多行无补全 | **P1** |
| G6 | 中断语义 | Ctrl+C=中断当前操作·两击退出 | **Ctrl+C=退出整个会话**（L82-84 break）·中断协议已有但未接通 | **P1** |
| G7 | 状态栏 | 模型/上下文/费用/会话常驻 | 无（init 元数据已有·未透出未渲染） | **P1** |
| G8 | 错误可读化 | 分类错误+建议动作（限流/认证/网络） | 裸 error 串红框（L95）·log 实证 403/401 裸串（seat-r-cos.log L10/25） | **P1** |
| G9 | /命令体系 | /compact /clear /resume /model 等 | 仅 /quit（L87） | P2 |
| G10 | 会话管理 UI | resume/fork/compact 入口 | 协议已有 resume/fork（chat-headless L42-44）·无 UI 暴露 | P2 |
| G11 | token/费用读数 | 实时读数+结果统计 | result 行有 num_turns 未渲（L209-212）·无 token 面 | P2 |
| G12 | 通知 | 后台完成/提醒可见 | 无（同步阻塞形天然不需要·流式化后需补） | P2 |
| G13 | diff 渲染 | 编辑工具变更对比展示 | 无（依赖 G4 透传） | P2 |

## §三 · 优化方案（两层分列）

### A 层 · 瘦客户端可达（python+rich/prompt_toolkit 现有栈内改·不动 daemon）

1. **排版重做（G1·P0）**：去回复大框——用户行=「❯ 你 · HH:MM:SS」前缀+回复体直接 `Markdown` 打出（无边框）；分隔=空行+dim 细线；错误改紧凑红字条（非大框）。
2. **历史一致形（G2·P0）**：启动渲染改逐回合（与主循环同前缀样式·dim 化）·取消单面板；截断放宽（首屏 ~12 回合·单条 ≤600 字+「…N 字截断」尾注）。
3. **输入升级（G5·P1 强体感·建议提入首批）**：`prompt_toolkit` 替换 `con.input`——↑↓历史、多行粘贴（反引号围栏/Shift+Enter 检测）、`/` 命令补全、粘贴大段保护提示。
4. **Ctrl+C 两段语义（G6·P1）**：一次=置「中断请求」提示（daemon interrupt 端点通后真中断·未通前显示「中断需 daemon 支持·忽略」）+不清屏不退出；**2 秒内两次=退出**（对齐 CC 习惯，消「误按即断会话」）。
5. **错误分类可读化（G8·P1）**：HTTP 401/403→「认证/鉴权失败——查 TRIMODEL 键与 provider 面」；timeout→「回合超时 300s（回合继续在后台完成·下条消息前会串行排队）」；ConnectionError→「daemon 8711 不可达——查 daemon 状态」。**负路径**：daemon 停机→红字条提示不崩溃。
6. **状态栏（G7·P1）**：首行 init 元数据（model/seat/session 短码）常驻顶栏；依赖 B-3 元数据透出（无则先显示本地已知值）。

### B 层 · 需 bridge/daemon 协议增强（seat manager 面）

1. **流式端点（G3·P0 核）**：manager 订阅 child stdout，新增 `GET /internal/v1/agents/{seat}/stream`（SSE 或 chunked）——`assistant`/`result`/`error` 行实时透传；客户端 deliver 改「POST 派发+GET stream 读」。一期降级形（若 SSE 成本高）：`GET /internal/v1/agents/{seat}/events?since=<n>` 轮询（500ms）·协议行原样转发。
2. **工具事件透传（G4·P1）**：assistant 行 `tool_calls`（协议已有）+tool 执行结果事件透传至 stream；客户端渲染折叠卡片（工具名+参数摘要一行·展开看结果）。
3. **interrupt 端点（G6·P1）**：`POST /internal/v1/agents/{seat}/interrupt` → child stdin `control_request interrupt`（协议 L233 已实现）——接通 A-4 真中断。
4. **元数据端点（G7·P1 小）**：message 响应附 init 元数据（model/session_id/num_turns）或 `GET .../meta`——状态栏数据源。

## §四 · 排期建议（CEO「不美观」主刀 P0 最小集）

| 批 | 件 | 层 | 估量 |
|---|---|---|---|
| **P0-1 瘦客户端重排版** | G1 排版连贯流+G2 历史一致形+G8 错误可读化+A-4 Ctrl+C 两段 | A | 1 天内 |
| **P0-2 输入升级** | G5 prompt_toolkit（多行/历史/补全） | A | 半天 |
| **P0-3 流式最小形** | B-1 SSE（或轮询降级形）+客户端接流 | B+A | 1-2 天（降级形当天） |
| P1 批 | G4 工具卡片/G6 真中断/G7 状态栏 | B+A | P0 后一窗 |
| P2 批 | G9-G13 | B+A | 候排 |

- 建议序=**P0-1 → P0-2 → P0-3**：前两批当天即可消 CEO 点名「不美观」主体（框堆叠+历史+误退）；P0-3 协议批随 CTO/FSD 排。
- 产线冲突注：seat-chat.py 现役在用（r-cos 在跑）——改版走「v3 并行文件+冒烟切换」禁原地改运行件（batch 偏移错位家族教训）。

## §五 · 验收锚（P0 集铸锚·候任务书采）

- **A1 连贯流**：连续 3 回合回复区零 Panel 边框堆叠（文本快照断言·分隔仅 dim 细线）。
- **A2 历史一致形**：启动渲染逐回合样式==主循环样式；单条截断带尾注。
- **A3 输入**：↑ 调上一条；3 行粘贴成多行提交一次；`/` 出补全列表。
- **A4 Ctrl+C**：单击=提示不清屏不退出；2 秒双击=退出；长等待中单击不断会话。
- **A5 流式**：协议形=首增量渲染延迟 <2s（>1000 字回复案）；降级形=回复到达即整段渲+耗时提示。
- **A6 负路径**：daemon 8711 停机→客户端红字条提示不崩溃；busy 回合被拒显示明确提示。
- 验收形=非作者手测+文本快照（UI 渲染验证门纪律）；实现态走查归本席（对照本卷源码锚）。

## §六 · 附带观察（非本单主题·供归口）

- **契约加载失败复现 3 次**（seat-r-cos.log L4-6/L18-20/L45-47）：board.contract.yaml=版本 4.2 未支持（仅 3.0/3.1）；**product-manager.contract.yaml=schema 失败（unrecognized keys `escalate`/`maintenance`+io_contract required）**——r-cos 席 contract prompt 实际未加载（running without contract prompt 路径）·影响席面语义一致性。归 CHO/CTO 契约面（五件套/ContractV3 spec）·建议另单。
- trimodel 401→fallback deepseek 链正常动作（log L23/34/36）·但 403 三连无 fallback 提示——G8 错误可读化的实锚案例。

—— PM 小案（m-pm·trirlc chat 交互台对标评估·CEO 直令转派）·写前现查 2026-12-12T09:24:41+0800（闸代填·D-47 正形）
