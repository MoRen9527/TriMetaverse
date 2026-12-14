# TOS 建成后四域直连面评估（CPO 主笔产品面·CTO 会签候落·CEO 2026-12-15 02:0x 令）

- sourceOfTruth: 本件（评估卷 v1.0·候 CTO 会签→回执 BOD）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 2026-12-15 02:0x 令（BOD 派·「有了 TOS，四域（TriRMC/TriRLC/TriMMC/TriMLC）应该不需要直接联系了」）·三要求=盘点定性/过渡方案/DEM 续号登记
- 实勘时点: 2026-12-15T02:19-02:24（活体 healthz 现探 8711/8713 + 四仓 src 现读 + W51 TOS 全链梳理卷 `bod-tos-r-chain-survey-20261214.md` 对表）

## §〇 · 结论先行

**方向认同·分层退直连——不是"一根不剩"，是"协调面全退 TOS、本地电源闸+告警独立通道保留"**：

1. **TOS 已建成的是「派工入口」**（TOS→四域 push·TCOS_DAEMON_ROUTES 四路由 r-duty-→8710 / r-→8711 / m-duty-→8712 / m-→8713）；**四域之间现存的直连面全部是 TOS 未成前的过渡态**（mc_link 心跳/replay·mirror 任务镜像·名册拉取·init 配置同步）——方向上应收口 TOS：**成立**。
2. **但有三类要留/候定性**：①**本机电源闸**（RLC→MLC 同机 loopback 读·同机同电源域本地事实——跨机绕 TOS 反增延迟+TOS 挂则两本机 daemon 电源闸失明）→**建议保留直连**；②**告警独立通道**（RMC cron alarm HTTP 辅形·独立性原则「告警链不依赖任何可能同时死的通道」）→**建议保留**；③基础设施隧道（TOS 自己的 tcos-tunnel-dev/sg/rhy 接入面）→**不是四域互连·保留**。**（CTO 会签后终形：可退 8 项〔含 R3〕·保留 5 项〔X1 电源闸·X2 告警独立通道〔现役未启用留档〕·M4 notify 拉取〔短期保留·pull 单向安全形〕·X3 wake 隧道〔归 TOS 接入面 infra〕·T1 TOS 接入隧道〕·缺口 1〔node 级心跳端点·补口 POST /v1/domains/heartbeat ≤1 天〕）**
3. **切换前置差口（CTO 会签确认）**：TOS 有 per-task 上报（/v1/tasks/{id}/heartbeat|submit|close）·**无 node/域级心跳·无 mirror 数据面·无通知信箱**——补口=阶段 0 新增 POST /v1/domains/heartbeat（x-daemon-id 鉴权·估 ≤1 天）——补完才能切。
4. **量级初估（候 CTO 背书）**：阶段 0 端点补齐 1-2 天（CTO 域）+阶段 1 影子双跑 1 周窗+阶段 2 逐面切换 2-3 天≈**1-1.5 周**（与 030/TOS 主线并行不冲突）。
5. **DEM-035 已入池待审**（W51 池·来源锚=BOD 转达 CEO 令+本卷结论）。

## §一 · 现役四域直连面实勘盘点（逐项·活体现探 2026-12-15）

| # | 面 | 方向·机位 | 实锚（代码/活体） | 有 TOS 后定性 |
|---|---|---|---|---|
| **R1** | mc_link 心跳+结果回放（ConnectionManager：POST /internal/v1/heartbeat + /internal/v1/tasks/result） | RLC（本机 8711）→RMC（河源 8710）跨机 | RLC app.ts L1056/L1150；**活体 healthz：mc_link=degraded·totalFailures=373（CTO 02:2x 复勘·初探 351）·ECONNREFUSED·alarmSent=true·notifyFailures=371**；**CTO 勘正：mc_peer 是码内硬编码字面量（RLC app.ts L1897 'trirmc'/MLC L1913 'trimmc'）——勿作对端证据·R1 目标以 env 实读为准=User 级 TRIMC_BASE_URL=http://8.155.54.79:8710（河源 TriRMC）** | **可退**→TOS（seat-registry/employee-registry 心跳聚合位） |
| **R2** | TaskMirrorPusher 任务镜像（POST /internal/v1/tasks/mirror·30s 心跳+localBus 事件驱动） | RLC→RMC | mirror/pusher.ts；RMC app.ts L411 /internal/v1/tasks/mirror 接收面 | **可退**→TOS task-lifecycle 即镜像正主（mirror=过渡态） |
| **R3** | agent 请求代理（connected 时把 /internal/v1/agent 请求代理到 trimcBaseUrl 侧） | RLC→RMC | RLC app.ts L3179 | **可退·随 R1 同门控**（CTO 定性：现役休眠·connected 门控+8711 state degraded=零激活·不单列工期） |
| **R4** | init 五维配置 sync 状态拉取（/internal/v1/config/sync/status·init 期低频） | RLC→RMC | RLC init-sync.ts L666 | 可并→TOS /v1/config/snapshot 已有（候 CTO 核形状） |
| **M1** | mc_link 心跳+结果回放（同 R1 形） | MLC（本机 8713）→MMC（sg 8712） | MLC app.ts ConnectionManager；**活体 healthz：mc_link=connected·mc_peer=trimmc**（CTO 勘正：mc_peer 字面量勿作对端证据·MLC 被启动器另覆→sg） | **可退**→TOS |
| **M2** | MLC TaskMirrorPusher（同 R2 形） | MLC→MMC | MLC mirror/pusher.ts | **可退**→TOS |
| **M3** | 名册拉取（listAgentsForDisplay → TRIMC_BASE_URL /internal/v1/agents M 面注册表） | MLC→MMC | MLC agent-tool.ts L21-24（**=TD-001·DEM-034 在池**）；对比 RLC 侧同件已改为本域名册视图端点（agent-tool.ts L16「旧形已退役」·scope=rlocal）；**CTO 确认：TriMLC 仍旧形（TD-001 只修 RLC 侧）→DEM-034 补 MLC 同修** | **可退**→本域名册视图端点（照 RLC 已落形）+TOS seat-registry 归一（DEM-034 同向） |
| **M4** | notify 拉取（MLC notify/puller ← sg TriMMC notify mailbox·TRIMC_NOTIFY_SG_URL） | MLC→MMC（sg） | MLC notify/puller.ts L73（未配置=不启动） | **短期保留直连**（CTO 定性：pull 单向安全形·TOS /v1/notify 是「立即拉」hint 非信箱·长期另立） |
| **M5** | init config sync status（同 R4 形） | MLC→MMC | MLC init-sync.ts L666 | 同 R4 |
| **X1** | 电源闸轮询（RLC power-follower 读 MLC 8713 healthz·TRILC_FOLLOW_PRIMARY_URL·同机 loopback） | RLC→MLC（同机·跨面） | power-follower.ts L138；**活体 healthz follower：state=following/none·lastPollAt=现·pollFailures=0** | **建议保留直连**（理由见 §二 B-1） |
| **X2** | cron 告警 HTTP 辅形（TRIRMC_ALARM_HTTP_URL → MMC 8712 notify 端点） | RMC→MMC | RMC cron/alarm.ts L331+/alarm-wiring.ts；**CTO 实测：河源 trirmc.service systemd 配置面（Environment+EnvironmentFile=api-token.env）无 TRIRMC_ALARM_* → 现役未启用（disabled 留档）** | 保留独立通道（现状未启用留档·§二 B-2） |
| **X3** | wake 反向隧道（dev→sg 18713/18711·sg seat-wake POST 回 dev 8713）keeper | sg→本机（M 域内·跨机 infra） | rlc-mlc-wake-tunnel-keeper.ps1 头注链 | **保留·归 TOS 接入面 infra**（CTO 定性·同 T1 族） |
| **T1** | TOS 接入面隧道（tcos-tunnel-dev / tcos-tunnel-sg / bod-tcos-tunnel-rhy） | TOS↔四域 | fsd-tos-sameport-tunnel-closeout-20261215 §一 三腿（CTO 勘正：腿名以 FSD 同号卷为准=tcos-tunnel-sg/tos-r/rhy+dev keeper） | 非四域互连（=TOS 自己的接入路径）→**保留** |
| 非四域注 | 配置拉取（RLC/MLC→TriModel API 3333·trimodelApiUrl）·TriRLC→TriModel rlc face pull | RLC/MLC→TriModel（配置层） | env.ts trimodelApiUrl | 非四域面·不入本表（配置层另线） |

**盘点小结**：四域互连面共 **12 项**（R1-R4/M1-M5/X1-X3）+TOS 接入隧道 1 类（T1）。其中「跨机」7 项（R1 R2 R3 R4 M1 M2 M4…）+同机/同面 3 项（X1 X2 X3）。**R 域当前直连是断的（mc_link degraded·CTO 复勘 373 次失败=ECONNREFUSED）**——这个活体读数本身就是「四域直连面脆弱」的证据（跨机直连依赖单条网络路径·无 TOS 时代已现症）。

**CTO 端点细读（技术面·会签补漏 f）**：TOS 有 per-task 上报 /v1/tasks/{id}/heartbeat|submit|close（daemon 鉴权）·**无 node/域级心跳**·**无 mirror 数据面**·**无通知信箱**——「域→TOS 上报」缺 node 级心跳口（补口见 §二 C-4）。

## §二 · 三分类判定（有 TOS 后是否仍需要直连）

**A. 可退直连（改走 TOS 中转/归一·共 7 项）**：R1·R2·R4·M1·M2·M3·M5
- 判据：TOS 已具对应承载位（task-lifecycle/dispatch journal/seat-registry/config snapshot）或可归一（名册→TOS seat-registry）；退法=改 TOS 端点调用，非删功能。
- 前置差口（候 CTO 核）：**「域→TOS 状态上报/心跳」端点**——TOS 现有 push 派工面+task-lifecycle 回执面（TCOS_RESULT marker）是否足以承载心跳/mirror 语义，候 CTO 定形。

**B. 建议保留直连（3 项·逐项理由）**：
- **B-1 X1 本机电源闸**（RLC→MLC 同机 loopback 读·power-follower）：①它是**同机宿主机健康面**（电源/电量是两台本机 daemon 共享的物理事实），不是"域间协同"；②跨机绕 TOS 转=把"本机电源判断"变成跨机依赖（TOS 在 39.108…·TOS 挂则 8711/8713 两本机 daemon 电源闸同盲）；③现役活体=following/none·pollFailures=0（稳定·延迟敏感）。**产品判：保留**（如 CTO 有技术异议可并入争议清单）。
- **B-2 X2 告警独立通道**（RMC cron alarm HTTP 辅形）：RMC alarm-smtp.ts 头注原文「独立通道不依赖任何可能同时死的 daemon」——告警链绑 TOS=把告警的独立性让渡给新单点。**产品判：保留**（若现役 env 未启用=留档备查）。
- **B-3 T1 TOS 接入隧道**（tcos-tunnel-dev/sg/rhy）：这是 TOS 到四域的接入路径（TOS 自己的基础设施），不是四域互连→**归 TOS 接入面·保留**。

**C. CTO 已定性（4 项·会签 d0a4306f4）**：R3 agent 代理=**可退·随 R1 同门控**（现役休眠·不单列工期）｜M4 notify 拉取=**短期保留直连**（pull 单向安全形·TOS /v1/notify 是「立即拉」hint 非信箱·长期另立）｜X3 wake 隧道=**保留·归 TOS 接入面 infra**（同 T1 族）｜**TOS 上报端点差口=确认**（task 级有·node 级无）·补口=阶段 0 新增 **POST /v1/domains/heartbeat**（x-daemon-id 鉴权·估 ≤1 天）。

**会签后终形计数**：**可退 8 项**（R1 R2 R3 R4 M1 M2 M3 M5）＋**保留 5 项**（X1 电源闸·X2 告警独立通道〔现役未启用留档〕·M4 notify 拉取〔短期保留〕·X3 wake 隧道〔归接入面 infra〕·T1 TOS 接入隧道）＋**缺口 1**（node 级心跳端点·补口 POST /v1/domains/heartbeat ≤1 天）。

## §三 · 过渡方案（分步·保留项·回滚窗·工期）

- **阶段 0（前置·CTO 会签定形）**：TOS 侧新增 **POST /v1/domains/heartbeat**（x-daemon-id 鉴权·node 级心跳补口·估 ≤1 天·CTO 域）——mc_link 心跳/mirror 的对应承载候其随形。
- **阶段 1（影子双跑·1 周窗）**：TOS 中转面与四域直连面**并行只读**两路对比（一致率 100% 才算过）——四域直连面**原样保留不删**。
- **阶段 2（逐面切换·2-3 天）**：R1/R2/R4/M1/M2/M3/M5 逐面切配置开关（逐面独立·不绑一批）→ 切换后面落 TOS。
- **阶段 3（旧直连退役）**：切换后保留一版窗（配置开关可回接）→ 窗后按退役时点纪律删（同 TriRLC cron 转发壳先例）。
- **回滚窗**：每面切换后 1 版窗内=配置开关回直连形态；阶段 1 影子期零改动零风险。
- **保留项（不切换）**：X1 电源闸（B-1）·X2 告警辅通道（B-2）·T1 TOS 接入隧道（B-3）。
- **工期初估总账（CTO 会签背书同意）**：≈1-1.5 周（阶段 0 端点 ≤1 天+阶段 1 双跑 1 周+阶段 2 逐面 2-3 天·并行面），与 030/TOS 主线不冲突。**CTO 附加判据=切前影子一致率 100%+回滚开关已验**（并入验收口径）。
- **产品面验收口径（CPO 提·候会签）**：①切换后 healthz 四域读数不再出现 mc_link/direct 面（或降级为仅保留项读数）②TOS dispatch/task-lifecycle 单账可查全链（派工→交付→回执）③四域间直连调用计数=0（保留项白名单内除外）——机械可判。

## §四 · DEM 登记（池管理权面）

- **DEM-035「TOS 统一中转 · 四域直连面收敛」**——入池待审（候周日评审四态裁·批前零动工）；来源锚=BOD 转达 CEO 2026-12-15 02:0x 令+本评估卷结论;关联=DEM-029（四域联通·已完成态）/DEM-030（统一规划·TOS 编排面）/DEM-034（TD-001 名册拉取同向）/DEM-031（daemon k8s 化·相邻）。详见 W51 池行+详情节。

## §五 · CTO 会签（已落·2026-12-15 02:27·会签卷 `d0a4306f4`·`cto-tos-four-domain-direct-signoff-20261215.md`）

**会签段（照录·CTO 原文）**：「—— CTO 会签（m-cto 小狄）：技术面会签通过（评估结论成立）——12 项盘点经本席独立实测勘补（补漏 §一 7 条）·C 类四项定性照本席裁（R3 可退随 R1／M4 短期保留／X3 归接入腿保留／TOS 上报端点差口确认·补口 ≤1 天）·量级背书同意。两点本席技术裁：①mc_peer 硬编码勿作对端证据（以 TRIMC_BASE_URL env 实测为准）②「域→TOS node 级心跳端点」补形=POST /v1/domains/heartbeat（daemon 鉴权·估 ≤1 天·随 DEM-035 阶段 0）。」

**会签补漏 7 条（CTO 实测·已随勘入 §一/§二）**：a. mc_peer 硬编码字面量勿作对端证据（R1 目标以 env 实读为准=User 级 TRIMC_BASE_URL=http://8.155.54.79:8710 河源 TriRMC；MLC 被启动器另覆 connected→sg）｜b. R1 现探补：degraded·totalFailures 373·ECONNREFUSED·alarmSent true·notifyFailures 371（时点差初探 351）｜c. X2 现役未启用（河源 trirmc.service systemd 配置面无 TRIRMC_ALARM_*→disabled 留档）｜d. M3：TriMLC 仍旧形（TD-001 只修 RLC 侧）→DEM-034 补 MLC 同修｜e. R3 现役休眠（connected 门控+8711 degraded=零激活）｜f. TOS 端点细读：有 per-task 上报 /v1/tasks/{id}/heartbeat|submit|close·无 node/域级心跳·无 mirror 数据面·无通知信箱｜g. T1 腿名以 FSD 同号卷为准（tcos-tunnel-sg/tos-r/rhy+dev keeper）。

—— 联评估完形注：CPO 主笔 0e29acae3＋CTO 会签 d0a4306f4——联评估卷终形·候回执 BOD 转 CEO。DEM-035 已入 W51 池待审。

## §六 · 使用依据

- CEO 2026-12-15 02:0x 令（BOD 转）
- W51 TOS 全链梳理卷 `bod-tos-r-chain-survey-20261214.md`（TOS 8708/四域路由表/三形态鉴权/隧道）
- `fsd-tos-sameport-tunnel-closeout-20261215.md`（TOS 路由表四键+三隧道锚）
- 四仓 src 现读：TriRLC app.ts/power-follower.ts/mirror/pusher.ts/init-sync.ts/config/env.ts/tools/agent-tool.ts·TriMLC app.ts/notify/puller.ts/agent-tool.ts/init-sync.ts·TriRMC server/app.ts/cron/alarm*.ts·TriCompany src/os/server.ts（TOS 端面）
- 活体现探 2026-12-15T02:22: 8711 healthz（mc_link degraded·mc_peer trirmc·follower following/none）·8713 healthz（mc_link connected·mc_peer trimmc）
- TD-001（tech-debt-ledger·DEM-034 在池）

—— CPO 小乔（m-cpo·主笔产品面）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）·写前现查 2026-12-15T02:24:00+0800
