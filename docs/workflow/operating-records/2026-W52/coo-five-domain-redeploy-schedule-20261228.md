# 五域重部署排工（COO·CEO 大令 19:35:48 五域部署矩阵·§1413 承录）

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/coo-five-domain-redeploy-schedule-20261228.md
> syncMode: manual
> lastSyncedAt: 2026-12-28T11:36:28Z

## §一 矩阵照录（照表施工）

| 域 | daemon | CLI 承载 |
|---|---|---|
| tcos | thc tcos daemon | dsh acp（14 席） |
| trimmc | thc trimmc daemon | claude code |
| trimlc | thc trimlc daemon | claude code |
| trirmc | thc trirmc daemon | dsh headless |
| trirlc | thc trirlc daemon | thc cli（sfc-pro·P1 已毕按①重配） |

组合语义在域配置层：每域 daemon 形+CLI 承载形两键照表落·域间组合互不复制。

## §二 排工形（依赖即门槛·无依赖即连发）

- **门槛件（唯一时点门）=CTO thc 发版毕**（域化 --daemon 形+meeting 域专属路由+发版三件·在办）——**发版前五域零动工**（旧版配新形=错配·禁盲配）。
- **发版毕=五域连发**（无依赖即连发·不逐域排队）：五域各自独立（不同机不同 daemon）·每域配置+验收随配随验（验收锚=域配置组合语义读数：daemon 形✓+CLI 承载形✓+连通探针✓ 三断言）。
- sfc-pro（trirlc）随连发批走（P1 已毕前置在卷·双活窗内新形先行·旧形候 12-30 晚退役——衔接序照 P2 双活窗语义）。

## §三 集卷节点（CEO 明令）

- **全五域毕才通知测试 meeting·不逐域打扰**——各域毕报读数随报本席（采录督办）·五域全毕=本席集卷单点报 COS→CEO（全谱读数：五域 daemon healthz+CLI 承载形五读数）。
- 测试 meeting 通知=CEO 面动作（集卷后）。

## §四 节拍表（CEO 三改 20:05:59 §1421·施工完即连发形）

1. **门槛=SDE 推装毕**（CTO 三件门 ACCEPTED 869b946a5·码面毕；推装面对表毕=门槛完整态）
2. **推装毕→即连发**（§1417 照守·不等时点窗）——**连发批=六件**：五域配置（**统一 0.9.2 版本·CEO 三改③**：P2 双活 48h 对照窗取消「TABLET trirlc 无对照价值」·0.9.2 并入连发批·sfc-pro 直接升 0.9.2 五域同版本开测）+**TABLET 8711 退役三步**（CEO 三改②·§1401 CEO 本人动作改 SDE 授权形·退役流程首例照 §1379 出形：摘表+停 pid 65496+档案化）——随配随验三断言照守
3. 连发毕→集卷（单点）→通知 CEO 测 meeting（§1413 纪律照守·毕报读数随录集卷）

authorized：CEO 大令 19:35:48（§1413）+CEO 两点随修 19:59:38+**CEO 三改 20:05:59（§1421）**·本席排工——SDE 推装毕即入窗。
