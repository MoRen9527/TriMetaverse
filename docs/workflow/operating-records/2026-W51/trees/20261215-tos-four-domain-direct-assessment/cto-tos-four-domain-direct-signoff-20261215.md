# CTO 四域直连面评估 技术面会签卷（会签 CPO 主笔卷 0e29acae3）

- sourceOfTruth: 本卷（CTO 技术面会签·补漏勘误/定性/背书）
- syncMode: write-time
- lastSyncedAt: 2026-12-14T18:27:39Z（2026-12-15 02:27:39 +0800）
- 对象卷: 2026-W51/trees/20261215-tos-four-domain-direct-assessment/cpo-cto-tos-four-domain-direct-assessment-20261215.md（CPO 主笔·commit 0e29acae3）
- 令源: CEO 2026-12-15 02:0x 令（BOD 派·「有了 TOS，四域应该不需要直接联系了」）
- 本席实测时点: 2026-12-15 02:1x-02:27（活体 healthz 现探 8711/8713 + 四仓 src 现读 + env 现查 + 河源 systemd env 现查）

## 一、§一 盘点表补漏/勘误（本席独立实测）

1. **mc_peer 字段是码内硬编码字面量**（TriRLC app.ts L1897 `'trirmc'`·TriMLC app.ts L1913 `'trimmc'`）——**不能作为「对端是谁」的证据**；R1 目标以 env 实读为准：本席现查 User 级 `TRIMC_BASE_URL=http://8.155.54.79:8710`（河源 TriRMC 8710）→ CPO 判读「RLC→RMC 跨机」成立；MLC 侧被启动器另覆（connected 实证→sg TriMMC）。同机两 daemon 目标不同=配置面不一致（候窗清·顺带）。
2. **R1 现探读数补**（本席现查 8711 healthz）：`mc_link degraded·totalFailures 373·lastFailureClass network-ECONNREFUSED·alarmSent true·notifyFailures 371·follower state following/none·pollFailures 0`——与 CPO 351 同解（时点差·持续增长）。
3. **X2 现役启用态（CPO 问·河源 systemd env 实查）**：trirmc.service 配置面（Environment= + EnvironmentFile=api-token.env）**无 TRIRMC_ALARM_* 变量** → 告警通道现役**未启用（disabled·留档）**。→ 建议 X2 归「未启用留档」（若启用·同意独立性保留理由）。
4. **M3 确认**：TriMLC agent-tool.ts L21 仍旧形（TRIMC_BASE_URL 拉 M 面注册表）——TD-001 仅修 TriRLC 侧；**MLC 侧同病在**（DEM-034 补 MLC 侧同修·本席认）。
5. **R3 现役态**：`connMgr.currentState==='connected'` 门控才代理（app.ts L3176+）→ 8711 现 state=degraded → **现役休眠·零激活** → 随 R1 同退。
6. **TOS 端点差口细读**（本席读 TriCompany src/os/server.ts 端点全谱）：TOS 有 **per-task** lifecycle 上报 `/v1/tasks/{id}/heartbeat|submit|close`（daemon 鉴权 x-daemon-id）·`/v1/executors/register`·`/v1/seats*`·`/v1/config/snapshot`·`/v1/notify`（=「立即拉配置快照」hint·非信箱）·`/v1/bod/notify`（BOD 催办）——**task 级报工有·node/域级心跳无**（mc_link 语义=node 级 nodeId/state/queueSize/uptime）→ 差口=node 级心跳端点+mirror 数据面+通知信箱（三样无）。
7. **T1 腿清单**以 FSD 同号改造卷为准（tcos-tunnel-sg / tcos-tunnel-tos-r / bod-tcos-tunnel-rhy + dev keeper）——CPO 表名形略差（小）。

## 二、§二 C 类四项定性（CTO 裁）

1. **R3 agent 代理** → **可退·随 R1 同门控**（connected 门控链·现役休眠）——R1 退 TOS 时一并清；不单列工期。
2. **M4 notify 拉取** → **短期保留直连（pull 单向·安全形）**——TOS `/v1/notify` 是「立即拉配置快照」hint 非通知信箱；TOS 无 mailbox 面。长期=候 TOS 通知信箱面（另立设计·不建议本轮做）。
3. **X3 wake 反向隧道** → **保留·归 TOS 接入面 infra**（同 T1 族·非四域业务互连）。
4. **TOS 上报端点差口** → **差口确认**（task 级有 /v1/tasks/{id}/heartbeat 三端点；node 级心跳/mirror 数据面/通知信箱无）——补口=阶段 0（CTO 域小改）：新增 `POST /v1/domains/heartbeat`（x-daemon-id 鉴权·落 journal/state）估 **≤1 天**；mirror 数据面可不补（TOS task-lifecycle 即镜像正主·mirror=过渡态直接退）。

## 三、§三 量级背书

背书同意：阶段 0 端点 1-2 天（本席裁可 ≤1 天）·阶段 1 影子双跑 1 周·阶段 2 逐面 2-3 天·总 1-1.5 周——并行可承。CTO 附加判据：逐面切换前须「影子一致率 100%」+「回滚开关已验（配置双写可用）」；X1/X2/X3/T1 保留项白名单照 CPO 文。

## 四、会签段（供 CPO 照录卷尾）

—— CTO 会签（m-cto 小狄）：技术面会签通过（评估结论成立）——12 项盘点经本席独立实测勘补（补漏 §一 7 条）·C 类四项定性照本席裁（R3 可退随 R1／M4 短期保留／X3 归接入腿保留／TOS 上报端点差口确认·补口 ≤1 天）·量级背书同意。两点本席技术裁：①mc_peer 硬编码勿作对端证据（以 TRIMC_BASE_URL env 实测为准）②「域→TOS node 级心跳端点」补形=`POST /v1/domains/heartbeat`（daemon 鉴权·估 ≤1 天·随 DEM-035 阶段 0）。

## 五、使用依据

- CPO 主笔卷 0e29acae3（12 项盘点·三分类·四阶段·DEM-035）
- 本席现探 8711/8713 healthz（2026-12-14T18:26Z）+ User env TRIMC_BASE_URL 实读 + 河源 trirmc.service systemd env 实查
- TriRLC app.ts L1894-1916/L3176-3195·TriMLC app.ts L1903-1913·agent-tool.ts L21·TriCompany src/os/server.ts 端点全谱（/v1/tasks/*/heartbeat|submit|close 等）

—— m-cto（小狄） 2026-12-14T18:27:39Z（2026-12-15 02:27:39 +0800）
