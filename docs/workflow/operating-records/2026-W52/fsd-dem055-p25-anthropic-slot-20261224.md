# FSD 分件毕报 · DEM-055 P2.5 次批（anthropic 槽+两槽分派面齐）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T22:14:00Z（时刻现查·+08=2026-12-24 06:14）
- author: FSD 小全（m-fsd）
- 状态: `SUBMITTED`（候 CTO 审形·TriModel 零 git 工作区直落照录）

## 一、落码（TriModel src/direct-wire.ts+client.ts+index.ts·工作区直落）

**anthropic 槽本体（direct-wire.ts）**：
- `createAnthropicDirectAdapter`：anthropic Messages 直调（`${baseUrl}/v1/messages`+`x-api-key` 头+`anthropic-version`）+**parseAnthropicSSE 现役共享解析器复用**（DeepSeekAnthropic/TriMetaverse/Anthropic provider 同源零新解析层·复用红利同 openai 槽）。
- 请求组装 `buildAnthropicBody`（internal Message OpenAI 形→anthropic Messages 形）：system 拆顶字段/assistant tool_calls→tool_use 块（arguments JSON 解析·坏参空 input 不猜）/tool role→user tool_result 块（tool_call_id 面）/tools→anthropic {name, description, input_schema} 形。
- D-46 同族：值面只进 x-api-key 头·错误面只带状态码。

**两槽分派面**：`createDirectWireAdapter(wire)` wire 二值映射（openai 首批/anthropic 次批齐）+client.ts 两处 not-wired 分支解除（stream 生成器+chat helper 双面分派换 adapter）+index 导出追加（createAnthropicDirectAdapter/createDirectWireAdapter）。

## 二、自测

| 面 | 读数 |
|---|---|
| direct-wire 族全测 | **13/13**：anthropic 槽新五测（直调形对表/**翻译面 stub 请求体断言**〔system 拆顶·tool_use 块 arguments JSON 解析·tool_result 块·tools→input_schema〕/**兜底翻面 not-wired 解除实证**〔wire=anthropic→client.stream 兜底流真触发〕/D-46 探针〔403 零 apiKey〕/分派面二值）+openai 槽既有族回归（含 not-wired 裁判据两测**随形翻面**——裁判据退役→anthropic 兜底真触发断言·协议形实证=翻面测 stub 改 anthropic SSE 形〔OpenAI 形喂 anthropic 槽解析空=假翻面·协议形即真值面〕） |
| TriModel 全量 | **412/14+16 skipped**（基线 407→412·+5 新测全绿·14 fail 同基线零新增） |
| tsc/build | RC=0/RC=0 |

## 三、技术债务标记

1. **请求组装试点完备面精简**：system 单段拼（多段 \n\n 接）/content 数组块形（user 多块）未穷——兜底面语义（主链耗尽后才走）消息形典型简·完备翻译面候窗（对照 deepseek-anthropic.ts 现役完备形）。
2. **anthropic-version 头硬编码**（'2023-06-01'）——版本随上游动候窗配置化。
3. **翻面测 stub 协议形纪律**（OpenAI 形喂 anthropic 槽=解析空假翻面）——协议形即真值面·入翻面测范式照 QA-B/D 根因同族。

## 四、使用依据

CTO chat 面审形接续（anthropic 槽=次批）· 增补十九 §3.2（DirectWireAdapter 两槽 wire 位）/§七（CEO 定调兜底 1-2 条）· 现役实锚：providers/stream/anthropic-sse-parser.ts（共享解析器复用）· deepseek-anthropic.ts（翻译形参照）· QA-B/D stub 形（anthropic SSE 真形范式）
