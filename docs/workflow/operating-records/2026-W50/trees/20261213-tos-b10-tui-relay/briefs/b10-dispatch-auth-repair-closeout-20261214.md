# B10 投递面鉴权修复收口简报

- sourceOfTruth: 本简报（BOD 2026-12-14 B10 投递面鉴权修令的 FSD 实勘与验证记录）
- syncMode: write-time
- lastSyncedAt: 2026-12-14T12:15:53Z（2026-12-14 20:15:53 +0800）
- 状态: PASS（RLC/DEV 值面对齐+tcos 进程生效+r-cos 真收真回；RIRMC 复核无需改值）
- 安全边界: 全程 stdin 直传与机内哈希对表；token 值未打印、未入卷；本机配置未改。

## 一、根因

1. 本机 User 域 `TRILC_INTERNAL_TOKEN` 对 8711、8713 的 `/internal/v1/staffing/roster` 均为 **200**，SHA256 前缀均为 `89fa0b84ca6a`，证明两 daemon 现役门值相同且可用。
2. TOS `/srv/fleet/tcos-env/tcos.env` 原 `TCOS_TOKEN_RLC=e8e7d5cfd603…`、`TCOS_TOKEN_MLC=b6f72424d7a7…`（此处仅记哈希前缀），与本机不一致；TOS 侧 r-local、m-local 探针均 **401**。
3. `TRIRMC_INTERNAL_TOKEN` 原哈希 `5563cb421b9e…`：18710 `/healthz` 与 `/internal/v1/agents` 均 **200**，故不是 token 错。`/internal/v1/staffing/roster`=404 是 TriRMC 无此端点，不能按 401 同族处理。

## 二、改笔

- 通过 PowerShell→SSH stdin 直传本机 canonical token，TOS Python 原子更新同一份 env 的 `TCOS_TOKEN_RLC`、`TCOS_TOKEN_MLC` 两键；前置旧哈希逐键断言，写后逐键值面断言。
- 回滚锚：`/srv/fleet/tcos-env/tcos.env.bak-fsd-b10-auth-20261214`。
- 两键修后哈希均为 `89fa0b84ca6a…`；`TRIRMC_INTERNAL_TOKEN` 未改。
- `tcos.service` 优雅重启：pid **101232→146451**，active；healthz `ok:true/routes_loaded:true/auth.caller:true/auth.daemon:true`。
- 读取新 pid 的 `/proc/<pid>/environ` 做机内哈希断言：RLC/DEV=`89fa0b84ca6a…`、RIRMC=`5563cb421b9e…`，三项均 match，证明运行进程而非仅文件已生效。

## 三、断言证据

- 更新后 TOS 实探：r-local roster **401→200**；m-local roster **401→200**。
- RIRMC：healthz **200**（service=trirmc/ok=true）、`/internal/v1/agents` **200**；staffing/roster 与 roster 均 404=端点面缺席，未误改 token。
- tcos `/v1/seats/summary` **200**：m-local=`ok`、15 agents/15 online；r-hy=`ok`、17 agents；m-sg=`ok`、14/14。r-local=`disabled` 为当前 `seat-registry.ts` 固定投影（源码行 332），不是本轮鉴权失败；实际 r-cos 直投成功如下。
- TCOS API 确定性探针 `fsd-b10-auth-r-cos-20261214-2012`：HTTP **200**，r-cos 回复 **`R-COS-AUTH-OK`**。journal 仅 `dispatch_created→delivered_bridge`，无 native_first/fallback，属直达 COS 正形，非 native 失败。
- CEO 手测同形：TOS bod-chat→holder 实际执行 `tcos-dispatch --employee r-cos`，工具返回 `ok:true`、`daemon_task_id=rlc-task-1797250393126`、耗时 **4811ms**，r-cos 原文 **`R-COS-HOLDER-OK`**；TUI 显示“已投递成功，小贾已回执”。历史 backfill 中旧 401 叙述仍在，但本轮工具输出及回执均为成功态。

## 四、遗留说明

- TriRMC 的 staffing/roster 路径未实现，验证应使用其现役 `/internal/v1/agents`；本轮不扩码补端点。
- r-local 在 `/v1/seats` 的 disabled 固定投影与实际可投递并存，属 seat-registry 展示语义后续治理面，不阻断本令验收。
