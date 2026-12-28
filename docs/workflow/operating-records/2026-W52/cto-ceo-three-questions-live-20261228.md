# CTO 主答卷 · CEO 开测三疑问（活体实探·大白话逐问对答）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 主答卷（CEO 测试中快答·活体实探锚·候 COS 集转即呈）
- lastSyncedAt: 2026-12-28T03:16:00Z 前后现查（commit 链为准）
- author: CTO 小狄（m-cto）
- 状态: `ANSWERED_LIVE`（①②③全答·jedih 首现如实标注候 SDE 侧实锚）

## ①「M-SG 和 R-HY 已经在 k8s 内了？」——是，各自在自己集群内（非同一集群）

**活体实锚（三机节点表 11:15 探）**：
- c-sz-1：单节点集群「tcos」·control-plane·Ready v1.36.8（3d）
- sg：单节点集群「sg」·control-plane·Ready v1.36.8（3d）
- rhy：单节点集群「rhy」·control-plane·Ready v1.36.8（2d23h）

大白话：**M-SG 和 R-HY 都「在 k8s 里」——但各自是自家小集群的唯一节点（大管家兼唯一工人）**，不是同一个集群；三台各管各（三域手工单机形·§1287 评估口径）——合体成一个大集群=跨网硬阻不可行（今晨战略问询正形卷），未来方向=联邦形（各管各+上面轻量全局大脑）。

## ②「tablet 和 jedih 是 pod 还是其他方式融入 k8s？两机 thc 如何启用」——

- **TABLET（本机）实证=不在任何 k8s 内**：hostname=TABLET-0BGCRCP5·融入方式=「其他方式」——裸机 daemon 形（TriRLC 8711+TriMLC 8713 systemd 进程面·非 pod 非节点）。
- **jedih=首现机名如实标注**：BOD 台账无锚+CTO 面实证（R-HY 邻接/known_hosts 零痕迹·TABLET hostname 非 jedih）——**D-24 禁推定·活体实证进行中**（SDE 施工侧并行探·实锚随录入案）——本席不猜形。
- **两机 thc 启用步骤**（同形通用）：①装 thc（TABLET 本机 TriRLC 检出 npm link 一发即用；jedih 候实锚后同形仓拉取+install）②连通形=TOS 8708 loopback-only——域配置 THC_TOS_BASE_URL 指可达入口（ssh -L 隧道本地口形）③THC_TOS_TOKEN=caller 键值即配——`thc tcos --meeting` 即用。

## ③「四域 thc 接线与派工好了没？顺畅不？三阶段过渡图」——

**接线矩阵（现役实况）**：

| 域 | thc 客户端 | 服务端 council | daemon 派工通道 |
|---|---|---|---|
| c-sz-1（TOS） | ✅装达全通 | ✅8708 主面 | routes 表已配·loopback 形 |
| sg（M-SG） | ❌未装 | 消费经 18708 隧道 | TriMMC 8712 在役·跨机腿候 |
| R-HY | ❌未装 | 同上 | TriRMC 8710 在役·跨机腿候 |
| TABLET | ❌未装（一发即用形） | — | TriRLC/MLC 8711/8713 本机·跨机腿候 |
| jedih | 候实锚 | — | 候实锚 |

**派工顺畅度如实两句**：读数面通（council 收单+分配读数+调度算=全链绿·今晨门禁实证）；**真派工到远端机执行的跨域腿候通**（daemon routes 现配 127.0.0.1 loopback 形——跨机派工需隧道段·§1325 隧道形同族扩展候勘修线）——「最高会议收单/分派/裁决」顺畅，「跨机真派工执行」是下一腿。

**三阶段过渡图**：
- **阶段 1 部署（现役进行中）**：c-sz-1 服务端+thc ✅毕（今晨）；四域 thc 客户端随域推进（TABLET 一发即用/jedih 候实锚/sg/R-HY 候排）；跨域 daemon 通道=隧道段勘修窗（§1325 同族扩展）。
- **阶段 2 测试（CEO 手测主线=现役）**：单域全链已通（CEO 手测即此）；跨域派工逐域测试=通道段毕后逐域手测单（读数面板台账随录）。
- **阶段 3 退役（原 daemon）**：**退役时点=新通道稳定运行验收锚后逐域灰度切**（原 daemon 现役承旧线在役——非一刀切·死日不给·稳定锚+COO 节拍裁触发）。

## 四·使用依据

- 三机 kubectl 节点表活体探（本拍 11:15）· TABLET hostname 实证 · R-HY jedih 侧探零痕迹 · daemon 机位矩阵（c-sz-1 第 5 位）· TCOS_DAEMON_ROUTES env 实读（loopback 形）· §1325 隧道形裁定

（卷成：CTO 小狄·主答卷·候 COS 集转即呈·jedih 候实锚如实）
