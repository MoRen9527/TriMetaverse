# IPD + FADE-001 + FADE-008 收进 TOS · 完工收口简报（FSD）

- author: FSD 小全（m-fsd）
- 令源: BOD 派工【施工令·IPD+FADE-001+FADE-008 收进 TOS】（CEO 2026-12-15 02:4x 令）
- 收卷时刻: 2026-12-15 02:51 +0800（2026-12-14T18:51Z 现查原值）
- 方案卷锚: `2026-W51/fsd-ipd-fade-tos-integration-plan-20261215.md`
- TriCompany 交付锚: `11434a8ba7bb0891685198ea2ac25196c45d804a`（dev·base `bd70d79`）
- TOS release: `20261214T184953Z-11434a8`（prev `20261214T181910Z-bd70d79`）

## 一、根因（BOD 三段①）

1. **IPD**：执行真源（`runtime/cognition/ipd_case_engine.py`＋CLI `chief_of_staff_ipd_case.py`）只在 TriCompany 仓内，TOS 8708 无任何 IPD 端点→无法经 TOS 调度；且 TOS 释放树 Python 缺 `ecdsa`（引擎 import web3_signing 链）→ 引擎在 TOS 不可导入。
2. **FADE-001**：生产周迁移仍是河源 TriRMC cron job `9c81c7ec`（bash 十段链）；OS 侧 N3a `chain-driver.ts` 只在库面未接 8708 端点；`cron-adapter.ts`（N4a）handler 导出未挂线→TOS 无 FADE-001 workflow 触发/调度面。
3. **FADE-008**：规范（LG-079 v3 PACE 四段）+ N2b/N2c `pickup-governance.ts`＋契约件已落，但无 8708 HTTP 状态机、无 charter/周平面登记/树注册/node-status 机记账→治理闭环仍靠散件与人工。

## 二、改笔（BOD 三段②）

### TriCompany `11434a8`（9 files +1902/−1）

| 文件 | 改笔 |
|---|---|
| `src/os/workflow-config.ts`（新） | workflow 共用配置面：env（`TCOS_WORKSPACE_ROOT`/`TCOS_PYTHON_BIN`/`TCOS_WORKFLOW_TIMEOUT_MS`/`TCOS_FADE001_ROOT`/`TCOS_FADE001_SOURCE_ROOT`/`TCOS_FADE008_ROOT`/`TCOS_CONTRACTS_DIR`/`TCOS_DOMAINS_HEARTBEAT_PATH`）＋注入缝＋python `-B` argv 直调（零 shell·`pythonChildEnv` 最小环境不传任何 token） |
| `src/os/ipd-workflow.ts`（新） | IPD 适配层：`POST /v1/ipd/cases`（task-intake）·`GET /v1/ipd/cases[/:id]`·`POST /v1/ipd/cases/:id/actions` 白名单（intake-approve/step/discovery/intelligence/submit/signoff/rollback/reopen-intake/freeze/unfreeze）→ CLI 直调（`--` 隔断 task·`--workspace-root` 注入） |
| `src/os/fade001-workflow.ts`（新） | 沙箱周 dry-run：`POST /v1/fade/001/plane-shift`（源周拷贝→`weekly_plane_shift` CLI 无 `--sync`→`run.json`＋`shift-ade.json`）·`GET /v1/fade/001/runs[/:id]` |
| `src/os/fade008-workflow.ts`（新） | PACE 治理状态机：P `POST /v1/fade/008/charters`·A `/attach`（周平面登记面＋跨域供料单）·C `/commission`（tree-op＋复用 `pickupRun` 三锚门＋可选 `routeDispatch` dispatch/journal 接线）·E `/echo`（`closeoutCheck` 四件＋`node-status.jsonl` 机记·`ledger_closeout:pending-COS`）·GET list/detail |
| `src/os/domain-heartbeat.ts`（新） | DEM-035 阶段 0 可并用：`POST/GET /v1/domains/heartbeat`（daemon 鉴权·载荷白名单投影·JSONL 落卷＋latest 内存表） |
| `src/os/cron-adapter.ts`（+20） | `CRON_DOMAIN_ROUTE_KEY`＋`domainEndpointsFromRoutes`（rmc→`r-duty-`/rlc→`r-`/mmc→`m-duty-`/mlc→`m-`） |
| `src/os/server.ts`（+153） | 挂线上列全部端点（caller 门＝`requireCaller`·daemon 门＝`authDaemon`）＋`POST /internal/v1/cron/orders` 接线（N4a·CA-03 403 原样回传）＋`workflow` 注入缝 |
| `src/os/audit-journal.ts`（+17） | 扩事件族 `workflow_ipd`/`workflow_fade001`/`workflow_fade008`/`domain_heartbeat`/`cron_order`（只记 workflow/action/ref/rc/status·D-46 零正文零敏感） |
| `test/os/workflow-plane.test.mjs`（新） | 新 11 案白盒（详见 §三） |

### TOS 部署面（J8 九步·既有部署形）

- push tos-bare dev：`bd70d79..11434a8`；bare 顶=`11434a8ba7bb0891685198ea2ac25196c45d804a` ✓
- staging `20261214T184953Z/TriCompany` ← `git archive`＋reuse-prev（node_modules 212M＋TriModel 179M＋agent-core nm cp）→ `/opt/node22` build 两段 rc=0 → agent-core dist/src 同步进 node_modules/@tricompany/agent-core → `RELEASE.json`（七件 files_sha16：server `e6073c847909bac2`·workflow_config `e6c31d955e636cb1`·ipd_workflow `8ca1ea51ded02e39`·fade001_workflow `514f42fab823316e`·fade008_workflow `4009848fab7c9228`·domain_heartbeat `c72881d9a77c698e` 等）→ a-w 封存 → release `20261214T184953Z-11434a8` → previous←`20261214T181910Z-bd70d79`·current→新 release → deploy.log 追加 → tcos restart（MainPID `148354→148800`·ActiveEnter `Tue 2026-12-15 02:50:13 CST`·`/proc/148800/cwd`=新 release·healthz `routes_loaded:true` auth 双 true）
- TOS `tcos.env` 追加 6 键（备份 `tcos.env.bak-20261215-workflows`·fleet:fleet 600）：`TCOS_WORKSPACE_ROOT=/srv/fleet/TriMetaverse`·`TCOS_PYTHON_BIN=/usr/bin/python3`·`TCOS_FADE001_ROOT=/var/lib/tri/tricompany/fade001`·`TCOS_FADE001_SOURCE_ROOT=/var/lib/tri/tricompany/fade001/source`·`TCOS_FADE008_ROOT=/var/lib/tri/tricompany/fade008`·`TCOS_DOMAINS_HEARTBEAT_PATH=/var/lib/tri/tricompany/domains-heartbeat.jsonl`
- 前置：TOS fleet user-site `pip install --user ecdsa` → ecdsa 0.19.2（IPD 引擎导入依赖）
- 沙箱源快照：dev `2026-W50`＋`2026-W51`（8.2M+904K·660 files）拷贝至 TOS `/var/lib/tri/tricompany/fade001/source/`
- TriRMC/TriRLC 码面**零触**（被调度/验收对象·本单无对接面改动）

### 施工中对账一处（如实记）

- 首版 tcos.env 追加时 `TCOS_PYTHON_BIN` 行值为空（heredoc 引号展开失误）→ 首次 IPD 活体探针 500 `The argument 'file' cannot be empty. Received ''` 暴露 → 修该行=`/usr/bin/python3`+restart→复测全通（修正记录留此·env 备份仍为追加前态）。

## 三、断言证据（BOD 三段③）

### 白盒 / 构建（本机）

- `npm run build` rc=0（agent-core＋root 两段 tsc 零错）
- `TCOS_COMPANY_ROOT="D:/Code/ai/TriCompany" node --test test/os/*.test.mjs` → **102/102 pass 0 fail**（既有 91＋新 11；新案：IPD-AUTH/01/02/03、FADE001-01/02、FADE008-01/02/03、HEARTBEAT、CRON-ORDER）
- 新 11 案要点：IPD argv 组装（`-B -m … task-intake --case-id=… --slot-answer=… --workspace-root=… -- <task>`·env `PYTHONDONTWRITEBYTECODE=1`·audit 不含任务正文）；FADE-001 沙箱拷贝+无 `--sync`+env 净化（token 不入子进程）+run 落卷+负路径 400/422；FADE-008 P→A→C→E 顺次（`pickup_ok` 三门全 ok·`closeout_ok` 四件·ledger 事件 plan/attach/commission/echo·幂等）+负路径（未 attach commission 409·非 sha16 closeout_incomplete:artifact_commit·非法 face 400·契约缺 `contract_absent_refused` 400）+dispatch 接线（假 executor→`delivered_native`·journal `r-local`/accepted）；HEARTBEAT 401/200/白名单；CRON-ORDER 401/403 原样回传/域未注册 400

### 活体读数（TOS 8708 实测·caller=`dev` 反查身份·daemon token 实签）

**① IPD（真任务经 TOS 走通）**

| 步 | 请求 | 读数 |
|---|---|---|
| 建档 | `POST /v1/ipd/cases`（case_id=`IPD-20261215-PLATFORM-901`·7 slot answers·project-delivery） | 200·rc=0·`status=awaiting-intake-approvals`·`missingIntakeSlotKeys=[]` |
| 读 | `GET /v1/ipd/cases/IPD-20261215-PLATFORM-901` | 200·`status=awaiting-intake-approvals` |
| 签 | `actions intake-approve role=CEO` | 200·ok |
| 签 | `actions intake-approve role=CEOChiefOfStaff`（引擎签名链序） | 200·`status=waiting-stage-output`·`currentStageKey=discovery` |
| 推进 | `actions discovery`（project-delivery·真实阶段自动化） | 200·rc=0·返回键含 `advanced/automationStageKey/generatedFiles/submitted/…` |
| 落盘 | `GET` status + 文件 | `status=waiting-stage-output`·stage=discovery·stages=10·case 目录 `case.json/events.jsonl/intake-brief.json/work-items/01-discovery.json`；`/srv/fleet/TriMetaverse/reference/discovery/IPD-20261215-PLATFORM-901/` 5 件（competitor-landscape/common-capability-matrix/highlight-opportunity-memo/reference-functional-brief/reference-source-catalog.json） |
| 清单 | `GET /v1/ipd/cases` | count=5（含新案·摘要 status/current_stage 正确） |

**② FADE-001（沙箱周 dry-run 真数据）**

- `POST /v1/fade/001/plane-shift` body `{from_week:"W50", to_week:"W51", 起始日字段:"2026-12-14"}` → **200·ok=true·rc=0·status=pass·dry_run=true**
- `run_id=fade001-W50-W51-20261214T185056Z`；`stage_artifacts=[create,migrate,validate,validate_live_family,agent_close]`；steps：create pass·migrate pass·carry_over skip·validate pass·validate_live_family pass·agent_close pass（0.6s）
- 落卷：`/var/lib/tri/tricompany/fade001/runs/fade001-W50-W51-20261214T185056Z/run.json`＋`shift-ade.json`；沙箱 `/var/lib/tri/tricompany/fade001/sandbox/fade001-W50-W51-20261214T185056Z/operating-records/{2026-W50,2026-W51}`
- `GET /v1/fade/001/runs/:id` 200（status=pass·dry_run=true）＋`GET /runs` count=1

**③ FADE-008（PACE 四段·真任务=本次收编任务书 `CH-20261215-TOSORCH-001`·week 2026-W51·face=M-local·owner=m-fsd）**

| 段 | 请求 | 读数 |
|---|---|---|
| P | `POST /v1/fade/008/charters` | 200·ok·status=`planned`·charter.json 落盘（ruling_stays_with_seat 载） |
| A | `POST …/attach` | 200·status=`attached`·registry 行落 `weeks/2026-W51/charter-registry.jsonl`·`supply-letter.json` 出（跨域供料单·reply COS） |
| C | `POST …/commission {tree_id:"CH-20261215-TOSORCH-001-t1"}` | 200·status=`commissioned`·`pickup_code=pickup_ok`·三锚门 gates[1 registry_presence/2 charter_id_idempotency/3 execution_domain_matrix] 全 ok·`tree-op.json`＋`pickup-ledger.json`＋`pickup-journal.jsonl` 落 |
| E | `POST …/echo`（brief/checkpoint/artifact_commit=`11434a8ba7bb0891`/resume_point） | 200·`closeout_code=closeout_ok`（brief present·checkpoint present·artifact_commit sha16_ok·resume_point present）·status=`echoed`·`ledger_closeout=pending-COS`·`node-status.jsonl` 落行 |
| 读 | `GET /v1/fade/008/charters/CH-20261215-TOSORCH-001` | ledger 事件序 `[plan, attach, commission, echo]`·node_status_n=1·trees `[[CH-20261215-TOSORCH-001-t1, pickup_ok]]` |

**④ DEM-035 阶段 0（可并用）**

- `POST /v1/domains/heartbeat`（x-daemon-id=trirmc/trimmc + token）→ 200（state=idle·metrics 投影保留）·无 token → 401 `unauthorized_daemon`·`GET /v1/domains/heartbeat` count=2（trimmc/trirmc latest·ts 18:51:03Z）
- audit journal：workflow 事件 9 条（ipd/fade001/fade008/domain_heartbeat），D-46 零正文

## 四、DEM-024 提审五要素包

- **分支**: TriCompany `dev`（tip 已推 tos-bare dev；origin/sg-server 未推）
- **tip**: `11434a8ba7bb0891685198ea2ac25196c45d804a`
- **base**: `bd70d79`
- **diffstat**: 9 files changed, 1902 insertions(+), 1 deletion(-)（新件 5＋改件 4＋新测试 1）
- **selftest**: build rc=0；os 全量 102/102；TOS 端 build rc=0＋J8 部署＋三件活体读数（上§三）
- **journal 摘要**: 提交 `11434a8`；tos-bare `bd70d79..11434a8`；deploy.log 追加 release=`20261214T184953Z-11434a8`·prev=`20261214T181910Z-bd70d79`（ts 见 deploy.log）；tcos restart MainPID `148354→148800`·cwd=新 release·启动日志未报错
- **回滚**: release 切 previous（`20261214T181910Z-bd70d79`）＋`systemctl restart tcos.service`；tcos.env 还 `tcos.env.bak-20261215-workflows`（追加前态）；码面 `git revert 11434a8`。状态目录（`/var/lib/tri/tricompany/fade001`·`fade008`·`domains-heartbeat.jsonl`）独立可清；IPD 测试案 `IPD-20261215-PLATFORM-901` 留在 `/srv/fleet/TriMetaverse` workspace（候 COS 处置）。

## 五、技术债务 / 观察项（如实·候窗/候裁）

1. TOS Python 依赖：fleet user-site `ecdsa 0.19.2`（IPD 引擎 web3_signing 依赖·pip --user 安装·host 级记录）。
2. 河源 weekly-plane-shift job（9c81c7ec）现 `lastRunStatus=error·consecutiveErrors=14`（既有状态·本单零触）。
3. FADE-001 首期端点=迁移器 dry-run（无 `--sync`）；十段链全跑端点（`chain-driver.runOsChain` 已有构造面）与生产 cron 切 TOS=候窗（需 CTO/CEO 裁窗·rc.2 护栏照守）。
4. FADE-008 登记面/树注册/node-status 落 TOS 阴影账（`/var/lib/tri/tricompany/fade008`）；与 TriMetaverse 真 operating-records 合流=候窗（变更决策归 COS/CTO）；裁决/销账留席（`ledger_closeout=pending-COS`）。
5. 可选 `commission dispatch:true` 与 `/internal/v1/cron/orders` 真域下发仅白盒覆盖、活体未实测（避免扰动在役席位与四域 cron）。
6. IPD 活体测试案 `IPD-20261215-PLATFORM-901` 为真案（TOS workspace 落盘·status=waiting-stage-output/discovery）；是否需要 COS 收口/留档候裁。
7. 活体 caller 用 `dev` 键（x-tos-caller: dev）；workflow 端点全 caller 门、heartbeat 全 daemon 门。

## 六、使用依据

- BOD 派工令（CEO 2026-12-15 02:4x）；方案卷 `2026-W51/fsd-ipd-fade-tos-integration-plan-20261215.md`
- TriCompany `src/os/{workflow-config,ipd-workflow,fade001-workflow,fade008-workflow,domain-heartbeat,server,cron-adapter,audit-journal}.ts`＋`test/os/workflow-plane.test.mjs`
- TOS：release `RELEASE.json`、`.deploy/deploy.log`、`tcos.env`（值面零回显）、`/var/lib/tri/tricompany/{audit.jsonl,fade001,fade008,domains-heartbeat.jsonl}`、`/srv/fleet/TriMetaverse` case/discovery 产物
- 活体读数原样（§三）
