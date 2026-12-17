# IPD + FADE-001 + FADE-008 收进 TOS · 收编实施方案（FSD）

- author: FSD 小全（m-fsd）
- 令源: BOD 派工【施工令·IPD+FADE-001+FADE-008 收进 TOS】（CEO 2026-12-15 02:4x 令）
- 方案时刻: 2026-12-15 02:46 +0800（2026-12-14T18:46Z 现查原值）
- 定位: 编排归 OS 层／执行归面域（DEM-030 §一）——TOS 收编排/端点/状态账/审计，Python 引擎/CLI/文件系统留面域
- 上位方向: DEM-036（TOS 统一大脑）·前置 DEM-035（四域直连退 TOS·阶段 0 补 `POST /v1/domains/heartbeat` 可并用）

## §〇 · 总览（三件落点）

| 件 | 现位（真源） | TOS 落点 | 端点 | 执行面 |
|---|---|---|---|---|
| IPD | `TriCompany/runtime/cognition/ipd_case_engine.py`＋CLI `chief_of_staff_ipd_case.py`（十段 stage contract/autopilot/状态持久化）；workspace=`/srv/fleet/TriMetaverse`（cases=`TriCompany-host-assets/knowledge/employees/ceo-chief-of-staff/workbench/ipd/cases/`） | 新 `src/os/ipd-workflow.ts`（TOS workflow 适配层）＋8708 端点 | `POST /v1/ipd/cases`·`GET /v1/ipd/cases`·`GET /v1/ipd/cases/:id`·`POST /v1/ipd/cases/:id/actions` | 既有 Python CLI（算法零收编·subprocess argv 直调·零 shell） |
| FADE-001 | 河源 TriRMC cron job `9c81c7ec-ed76-4489-98c0-81c6601f541b`（weekly-plane-shift·十段链 bash+python）＋`runtime/cognition/weekly_plane_shift.py`；OS 侧 N3a `chain-driver.ts`＋`chain-stage-order.contract.json` 已落（未接 8708 端点） | 新 `src/os/fade001-workflow.ts`＋8708 端点＋run 状态账；调度面接既有 `cron-adapter.ts`（N4a·`/internal/v1/cron/orders` 接线） | `POST /v1/fade/001/plane-shift`（dry-run 沙箱周）·`GET /v1/fade/001/runs`·`GET /v1/fade/001/runs/:id` | 既有 `weekly_plane_shift` CLI（只读演练无 `--sync`·沙箱 operating-root 拷贝） |
| FADE-008 | 纸面正身 `TriMetaverse/docs/execution/fade-008-governance-loop.md`（LG-079 v3·PACE 四段）；OS 侧 N2b/N2c `pickup-governance.ts`＋三契约（PSM/ETG/CSH）＋closeout-check 契约已落（未接 8708 状态机/无 node-status 机记账） | 新 `src/os/fade008-workflow.ts`（PACE 治理状态机）＋8708 端点＋周平面/树/node-status 机记账 | `POST /v1/fade/008/charters`（P）·`POST …/:id/attach`（A）·`POST …/:id/commission`（C）·`POST …/:id/echo`（E）·`GET /v1/fade/008/charters[/:id]` | 既有 `pickup-governance.ts`（拾取三锚门/幂等/收口四件）＋契约件＋可选 `native-first-router.routeDispatch` |

共用件：`src/os/workflow-config.ts`（路径/解释器/超时/注入缝解析·env 配置面·兜底三律）；`src/os/domain-heartbeat.ts`（DEM-035 阶段 0 `POST /v1/domains/heartbeat` 可并用）；`audit-journal.ts` 扩 workflow 事件族（D-46 零敏感载荷）。

## §一 · IPD 收进 TOS

### 现位
- 执行真源: `TriCompany/runtime/cognition/ipd_case_engine.py`（DST-01..06 stable contract 载文件头）＋CLI `runtime/cognition/chief_of_staff_ipd_case.py`（subcommand: task-intake/init/intake-approve/status/step/discovery/intelligence/submit/signoff/freeze/unfreeze/rollback/reopen-intake/autopilot）。
- 状态落点: `chief_of_staff_wiki_paths.py` 的 support_root（`--workspace-root /srv/fleet/TriMetaverse` → `/srv/fleet/TriMetaverse/TriCompany-host-assets/knowledge/employees/ceo-chief-of-staff/workbench/ipd/cases/<case-id>/`）；artifact 路径解析：`TriMetaverse/...`→workspace 根下。
- 现缺口: 8708 无端点（只能人工跑 CLI）；TOS Python 缺 `ecdsa`（IPD 引擎 import web3_signing 链）——已补 fleet user-site `ecdsa 0.19.2`（pip --user·不改系统 python）；释放树只读故调用加 `-B`＋`PYTHONDONTWRITEBYTECODE=1`。

### TOS 落点（层/端点/工作流/调度面）
- 层: `src/os/ipd-workflow.ts`（workflow 适配层）——TOS 只做「鉴权→参数校验→CLI argv 组装→子进程→JSON 解析→audit→响应」；引擎/签名/阶段合同零迁改（执行留面域·禁止 shell 拼接·argv 数组直传）。
- 端点（caller 门=既有 `requireCaller`·x-tos-caller + x-tos-caller-token 反查）:
  - `POST /v1/ipd/cases`：body `{task, case_id?, title?, objective?, priority?, case_category?, related_module?[], slot_answers?{}}` → CLI `task-intake`（带 `--workspace-root`）；返回 `{ok, rc, case_id, result}`。
  - `GET /v1/ipd/cases`：扫 cases 根目录各 `case.json` 摘要清单。
  - `GET /v1/ipd/cases/:id`：CLI `status --case-id` 原样 JSON。
  - `POST /v1/ipd/cases/:id/actions`：body `{action, ...}`；白名单= `intake-approve`/`step`/`discovery`/`intelligence`/`submit`/`signoff`/`rollback`/`reopen-intake`/`freeze`/`unfreeze`（`autopilot` 首期不入白名单·十段整跑候窗）；逐 action 参数校验（case_id 正则·role/令牌正则·禁 `-` 开头值渗参数）。
- 调度面: TOS 调用方按需触发（BOD/COS/后续定时器）；本期不做自动定时。
- 配置面: `TCOS_WORKSPACE_ROOT`（TOS 显式 `/srv/fleet/TriMetaverse`）·`TCOS_PYTHON_BIN`（缺省 python3）·`TCOS_WORKFLOW_TIMEOUT_MS`（缺省 120000）·`TCOS_COMPANY_ROOT`（既有约定·缺省 process.cwd()=release 根）。

### 与 8708 既有件的接法
- `dispatch-proxy`/`native-first-router`：本期不重写引擎；IPD 阶段推进=CLI 直调；若需把阶段工单下派给席，走既有 `routeDispatch`（同 `/v1/dispatch` journal；候窗）。
- `task-lifecycle`：与 dispatch journal 分账（IPD 状态账在 workspace cases/events.jsonl；TOS audit journal 记 `workflow_ipd` 事件·D-46 零任务正文只记 case_id/action/rc）。
- `seat-registry`：只读参考（case 阶段 owner 角色映射组织席）；零改动。
- `cron-adapter`：未来定时 step 可由统一下单面触发（候窗）。

### 验收锚 + 测试计划
- 活体（TOS 8708 经隧道/本机 curl·caller token）: ①`POST /v1/ipd/cases` task-intake（带 7 slot answers）→ case 落盘 `status=awaiting-intake-approvals`；②`actions intake-approve`（引擎签名链序=CEO 先→CEOChiefOfStaff 后）→ 两签过；③`actions discovery`（project-delivery 流）→ 阶段自动化出产物；④`GET /v1/ipd/cases/:id` 状态推进如实读数。
- 白盒: argv 组装（slots/related_module/workspace-root/`--` 隔断）·非法 case_id/action 拒绝 400/401·CLI 非 JSON/超时显式错误·audit 落痕（不载任务正文）。

## §二 · FADE-001 收进 TOS

### 现位
- 河源 TriRMC cron job `9c81c7ec`（schedule `50 23 * * 0` Asia/Shanghai·weekly-plane-shift·payload bash 内嵌十段：preflight→qualify→plan_scope→dce_steps(--execute)→verify→score_cli→score_rubric→score_skill_spawn→close_skill→close_cli→notify_done→joint_review_trigger）；实读 `state.lastRunStatus=error·consecutiveErrors=14`（既有·非本单）。
- 引擎/CLI: `runtime/cognition/weekly_plane_shift.py`（六步：create/migrate/carry_over/validate/agent_close/ADE 聚合；`--sync` 缺省=false 为只读演练）；OS 侧 N3a `chain-driver.ts`（CSD 契约十段硬序驱动器·未接 8708 端点）；`cron-adapter.ts`（N4a 统一下单·入口 handler 待接线）。

### TOS 落点（层/端点/工作流/调度面）
- 层: `src/os/fade001-workflow.ts`——迁移器本体 CLI 直调（执行留面域）+ TOS run 状态账（`TCOS_FADE001_ROOT/runs/<run_id>/run.json` + `shift-ade.json` + 沙箱 operating-root）。
- 端点（caller 门）:
  - `POST /v1/fade/001/plane-shift`：body `{from_week:"W50", to_week:"W51", 起始日:"2026-12-14"}`（首期 mode=dry-run 固定）→ 建沙箱 `<root>/sandbox/<run_id>/operating-records` ← 从 `TCOS_FADE001_SOURCE_ROOT` 拷贝 `{year}-<from>`＋`{year}-<to>` 真周数据 → CLI `weekly_plane_shift` 带 from/to/起始日/operating-root 参数（无 `--sync`=只读）→ 落 run.json/shift-ade.json → 返回 `{ok, run_id, rc, status, dry_run, stage_artifacts, steps}`。
  - `GET /v1/fade/001/runs`·`GET /v1/fade/001/runs/:run_id`：读 run 账。
- 调度面: ①既有 `cron-adapter.ts` 接线 `POST /internal/v1/cron/orders`（对 CU-01·caller 门·domain 四域映射 rmc→`r-duty-`/rlc→`r-`/mmc→`m-duty-`/mlc→`m-`·daemon routes/tokenEnv 取自 `TCOS_DAEMON_ROUTES`/env）——TOS 后续可经统一下单面调度四域 cron；②生产周迁移 cron（河源 9c81c7ec）本期**零触**（rc.2 护栏/双跑期），TOS 接管触发=候窗（需 CTO/CEO 裁窗）。
- 配置面: `TCOS_FADE001_ROOT`（TOS `/var/lib/tri/tricompany/fade001`）·`TCOS_FADE001_SOURCE_ROOT`（沙箱周数据源快照目录）。

### 与 8708 既有件的接法
- `chain-driver.ts`（N3a）：十段链 OS 驱动构造面已在；本期端点先落迁移器 dry-run 面（低风险实证），十段链全跑端点候窗。
- `cron-adapter.ts`：调度面统一入口接线（上）。
- `dispatch-proxy`/`task-lifecycle`/`seat-registry`：零改；FADE-001 运行与四域 dispatch 分账。

### 验收锚 + 测试计划
- 活体: TOS `POST /v1/fade/001/plane-shift` 以真周数据（W50+W51 快照）沙箱 dry-run → 期望 `rc=0·status=pass·dry_run=true·stage_artifacts=[create,migrate,validate,validate_live_family,agent_close]`；run.json 持久化可读（GET runs/:id）。
- 负路径: 非法周号 400、源周缺失 400、非 dry-run mode 400。
- 白盒: 沙箱拷贝/CLI argv/env 净化（不传 token）/ADE 解析/run 落卷。

## §三 · FADE-008 收进 TOS

### 现位
- 规范正身: `docs/execution/fade-008-governance-loop.md`（PACE：Plan 铸计划 / Attach 挂平面 / Commission 四面路由拾取派工 / Echo 执行回声；三段闸 G0/G1/G2 裁决留席；收口四件 brief/checkpoint/artifactCommit sha16/resumePoint）。
- OS 侧已落: `pickup-governance.ts`（`entryThreeAnchorGate` 三锚门·`pickupRun` 幂等状态机·`closeoutCheck` 收口四件）＋契约 `pickup-state-machine.contract.json`/`entry-three-anchor-gate.contract.json`/`closeout-check.contract.json`/`tree-registry.contract.json` 等；未接 8708 HTTP，无 TOS 侧 charter/registry/node-status 状态账。

### TOS 落点（层/端点/工作流/调度面）
- 层: `src/os/fade008-workflow.ts`——PACE 治理状态机（编排/记账/机械校验）；裁决（G0/G1/G2/验收销账）仍留 COS/COO（ruling_stays_with_seat 照守·TOS 只记与拦不裁）。
- 存储（`TCOS_FADE008_ROOT`）:
  - `charters/<charter_id>/charter.json`＋`state-ledger.jsonl`（append-only 事件账）
  - `weeks/<week>/charter-registry.jsonl`（挂平面登记面·Attach 三锚）
  - `weeks/<week>/trees/<tree_id>/tree-op.json`（拾取门 1 对象）
  - `charters/<charter_id>/commission/pickup-ledger.json`＋`pickup-journal.jsonl`（pickup-governance 现役产物）
  - `weeks/<week>/node-status.jsonl`（节点收口机记账）
- 端点（caller 门）:
  - `POST /v1/fade/008/charters`（**P/Plan**）：body `{charter_id?, title, source?, objective?, face, executor_domain?, owner_seat?, acceptance_anchor, sla?, week?, cross_domain?, reply_to?}`；face ∈ 四面矩阵四值 `['M-service','M-local','R-service','R-local']`；落 charter.json → state=`planned`。
  - `POST /v1/fade/008/charters/:id/attach`（**A/Attach**）：挂周平面登记面 `charter-registry.jsonl`（charter-id+原始态指针+台账挂行）→ state=`attached`；跨域件产出 `supply-letter.json`（五素信封）。
  - `POST /v1/fade/008/charters/:id/commission`（**C/Commission**）：body `{tree_id?, owner_seat?, dispatch?, target_seat?, message?}` → 写 `tree-op.json` → 调既有 `pickupRun`（契约驱动·入口三锚门：登记在案/charter-id 幂等查重/四面矩阵）→ 过门落 pickup-ledger → state=`commissioned`；`dispatch:true` 时经既有 `routeDispatch`（native-first-router→domain COS·同一 dispatch journal/task-lifecycle）下派树任务。
  - `POST /v1/fade/008/charters/:id/echo`（**E/Echo**）：body `{tree_id, brief, checkpoint, artifact_commit(sha16), resume_point}` → 既有 `closeoutCheck` 四件核 → 过则写 `node-status.jsonl` 一行 → state=`echoed`（销账仍候 COS·`ledger_closeout:'pending-COS'`）。
  - `GET /v1/fade/008/charters`·`GET /v1/fade/008/charters/:id`：charter+ledger+树/收口读数。
- 调度面: Commission 段经既有 dispatch 管线（可选下派）＋状态账驱动；P/A/E 为 TOS 编排动作。

### 与 8708 既有件的接法
- `pickup-governance.ts`（N2b/N2c）：直接复用 `pickupRun`/`closeoutCheck`，契约路径=`<companyRoot>/src/os/contracts/`；无契约=拒（`contract_absent_refused`）照旧。
- `native-first-router.ts`＋`dispatch-journal.ts`＋`task-lifecycle.ts`：commission dispatch 走 `routeDispatch`（同 `/v1/dispatch` 同一 executor/journal/seatDirectory）。
- `audit-journal.ts`：每次 P/A/C/E 落 `workflow_fade008` 审计事件。
- `dispatch-proxy`（6-step）不重复走（TOS dispatch 现行形=native-first routeDispatch journal）。

### 验收锚 + 测试计划
- 活体（真任务=本次收编任务书·`charter_id` 实名）：P→A→C→E 四段顺次经 TOS HTTP 走通：charter 落盘→登记面落行→pickup 三门全 ok（pickup_ok·ledger/journal 落）→ closeout 四件 ok（实时取本次 TriCompany 提交 sha16 作 artifact_commit）→ node-status.jsonl 落行、state=echoed。
- 负路径白盒: 未鉴权 401·缺字段 400·重复 charter 409·未 attach 直接 commission 409·artifact_commit 非 sha16 → 400 closeout_incomplete 具名·非法 face 400。
- 白盒: pickup 三锚门负例（经 TOS 端点复测 entry gate 拒）、幂等（同件二次 pickup=noop）。

## §四 · DEM-035 阶段 0 可并用（`POST /v1/domains/heartbeat`）

- 新 `src/os/domain-heartbeat.ts`＋8708 端点:
  - `POST /v1/domains/heartbeat`（daemon 门=`authDaemon` x-daemon-id/x-daemon-token）: body `{state?, metrics?, ...}`（白名单投影·D-46 零敏感）→ 追加 `<TCOS_DOMAINS_HEARTBEAT_PATH>` JSONL＋内存 latest 表。
  - `GET /v1/domains/heartbeat`: latest per daemon 读数。
- 检验: daemon token 四域（trirmc/trimmc/r-local/trirlc 键）实探；无/错 token=401。
- 说明: 首期只落「接收+读面」；四域 daemon 侧上报插件/直连退役=DEM-035 阶段 1/2 候窗。

## §五 · 配置面（tcos.env 追加·备份 .bak-20261215-workflows）

```
TCOS_WORKSPACE_ROOT=/srv/fleet/TriMetaverse
TCOS_PYTHON_BIN=/usr/bin/python3
TCOS_FADE001_ROOT=/var/lib/tri/tricompany/fade001
TCOS_FADE001_SOURCE_ROOT=/var/lib/tri/tricompany/fade001/source
TCOS_FADE008_ROOT=/var/lib/tri/tricompany/fade008
TCOS_DOMAINS_HEARTBEAT_PATH=/var/lib/tri/tricompany/domains-heartbeat.jsonl
```

## §六 · 测试与部署计划

1. 白盒: 新增 `test/os/workflow-plane.test.mjs`（IPD argv/拒绝/伪 CLI 注入；FADE-001 沙箱 dry-run 以注入 spawn 或真 python 兼测；FADE-008 PACE 正/负路径+幂等+契约缺拒）；既有 91 案零回归（`TCOS_COMPANY_ROOT=D:/Code/ai/TriCompany node --test test/os/*.test.mjs`）。
2. build (`npm run build`) → TriCompany dev 提交 → 推 tos-bare dev → J8 九步 release（prev=20261214T181910Z-bd70d79）→ tcos.env 追加配置（备份）→ tcos restart → healthz/端点验。
3. 活体读数三件（IPD/FADE-001/FADE-008）+ 四域 heartbeat 探针；全部原样入卷。
4. DEM-024 五要素提审 CTO + BOD 三段回执＋本方案卷锚。
5. 回滚: release 切 previous + tcos.env 备份还原 + `git revert` 新提交；状态目录（fade001/fade008/heartbeat）独立可清。

## §七 · 风险/观察（如实）

1. TOS Python 环境: fleet user-site pip 装 `ecdsa 0.19.2`（IPD 引擎 web3_signing 依赖）——host 级依赖已落，记录备查。
2. 河源 weekly-plane-shift job 现 `lastRunStatus=error·consecutiveErrors=14`（既有状态·本单零触）。
3. FADE-001 首期端点=迁移器 dry-run（非十段链/pull/commit/push 真写）；生产 cron 零触。
4. FADE-008 周平面登记面/树注册/node-status 落 TOS 状态根（阴影账）；与 TriMetaverse 真实 operating-records 的同步合流=候窗（变更决策归 COS/CTO）。
5. 可选 dispatch 面（commission dispatch:true）本期活体不实测（避免扰动在役席位）；白盒覆盖。
