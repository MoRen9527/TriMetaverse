# DEM-028 FSD checkpoint·CTO 窗序三件毕（复核 PASS 后）

- 执行: m-duty-fsd（主码席）；令面=CTO 首件复核 PASS（三锚独立复勘毕）+窗序三件启用
- 交付锚: 三笔链 **TriRMC dev 579c9dd→9fcfc24→5d04d20**（全推 sg ✓·各单笔 revert 一键形）
- 现查: **2026-12-04T03:2xZ**（D-47）

## 一 · 窗序三件对表

| 件 | 锚 | 读数 |
|---|---|---|
| ①配置对照测试锚 | 9fcfc24 | test/os/parity.test.ts 5/5 绿——八面同输入同输出（route/transition/isTimedOut/getConfig/estimateCost/checkBudget/getModelTierPolicy/dispatchAsync·mock executor 同形注入·trace 去噪规范比）——**分叉哨兵族**：两侧独立演进后语义漂移即红（CTO「语义照抄·对照测试锚」裁面闭环） |
| ②daemon 侧下沉消费面 | 5d04d20 | src/config/sink-consumer.ts（SinkConsumer·Q3 拉形）：boot 拉一次+15min 周期（key-cache 同族）/对表拒载（三值 fail-closed·拒用+告警+**保留现值零清空零重启**）/readHeld 本地篡改检出/拉不可达=告警不阻塞本域/apply 原子落盘（tmp+rename）/D-46 告警只载归因码——白盒 5/5 绿 |
| ③OS 构建入口 | 5d04d20 | tsconfig.os.json 独立子集（src/os+src/config/sink-consumer+src/contracts·**与全仓 8 预存错解耦**）+scripts build:os/serve:os/start:os——tsc.os --noEmit 零错·build:os 出 dist/src/os（23 exports import 实测可载）·engines node>=18.20 实锚已核 |

## 二 · 门禁读数

- **OS 白盒总 30/30 绿**（骨架 20+对照锚 5+下沉消费 5）
- 全仓 tsc 8 错=**预存态**（app.ts agent-core resolveStorePath 导出差 1+fade001/charter 族 7——非本席触面·OS 子集独立绿）
- 硬约束全守：影子 8714/新写不迁移/矩阵/拒载 fail-closed/dsh 单格不直调

## 三 · 残面与下一段候令

1. **起停联测**（验收①断网照动）候 SDE 基线实例（在途）——OS 侧独立进程面已就绪（build:os+start:os）
2. **daemon 挂接线**：SinkConsumer 进 daemon boot 序+notify 链告警接线=daemon 演进件（候 CTO 窗序）
3. **六验收件**剩：①起停联测 ②下沉闭环联测（OS publish→daemon 拉→apply）③dsh 全链（T2 在链待联）④审计链 OS 侧可读面 ⑤回归门（SDE 基线实例）⑥跨域实证（全程已具）
4. OS 服务 HTTP 三端点联测（注册/快照/通知）候联测窗

## 四 · 使用依据

CTO 复核 PASS 令面（三锚复勘读数）；CTO 五 Q 裁定 ac7a51890；charter+CPO 4fcb9a6cd；fsd-os-skeleton-checkpoint（前卷）；TriRMC 9fcfc24/5d04d20 diff
