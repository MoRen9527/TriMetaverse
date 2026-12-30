# FSD §1597 TUI 断网恢复 UX 小件毕报（fsd-1597-ux）

- 时刻面：2026-12-30 深夜窗（UTC+8）·令源=CTO 派工令（§1597·并入 0.9.20 候件窗·不候 ③ keys 先行）
- 实勘锚承接：pollMessages 失败零断循环（setInterval 持续）——「滞留失败态须手动重开」=感知问题（CTO 实勘锚照收）

## 一、实现方案（修形三款照令）

1. **①失败态→恢复态转换提示**：pollFlowState 纯函数态机（TriRLC thc-meeting-tui.ts export·白盒直测形）——ok→ok 零提示零噪声·fail→ok=「〔消息流〕连接已恢复（中断 N 拍后自动续）」一行（灰标·追加点 rl.prompt() 照 0.9.13 件三形）——draw 加 lastPollOk/failCount 状态记忆
2. **②失败刷屏节流**（CEO 刷屏痛点直治）：连败首拍打印一次（「轮询失败（exit N）」照役原文案）·后续连败拍静默·每 POLL_FAIL_REPORT_EVERY=12 拍（≈1min@5s poll）轻量「已失败 N 拍（恢复后自动续·零逐拍刷屏）」一报——节流步长=UI 常量非兜底值面（非 env 配置域·如实注）
3. **③旧文案更新**：L114「（ws 二期候窗）」→「（ws 订阅 THC_TUI_COUNCIL_WS_URL 零配=poll 照役·§1597 ③文案更新：0.9.18 拍③在役形）」+「自动续」语义词面（L236 实锚同步照令）

- **自动重连语义零改**（poll 循环已在——本件=UX 转换提示件非重连机制件·如实呈 CEO 面照令）

## 二、门禁四断言读数

1. **断网→恢复转换提示行断言 ✓**：TT-W2a pollFlowState 四态全谱（ok→ok none/ok→fail first-fail/fail→fail 静默+12 拍 throttled 周期再报/fail→ok recovered+计数清零态复位）
2. **连败节流断言 ✓**：TT-W2a（第 2 拍静默·第 12/24 拍 throttled·步长=POLL_FAIL_REPORT_EVERY）
3. **文案更新断言 ✓**：TT-W2b（旧「ws 二期候窗」词面全摘源级断言+在役形词面在+活值降级态断言〔fetchFn throw→exit 3+输出含 THC_TUI_COUNCIL_WS_URL+自动续〕）
4. **现役 poll 链零回归 ✓**：TUI 族 33/33（TT-D1 pollMessages 案在面绿）·全量 **974 面 969/5**（既有族五名恒态零新增·净增 TU 两案）·tsc RC 0

## 三、五要素包（DEM-024）

| 要素 | TriRLC（本件单域） |
|---|---|
| 分支 | dev |
| tip | 403250f（sg-server 腿推成验真 ls-remote·origin 47.245 pushurl 腿成·GitHub 腿断连窗续候复推） |
| base | 549cec9（§1581 CLI 面） |
| diffstat | 2 文件+76/-3（tui 39/test 40） |
| selftest | 974 面 969/5（既有五名恒态零新增） |
| journal | 本卷 fsd-1597-ux |

## 四、技术债务标记

- 节流步长 12 拍=UI 常量（零 env 面）——运维调频需求候 env 化窗（零硬编码兜底纪律=UI 常量非兜底值面如实划界）
- 转换提示行=灰标（C_GRAY）——恢复提示视觉强度候 CEO 上机复测反馈窗
- GitHub 断连窗续（三仓 origin github 腿在途·sg/47.245 腿全验真）

## 五、候令面

- CTO 门审（0.9.20 候件窗并窗件一）·0.9.20 bump/发版=候件窗齐（③TUI 第三屏+test script 归一随窗）·CEO 上机复测锚=断网→恢复转换提示行+连败节流读数（推装毕）
