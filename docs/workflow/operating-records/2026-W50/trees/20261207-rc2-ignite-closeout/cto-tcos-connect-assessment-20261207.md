# TCOS（TriCompany-OS）活体接通·评估卷（CEO 20:4x 令·rc.3 影响面）

## 元信息头

> 版本: `v1.0.0`（接通评估卷·现状盘点不预写方案·029 候批纪律照旧）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-rc2-ignite-closeout/cto-tcos-connect-assessment-20261207.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-07T20:43:46+0800`（现查原值·同日）

## §一 · 现状盘点（实勘锚）

- **骨架**：`TriCompany/src/os/` 12 件 TS·1532 行（server/types/trilc-executor/dispatch-proxy/capability-router/audit-journal/config-snapshot/cost-controller/employee-registry/scheduler 等）·**迁移落位毕**（A 档·CEO 六件序②·复制非移动——TriRMC/src/os 原面照跑）。
- **服务形**：端口 **8714**（矩阵锁死·env 覆）；端点=executors register/list+config snapshot/publish（admin token 门）+notify+healthz；出向 dispatchAsync 库级派发。
- **在役态**：**8714 未起**（端口空·无 unit·当前=代码在库未在役）——rc.2 跑面**零依赖 TCOS**（supply/preflight/dce/close 全走 8710 agent 面+TC runtime cognition py 面）。
- **勘证底**：部署态测试 2026-12-05 两轮 a–h 全绿+派发联调正负例（卷=TMV 2026-W49 os-deploytest）；**RDT 四卷勘补读数表**＝daily-progress 引 RDT v2.3.4 门槛勘正（a899793·90→95 勘注）——教程调实勘四卷实锚在 RDT 学习腿（非 W50 树目录）。

## §二 · 对 rc.3 的影响面（点火门参照）

| 候批件/门槛 | 是否被触 | 判 |
|---|---|---|
| run 链（十段/preflight/supply） | **不触**——TCOS 在 8714 独立进程·不改 8710/链面 | 零影响 |
| 门槛 95（debug→test 双>70／test→prod 双>95·flag 态） | **不触**——门槛在 round_runner/score 引擎·TCOS 不在判定链 | 零影响 |
| 预发布闸（门一/二四件·version_tier） | **不触**——闸在 TC cognition py+TriRMC runner·TCOS 不被引用 | 零影响 |
| rc.2→rc.3 晋级面（合格 run/CEO 审阅/verify/版本号） | **不触**——晋级判据零引用 TCOS | 零影响 |
| cap/preauth 成本闸 | **不触**（TCOS cost-controller=骨架库级·未接线 rc 面） | 零影响 |

**改造量级（接通最小面）**：①**起进程**（8714·unit 化照 trimc/trimmc/trimodel 守护化正形：StartLimit 120/5+EnvironmentFile+cwd 照原）②**dist 面债**：`@tricompany/agent-core` 包缺=TS2307（dist 11 js emit 在=运行面可用·候包就绪清债——**不阻起服**·tsx/dist 现状即跑）③**接线面=零**（一期骨架自身端点+audit journal 自洽·**不触 rc 链**）——即「接通」=**把已在库已测的骨架起起来**·非新开发。

## §三 · 风险面（三条·均有护栏）

1. **端口矩阵**：8714 新增=与四 daemon 并行——矩阵顺延核准在案（ac7a51890·锁死）·风险低。
2. **守护化族三件套**：trimc/trimmc/trimodel 三案教训（StartLimit 段漏落/双 EF 同键后载覆盖/先停旧验 FREE 再起）——unit 化照 D 系正形一次做对。
3. **rc.3 前「接通」=链外新变量**：TCOS 起服后进入 8714 常驻面——**不触 rc 判定链但进机面监控盘**（探活/端口矩阵扩展）——护栏=起服验收锚（healthz+端点正负例+audit journal 一行）+「影子观察期」（起服后不动 rc 面·rc.3 照原判据跑）。

## §三.5 · 执行器→dsh CLI 调用链核验（CEO 追问补节·逐跳实读）

**全链形（trilc-executor.ts 头注承录形）**：OS dispatch（8714）→ `POST /internal/v1/agents/{employeeId}/message`（8710）→ daemon session-bridge → `dsh --profile headless` 进程 → 供应商 CLI 层（DS 面）。

| 跳 | 内容 | 现态（实读锚） |
|---|---|---|
| 跳 1 | OS executor 派发（`trilc-executor.ts` L55 `POST {daemonBaseUrl}/internal/v1/agents/{id}/message`·daemonBaseUrl 缺省 `http://127.0.0.1:8710`） | **已实现**（DEM-028 Q5 裁形·T2 已合入 dev·超时 300s+onAudit 对账钩子） |
| 跳 2 | 8710 端点在役（`TriRMC/src/server/app.ts` L218 `POST /internal/v1/agents/{id}/message`·寻址 sessionId/agentId/name 三级+实时注册表兜底） | **已实现在役**（M1 Phase-2 SendMessage 桥·queued→running→completed/failed 状态机） |
| 跳 3 | session-bridge spawn（`src/orchestration/session-bridge.ts`：`dsh --profile headless -n {id} "task"`·dshBin 四级解析：显式注入→env TRIRMC_DSH_BIN→实勘位 `/srv/fleet/dsh/node_modules/.bin/dsh`→PATH which） | **已实现**；**dsh bin 活体在**（实勘位 `DSH_BIN_OK`·令五回切后 DS 轨在役） |
| 跳 4 | dsh→供应商 CLI（DS 面·profile headless·受限工具集） | **已实现**（dsh 通道=今晨全链修毕·供给绿实证） |

**最小路径三步走完时此链=「已通」**——四跳现态全「已实现」且底座（8710 在役+dsh bin+DS 轨供给）今晨已活体验证；**OS 侧唯一缺口=executor adapter 一行接线（跳 1→跳 2 的 daemonBaseUrl+internalToken 配置面）**——此为最小增项（L4 注「只需 OS 侧 executor adapter 接线（一行）」承录）。

**验收锚补（CEO ④）**：起服后**真跑一发供应商调用为锚**（非仅 healthz）——`OS dispatch → 选一个 headless profile employeeId → POST message（"Reply with just OK"）→ 断言 completed+回文本非空+audit journal dispatch 事件行（task_id+daemon_task_id 双域对账锚）`——此锚过=「OS 能调到 TriRMC 的 dsh CLI」实证·入接通验收三条之外第四条。

## §四 · 结论

**影响不大→给接通最小路径（随卷呈批）**：

- **接通=三步**：①unit 化（tcos.service·照守护化正形三件套+cwd=`/srv/fleet/TriCompany`）②起服+验收锚（healthz `service:'tri-company-os'`+executors 端点正负例+audit journal 首行）③影子观察（8714 常驻·rc 面零动·观察窗随 rc.3）。
- **验收锚三条**：healthz ok/service 名正名/audit journal `os_boot` 行。
- **rc.3 影响=零**（本评估实证：五对照表全不触）——接通动作与 rc.3 判据链正交。
- **候批**：CEO 批「接通最小路径」即执行（本卷=现状盘点不预写执行方案细节·执行面候批后走 FSD/SDE 交单形）。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
