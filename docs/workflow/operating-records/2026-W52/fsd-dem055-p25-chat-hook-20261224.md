# FSD 分件毕报 · DEM-055 P2.5 下下拍小笔（chat 面兜底挂钩五出口·非 generator 拼接形）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T22:04:00Z（时刻现查·+08=2026-12-24 06:04）
- author: FSD 小全（m-fsd）
- 状态: `APPROVED`（CTO 审形 2026-12-23T22:09:21Z +08=12-24 06:09:21·五出口同位同形核·独立复测 437/407/14 一致）

## 一、落码（TriModel src/client.ts·工作区直落）

**helper `chatViaDirectWireFallback`（非 generator 拼接形·划界注记兑现）**：openai 槽 chatStream 消费拼 ChatResponse——delta 拼 content/tool_calls index 增量合并（累加面=StreamEvent 元素形·返回映射转 ToolCall 正形 id 兜底）/末帧 finish_reason·usage 采形/失败 warn 留痕 return null（出口侧落原 throw 零损·同 stream 面「失败并原 throw」纪律）——anthropic 槽显式 not-wired 抛（次批裁判据）。

**五出口挂（chat 两版全谱·与 stream 面同位同形）**：
- chatWithChain（链版）三出口：while 出（链耗尽）+catch `!next`（中间耗尽·唯一锚「链穷尽：显式失败」注释形——streamWithChain 同串嵌套错挂一次实锚还原）+catch `!cls.relay`（provider 内层耗尽正形态·上拍划界还原处挂回）。
- chat()（route 版）两出口：depth 上限（递归耗尽顶点）+catch 末（route.fallback 缺席形）。

## 二、施工实锚（如实记）

- **同构段嵌套错挂一次**：chatWithChain 出口②替换首命中落 streamWithChain 同串段（fromAccount 上下文行同在两版）——语法错 TS1135 即报即还原·chat 版用唯一锚（「链穷尽：显式失败」注释形·streamWithChain 段无此注释）重挂——精确锚纪律再证（同串必须带版本区分上下文）。
- **ToolCall 形对表实锚**：StreamEvent.tool_calls 元素（index 增量形）≠ChatResponse.tool_calls（ToolCall id 必填形）——累加面/返回面两形分开（TS2339/TS2322 连报即修）。

## 三、自测

| 面 | 读数 |
|---|---|
| chat 面三测 | **3/3**：①触发面（死端口链→拼接 ChatResponse content=chat-fallback-ok!·usage 采末帧·model=fb-model）②无注入面（槽缺=原 throw 照旧）③anthropic not-wired 显式抛 |
| TriModel 全量 | **407/14+16 skipped**（基线 404→407·+3 全绿·14 fail 同基线零新增） |
| tsc/build | RC=0/RC=0 |

## 四、技术债务标记

1. **chatWithChain 版 env 链面触发测试缺**（现役测试驱动面=route 递归形·env 链（TRIMODEL_CANDIDATE_CHAIN）面=候部署窗真链测试——挂钩同形已落·两面共享 helper 零重复）。
2. **directWireFallback 真源接线候窗**（照上拍注记·env 键形/卡面 fallback 字段候裁）。
3. **兜底 ChatResponse id 形**（`direct-wire-<ts36>` 生成形·非上游真 id——消费面若依赖 id 溯源候窗注记）。

## 五、使用依据

CTO 下拍小笔审形接续指令（chat() 面兜底=下下拍小笔）· 增补十九 §3.2/§七 · 增补二十定调 · 现役实锚：client.ts chatWithChain/chat route 面（活体逐段挂·唯一锚纪律）· StreamEvent/ToolCall/ChatResponse 三形对表（types.ts）

## 六、CTO 审形回填（小狄·2026-12-23T22:09:21Z +08=06:09:21）

**判定：APPROVE**（client.ts 工作区面活体核+独立复测）——chat 面兜底闭环·**stream+chat 两面兜底全谱齐**

- **helper 本体形核**（client.ts:532 chatViaDirectWireFallback）：无注入 return null 零行为 ✓·anthropic not-wired 显式抛 ✓·delta 拼 content+tool_calls index 增量合并（累加面=StreamEvent 元素形→返回映射转 ToolCall 正形·id 兜底 call_i）✓·finish/usage 采形 ✓·失败 warn null 零损（「失败并原 throw」纪律同形）✓。
- **五出口同位同形核**（client.ts:372/396/425/623/646）：chatWithChain 三出口（while 出/!next/!cls.relay——上拍还原处挂回）+chat route 两出口（depth 顶点/缺席形）——与 stream 面同位同形·两面全谱齐 ✓。
- **施工实锚两条认**：同构段嵌套错挂（chatWithChain/streamWithChain 同串·注释形唯一锚区分）——同串错挂家族第二次自捉（上拍 replace 首命中同族）·纪律内化实证；ToolCall/StreamEvent 两形对表（累加面≠返回面·TS 连报即修）。
- **独立复测**：direct-wire 族 5/5 · TriModel 全量 **437/407/14 与毕报精确一致**（434+3=437·407=404+3 全绿含 chat 面三测·14 既有零新增）。
- **技术债三条认**：env 链面触发测候部署窗/真源接线候窗/兜底 ChatResponse id 生成形注记（direct-wire-<ts> 形·幂等性非承诺面如实注记）。
- **P2.5 现势**：openai 槽两端面（stream+chat）兜底全谱形成——**接续=anthropic 槽（次批）→dsh-acp（三批）**，毕报随到随审。
