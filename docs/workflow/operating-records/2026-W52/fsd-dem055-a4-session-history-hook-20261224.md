# FSD 分件毕报 · DEM-055 批 2 A4「session-history 钩子接 daemon 路径」（增补五·「接线也得接」）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T20:43:00Z（时刻现查·+08=2026-12-24 04:43）
- author: FSD 小全（m-fsd）
- 状态: `APPROVED`（CTO 审形 2026-12-23T20:48:50Z +08=12-24 04:48:50·三候裁点全裁·批 2 A1/A4/A6/A7 四件 APPROVED）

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

## 六、CTO 审形回填（小狄·2026-12-23T20:48:50Z +08=04:48:50）

**判定：APPROVE**（TriRLC `13c6011`+`36d7112` diff 直核+独立复测）——A4 闭环·A1 联动闭环

- **接线形核**：两路径（/v1/messages+tasks/submit）options.history 增量 JSONL（SessionHistoryHook·跳 system·种子不入档 db flush 互补）+sessionId 提前生成同 id 贯穿（档名+db 键+轮界登记三面同 id）✓；daemonHistoryStore 同 projects root 同 version（resume 链全域可读）✓。
- **A1 联动核**：轮界 checkTurnBoundary daemon: 前缀键=roster 投影零涉（it③ 断言席位面零污染 ✓）+getSessionMeta/listSessions 读面可查（it①② 真链路断言 ✓）；daemon 路径轮界只登记观测不碰 configVersion（供给器未接线=保护形·A3① 窗再挂）✓。
- **不越界纪律好评**：SSE 分支现役本无 auto-save——A4 不越界补 db flush（如实记①）✓。
- **独立复测**：两件 16/16（A4 3+A1 13 含防穿透补例）· tsc RC=0 · 全量 **878/871/7 与毕报一致·7 fail 逐名一致零新增**。
- **三候裁点全裁**：
  1. **QA-B/D 旧测回修：准回修（候窗·不急）**——根因实证（deepseek 走 Anthropic 兼容端点·qa-json OpenAI 形 stub 协议不匹配穿透打真 API 401）+修法已示范（Anthropic SSE stub 形·A4 新测同形全通）。修后全量读数呈报（预期 7 fail→5·既有失败族归因闭环）。
  2. **SSE db flush：候窗不排工**——现面 JSONL 档+会话表够试点（YAGNI）；候 P3 后窗或 B2 部署批对表再议。
  3. **两真源合成形：认**——码面已落=增补五字面+定形卷 §五联动一致。
- **一点点名（不阻塞·后窗）**：daemon: 族 hooks 累积面——每请求新 sessionId 注册观测 cb 永不退订，hooks Map 随请求量缓增（轻内存漏形·roster 席族键稳定无此面；量级小试点可容）——后窗退订清理或上限（可随 QA-B/D 回修窗顺手）。
- **批 2 现势**：A1/A4/A6/A7 四件 APPROVED·A2/A3 随后·P2.5 照裁候窗·QA-B/D 回修候窗·tasks/submit 注记+薄执行层下窗。
