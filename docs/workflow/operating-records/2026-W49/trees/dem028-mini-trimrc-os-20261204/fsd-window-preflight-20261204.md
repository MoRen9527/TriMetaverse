# DEM-028 FSD 窗前置预勘卷（12:00 窗启前·read-only·零改码）

- 执行: m-duty-fsd（主码席）；令面=charter.md（W49 dem028 树）+CTO 预勘转达（12:00 窗前置必读）
- 现查: **2026-12-04T03:04Z**（=本地 11:04·D-47 现查原值粘贴）
- 性质: 窗前置只读预勘（零改码零触在役——窗未开恪守）·五硬约束承录面

## §一 · 现势实锚（六面）

| # | 面 | 读数 | 判 |
|---|---|---|---|
| 1 | TriRMC 检出 | **dev @ 521a7fb**（CTO 已 pull：原滞留 d9454d3 detached→现 dev=521a7fb ✓与预勘一致）；dp013-adopt/dp058-adoption 分支在（前工作保留） | ✓ |
| 2 | session-bridge 形 | **T2 dsh CLI 形已在 dev**（8252d9f 谱系合入·「dsh --profile headless」三 API 形头注实锚）——**dsh 单格基础已在链** | ✓ 利 |
| 3 | orchestration 清点 | **9 文件 1550 行**（capability-router/cost-controller/dispatch-proxy/employee-registry/employee-scheduler/index/session-bridge/trilc-executor/types）——CPO 卷「七件 1550 行」=行数符·件数表述差（如实注·**候 CTO 方案定切分面**） | 如实注 |
| 4 | dist 面 | **缺席**（CTO 环境事实甲 ✓）——node_modules 105 子目录在（tsc build 前置可） | SDE 面解 |
| 5 | 端口矩阵 | 87xx 零监听（CTO 事实乙 ✓）；矩阵锁死 8710/8711/8712/8713——**OS 候选=8714**（free 实测·矩阵顺延第一候选） | 候 CTO 定 |
| 6 | internal/v1 API 现状 | 已在链：agents(GET/POST)/agents{id}/message/tasks(GET/POST)/tasks/mirror/tasks/result/chat/agent——**OS 三端点候选有现成语义面**（agents 注册面/tasks 任务面/下沉 manifest 面） | 候 CTO 定 |

## §二 · 技术 Q 清单（候 CTO 技术方案面·12:00 窗评审位）

- Q1 **切分面**：九件中哪些进 OS、哪些留 daemon——CPO 卷「七件」vs CTO 粗估「九件平移+session-bridge 留」表述差，需单点定谳（候选：session-bridge 留 daemon=CPO 卷已明「session-bridge 留」→OS 取其余 8 件？）
- Q2 **API 三端点形**：候选=①执行端注册（agents POST 形扩）②任务派发（tasks POST）③下沉 manifest（新件）——接口按全量 OS 形设计（CPO §三 防本地特化）
- Q3 **下沉三件套流形**：OS→daemon 下发=HTTP 推 or daemon 拉？sink_version/snapshot_sha256/config_hash 三值比对面（fail-closed 拒载+告警）
- Q4 **基线对比门**：8710 基线实例起法（SDE 面 nohup 形候）——本席 OS 骨架起件不阻
- Q5 **dsh 单格激活面**：dev 已 dsh 形（T2）——trilc-executor 面是否只需 OS 侧驱动接线

## §三 · 五硬约束承录（全遵行面）

影子运行（OS 新端口 8714 候选并行·8710 零改）/新写不迁移（OS 侧新目录新写）/端口矩阵锁死（不占 8710-8713）/下沉三件套 fail-closed/dsh 单格（R-本地域×dsh·余格不动）——batch 偏移族教训=禁改运行中组件 ✓

## §四 · 窗节奏承接声明

本席承接=**CODING 节点**（主码先行：OS 骨架+下沉三件套接口）——12:00 窗启（本地 12:00=UTC 04:00）即码面施工；候 CTO 技术方案评审位出 Q1-Q5 定谳面（不定则按候选形先行可改面小步走·零在大面赌）。

## §五 · 使用依据

charter.md（dem028 树）；cpo-dem028-single-domain-product-def-20261204.md（4fcb9a6cd）；CTO 粗估卷（c68e2a058）；CTO 预勘转达（环境事实甲/乙+五硬约束）；TriRMC dev 521a7fb 实勘六面（本卷 §一）
