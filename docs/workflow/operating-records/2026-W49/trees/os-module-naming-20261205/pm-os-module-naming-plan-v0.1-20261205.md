# OS 模块独立定名方案 v0.1（CEO 令·PM 主办·五 facet·先方案后迁移）

- sourceOfTruth: 本件（OS 模块独立定名方案·PM 主笔·候 CEO 批）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 令「OS 模块虽跑在 TriRMC 上·模块独立·不得叫 TriRMC-os；『TriCompany-OS』可以·单独代码仓也可以」（COS 2026-12-05T14:57:10 转·五 facet+流程：先方案呈 CEO·不大动码·批后迁移窗）

## §零 · 现状实勘（15:09 只读）

- **模块本体**：`TriRMC/src/os/` 11 文件 1530 行——**DEM-028 单机双进程 OS 侧·端口 8714**：`employee-registry`（员工注册）/`employee-scheduler`（调度）/`capability-router`（能力路由）/`dispatch-proxy`+`trilc-executor`（派发）/`cost-controller`/`audit-journal`/`config-snapshot`/`server`（端点：healthz·executors register/list·config snapshot/publish·notify）。
- **healthz service 名**：`service:'trirmc-os'`（server.ts L10/L78 两处）。
- **env 前缀**：`TRIRMC_OS_*` 五键九处（ADMIN_TOKEN/AUDIT_PATH/PORT/SINK_ENABLED/URL）。
- **端口矩阵**（已核准 ac7a51890）：8710 RMC／8711 RLC／8712 MMC／8713 MLC／**8714 OS**。

## §一 · 模块正名（facet ①）

- **正名=TriCompany-OS**（CEO 认可形）；**短形/前缀=TCOS**；**禁形**：TriRMC-os／trirmc-os（现 healthz 值）。
- 语义依据（实勘强化）：模块内容=**员工注册+调度+能力路由+派发+成本+审计**——是**公司操作系统面**（组织怎么运转），非 TriRMC 运行时本体（谁在跑）。CEO 定名与模块实质一致。

## §二 · healthz service 名（facet ②）

- `trirmc-os` → **`tri-company-os`**（2 处定义）。
- **过渡形**：一期 healthz 体加 `legacy_service:'trirmc-os'` 兼容字段（消费面=健康探测/巡检判据·候 SDE 核引用面后二期删 legacy）。

## §三 · env 前缀（facet ③）

- `TRIRMC_OS_*` → **`TCOS_*`**（5 键：`TCOS_ADMIN_TOKEN`/`TCOS_AUDIT_PATH`/`TCOS_PORT`/`TCOS_SINK_ENABLED`/`TCOS_URL`）。
- **一期双读过渡**：`process.env.TCOS_X ?? process.env.TRIRMC_OS_X`——部署面（启动器/daemon env 持有位）零改即兼容（防「轮换漏改启动器持有位」教训族）；二期切完删旧名。
- 备选前缀 `TRICOMPANY_OS_*`（全名零歧义·长形）——推荐 `TCOS_`（短·grep 无撞名）。

## §四 · 目录与仓归属（facet ④）

- **一期（CEO 批后·不大动码）**：目录留 `TriRMC/src/os/` + **模块身份文档化**（README/头注：本模块=TriCompany-OS·独立模块·TriRMC 仅为宿主仓）+ service 名/env 按 §二/§三改。
- **二期（迁移窗候批·两档）**：
  - **A 档**：迁 `TriCompany/src/os/`（同仓跨目录·import 面改·成本中）；
  - **B 档（推荐）**：**独立仓 `TriCompany-OS`**（CEO「单独代码仓也可以」·解耦最彻底·成本=import/构建/部署全改——候 CTO 估）。
- 推荐 B 档为二期目标、A 档为成本否决时备选。

## §五 · 与 TriRMC 边界（facet ⑤）

- **TriRMC=运行时载体**（8711 daemon／fade001 loop／十段引擎——执行面「谁在跑」）。
- **TriCompany-OS=公司操作系统面**（8714：员工注册/调度/能力路由/派发/成本/审计——组织运转面「怎么运转」）。
- **一面之界**：OS **不执行任务**（派发出去）；RMC **不调度员工**（执行进来）。接口=HTTP 四端点（register/executors/snapshot/notify）+env 契约；派发面 OS→daemon 走 `DaemonDispatchExecutor`（OS 作调用方）。
- 端口矩阵不变（8714 已核准）。

## §六 · 版本顺序（facet ⑤·流程约束）

1. **本方案（v0.1·命名/归属）呈 CEO** → 2. **批后改名+文档**（service 名/legacy 字段/env 双读/模块 README·**不大动码**）→ 3. **迁移窗**（二期 A/B 档·候 CTO 估排·单独任务书）。
- 本卷**零代码改动**（只出方案）——遵 CEO「先方案·不大动码」。

## §七 · 待裁与配合

- 待 CEO 裁：正名确认（TriCompany-OS/TCOS）·二期 A/B 档取向·env 双读 vs 直改。
- 待 CTO：迁移成本估（B 档）·双读实现的类型面·healthz 消费面清点。
- 待 CPO：产品口径（模块对外表述·与公司产品线定位对齐）。
- 待 SDE：批后改名的执行面（改码/部署 env 同步）·迁移窗施工。

—— PM 小案（m-pm·OS 模块定名方案 v0.1·零码改动）·写前现查 2026-12-05T15:09:15 +0800（date 现查原值·D-47 正形）
