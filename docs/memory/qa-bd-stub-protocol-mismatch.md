# QA-B/D 既有 fail 真根因·stub 协议不匹配家族

**根因（FSD A4 实证·2026-12-24·TriRLC 13c6011 毕报）**：QA-B/QA-D 既有 fail（TriRLC 全量 7 fail 族两名额）真因=TriModel deepseek 走 **Anthropic 兼容端点**（`anthropic-proxy.ts:43`·DEEPSEEK_ANTHROPIC_BASE_URL），而 qa-json 测试用 **OpenAI 形 stub+DEEPSEEK_BASE_URL 键**——协议不匹配致请求穿透 stub 打真 API 得 401。非产品缺陷，纯测试 stub 形错配。

- **识别信号**：既有 fail+stub 上游测试+错误指向真 API 401=先疑 stub 协议形与现役 wire 不匹配（截断伪影家族近亲：中间层假设错）。
- **修法示范**：A4 新测改 **Anthropic SSE stub 形**全链真通（a4-session-history-hook.test.ts 可抄）。
- **CTO 裁（2026-12-24 04:48Z·A4 审形回填 5f34b320f）**：准回修候窗（不急）·修后全量读数呈报·预期 7 fail→5 归因闭环；daemon: hooks 累积面（观测 cb 永不退订轻内存漏形）随该窗顺手退订清理。
- 教训通式：**stub 测试的协议形必须对现役 wire 实勘**（Provider 域多 wire 形态下「以为的端点形」≠「实际走的端点形」——wire-protocol 三级解析在 Provider 内部）。
