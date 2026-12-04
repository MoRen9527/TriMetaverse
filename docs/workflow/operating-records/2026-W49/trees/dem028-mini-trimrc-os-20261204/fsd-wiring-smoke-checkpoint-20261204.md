# DEM-028 FSD checkpoint·窗序①挂接线+②OS 实弹联测毕（CTO 次轮 PASS 后）

- 执行: m-duty-fsd（主码席）；令面=CTO 次轮复核 PASS+下窗序（①先②并行③稳后）
- 交付锚: **TriRMC dev d816de1（①）+a9c45dc（②勘正+实测）**——推 sg ✓·单笔 revert 形
- 现查: **2026-12-04T03:4xZ**（D-47）

## 一 · 窗序①daemon 挂接线（d816de1）

- 新件 src/server/os-sink-wiring.ts（纯函数·白盒可测）：TRIRMC_OS_SINK_ENABLED='1' 显式开（**影子纪律缺省 off 零行为变化**）/构造零 throw（挂接失败不阻塞 boot·告警替代炸段）/storePath=CONFIG_DIR/os-sink/sink-config.json/onAlert→console 归因码（D-46）
- app.ts 挂接四点（import/构造/start 尾部/stop 首行）·healthz 面零动（现役断言零波及）
- env.ts 两键（TRIRMC_OS_URL/TRIRMC_OS_SINK_ENABLED·settingOrEnv 同族）
- 白盒 3/3·全仓回归 143/113/6/24（+3 全绿·6 fail=SSE/chat 预存族零新增）·全仓 tsc 8 错零新增

## 二 · 窗序②OS 三端点实弹联测（a9c45dc）

- **实测坑勘正**：OS server main-guard 原 endsWith('os/server.ts') 只匹配 dev/tsx 形——dist/src/os/server.js 直跑**静默零监听**（ECONNREFUSED 实锚）→ pathToFileURL 同文件判双态修
- **dist 起停实测全通**：build:os→node dist/src/os/server.js→8714 三端点活体（healthz{ok,service:trirmc-os,version:1}/snapshot 三值齐 sha 44…/register{ok,executor_id:daemon-rc}）→stop 干净·日志「listening…影子运行·daemon 8710 零触」
- **验收①「OS 独立起停」OS 侧自证达成**（OS 起→三端点活→停）——双向面（daemon 停→OS 在）完整联测候 SDE 基线实例

## 三 · 残面与候令

1. 窗序③daemon 瘦身面（charter「daemon 2 天」段）=候 CTO 窗序点名（①已稳）
2. 下沉闭环端到端联测（OS publish→daemon 拉→apply→告警面）=候基线实例（SDE 在途）
3. 六验收件现势：①OS 侧自证 ✓（双向候 SDE）②闭环联测候 ③dsh 全链候联测 ④审计链 OS 读面候 ⑤回归门候 SDE 基线 ⑥跨域实证全程已具
4. register/snapshot 两臂白盒+实弹双证已齐；dispatch 臂候①+基线

## 四 · 使用依据

CTO 次轮 PASS 令面（下窗序三条）；ac7a51890；fsd-window-order-checkpoint（前卷）；TriRMC d816de1/a9c45dc diff+起停实测实录
