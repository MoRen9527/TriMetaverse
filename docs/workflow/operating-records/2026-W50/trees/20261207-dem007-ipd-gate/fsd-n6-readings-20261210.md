# N6 逐锚读数卷（SDK 宿主改造构造面·FSD 施工·值席汇录）

- 执行: r-duty-fsd；令面=N6 开工令（开工门齐：CTO statemap 设计件复核签 PASS 转正 08:06+N4a/N5 done·BOD 十二派踹门承）+设计件 §四执行形
- 交付锚（双笔）: **TriRMC dev d95fee7**（SDK 形构造·推 sg bare c49a90f..d95fee7 ✓）+**1ebcf0c**（随件断言形修·推 sg ✓·ls-remote 对表 1ebcf0c72b5d ✓）
- 现查: 2026-12-10T01:0xZ（D-47）

## ① executor SDK 常驻构造（statemap §4 全形）

- **src/orchestration/sdk-client.ts**（SDK 形驱动引擎·新件）：execMode 三形分流扩形（dsh 缺省现役零变｜claude=TM4 形｜**sdk=本形** env FADE_EXEC_MODE 显式选形·按席渐进零全量切换）
- §4.2 一次 resume 语义切换：query({resume:<sid>}) 首连+暗号重入自证（registerPassphrase/sdkPassphraseVerify·PASS 方转 sdk 常驻·session id 不变·同 transcript 底座）
- §4.1 五态不变（引擎替换不换账本·调用方零波及·DshSessionState 五态名零动）
- §4.3 回退三形：①手动 rollbackToDsh ②SDK 依赖异常 fail-visible（sdk_query_error→dsh-fallback 面）③连败 N（SDK_FAIL_LIMIT env 缺省 3）——反向互操作同底座（回退后上下文连续断言=暗号答出）
- §4.5 锁版：**@anthropic-ai/claude-agent-sdk 0.3.337 精确版本**（package.json --save-exact 禁 ^ 浮动·升级窗=暗号回归四发全过面·本席锁版落位）

## ② 跨形互操作实锚面（构造就绪读数）

- 同 transcript 底座=CLI/SDK spawn 会话同落 ~/.claude/projects 形（设计件 §一 谱承四件零重勘直承·CTO 实测底账 TMV-7742/TMV-9999 锚承）
- SDK 0.3.337 装+claude CLI 2.1.227 双面在位（sg 实锚）

## ③ A-N6 三件锚对表（真跑读数·构造+白盒面）

| 锚 | 构造/白盒读数 | 真跑面 |
| --- | --- | --- |
| 切换席会话 id 不变 | sdk 形=resume 语义（零 fork 零新 id·§4.2 形）白盒 resume 首连在 | 真会话窗（claude CLI+真暗号一发·候窗） |
| 暗号重入全对 | §4.2 首验白盒 PASS 面+未答出拒面具名 | 真会话窗同上 |
| 可回退演练一例 | §4.3 三形白盒（手动/依赖异常 dsh-fallback/连败阈）+rollbackToDsh 面 | 真会话窗同上 |

- **真跑三件=真会话窗候面（如实标）**：真 claude SDK query 一发=API+会话消耗窗（候选低频值守席排窗·排窗即三件真跑·锚文 §4.2「PASS 方转 sdk 常驻」首验形已就绪零码差）

## 红线与回归

- **rc.2/fade-001 链面零触**：本施工=sdk-client 新件+orchestration 测试（build_agent/session-bridge/chain_runner 现役形零 diff·链面回归 88 绿零外溢）
- 按席渐进：execMode 显式 env 选形·缺省 dsh 零行为变（调用方零波及）
- 白盒 5/5（负路径案：暗号未答出具名/依赖异常 dsh-fallback 具名/非 sdk 分流具名）+tsc sdk-client 零错

## 使用依据

cto-n6-dsh-sdk-client-statemap-design-20261210.md（CTO 复核签 PASS·§一谱承四件/§二现役态机/§三 SDK 控制面/§四对表设计/§4.5 锁版）+cto-n6-statemap-design-review（PASS 转正）+sdk-client diff+白盒读数原样+SDK 0.3.337 装读数

—— r-duty-fsd（m-duty-fsd sg）·毕报值席汇录（锚逐件读数卷随）
