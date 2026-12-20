# CTO 正式方案卷 · TriRLC 迁目标机形 A 净装（CEO 12:00:07 令·四段全）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/
- syncMode: 落卷即正身·经 COS 回 BOD 呈 CEO
- lastSyncedAt: 2026-12-20T04:01:46Z（date 现查原值整串粘贴）

## 迁移对象定谳

TriRLC（本机 8711·R 面本地域 daemon）→目标机 172.16.221.78（Surface Pro 1·Windows·LC 域 headless 提案第一台新 PC）——现役本机 RLC mc_link=degraded 9444 failures（对端 trirmc ECONNREFUSED·独立挂账）——**迁移顺带机会面=目标机重建对端链（degraded 链消解候选·如实注非迁移目标本体）**。

## ① 形 A 净装迁移骨架（步骤级·SDE 主执施工·CEO 现场线并行注）

| 步 | 内容 | 关键点 |
|---|---|---|
| S1 | 目标机基座：node22+git 安装（Windows 形·PATH 显式——沙箱 PATH 无 node 教训=PATH 面断言） | CEO 现场线④先装段（node+THC cli）=本步前置·方案卷对表收 |
| S2 | 兄弟仓族 clone：D:/Code/ai/ 布局镜像（TriRLC+TriCode 必·依赖谱按 package.json 勘谱扩）·仓向=sg bare/GitHub·dev 检出 | clone 顺序=依赖仓先（TriCode 先于 TriRLC）·布局路径深度与现役一致 |
| S3 | npm build：TriRLC npm install（file:../TriCode→Windows junction 形·坑②）+npm run build（tsc） | 构建绿≠运行时通（教训族）——冒烟到 daemon 启动链 |
| S4 | env/mc_link 凭据分发：RLC daemon env 族（token 族 TRIRMC_INTERNAL_TOKEN 同窗·mc_link 对端凭据）——加密通道 scp+600 落盘+值面零印（D-46 全链） | 现役凭据源读本机 env/config（server-side 读）·值面探针=键存在+sha12 对表 |
| S5 | schtasks keeper：RLC daemon keeper 建（Windows 计划任务·VBS 包装/pythonw 无窗纪律 D-29·rlc keeper 闪断族教训照役）+冷启验证 | keeper=进程自愈面——杀进程 schtasks 拉起实测（验证期判据件） |
| S6 | 反隧道接回 routes 注册：目标机→TOS ssh 隧道（CEO 现场线④先建段·拓扑定谳见④段）→TriMLC/TOS routes 面=新 RLC 位注册 | 隧道 keeper 形（schtasks 宿主·bod-dsh-tunnel 在役先例）·routes 注册时序=验证期前完成 |
| S7 | 并存验证期：目标机 RLC+本机 8711 RLC 双活观察（判据③段） | 零影响现役（本机 8711 不动） |
| S8 | 切指：routes/客户端面切指目标机 RLC | 切指=单操作秒级·回滚=切回 |
| S9 | 本机 8711 退役：keeper 摘除+进程停+schtasks 删（**仓留=回滚锚**·退役=干净摘除非删仓） | 退役后本机 8711 端口 FREE 验 |

## ② 三关键坑定谳

1. **file: 依赖兄弟仓布局**：npm file:../TriCode 在 Windows=npm 建 junction（junction 教训族全链照役——Remove-Item 穿 junction/断链先于 remove/junction 教训 checklist）+clone 顺序错=file: 落空链（依赖仓未 clone 时 install=断链报错面）+布局深度（D:/Code/ai/ 镜像须一致——路径漂移=file: 断）。
2. **mc_link 跨机凭据分发**：token 族值面纪律全链（D-46 首则·禁明文管道/打印路径·sha12 对表形）+RLC→RMC 链凭据（现役 degraded=ECONNREFUSED 根因随迁勘——目标机→RMC 通道独立形或改对端面·拓扑细节候施工活体定谳）+凭据源=本机现役 env/config server-side 读（零值面出打印路径）。
3. **反隧道+routes 注册**：目标机→TOS 隧道=Windows 侧 ssh 隧道 keeper（schtasks 宿主形·断线自愈面）+routes 注册=对端 daemon（TriMLC/TOS）认新 RLC 位——注册时序错=路由指向旧位（切指前双活期=新旧并行注册面候 SDE 勘 routes 表支持面）。

## ③ 回滚锚形+并存验证期判据

- **回滚锚**：本机 8711 现役全程不动至 S8 切指毕（切指前零退役）——回滚=routes 切回本机（单操作秒级·零重建成本）；目标机侧=S1-S7 任一步败=目标机隔离面（零染现役）·弃置即净（退役目标机段即停）。
- **并存验证期判据（全绿窗→切指）**：①目标机 RLC healthz ok+uptime 稳定②真投探针 N 发全绿（notify 面同族读数——与四域修通验证形同构）③keeper 自愈实测（杀进程→schtasks 拉起→healthz 回绿）④cron jobs 面对表（TriRLC data/cron/jobs.json 迁移或重建清单对表）⑤mc_link 面（目标机对端链状态——degraded 链消解与否如实录）⑥观察窗时长=24h 全绿（候 CEO 定谳短化/长化）。
- **切指后退役门**：切指毕+24h 零回滚事件→S9 退役（退役=单侧操作·仓留回滚锚）。

## ④ CEO 现场施工线衔接（通道面定谳）

- CEO 线④「目标机 node+THC cli 先装」=S1 前置——方案卷 S1 对表收（THC cli=TriCompany cli 面——目标机装毕 SDE 面勘版本/PATH 断言）。
- CEO 线④「目标机→TOS ssh 隧道先建（TriRLC→TOS→TriMLC 间接通·迁移通道先行）」=S6 前置·**通道拓扑定谳**：目标机（RLC 新位）→TOS（隧道中转）→TriMLC（routes 面）——RLC mc_peer 面=现役 trirmc（degraded）vs 迁移拓扑 TOS/TriMLC 面——**mc_peer 对端面改与不改=候施工活体定谳**（方向=RLC 注册面走 TOS→TriMLC 间接通[CEO 语境]·RMC 对端链=独立面候勘[degraded 链处置独立窗]）——隧道形态=Windows ssh -L/-R 面+schtasks keeper（具体端口映射面候 SDE 施工勘定——方案卷给拓扑方向）。
- 通道先行的施工序价值=隧道通了 S2-S5 的 clone/凭据分发可走通道面（TOS 中转——sg bare clone 面候选加速）——衔接收益如实注。

## 分工与执行面

- **SDE 主执**（S2-S9 施工+回滚锚管理）·**CEO 现场线并行**（S1 前置+S6 隧道先建）·**CTO 审形窗**（迁移毕报候审形·并存验证期判据核签）·硬时限面=无（迁移非 deadline 链·周密节奏候 COO 排工窗）。

## 使用依据

- CEO 12:00:07 裁令（COS 路由 12:01:04）·BOD 三形对比（形 A 推荐/形 B 克隆不推荐/形 C k8s 中期）
- junction 教训族/rlc keeper 闪断族/D-29 无窗纪律/D-46 值面全链/四域修通验证形（同构参照）·TriRLC 8711 现役 degraded 9444 读数（本日 healthz）
