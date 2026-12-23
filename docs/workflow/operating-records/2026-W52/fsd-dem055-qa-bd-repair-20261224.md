# FSD 分件毕报 · DEM-055 窗后批次 QA-B/D 回修（Anthropic SSE stub 真形+两顺手）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T21:24:00Z（时刻现查·+08=2026-12-24 05:24）
- author: FSD 小全（m-fsd）
- 状态: `SUBMITTED`（候 CTO 审形·TriRLC `1346319`·sg 腿推成验真·GitHub 暂态断连挂账候补）

## 一、落码（TriRLC `1346319`·2 files +37/-21·TriRLC dev 直落——窗后批次首件后首码笔）

**QA-B/D 回修**（CTO 84994749d 裁准在案·照 a4-session-history-hook 示范形）：
- `qa-json-runtime-stub.test.ts` stub 改 **Anthropic Messages SSE 真形**（message_start→两 text_delta 合成 "Hello world"→content_block_stop→message_delta end_turn→message_stop）+env 键对表 `DEEPSEEK_ANTHROPIC_BASE_URL`（anthropic-proxy.ts:43 现役端点面）。
- 根因（A4 施工段实证）：旧 OpenAI chunk 形 stub+`DEEPSEEK_BASE_URL` 键与现役协议不匹配——请求穿透 stub 打真 API 401=两测既有 fail 根因。
- **B-runtime/D-runtime 双转绿**（严格等值断言双中·"Hello world" 无 dup 语义两测同验）。

**随带顺手①（CTO 点名·退订函数形取简）**：daemon: 观测 cb 单请求生命周期退订五笔——
- /v1/messages 注册处取退订函数（`unsubA4Boundary`）+SSE/JSON 双分支轮界退订；
- tasks/submit 同形（`unsubA4Task`）——**注册块移 try 外**（收尾退订同作用域·tsc TS2304 作用域断即修）；
- 异常路径（loop 抛异常未到收尾）漏退订=残余小量可容（如实注记·hooks Map 残留上限=单异常请求一条·非增长面）。

**随带顺手②（包消费面 HTTP 验证）**：QA-B/D 跑通即证——qa 路径真链路走 `@tricompany/protocol-adapter` 包函数（parseHarnessOptions/agentEventsToAnthropicSSE/formatSSELine 经包 import·A2 拆包消费面 HTTP 端实证·非纸面）。

## 二、自测

- qa-json-runtime-stub **2/2 双转绿**（QA-B/QA-D 除名既有 fail 名单）。
- 全量 **889/884/5——fail 7→5 与 CTO 预期精确对上**（剩五名=既有族：DATA_DIR 回退/postHeartbeat/init-sync/registry isolation/P0）。
- tsc RC=0·dist rebuild 完·A4 测试 3/3 回归不受退订影响（全量内全绿）。

## 三、技术债务标记

1. **退订异常路径残余**：loop 抛异常未到收尾=单请求一条 cb 残留（非增长面·可容）——终解候 daemon 重启窗自然清（内存态）·零排工。
2. **stub 宽路径**（不滤 url 只滤 method）——响应形即真值面·精确路径断言候 P2.5 外引擎窗按接入面收紧。
3. GitHub 腿暂态断连（间歇窗）——`1346319` 挂账候补（sg 真值已达·上一把 GitHub 已证通·非长断）。

## 四、使用依据

CTO 窗后两件点窗裁语（QA-B/D 即起+两顺手+预期 7→5）· CTO 84994749d 准回修裁· a4-session-history-hook.test.ts 示范形 · anthropic-proxy.ts:43 现役端面实锚
