# STE 部署态测试证据卷·虚拟公司 OS（DEM-028 单域版·河源 8714·判据 a-h 逐条·2026-12-05）

- sourceOfTruth: 本卷（trees/os-deploytest-20261205/·STE 判据侧正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=commit 时戳（零手打）
- 对象: **河源 /srv/fleet/TriRMC 检出 dev@30a98aa13**（BOD 派单对象·`start:os` 生产形接 auditPath 补笔版）·OS 端口 8714（矩阵顺延·env 缺省）
- 分工: STE=判据面五条+a-h 探针+本卷；SDE=环境起停+对时（起毕招呼/我探毕招呼停·两向确认在链）+环境侧卷另件
- 实测窗口: 12-05 11:48 前后（起→探→停全窗十数分钟·周拍 12-06 23:50 前完成）
- 纪律守: 真根零触（仅 ls 只读·未跑三命令）·不触 cron·8710 零扰·值面零回显（D-46·测试 token=deploytest-tok-1 明示非真实凭据）

## §一 · 判据 a-h 逐条读数（CTO 审核面·全实测非转抄）

### a 起停（进程/端口/日志）

| 项 | 读数 | 判 |
|---|---|---|
| 进程 | pid **229431** `node dist/src/os/server.js`（父 sudo 229429·SDE 起·与 SDE 报 pid 一致） | ✓ |
| 端口 | `127.0.0.1:8714 LISTEN`（node pid 229431·fd21） | ✓ |
| 启动日志 | `[trirmc-os] listening on http://127.0.0.1:8714（影子运行·daemon 8710 零触）` | ✓ |
| **停后** | curl HTTP=**000**（拒绝）·`ss :8714` 无监听·OS 进程**零余**（三重证实） | ✓ |

### b 审计链（操作留痕）

| 项 | 读数 | 判 |
|---|---|---|
| healthz | `{"ok":true,"service":"trirmc-os","port":8714,"version":1,"uptime_s":14}` **HTTP=200** | ✓ |
| publish 拒形 | 无 header POST /v1/config/publish → **HTTP=401**（fail-closed 门实证） | ✓ |
| publish 正例 | 带 `x-os-admin-token` → 200·`sink_version:2`+snapshot_sha256+config_hash（三值零配置体·D-46 ✓） | ✓ |
| audit 读面 | GET /v1/audit → 200·entries **两事件齐**：`config_published`(03:48:22.057Z·sink_version=2)+`executor_registered`(executor_id=ste-probe·03:48:22.103Z) | ✓ |
| 落盘实证 | `/tmp/os-audit-deploytest.jsonl` **361B·2 行**·append-only JSONL·fleet:fleet | ✓ |
| 空基线 | 起后首读 `entries:[]`→操作后增量=事件驱动正形 | ✓ |

- 注：三类审计事件中 `task_dispatched`（OS→daemon 出向派发）本窗未触发——出向派发面=OS↔daemon 调度联调另窗·如实档。

### c daemon 面零扰（含真根零触硬红线+周拍前只读纪律）

| 项 | 读数 | 判 |
|---|---|---|
| 8710 起前基线 | `{"ok":true,"service":"trirmc","mcLedger":"ok",...jobCount":7,"degraded":true,"consecutiveFailures":12}` | 基线 |
| 8710 起后/停后 | **与基线逐字同**（jobCount=7·degraded=true·consecutiveFailures=12 全不变） | ✓ 零扰 |
| 真根零触 | 仅 ls 只读（mtime 10:35:14 前后不变）·三命令（preflight/check_ceo_ruling/cos_decision_gate）**零执行** | ✓ |
| 真根观察即报 | 观察到目录 mtime 12-05 10:35:14+`.ceo-ruling-consumed.json.bak-20261205T023444Z`→**即报 COO**→COO 回执「正规（BOD 落件链：bak 名时刻=改名动作/目录 mtime=新件落位·预落纸未消费已核）」 | ✓（哨兵形） |

### d 端口矩阵（隔离）

| 项 | 读数 | 判 |
|---|---|---|
| 基线与起后 | 起前：仅 8710（trirmc pid 165129）·8711/8712/8713/8714 全 FREE；起后：**8710 不变+8714 新增（OS）**·8711/8712/8713 仍零占 | ✓ **8710/8714 隔离成立**（OS 只占矩阵顺延位） |

### e dsh 面（按部署可用性如实注）

- `/srv/fleet/TriRMC/scripts/dsh-gateway-client.mjs`（13683B·Nov 13）在位 + `scripts/dsh/` 目录在位；
- **运行面未激活**（无 dsh gateway 起·非本测试窗口范围）——如实注：静态在位·可用性未验·**非放行结论**。

### f OS↔daemon 接口面（HTTP 三端点真链路）

| 端点 | 读数 | 判 |
|---|---|---|
| POST /v1/executors/register | `{"ok":true,"executor_id":"ste-probe","consumers":1}` **200** | ✓ |
| GET /v1/executors | 快照见 ste-probe 注册（capabilities/registered_at） | ✓ |
| GET /v1/config/snapshot | `sink_version:2`+**config 反映 publish 后值**（{deploytest:true}）+sha/hash 与 publish 响应**逐字一致** | ✓ 真链路闭环 |
| POST /v1/notify | `{ok:true,hint:'pull: GET /v1/config/snapshot'}` **202** | ✓ |

- 真链路实证：publish 改配置→snapshot 读回同 sha→audit 留痕三面对齐。

### g 对象存在性先验

- 河源检出 **HEAD=30a98aa**（`feat(DEM-028): CTO 补笔令——start:os 生产形接 auditPath`）·`src/os/` **11 TS** 全在·`dist/src/os/` 11 JS 在位·`start:os` script 在 package.json ——「起在位 OS」按 BOD 勘正测 ✓（起失败场景未发生·非 N/A 卷）。

### h src↔dist 双面一致性（CTO 追补）

| 项 | 读数 | 判 |
|---|---|---|
| dist≥src mtime | **11/11 件全 OK**（含关键件 config-snapshot·audit-journal·server） | ✓ 无 stale JS |
| git status | 28 行·**M=0 · A=0 · ??=28**（全 dist 备份目录产物如 dist-bak-pre-*）→ **代码面零未提交改动** | ✓ |

- 首轮探针输出被 tail 截断 3 件（audit-journal/capability-router/config-snapshot）——补跑全量取 11 件（断链纪律：验证输出禁截断关键行·如实档）。

## §二 · 附加观察（非阻塞·如实档）

1. 8710 `cron.degraded=true · consecutiveFailures=12`=**既有面**（起前基线即在·与本测试零关系·OT 既有链条归 CTO/CTO 面处理）；
2. OS `version:1`（server 内置）·uptime_s 从 2 起算正常；
3. 审计卷 `/tmp/os-audit-deploytest.jsonl`=测试位（SDE 测毕清理·不落生产位纪律 ✓）；
4. 起停全程 daemon 零触（未 restart 任何 unit·未写 cron）。

## §三 · 结论

**判据 a-h 全过·OS 部署态可用（影子形）**——起停正形（三重证实）/审计链闭环（三类中两类实证+落盘）/daemon 零扰（逐字同基线+真根零触）/端口隔离（8710/8714）/dsh 如实注（静态在·未激活）/三端点真链路（publish→snapshot→audit 同 sha）/src↔dist 一致（11/11+零未提交）。报 **CTO 审核**·抄 BOD。SDE 环境侧卷另件并行。

## 使用依据

- BOD 派单（含 CTO 判据 a-g 预给 + h 追补）+SDE 起停配合（两向招呼在链）
- 实测证据：/tmp/ste-os-probe.sh 全量探针输出（a-h 段）+停后复核 ssh 读数+SDE 四证据交叉（pid/端口/日志/healthz 一致）
- 纪律：周拍前只读（真根三命令零执行）/D-46（测试 token 明示非凭据）/断链纪律（截断补跑）

—— STE 小柯（m-ste·OS 部署态判据窗）·落款=commit 对象时戳·时刻位记号形
