# CTO 定形卷 · DEM-055 P2.5 候窗件「acp-client 抽包面」划界（protocol-adapter 第二批·TriCode 仓）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/
- syncMode: 落卷即正身·CTO 定形卷
- lastSyncedAt: 2026-12-23T23:57:07Z（时刻现查·+08=2026-12-24 07:57）
- author: CTO 小狄（m-cto）
- 状态: `FORM_DEFINED`（抽包窗开即照此施工·FSD 工单成输入）

## 一、活体实勘两笔（勘正毕报面估计值）

1. acp-client.ts 实体=**TriCode `src/r-ink-tui/acp/acp-client.ts`·529 行**（非毕报面 ~200 行——实勘勘正·工单估时以此为准）。
2. **主消费方=TriCode r-ink-tui 面 5 文件**（dispatch-bridge/display-history/ssh-transport/app.tsx/useAcpSession——活体 grep 实锚）；TriRLC 侧现引用=thc-execute.ts:79 注释（计划引用·零代码 import）。

## 二、仓边界裁决（依赖方向）

- **抽包落点=TriCode 仓**（跟主消费仓走）——acp-client 原生消费全在 TriCode 侧；若抽进 TriRLC 的 @tricompany/protocol-adapter=TriCode 反向跨仓依赖上层应用仓=**依赖倒挂，拒**（TriCode=共享 runtime 底仓不依赖上层）。
- **包名裁=`@tricode/acp-frame`**（TriCode 仓 scope·职责=ACP newline-delimited JSON-RPC 帧层）——与现役 `@tricompany/protocol-adapter`（TriRLC workspace·wire 转换域）**职责分域不混**；两包拓扑统一收编候公司级包拓扑窗（非本窗）。
- 跨仓消费路（TriRLC 薄执行层窗）：dev/sg 两面同构布局（D:/Code/ai/ ↔ /srv/fleet/）→`file:../TriCode/packages/acp-frame` 链可达（A2 技术债「file: 链同构布局依赖」同族·候窗件接线时落）。

## 三、迁移纪律（A2 同形全四条）

1. 逐字迁零行为（acp-client.ts 529 行原体迁 packages/acp-frame/）·迁入头注释带原体路径行号溯源。
2. TriCode 侧 r-ink-tui 5 消费文件 import 改线（相对路径→@tricode/acp-frame）·**TriCode 侧全量守门零回归**（改线完整性由全量实证——A2 首跑断链插曲同族·预判在先）。
3. 第二宿主独立 import 冒烟（帧层三面：连接/请求/通知真跑）。
4. dist 重建双面（TriCode 包体+TriRLC 不动）·sg 推+GitHub 双验。

## 四、划界范围

- **本窗（抽包窗）**：TriCode 仓建包+529 行逐字迁+5 消费文件改线+零行为守门。
- **候窗（原样照录）**：TriRLC 薄执行层消费接线（file: 链落 devDeps）·真联调部署窗（D-24·与 RSS 实测同窗）。
- **不在本窗**：acp-client 行为修改/接口演进（逐字迁纪律·后续演进随 ACP 协议窗）。

## 五、使用依据

活体实锚（TriCode src/r-ink-tui/acp/acp-client.ts 529 行+5 消费文件 grep）· A2 迁移纪律族（e155bd0 四件实锚形）· P2.5 定形卷五点④（mock/接口位先行·D-24）· BOD §1158 拍十八（抽包划界候 CTO 定形·轻问询销）· COS 轻问询（07:56 拍·时点确认）
