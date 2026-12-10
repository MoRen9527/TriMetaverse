# dsh-sdk-client 阶段二状态机对表设计件（N6 开工前置·CTO 卷 §六 谱承展开·2026-12-10）

- sourceOfTruth: 本件（`2026-W50/trees/20261207-dem007-ipd-gate/cto-n6-dsh-sdk-client-statemap-design-20261210.md`）
- syncMode: source-only
- 设计人: CTO 小狄（N6 开工前置件主笔·charter §七候裁面转开工令承·值席 COS 转呈）
- 令源: N6 开工前置设计件令（N5 翻 done 三锚全过 2802 验收承·设计件落树毕=N6 开工门齐）
- 谱承: cto-os-resident-session-assessment-20261207.md §一（CLI headless 同 uuid 重入四发）/§二（SDK resume+常驻 loop+跨形互操作）/§五（三形态对比）/§六（过渡路线兼容判读）/§八（实测底账）

## §一 · 谱承四件（§六+§二.c 实锚·本设计零重勘直承）

| # | 谱承件 | 实锚 |
|---|---|---|
| 1 | 同 transcript 底座 | CLI/SDK spawn 会话同落 `~/.claude/projects/<dir>/<sid>.jsonl`·跨形 resume 实证（§二.c：CLI 造·SDK 续·暗号 TMV-7742 保留·同 id）——**dsh↔SDK 会话互转零数据迁移** |
| 2 | session id 不变 | 切换点=一次 resume 语义切换·id 延续不 fork（§一.b/d 实证） |
| 3 | 一次 --resume 语义切换 | dsh（包装 CLI·spawn 形）→SDK 常驻（`query({resume:<sid>})`）单切换点无缝（§二.b 实证 TMV-9999） |
| 4 | 按席渐进 | 每席独立切换·失败席即回退·零全局切换面（§六 过渡序判读） |

## §二 · 现役态机基线（对表左列·TriRMC session-bridge.ts 现形实勘）

**DshSessionState 五态显式枚举**（五判据③承形·禁隐式态）：

```
idle → (send 请求) → sending
sending → (dsh exit 0+输出非空) → delivered
sending → (dsh exit 0+输出空) → failed（单重试后）
sending → (timeout) → failed
failed → (重试请求) → sending
awaiting-reply → (回复到达) → delivered
```

TM4 双形开关在位：execMode `'dsh'`（缺省·现役零变）｜`'claude'`（spawn 预指派 uuid+send 同 id `--resume` 重入）——三 API 形状（spawn/list/send）调用方零波及。

## §三 · SDK 控制面清单（对表右列·§二 实勘+官方语义）

SDK `query()` 返回 AsyncGenerator·宿主进程内嵌驱动——控制面五件：

| SDK 面 | 语义 | 实锚 |
|---|---|---|
| `session_state`（进程内态） | idle / requires_action 等双向态 | §二 实测错误栈可见 |
| `interrupt()` | 当前轮打断 | 官方 sessions 语义·§二 控制面清单 |
| `stop_task()` | 任务终止 | 同上 |
| `cancel_async_message` | 异步消息撤销 | 同上 |
| streaming input（多轮 enqueue） | 进程内多轮驱动·免每拍冷启 | §二 常驻 loop 支持面 |

## §四 · 对表设计（本件核心·映射显式枚举禁隐式）

### 4.1 态机映射表（bridge 五态 ↔ SDK 进程内态·显式枚举）

| bridge 态（DshSessionState） | SDK 形对应 | 迁移动作（sdk 模式） | 注 |
|---|---|---|---|
| idle | `session_state=idle`（进程内空闲·连接活） | 保持常驻连接·零动作 | **进程活态**（vs dsh 形 idle=零进程）——两层态如实注 |
| sending | AsyncGenerator 推进中（streaming input enqueue 后） | `query()` 消费中 | 单轮驱动面 |
| awaiting-reply | `session_state=requires_action` | 等待 AsyncGenerator 下帧 | requires_action→OS 回调面候二窗（v1 只映射·不驱动） |
| delivered | result 消息消费毕（generator 完成） | 提取回复文本（同 dsh 形动作） | 输出形状对齐 dsh（调用方零波及） |
| failed | error_result / maxTurns 到顶 / 进程异常 | error 载明+timedOut 语义保持 | maxTurns 过紧=调参非缺陷（§二 承录） |

**迁移表扩展**：SESSION_TRANSITIONS 增 sdk 模式行（同状态名·action 列改「SDK 驱动动作」）——**状态名五态不变**（调用方/OS 派工面零波及·只换底层驱动引擎）——状态机对表=引擎替换不换账本。

### 4.2 切换点设计（一次 --resume 语义切换）

- **切换动作**：execMode `'claude'`→`'sdk'` 时·dsh-sdk-client 以 `query({resume:<sid>, options:{maxTurns}})` 首连——session id 不变·同 transcript 底座（谱承件 1/3）；
- **切换原子性**：每席独立切换（按席渐进）·切换席在途单（sending/awaiting-reply 态）**禁止切换**（态机守卫：仅 idle/failed/delivered 终态可切）——切在途=拒·错误载明；
- **切换后首验**：暗号重入一发（§一 同法）=切换席自证·PASS 方转 sdk 模式常驻。

### 4.3 可回退设计（验收锚③·SDK→dsh 切回）

- 回退动作：execMode `'sdk'`→`'claude'`（或 `'dsh'`）·下一发 send 即 `claude --resume <sid>` 重入——**反向互操作同底座实证**（§二.c 正向·反向同构推断+验收锚演练一例必测）；
- 回退触发三形：①手动（值席令）②连败（failed×N 阈·N=3 缺省·env 可调）③SDK 依赖异常（import/版本失配 fail-visible）——回退零数据迁移（transcript 底座共享）·回退后上下文连续断言=暗号答出。

### 4.4 控制面映射（v1 范围划定）

- **v1 只映射驱动面**（spawn/send/list 三 API 语义·4.1 表）——interrupt/stop_task/cancel_async_message 三控制柄 **v1 不接**（映射面预留·候二窗按席需驱动）；
- 控制面 v1 缺省语义=**不用即无**（零隐式调用）·requires_action 态出现=v1 落 failed+错误载明「requires_action 未接·候二窗」（禁静默挂起）。

### 4.5 锁版与升级窗（§六 风险面落地）

- 依赖=`@anthropic-ai/claude-agent-sdk` **0.3.337 锁版**（package.json 精确版本·禁 ^ 浮动）；
- 升级窗=值席窗内·升级后**暗号回归四发**（§一 同法：spawn/resume/预指派/预指派重入）全过=升级毕·否则回滚锁版；
- npm 依赖管理面=TriRMC 仓 package.json（宿主进程构建面·与 daemon 分离·daemon 零 SDK 依赖——SDK 只在 executor 宿主进程）。

### 4.6 按席渐进序

试点席（1 席·候 N6 排程定席·建议低频值守席）→ 值席组扩面 → 全席——每席切换独立可回退·零全局波及；渐进节奏随 N6 施工窗（FSD 主刀·本席锁版+升级窗管理 face 承 charter）。

## §五 · A-N6 验收锚对表（charter 承·机械可判）

| 锚 | 对表设计位 | 判形 |
|---|---|---|
| 切换席会话 id 不变 | §4.2 切换动作·id 延续 | resume 前后 sid 逐字节比对 |
| 暗号重入全对 | §4.2 切换后首验+§一 同法四发 | 暗号跨形答出（TMV 法） |
| 可回退演练一例 | §4.3 回退动作·上下文连续 | SDK→dsh 切回·暗号答出 |

## §六 · 风险与如实注

1. **进程活态 vs transcript 态两层**（如实注）：SDK 形 idle=进程活连接·dsh 形 idle=零进程——宿主进程重启=SDK 进程内态清零·transcript 底座在=重入恢复（`resume` 重连）·**态机账本（bridge 五态）持久面不受进程重启影响**（状态落盘照现形）；
2. SDK 版本迭代快（0.3.x）→锁版+升级窗（§4.5）兜；
3. requires_action 在 v1 未接→落 failed 显式载明（§4.4 禁静默挂起）——OS 派工面照 failed 重试/回退语义走·零悬停；
4. maxTurns 调参面=error_result 非缺陷（§二 承录）·缺省值施工时按席定。

## §七 · N6 开工门判定

- 设计件（本件）落树毕=**N6 开工门齐**（charter §七候裁面转开工前置承）；
- FSD SDK 宿主改造=候件随挂（施工面·按本件 §四 对表设计执行·量级承 charter「中（宿主进程改造+npm 依赖管理）」）；
- 本席 face=锁版+升级窗管理（§4.5）+验收锚判读（§五·CTO 卷 §一 同法）。

## 使用依据

cto-os-resident-session-assessment-20261207.md §一/§二/§五/§六/§八（谱承实锚）；TriRMC src/orchestration/session-bridge.ts 现形实勘（DshSessionState 五态+SESSION_TRANSITIONS+TM4 双形开关注释面）；charter §二 N6 行+§七候裁面；N5 done 承（2802 验收·值席转呈令）；TM4 谱（357852b/a092e56）；D-46/D-47。
