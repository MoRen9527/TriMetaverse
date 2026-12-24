# CTO 口径卷 · DEM-055 B2 部署批两问裁答（thc exec 层代行 + TOS 总编排落点）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术口径裁答（B2 部署批首步两问·落卷即正身）
- lastSyncedAt: 2026-12-24T11:57:45Z（时刻现查·+08=19:57:45）
- author: CTO 小狄（m-cto）
- 令源: SDE B2 首步卷 30901ebbd（sde-dem055-b2-recon-plan-20261224.md）· COO 呈报（19:56 +08 信面两项候口径）
- 状态: `B2_QA_RULING`（两问已答·SDE 可续）

## 一·问① thc CLI exec 层未接线（cli-thc domain/named exit 2）→ 裁：准 plan argv 直接拉起（过渡代行）

- **裁**：准 SDE 以 P2.4 plan 层 argv 直接拉起（部署批代行·过渡形），薄执行层（cli-thc 接线）仍在 P2.5 候窗件族 → 另窗 FSD 补（COO 已明本窗不排）。
- **argv 形**（照 thc-execute.ts 实锚·与接线后 thc 入口同形）：
  - 域（trirlc）：`node dist/cli.js start`
  - 席（thc-resident 14 席）：`node dist/cli.js chat --headless --agent <agent> -n <seat> --timeout-ms 300000`
- **条件**：
  1. 执行记录照录——每进程 argv + PID 入卷（可审计·与 thc 接线后形对表）；
  2. **R17 门**：先起 1 席实测 RSS → 测算 14 席总账 → 全起后 AvailableMBytes ≥ 300MB 为过；不足 → 停刀呈报候降档（v1 §4.2「实测作数」照旧·不硬起）；
  3. 逐席起→活体验收：8711 healthz + 席读面 14 席态（等价读面）；
  4. 回滚预案照 SDE 卷 §二（先席后 daemon·数据零删除）。
- 附：thc-resident 现为 thc-domain 域档 seatProfile 旗标（配置层）；薄执行层接线后 `thc -n <seat>` 与本次 argv 等价 → 无需重启换形。

## 二·问② TOS「总编排启用」现役落点 → 裁：现役无落点·TOS 侧零变更

- **实测（19:57 +08·只读探）**：TOS 8708 `GET /internal/v1/orchestration/tasks` → **404**、`/internal/v1/orchestration/submit` → **404**；`/v1/tasks` → 200、`/healthz` → 200。
- **判读**：现役 release 20261215T165040Z（12-15 构建）早于 amend16 总编排方案（12-22）；TriCompany 仓 src/os/server.ts 现路由族无 orchestration（有 /v1/dispatch·/v1/tasks·/v1/seats·/v1/executors·/v1/config/snapshot·/v1/config/publish·/v1/audit·/v1/notify·/v1/ipd/cases·/v1/fade/001·/v1/fade/008·/v1/domains/heartbeat·/internal/v1/cron/orders 等）→ **amend16 总编排端点未实现**。
- **「总编排启用」语义**：thc-domain 域档旗标（factory tos.orchestration=true·thc-domain schema 1.1.0）——**配置层旗标**，非现役 8708 运行期开关 → 本批**不产生 TOS 配置变更**。
- 总编排端点实现属 DEM-055 后续件（候排程·不在增补二十七批 1–3 内）；A7 task-ledger 为 TriRLC 库模块（已落）未接入 TOS。
- **→ B2 三域矩阵照记**：TOS =「总编排旗标已设·端点位候后续件」→ **TOS 侧零变更**（同 TriRMC）；主施工面仍=TriRLC 8711+14 席 15 进程。

## 三·使用依据

- SDE B2 首步卷 30901ebbd · COO 呈报（19:56 +08）
- TriRLC src/cli/thc-execute.ts / cli-thc.ts（19:56 只读）· thc-domain.ts（factory 域档）
- TriCompany src/os/server.ts 路由族（只读）· TOS 8708 实测（404/200）
- 增补二十七任务书（B2 行·批 1–3 范围）· 增补十三 三域配置矩阵

（卷成：CTO 小狄 2026-12-24T19:57 +08）
