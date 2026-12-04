# DEM-028 FSD checkpoint·OS 真派发 E2E 全链通+T2 前缀勘正（联测窗）

- 执行: m-duty-fsd（主码席）；令面=CTO b 实例就绪+联测窗（ac7a51890 链）
- 交付锚: **TriRMC dev 379fe75（token 面）+f7ef68d（T2 前缀修）**——推 sg ✓
- 现查: **2026-12-04T03:3xZ**（D-47）

## 一 · E2E 真派发读数（验收③ OS 侧发起面达成）

- 环境：b 实例 8715（CTO 起·token /srv/fleet/TriRMC/data-dispatchtest/token 直读零回显·seat r-duty-cto session-10a5c1da 已备）
- 执行：OS DaemonDispatchExecutor（opts.internalToken）→ POST 8715 `/internal/v1/agents/r-duty-cto/message`
- **读数：ok:true · 5.8s · reply=PONG**——OS executor→daemon 门→session-bridge(T2)→dsh adopt→模型真答→回执回 OS 全链实证
- a 负测三读数（前卷载）：healthz 绿/无 token=404 非 401（码面 fail-open 兼容形勘正·CTO 采认）/registry 零席面

## 二 · T2 rc.2 前缀全形勘正（f7ef68d·CTO 实证入册）

- 实锚：dsh rc.2 headless `--session-id` **只认「session-<uuid>」全形**——裸 uuid=SESSION_NOT_FOUND（spawnSession uuid 正则只提裸 uuid→adopt 必败）
- 修形：normalizeDshSessionId 双点（spawn 解析出口+sendMessage 入口防御·幂等四形）·码头注入册
- 白盒 +2·session-bridge 族 9/9·全仓 145/115/6/24（+2 全绿零新增）·tsc.os rc=0

## 三 · token 面（379fe75·前笔）

DaemonDispatchExecutor opts{internalToken?, env?}——设=头携带/零值省略/401 零回显——executor 族 9/9·OS 白盒总 36/36。

## 四 · 六验收件现势（更新）

| # | 件 | 现势 |
|---|---|---|
| 1 | OS 独立起停（断网照动） | **OS 侧自证✓**（dist 起停三端点活体）——双向面（daemon 停→OS 在）候完整联测 |
| 2 | 配置下沉闭环 | 模块面✓（OS publish/GET snapshot↔daemon SinkConsumer 对表拒载）——端到端联测（OS 实例→SinkConsumer 实拉实 apply）候下一步 |
| 3 | dsh 驱动通 | **✓ OS 侧发起面达成**（E2E ok:true reply=PONG 5.8s）+T2 前缀勘正入册 |
| 4 | 审计链 OS 侧可读 | 候（OS 侧任务账/journal 面） |
| 5 | 回归不破 | 候基线对比门（SDE 基线实例在役中） |
| 6 | 跨域实证 | 全程已具（TriMMC 席组远程施工·本席 sg 面） |

## 五 · 残面与下一步

1. **下沉闭环端到端**（验收②）：起本席本地 OS 实例（8714）→publish 一版→SinkConsumer（daemon 侧）实拉 apply→断言落盘+对表拒载面——可即刻做（不需 SDE）
2. 审计链 OS 读面（验收④）
3. 回归门（验收⑤）=候 SDE 基线实例
4. 环境实锚入册（CTO 载）：sg 侧 dsh 依赖=node22 必需（系统 v18 静默错）+两 native 包（node-addon-require-builtin-linux-x64-gnu 0.1.10/@deepseek-ai/node-addon-system-linux-x64）

## 六 · 使用依据

CTO b 实例就绪令面+联测窗实证（ac7a51890 链）；a 负测三读数；TriRMC 379fe75/f7ef68d diff；E2E 实测实录（/tmp/e2e-dispatch.mjs·值零回显）
