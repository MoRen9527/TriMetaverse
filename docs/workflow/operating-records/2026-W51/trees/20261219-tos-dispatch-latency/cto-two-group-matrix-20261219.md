# CTO 对照矩阵勘定卷 · 两组服务域（CEO 21:16:34 令·技术面·COO 任务形态谱槽）·候合流

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/
- syncMode: 落卷即正身·随合流卷呈 CEO 终裁
- lastSyncedAt: 2026-12-19T13:17:45Z（date 现查 2026-12-19T13:17:32Z healthz 原值·卷面落盘时整串粘贴）

## 组① R 面对中段：TriRMC 8710（河源·headless 族）vs TriMMC 8712（sg·常驻族）

| 维 | TriRMC 8710 | TriMMC 8712 |
|---|---|---|
| daemon 形态 | 河源独立仓 daemon（本日活体 healthz ok·cron 7 jobs **degraded 14 consecutiveFailures**——独立挂账） | sg daemon（TRIMC_CONFIG_DIR=/var/lib/trimc·cron 17 jobs·job store 实锚本日勘） |
| 席组构成 | 14 席 **dsh headless 形**（CEO 指正载体面·resume 重入互达·bridge 端点 sendMessage 形） | sg 值班组常驻 CC 会话席（8460 代理族·notify watcher 机械化族） |
| 通信形 | bridge resume 重入（同步 RPC·timeout 梯形 30s-600s） | 常驻席 SendMessage 直达（M-004 主形）+notify 注入+唤醒一体（watcher 敲席） |
| 资源账 | 河源 PC 轻载（零常驻驻留·按需进程） | sg 服务器 7×24 常驻驻留（服务器级资源面） |
| 任务形态谱（COO 槽） | R 面 daemon（自演化/研发环境任务谱） | M 面服务域（值席/派工/跨机路由任务谱） |

## 组② M 面本地对：TriRLC 8711 vs TriMLC 8713（本机双 daemon）

| 维 | TriRLC 8711 | TriMLC 8713 |
|---|---|---|
| daemon 形态 | R 面本地域 daemon（本日活体 ok·uptime 97446s·**mc_link=degraded 9444 failures network-ECONNREFUSED 持续恶化中**〔8953→9444 本日涨·对端=trirmc·alarmSent=true〕——独立挂账非本面阻塞） | M 面本地域 daemon（本日活体 ok·uptime 517278s·mc_link=connected 绿·mc_peer=trimmc） |
| 席组构成 | R 面本地席组（现役形态候细勘——headless/常驻混合面候窗勘定） | m-cos 常驻 CC 会话席宿主（M-COS-PROBE 实锚·M 面路由中枢面） |
| 通信形 | 候勘（现役席组形态定） | 常驻互发（SendMessage 直达面·notify 注入+唤醒三件套①正建面） |
| 资源账 | 与 TriMLC 同机——**双 daemon 同机资源分摊面**（本机 PC·常驻驻留+按需混合现势） | 同左（同机对偶面） |
| 任务形态谱（COO 槽） | R 面本地任务谱 | M 面本地任务谱（路由中枢/常驻席面） |

## 对表结论（技术面）

1. **两组同构性成立**：①组=远距离对（河源 vs sg·跨机跨域）②组=本机对偶（同机双 daemon）——两组共同验证「daemon 形态（headless vs 常驻）与任务谱强相关」：远距离轻任务组（TriRMC）已 headless 现役·近距高频协同组（TriMLC）常驻现役——**形态分布与任务谱匹配=现役自发形成的准实验证据**（TriRMC headless=轻任务谱跑通活体先例·TriMLC 常驻=高频协同需求活体先例）。
2. **试点观察矩阵扩展**（观察指标候选四之上）：+⑤跨组对照指标（TriRMC headless 组 vs TriMMC 常驻组同任务谱段效率对比·resume 时延 vs SendMessage 时延同任务双测）+⑥ degraded 链独立处置面（RLC→RMC ECONNREFUSED 面与 headless 化无关·独立挂账不混试点变量）。
3. **变量控制注**：TriRMC 试点对比观察的对照臂=TriMMC（远距对）+TriMLC（本地对）双参照——任务谱差异=COO 面控制变量（同谱任务分段对比·异谱段不混比）。

## 使用依据

- CEO 21:16:34 对比勘定令（COS 路由 21:17:00）
- 四 daemon 活体 healthz 直读（8710/8711/8712/8713·2026-12-19T13:17:32Z 读数）
- TriRMC 实勘卷（e339a2761+5f17fafc7）·TriMMC job store 本日勘（/var/lib/trimc/cron/jobs.json 17 jobs）
