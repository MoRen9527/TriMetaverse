# FSD 分件毕报 · DEM-055 批 2 A4「session-history 钩子接 daemon 路径」（增补五·「接线也得接」）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T20:43:00Z（时刻现查·+08=2026-12-24 04:43）
- author: FSD 小全（m-fsd）
- 状态: `SUBMITTED`（候 CTO 审形·TriRLC `13c6011`+`36d7112`·远端顶验真一致）

## 一、落码（TriRLC `13c6011`·app.ts +57 +新测试 244·A1 补例另笔 `36d7112`）

两真源合成形（COO 派工单「形=增补五定谳（接 A1 会话表·CTO 卷 fbb354db5 同真源）」·解读如实呈候裁）：

- **主件（增补五字面·「接线也得接」）**：daemon 两路径接 agent-core `options.history` 增量 JSONL 钩子——
  - `/v1/messages`：sessionId 提前生成（原 auto-save 段生成时点前移·**同 id 贯穿两持久化面**：session-history JSONL 档名+sessions.db 键）·loopOptions 增 `history: {store: daemonHistoryStore, sessionId, cwd: env.cwd}`（SSE/JSON 两分支共享构造·两分支 loop 均带钩子）。
  - `tasks/submit` 执行体：`runCompactingAgentLoop` options 增 `history: {store, sessionId: entry.sessionId, cwd}`（透传面实勘 `{...options}` 直通 agentLoop）。
  - `daemonHistoryStore`=createTriRLCApp 侧新实例 `new SessionHistoryStore(join(env.dataDir,'projects'), 'trirlc-0.9.1')`——与席位族同 projects root 同 version（**resume 链全域可读**）。
- **联动件（CTO 卷 §五「A4 session-history 钩子接此位」闭环）**：两路径轮界（SSE 分支 res.end 前+JSON 分支 auto-save 后+tasks/submit 成败统一收尾）调 `sessionStore.checkTurnBoundary('daemon:<id>', {sessionId})`——会话锚+turnBoundaryAt 进 A1 会话表+触发 `registerTurnBoundary` 注册的观测 cb（A4 在两路径 loop 起手前注册·观测留痕形）。键=`daemon:` 前缀——**state() 按 roster map 零涉**（席位投影零污染·listSessions/getSessionMeta 读面可见·测试断言）。
- **A1 补例（`36d7112`·CTO 审形后窗补照落）**：cloneMeta 防穿透独立回归例——三读面入口（get/getSessionMeta/listSessions）改值→真源零染逐一显式断言（嵌套 modelProfile 深拷+标量双面）。

## 二、施工实锚三处（如实记）

1. **SSE 分支现役无 auto-save**（app.ts L3202 auto-save 块在 JSON mode 分支内——wantsStream=false 路径）：SSE 分支此前零会话持久化。A4 **不越界补 db flush**（增补五字面=history 钩子接线·非 db 面扩充）——SSE 分支会话现持久化面=JSONL 档+会话表登记（A4 新增）；db flush 候窗候裁（技术债条目③）。
2. **stub 协议坑（QA-B/D 既有 fail 根因实证）**：TriModel deepseek 现役走 **Anthropic 兼容端点**（anthropic-proxy.ts:43·`DEEPSEEK_ANTHROPIC_BASE_URL` env）——qa-json-runtime-stub 的 OpenAI 形 stub+`DEEPSEEK_BASE_URL` 键与现役协议不匹配（请求穿透 stub 打真 API 401）。本测**不沿抄坏形**：stub 改 Anthropic Messages SSE 形+键名对表——首例全链真通（与既有 QA-B/D fail 相互印证根因·如实记不改旧测）。
3. **竞态面**：客户端流毕≠服务端 handler 收尾毕（轮界登记在 res.end 后同栈跑）——测试轮询等待形（250ms×20）。

## 三、自测

- 新 `test/server/a4-session-history-hook.test.ts` **3/3**：①/v1/messages SSE JSONL 档+会话表可查+JSON 分支同 id 贯穿 db ②tasks/submit SSE 全链（submit→stream→终态）档名=entry.sessionId 贯穿+会话表 ③roster 投影零涉（state() 无 daemon 键·listSessions 含）。
- A1 补例后 `seat-session-store.test.ts` **13/13**。
- 全量 **878/871/7——7 fail 名单与基线逐名一致零新增**（编号偏移 4=补例+A4 三例·名单 53/56/105/164/P0/QA-B/QA-D 全同）；tsc RC=0；dist rebuild 完。

## 四、技术债务标记

1. **A4 轮界 cb=观测留痕最小形**（console info·sessionId/changed/turnBoundaryAt）——增值动作（档尾守卫/审计面）候窗候裁；钩位与抛错隔离已备。
2. **SSE 分支 db flush 缺席**（现役既有形非 A4 引入）——SSE 会话恢复现只有 JSONL 档（agent-core resume 链可读）——候 CTO 裁是否补（行为增量不擅自加）。
3. **JSON 分支双写冗余**（JSONL 增量+db 全量并存·种子消息只在 db 侧）——退役/合一候窗。
4. **观测 cb 与 daemon 会话键**：`daemon:` 前缀约定未入 schema 文档（注册/登记两处字面量）——候接线窗常量化。

## 五、使用依据

增补五正身（company-demand-pool L936·「把 history 钩子接到 daemon（tasks/submit、/v1/messages）路径上」+「若不执行 A 方案，接线也得接」）· CTO A1 定形卷 fbb354db5 §五（两读一钩·A4 接此位·钩子纪律）· COO 补派单（A4 即起·两真源同真源形）· CTO A1 审形 7c258b5ec（工单成裁语+cb 形对 §五确认·防穿透后窗补点名）· 现役实锚（loop.ts:348 record 形/SessionHistoryHook 签名/runCompactingAgentLoop 透传/anthropic-proxy.ts:43）
