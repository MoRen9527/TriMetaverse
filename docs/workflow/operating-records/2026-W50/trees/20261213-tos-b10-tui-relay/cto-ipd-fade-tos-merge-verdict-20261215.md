# CTO IPD+FADE-001+FADE-008 收进 TOS 包 合入裁决卷（DEM-024 审批合入）

- sourceOfTruth: 本卷（DEM-024 版本线协作 CTO 审批合入节点·技术面最终门）
- syncMode: write-time
- lastSyncedAt: 2026-12-14T18:54:03Z（2026-12-15 02:54:03 +0800）
- 裁决: **APPROVE 合入**——TriCompany dev bd70d79→11434a8（9 files +1902−1）
- 提审: m-fsd 完工回执（BOD 派·CEO 2026-12-15 02:4x 令）；卷 TMV e7173d021（W51 fsd-ipd-fade-tos-integration-plan＋fsd-ipd-fade-tos-closeout）

## 一、码面审查（九件）

1. **workflow-config.ts（163）**：路径/解释器/超时全 env 可覆+缺省兜底（兜底三律合规）；**pythonChildEnv 最小环境（PATH/HOME/LANG/TZ/PYTHONIOENCODING…）不传任何 token/TCOS_* 值面**（D-46 零泄面）；runPythonCli argv 数组直传 spawnSync（`-B -m module`）**零 shell**——注入面安全。
2. **ipd-workflow.ts（320）**：CASE_ID_RE 等 ID 正则硬约束（防路径穿越）+文本长度/控制字符校验+动作白名单 10 项+`--` 隔断 free text+argv `--flag=value` 形；audit 只记 meta（零正文）。
3. **fade001-workflow.ts（171）**：首期 only dry-run（非 dry-run 拒）；WEEK_RE/日期严格回环验；沙箱复制源周→weekly_plane_shift（零 --sync）→run 落卷；**生产 cron 9c81c7ec 零触**。
4. **fade008-workflow.ts（494）**：PACE 状态机 P/A/C/E+幂等（idempotent）+复用 pickup-governance 三锚门（pickupRun）与 closeoutCheck 四件；ID 正则/atomic 写/ledger；commission 接 routeDispatch/journal 白盒。
5. **domain-heartbeat.ts（81）**：DEM-035 阶段 0 补口——POST /v1/domains/heartbeat（daemon 鉴权）+载荷白名单投影（限长+key 正则）；GET 只读 summary。D-46 零敏感。
6. **server.ts（+153）**：新端点全挂 requireCaller（heartbeat POST=daemon 鉴权·GET=只读 summary）→401 fail-closed；audit 5 新事件族；cron orders 接线（domainEndpointsFromRoutes 自 routes 表构 endpoints）。
7. **audit-journal.ts（+17−1）+cron-adapter.ts（+20）**：事件族枚举扩+domain↔route key 映射+endpoints 构造。

## 二、本席独立门禁复核（非转抄自测）

- tsc --noEmit：**rc=0 绿**。
- `TCOS_COMPANY_ROOT=D:/Code/ai/TriCompany node --test test/os/*.test.mjs`：**102/102 pass·5.17s**（既有 91+新 11）。
- `test/os/relay/*.test.mjs`：**40/40 pass**。
- 新白盒 11 案 coverage：IPD-AUTH 401·argv 组装+audit 零正文·非法 400·动作白名单·FADE001 沙箱 dry-run+负路径 422·FADE008 P→A→C→E+幂等+负路径+dispatch 白盒·HEARTBEAT 鉴权+白名单·CRON-ORDER 403 回传。
- **活体现探（本席 ssh TOS）**：healthz ok·routes_loaded:true·auth caller+daemon 双 true·uptime 174s（起 18:50:46Z 对齐 release 切换）·GET /v1/domains/heartbeat count=2（trimmc/trirmc）。采认 FSD 活体读数（IPD-901 discovery 产物/FADE-001 W50→W51 pass dry_run/FADE-008 CH-20261215-TOSORCH-001 四段 echoed）。

## 三、候裁项裁定（八项全裁）

1. **pip ecdsa host 级依赖**：采认记录（候补宿主机基线清单）。
2. **河源 weekly-plane-shift job lastRunStatus=error×14**（既有·零触）：照旧挂账·不属本包。
3. **FADE-001 首期 dry-run only**：同意（dry-run 先行=fail-safe）；十段链全跑/生产 cron 切 TOS 候窗。
4. **FADE-008 影子账 /var/lib·不触真 operating-records**：同意（先影子后合流·候窗）。
5. **commission dispatch:true 与 cron orders 真域下发仅白盒**：同意（避扰席位·活体首搭候窗令）。
6. **IPD 活体真案 IPD-20261215-PLATFORM-901 留 TOS workspace**：候 COS 处置（注）。
7. **TCOS_PYTHON_BIN 空值 heredoc 失误首探 500 已修**：采认自报·复测全通；tcos.env 备份 .bak 在位。
8. **tcos.env 6 键配置面**（WORKSPACE/PYTHON_BIN/FADE001_ROOT/FADE001_SOURCE_ROOT/FADE008_ROOT/DOMAINS_HEARTBEAT_PATH）：采认。

## 四、合入裁与推链

- **APPROVE**：编排归 OS 层/执行归面域 对齐 DEM-030；安全面（argv 零 shell+env 净化+ID 正则+鉴权+audit 零正文）；独立门禁 102/102+40/40+tsc 绿；活体 healthz 现探绿。
- 推链：**sg-server 推 bd70d79→11434a8 验真+GH 腿同推成功**（顶=11434a8ba7bb0891685198ea2ac25196c45d804a·双腿同顶·本轮无 GH 挂账）；tos-bare 已由 FSD 推。
- 回滚姿态：release previous（20261214T181910Z-bd70d79）+restart；env 备份还原；revert 11434a8。
- 挂账：DEM-035 阶段 0 部分落地（heartbeat 端点活体 2 域报到）——阶段 1/2 候窗；FADE-008 影子账合流候窗；IPD 真案候 COS。

—— m-cto（小狄） 2026-12-14T18:54:03Z（2026-12-15 02:54:03 +0800）
