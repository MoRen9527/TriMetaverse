# DEM-054 线后①③ · notify 直派回归+隧道拓扑 · SDE 勘定与现势毕报

- **sourceOfTruth**: 本件=SDE 承线后①③（CEO 19:53:52 批令·COS 排工 19:54）勘定与现势记录；技术正形锚=CTO 三案卷（本树 cto-dispatch-three-case-recon-20261219.md·TMV 26e281876+5bbc8dae4——锚位勘正=TMV 载体非 TC·CTO 19:56 判答承录）
- **syncMode**: 树协议落卷（毕报经 COS 回 BOD 验锚记账+COO）
- **lastSyncedAt**: 2026-12-19T11:59:34Z（date 现查原值整串粘贴）

## 一·勘定面全录（①③技术正形实锚）

**勘 A·TriMLC 8713 端点族全形**（仓源 src/server/app.ts 实勘）：
- **投递段**：POST `/internal/v1/notifications`——body={message_id,source_seat,target_seat,urgent,title,body,advisory?}·ALLOWED_KEYS 五键白名单·**SOURCE_SEAT_WHITELIST=码内写死一期形**（app.ts:3906 `new Set(['mc-echo-pull'])`·「写死零 env」红线②技术形注）——reject-403 source_seat_not_allowed 形——delivery:'mailbox' 信箱注入·stored/duplicate 回。
- **唤醒段**：POST `/internal/v1/seat-wake`（BOD 实时收件三级链 W2 推唤信号消费口）——wakeActionHandler 注册形（setWakeActionHandler/isWakeActionWired 探针面·W2-a 形定后接线施工调用注）。
- mailbox 面=GET 可见+POST 已读（markRead）——**非投递端点**（撞词勘误录）。
- **两段绑定形定谳**：daemon 内**零自动 wake**（storeLetter 纯存储零 wake 调用）——注入+唤醒=**bridge 侧两段顺序调用形**（notifications 注入→seat-wake 推唤——FSD dispatch-bridge.ts 客户端构件面）。
- **①施工关键面**：bridge source_seat 扩席=SOURCE_SEAT_WHITELIST 码面改动+**TriMLC daemon 重启窗**（CTO 技术关对象——重启纪律族照役）。

**勘 B·TOS 隧道与路由拓扑实勘**：
- 现役双隧道：①`-R 127.0.0.1:18708→8708`（TOS→sg 反向·tcos-tunnel-key·12-12 起 pid 27995）②`-L 8712→sg 8712`（MMC 正向）——**第三条 -R（pid 161784 sshd 会话·etime 6h·13:56 建=FSD 联调窗）已背书 TOS 8711/8713 直端口**。
- TCOS_DAEMON_ROUTES 四域路由表=TD-024 standard-key 形预置（r-duty-→8710/r-→8711/m-duty-→8712/m-→8713·tokenEnv 键族）——**8711/8713 原死路由经现役 -R 已活**。
- **四域路由面全通活体验证**：TOS 127.0.0.1:8713→dev MLC healthz ok=true ✓·127.0.0.1:8711→dev RLC ok=true（degraded 现役态照实）✓·8712 MMC（-L 旧）✓·BASE_URL 8710 河源直连 ✓——**③拓扑目标面已成立形**。
- tcos-dispatch.mjs 正身定谳=TOS 派发驱动器（窗2 12-11·DaemonDispatchExecutor+tcos.env 路由·fork 形现役）——①出口改指=FSD 构件部署后此件/衔接面（CTO 判答两段解耦承）。

## 二·③现势终态（拓扑面毕·稳态面候窗）

- **拓扑目标面已通**（现役 -R 背书·零新增施工动作成立——13:56 建 -R 面即③拓扑实质面）。
- **-R 隧道 keeper 稳态化=候窗面**：现役 -R=会话 sshd 子进程（6h 活·脆弱面——会话断=隧道断）——keeper 化（本机 schtasks 形照 bod-dsh-tunnel 先例）=候归属定谳（非我面起——归属席定谳前双起=端口冲突）——候归属席知会/断线接管窗。
- **白名单族=候窗呈报面**：现役通=零急迫；限 IP 族风险（R-HY 同族教训——TOS 22 面高频连触限 IP 风险）=TOS 安全组入方向白名单 dev IP 呈报候窗（云控制面 jedih 人工面·变更呈报纪律照役）。
- sg 中转回退两通道并存 ✓（backup-key 拉取面+tcos-tunnel-key 隧道面独立并存照役）。

## 三·①现势（候 FSD 构件·勘定料全备）

- **候 FSD bridge 构件部署毕**（dispatch-bridge.ts 09d16e9 五件施工中·部署放行裁 f92f8f9b 已给）——构件毕=①出口改指施工即起（改指 8713 两端点+SOURCE_SEAT_WHITELIST 扩席码改+TriMLC 重启窗=CTO 技术关材料随施工毕报）。
- 勘定料全备（端点族全形/两段绑定 bridge 侧形/白名单写死位形/routes 表形）——FSD 构件毕我面施工=单窗动作（零再勘面）。
- **验收硬门**（CTO 关）：idle 席投信秒级唤醒实测（真打 seat-wake 形）+busy DEFER 留箱零丢信断言（v6 busy-guard 先例照验）——①施工毕双断言读数达 CTO 面。

## 四·挂账与 next_agent

- -R keeper 稳态化=候归属定谳窗（③余面）
- 白名单族（TOS 安全组/限 IP 化）=候窗呈报面（③余面·零急迫）
- ①出口改指=候 FSD 构件部署窗（勘定料全备）
- 全席深探循环化=T4b 窗（前令挂账照役）
- next_agent=FSD（构件部署毕知会→我①施工）+CTO（③现势毕报候审+①硬门候验）
