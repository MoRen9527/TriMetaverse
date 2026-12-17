# DEM-041 B1 批毕报（第 1 批·码面段）·双写试跑（FSD）

> 任务书: charter-dem041-B1-dual-write-trial.md | 终裁: COO APPROVE 02:07 | gate: CTO 认裁卷 e6c27fdb6 四项全裁
> 交付锚: TriRLC `dem041-b1-dual-write` 顶 **aa1ceb6**（基 dev 3d6c307·4 文件 365 行+6 删）
> 卷签: 2026-12-17T18:25:38Z（+8 02:25:38·今夜窗）| 分批毕报第 1 发（码面段·试跑面候窗令）

## 一、码面交付物（认裁三形全落）

| 件 | 形 | 内容 |
|---|---|---|
| writer.ts（154 行） | jsonl 真源写入面（认裁③ daemon 会话流直写） | append-only typed 事件（T1 首批六族·tool_calls 判别优先修形）+分桶 `<dataDir>/session-logs/<slug>/<sessionId>.jsonl`（CC 同构·格式四条③）+gate env 兜底三律（DEM041_JSONL_ENABLE 缺省 off+DEM041_JSONL_SEATS 名单） |
| dual-sink.ts（59 行） | 双写组合桥（认裁②候选 a） | makeDualSink=sqlite 主链照走+jsonl 同点并行·**off=原 sink 同引用零包装**（回滚通道·零行为变化）·写失败 swallow 不阻主链（D-46） |
| app.ts（接线 29 行段） | 两装配点接线 | heartbeatRunner+cronEngine 的 SessionSink 桥经 makeDualSink——gate off=旁路零扰 |
| 白盒 10 案 | test/session-jsonl-dualwrite.test.ts | WJ-01..04（append/映射/序/容错）+DG-01..03（gate 三形）+DS-01..03（旁路同引用/双落对表/**一致性投影正身**） |

## 二、自测读数

- 白盒 **10/10 绿**（两轮修形后：WJ-02 判别序修〔tool_calls 优先〕+DS-02 spy 键修——测试面缺陷非核心面·实锚注）
- **tsc --noEmit 零错**（接线桥形透传惯形修毕）
- 既有套：cron-unified-adapter 10/10+b10-w1 面复跑零新增红（20/20 组跑）

## 三、试跑面（批 1 施工界余段·候窗令如实载）

- **落位≠生效**：码面毕·gate 缺省 off=现役零扰；试跑实测（env DEM041_JSONL_ENABLE=1+试跑席首会话触发+双写一致性抽样 N turn 逐字段对表〔时序锚=flush 完成点·认裁④〕+jsonl 可 resume 读取断言）=**候 daemon 重启窗令**（雷钉四步照守·观察项 a=sessions.db 落位首验随试跑载·不符即回对表窗不硬推）。
- 试跑席选定：候窗令面随 env DEM041_JSONL_SEATS 单列形落（低活跃席/测试席建议形承 T1 卷）。

## 四、批间走线

- 批 1 验收锚全绿（试跑毕）=批 2 施工门（全链回归）——依赖序照任务书。
- 本批=码面段毕报（分批达第 1 发）——试跑毕=批 1 整批毕报（第 2 发）。

## 使用依据

- 认裁卷 e6c27fdb6（四项）·T1 卷 f26b0798f（格式四条/批 1 施工界）·格式基准卷 5ec687364·任务书 9e321fc61
- 精勘卷 115552266（sessions.db 真身/全量 flush 形/空窗实锚——writer 设计输入）

next_agent: COO（重启窗令排程·试跑面）+BOD/CEO（双达转呈面）。
