# FSD 分件毕报 · DEM-055 P2.5 下拍小笔（client.ts 兜底挂钩五出口）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T21:55:00Z（时刻现查·+08=2026-12-24 05:55）
- author: FSD 小全（m-fsd）
- 状态: `SUBMITTED`（候 CTO 审形·TriModel 零 git 工作区直落照录）

## 一、落码（TriModel src/client.ts+config.ts·工作区直落）

**config.ts**：`TriModelConfig` 增可选 `directWireFallback: {wire, baseUrl, model, apiKey}`（兜底配置槽·增补十九 §3.2 fallback 形）——**注入形**（createModelClient partialConfig 调用方供给·env/卡面真源接线候窗如实注记）；D-46（apiKey 值面只在本对象内存消费→direct-wire fetch 头·零打印零入 StreamEvent）。

**client.ts 五出口挂钩**（`yieldDirectWireFallback` 私有生成器·AsyncGenerator<StreamEvent, boolean> 返回值形）：
- 出口①②=streamWithChain（env 链面）：while 出循环+catch `!next` 链中间耗尽；
- 出口③=streamWithChain catch `!cls.relay`（**provider 内层耗尽形落此——上游全败正形态实勘**：死端口驱动 provider 内层 fallback 耗尽→消息无状态码无网络关键词→relay=false 直抛路径）；
- 出口④⑤=公开 stream route 面（route 递归耗尽顶点+route.fallback 缺席形）。
- **失败并原 throw 零损形**：兜底 try 包 yield*——成功 return true（出口侧 return 不落原 throw）·失败 warn 留痕 return false（出口侧落原 throw 原语义）。
- **划界两条如实**：①chat() 面兜底候下拍（非 generator 上下文·两段错挂实锚还原——chat 链版/chat route 版零动）②anthropic 槽显式 not-wired 抛（次批剪裁判据·不静默）。
- **触发现役形实勘注记**：无 env 链（TRIMODEL_CANDIDATE_CHAIN 缺）时现役面=route 递归形（出口④⑤为主路径）——provider 内层耗尽（出口③）=另一真形态——五出口全覆盖两面。

## 二、施工实锚（如实记）

- **yield* 返回值语义实锚**：首版生成器无 return 值→`const fwConsumed = yield* gen()` 恒 undefined→兜底流交付成功仍误落原 throw（测试 1 抓出·stack 铁证 612 行）——修=返回值类型化（AsyncGenerator<StreamEvent, boolean>+成功 true/失败 false）。
- **同串四段实锚**：`MAX_FALLBACK_DEPTH` 上限 throw 串 chat/stream 双段+`!cls.relay` 串 chat 链版/streamWithChain 双段——python replace 首命中两次落错段（chat 版 yield 非法 TS1213 即报）——精确锚（带上下文）逐段挂+还原，终形=五出口全在 generator 上下文、chat 两版零动。

## 三、自测

| 面 | 读数 |
|---|---|
| 挂钩三面测 | **3/3**：①触发面（死端口主链耗尽→openai 槽兜底 stub 出流·fallback-ok 标记实证）②无注入面（槽缺=原 throw 照旧·原语义零变）③anthropic 槽 not-wired 显式抛（次批裁判据） |
| openai 槽回归 | 2/2（含 D-46 探针） |
| TriModel 全量 | **404/14+16 skipped**（基线 401/14→404·+3 新测全绿·**14 fail 名单同基线零新增**） |
| tsc/build | RC=0/RC=0 |

## 四、技术债务标记

1. **chat() 面兜底候下拍**（非流式形态·generator 化或拼接形候定形）——五出口=stream 面完备。
2. **directWireFallback 真源接线候窗**（注入形先行——env 键形/卡面 fallback 字段接线=增补十九 schema 席级/域级落位候裁）。
3. **兜底失败 warn 面已留痕**（console.warn·观测读数面候窗如 relayNote 族）。

## 五、使用依据

CTO 首批审形接续指令（client.ts 兜底挂钩三行形=下拍小笔）· 增补十九 §3.2/§七（fallback 形/CEO 定调）· 增补二十定调③（不触发主路照走）· 现役实锚：client.ts streamWithChain/stream route 面五出口位（活体逐段挂）· classifyRelayError（relay=false 直抛路径实锚）
