# BOD→TOS→TriRMC/TriRLC 全链梳理卷（四步走第 1+2 步产物）

- 日期：2026-12-14 09:4x
- 令源：CEO 直令「不走验收树，先梳理实现原理/架构/代码地图，再定位 IPD/fade-001/fade-008 位置与实现程度，再完善优化方案，再测试验收」
- 承办：BOD（CEO 通道直接实勘——三仓本地活体+TOS/河源 ssh 实探+文档真源核读）
- 定性：认知梳理卷·非验收树·非施工件；第 3 步（完善优化方案）在本卷 §六 草案层，候 CEO 过目后展开
- **勘正批注（2026-12-15 TD-024 CEO 统一批随批·BOD 归口）**：本卷域名代指原用机器名派生键（r-hy/r-local/m-sg/m-local）——按 CEO 2026-12-15 标准命名口径勘正为 rmc/rlc/mmc/mlc（§一 跳2 已改·码面现值至 TD-024 P2 落地前仍旧键·读面别名兼容）；跳 1 补 BOD 位三形勘正（CEO 21:24 令）。

---

## 一、全链实现原理（一步一步·五跳）

### 跳 1：BOD（CEO 直连会话）
- 形态：claude 宿主会话（会议机制·非人格 agent），派工令=结构化信（target_seat/message/msg_id）。
- **勘正（CEO 2026-12-15 21:24 令·BOD 位三形）**：TOS 上 BOD=**自研 TUI+DSH**（7×24 在线·随时接入·接入灵活——**未来统一使用形**）；现 claude 宿主会话（TriMLC 侧）=**暂时 BOD 位**（过渡形）。本卷跳 1 以下以过渡形为现势叙述·目标形=TOS BOD。
- 入口：HTTP POST TOS 8708 `/internal/v1/dispatch`（或 board 形 close 面），鉴权头 `x-tos-caller`（caller 表 bod/dev/trimmc/trirlc 四键；bod 借 dev 键形）。**勘正（TD-024 D3 批·2026-12-15）**：caller 表目标形=派单权 5 席键（ceo/m-duty-cos/r-duty-cos/r-cos/m-cos）+**dev 键退役**+bod 转形预留（董事会成立前 bod 动作视为 CEO·成立后=董事会决议）——随 D3 P2 落地切换·落地前现势仍 bod 借 dev 键过渡；daemon 表同步改 4 域键（mmc/mlc/rmc/rlc）。本句叙述面归 BOD·代码修改面归 CTO/FSD（P3 归口分工）。

### 跳 2：TOS 8708（tcos.service·TriCompany/src/os/server.ts）
- 机位：39.108.232.105（TOS·star-city），监听 127.0.0.1 回环，前置由本机 keeper 反向隧道（bod-tcos-tunnel-dev·-R 8713/8711 双腿）与各域直连。
- 鉴权三族：`x-tos-caller/-token`（caller 表）·`x-daemon-id/-token`（TCOS_DAEMON_TOKENS 四键 trirmc/trimmc/r-local/trirlc）·`x-board-member/-token`（board close 形）。
- 派工核：`dispatch-proxy.ts` 收 DispatchRequest→`inferTargetDomain()` 前缀路由（**r-duty-\*→rmc / r-\*→rlc / m-duty-\*→mmc / m-\*→mlc**——此函数=FADE-008 §3 四面路由矩阵的代码正身；**勘正 2026-12-15 TD-024 批**：原记 r-hy/r-local/m-sg/m-local=修复前码面现值·按 CEO 标准域名口径勘正·代码面随 TD-024 P2 落标准键+旧键别名兼容〔r-hy↔rmc·r-local↔rlc·m-sg↔mmc·m-local↔mlc〕）→`dispatch-journal.ts` 记账→HTTP 转投目标域 daemon。
- 投递核：`native-first-router.ts`（M2 形：native-first domain-COS ingress + one explicit bridge fallback）——席存在性校验（SeatDirectory·G1 ghost-a-fix 注入缝·refresh-then-recheck）→`TCOS_ROUTE` 信封投席→席回 `TCOS_RESULT` marker→`task-lifecycle.markDelivered()` 销账。
- 在役实锚：今晨 healthz 全绿（routes_loaded/auth caller+daemon 双真/board ok）；route-restart 后 dispatch 复通（escalated→delivered_bridge 翻转）。
- 周边模块：seat-registry（席注册）·employee-registry/scheduler（员工注册/调度）·task-lifecycle/task-supervisor（任务生命周期/监督）·pickup-governance（拾取治理）·cost-controller（成本护栏）·audit-journal（审计）·cron-adapter（cron 适配）·trilc-executor（R 面执行形态）·board-store（board 鉴权 store）。

### 跳 3：域 daemon 四台（双域×服务/本地）
| daemon | 机位·端口 | 仓 | 角色 |
| --- | --- | --- | --- |
| TriRMC | 河源 R-HY·8710 | /srv/fleet/TriRMC（独立仓·src/index.ts） | R 面服务域：agent-loop/cron（周迁移 job 9c81c7ec）/fade001 自演化/policy-gate/task-controller/node-bridge/域内 os 子层（src/os/） |
| TriRLC | 本机·8711 | D:/Code/ai/TriRLC（src/index.ts 入口） | R 面本地域：CC-equivalent tools 注册族·server/app（8711 HTTP）·runtime/daemon·v2 TUI 引擎·bin `trirlc` |
| TriMMC | sg M-SG·8712 | /srv/fleet/TriMMC | M 面服务域（外网检索/打包作业·seat-wake-watcher） |
| TriMLC | 本机·8713 | D:/Code/ai/TriMLC | M 面本地域（notify-mailbox/巡检/cron） |

### 跳 4：session-bridge→常驻席
- native 形态：daemon 直投常驻席（claude 会话·seat-wake）——树二 t2 勘形对象，现役 dispatched 形态走 bridge fallback（delivered_bridge）。
- 席收 `TCOS_ROUTE` 信封→执行→树卷落盘→`TCOS_RESULT` 回执。

### 跳 5：树协议收口
- 任务书挂周平面（operating-records/<week>/）→face 路由→自动拾取（服务域全自动/本地域值守）→拆树（charter-id:tree-id=1:n）→节点收口（node-status.jsonl）→台账销账→C 面沉淀（FADE-006 标准配方+FADE-008 段链合同）。

---

## 二、架构设计要点

1. **双域四机+中央编排**：M/R 两域×服务/本地四 daemon，TOS 8708 唯一中央入口（回环监听·路由表驱动）。
2. **三形态鉴权分层**：caller（谁在派）/daemon（哪台域机）/board（close 面）三族 token 各自独立，哈希对表纪律管理。
3. **native-first+单一显式回退**：投递形态 native 优先，bridge 只留一条显式 fallback——形态可观测（dispatch journal status: native/bridge/escalated）。
4. **树协议=执行层标准**：任务书→树→节点收口三层结构，charter-id 回指、拾取三校验、拆树权=执行域/复核权=COO。
5. **治理内置**：cost-controller（成本护栏）/audit-journal（审计）/pickup-governance（拾取治理）随链在位，非旁挂。

---

## 三、代码地图（仓×关键路径）

### TOS（TriCompany 仓·/srv/fleet/TriCompany dist）
- `src/os/server.ts` — 8708 服务入口
- `src/os/dispatch-proxy.ts` — 派工代理（inferTargetDomain 路由矩阵）
- `src/os/native-first-router.ts` — 投递形态核（native-first+bridge fallback）
- `src/os/dispatch-journal.ts` / `task-lifecycle.ts` — 派工记账/销账
- `src/os/seat-registry.ts` / `cos-handles.ts` — 席注册/信封
- `src/os/pickup-governance.ts` / `task-supervisor.ts` / `task-lifecycle.ts` — 拾取治理/任务监督
- `src/os/cost-controller.ts` / `audit-journal.ts` / `cron-adapter.ts` / `trilc-executor.ts` / `board-store.ts`

### TriRMC（河源 8710·独立仓）
- `src/index.ts` — daemon 入口（dist/src/index.js）
- `src/os/` — 域内 os 子层（与 TOS 同构子集：dispatch-proxy/capability-router/employee-registry/trilc-executor…）
- `src/fade001/` — **自演化 loop 十段链正身**：charter_generator/charter_adopt/charter_fingerprint（任务书链）·build_agent/build_assertions（构建断言）·chain_runner/round_runner/chain_marker（链驱动）·**ipd_bridge.ts（IPD 接驳桥）**
- `src/cron/` — 周迁移 job 9c81c7ec（周日 23:50 北京·weekly_plane_shift）
- `src/agent-loop/` `src/policy-gate/` `src/task-controller/` `src/node-bridge/` `src/comm/`

### TriRLC（本机 8711）
- `src/index.ts` — 入口（tools 注册+skills 装载+daemon 启动）
- `src/server/app.ts` — 8711 HTTP 面
- `src/v2/` — **B10 统一 TUI 引擎**：tui.ts（界面）·engine.ts/passes.ts（渲染管线）·seats.ts（席位）·tickets.ts（票据）·store.ts/receipts.ts（状态/回执）·lock.ts/policy.ts
- `src/cli/` — chat-headless.ts（headless 形）
- `src/daemon/` — 生命周期（schtasks/systemd/launchd/watchdog）
- `bin` — `trirlc`/`trilc`→dist/cli.js（CEO 令：TriRLC 保留 chat·cli 名 trirlc chat）

### TriMLC（本机 8713）/ TriMMC（sg 8712）
- TriMLC：notify-mailbox.json（信箱正位）·cron·FADE-HOST-ACTIVATION.md
- TriMMC：席组+seat-wake-watcher（外网派工唤醒腿机械化）

### 文档真源
- `TriMetaverse/docs/execution/fade-008-governance-loop.md`（LG-079 v3·2026-10-15）
- `TriCompany/docs/engineering/fade-registry.md`（v2.2·FADE-001 拆分回窄+FADE-012 立）
- `TriCompany/docs/workflow/ipd-company-baseline-checklist.md`（IPD 三层基线导航）
- `TriCompany/docs/workflow/ipd-first-real-approval-backfill-001.md`（首件实批卷）
- `TriCompany/docs/training/fade-001/`（教程族 v2.4.0 四标准文档形）

---

## 四、IPD / FADE-001 / FADE-008 位置与实现程度

### FADE-008（治理闭环标准化实例）——位置：**日常派工的执行合同**
- 是什么：CEO 治理闭环（裁决→台账→COS 筛→任务书→挂平面→face 路由→树执行→销账→C 面沉淀）的标准化，PACE 四段（Plan 铸计划/Attach 挂平面/Commission 侦测派工/Echo 执行回声）。
- 在链路中的位置：**§3 四面路由矩阵=TOS dispatch 路由合同**（↔代码 inferTargetDomain 一一对位）；拾取三校验/拆树权=树协议规则正身。
- 实现程度：**合同成文（LG-079 v3）+运行面分段在役**——TOS dispatch+树协议每日实证（树二 6 分钟全毕即活例）；待验收点=四段各自完整证据链采集（E 段回声的台账销账自动化深度）。

### FADE-001（周工作平面迁移实例+自演化 loop）——位置：**周平面翻周+其自我进化机制**
- 本体：cron 9c81c7ec（河源周日 23:50 北京·weekly_plane_shift 五段链）；执行点 2026-10-18 令改形（TriRMC）。
- 补课件：agent plan（fade-001-plane-shift-agent-plan.md·在办树逐一点名/台账随迁核验）+考卷 FADE-001-paper-plane-shift.json 1.1-draft（T7 在办树随迁 20/T8 台账对表 15/T9 新周实质非空 10）。
- 自演化 loop：TriRMC/src/fade001/ 十段链（charter→round→轮末七席联审 A/B 双对象→improvements 六字段→charter 更新→呈 CEO 批→点火）——round_runner 实跑 48/48·S7 debug→test 门槛 95 已落码（TriRMC 0800121）·现役 run=r51-first-20261130·W48 真实弧线在案。
- 治理件：standing ruling DP-030（2026-12-14 落位·round_scope=shift-W51 起常设授权·15 轮）——14 连败治理断档解。
- 实现程度：**码面十段链全落+loop 实跑多轮；周迁移本体 W51 手工补迁毕，自然周自动验证候 W6 12-20 第 15 试**。
- 名目勘注：registry 现行版 FADE-001=周迁移域（2026-11-12 拆分回窄·维护域拆出 FADE-012）；「fade001 自演化」=服务该实例的演进 loop（ten-stage techplan·CTO 2026-11-13）。

### IPD（集成产品开发）——位置：**进化成果→公司制度的沉淀管道**
- 三层基线（ipd-company-baseline-checklist v1.0.0）：
  - A 层主真源：integrated-product-development-flow.md（阶段/gate/merge hook/回写原则）+ipd-long-term-contract-solidification-list（联审收口清单）
  - B 层执行真源：`TriCompany/runtime/cognition/ipd_case_engine.py`（DST-01~06 stable contract：templateFields 三件套/真实 evidence 底线/Coding 后禁 docs 假完成/packageHash+signatureChain+release 四组/manual-ceo-signoff 保留/simulated wallet 签名）+chief_of_staff_ipd_case_validation.py
  - C 层联审输入面：proving-ground 已验证能力→可审批对象
- 首件实批：backfill-001 **已完成闭合**（2026-07-03·CPO/CTO through-pass merge+runtime 双写+operating record 同步；PLATFORM-001 case 验证通过）。
- 与 fade001 的代码桥：`TriRMC/src/fade001/ipd_bridge.ts`（fe2-4·FSD 施工）——R3 点火门（无变更证据拒点火：base≠head+closeout_ready+ceo_approved 三条件）·R4 五链闭环（advance→dispatch→fade 十段→回执→advance）·R6 journal 单源断言；约束=**禁改十段链正身，只接不改**。
- 实现程度：**制度+引擎+首件全毕**；现役深度=IPD case 在日常产品开发中的触发频度与 TOS dispatch 的业务面串联待盘点（ipd_bridge 码面已备）。

### 三件套关系一句话
**008 管日常怎么派活，001 管周平面怎么翻周+怎么自我进化，IPD 管进化成果怎么沉淀为公司制度**——三者为嵌套管道：fade001 loop 改进 FADE-001→ipd_bridge→IPD 基线回写；FADE-008 是这一切日常运行的派工合同。

---

## 五、现役健康读数（2026-12-14 晨实探）

- TOS 8708 healthz 全绿：routes_loaded/auth caller+daemon 双真/board ok/supervisor 正常扫（uptime 3.8h）。
- dispatch 形态：route-restart 后 delivered_bridge 翻转（escalated 根因细勘线仍候 COO/CTO·非阻断）。
- 周迁移：W51 手工补迁毕（正参 pass·carry-over 到位）；standing ruling 在位。
- fade001 loop：r51-first run 在役·round_runner 48/48 基线在案。
- 河源灾备：互信+首备+每日 04:00 timer（keep 7）在役。
- B10 TUI：B10-4 门禁 PASS·CEO 实用验收段进行中（trirlc chat+bot-chat 实测）。

---

## 六、优化方案草案（第 3 步候选方向·候 CEO 圈选后展开）

| # | 方向 | 内容 | 成本 |
| --- | --- | --- | --- |
| O1 | dispatch 可观测闭环 | escalated 根因细勘收线+dispatch journal 状态族自动巡检（native/bridge/escalated 三态日报） | 低 |
| O2 | fade001 r52 点火 | r51 收口→R3 点火门证据链齐备（base/head/closeout/CEO 批）→r52 点火；standing ruling 已在位 | 中 |
| O3 | IPD↔TOS 业务串联 | IPD case 从 TOS 派工触发的端到端验证（ipd_bridge 已备·业务面首例实走） | 中 |
| O4 | FADE-008 段链证据自动采集 | PACE 四段证据链自动出题/自动评分（考卷机制接 dispatch journal） | 中高 |
| O5 | 河源 bare git 级流转 | sg→河源 key 面勘后修，文件级流转升 git 级（灾备完整性） | 低 |
| O6 | TOS 鉴权身份表语义重铸（TD-024 D3） | 三表键按员工/域/收口三视角立身份：caller=派单权 5 席键（ceo〔来自 bod〕/m-duty-cos〔mmc〕/r-duty-cos〔rmc〕/r-cos〔rlc〕/m-cos〔mlc〕）·daemon=4 域键 mmc/mlc/rmc/rlc（并 D1）·board=ceo+四域 COS；dev 键舍弃（git 仓不进产品/代码概念）；bod 身份转形预留（董事会成立前=bod 动作视为 CEO·成立后=董事会决议）+TriMLC 侧 bod 暂态→未来统一 TOS 设 bod；中继已备 ceo 键先例（relay-server.ts L7） | 中 |

> O6 增补注（2026-12-15 21:12 CEO 直令·RDT 执笔转录）：原设计鉴权身份表语义缺陷补报 TD-024（D3 段）；细节与四阶段并入见 `rdt-two-plane-four-domain-naming-defect-plan-20261215.md` §二 D3/§四 增补行。

---

## 七、第 4 步（测试与验收）候排

候 CEO 圈选优化方向后，按圈选面出测试方案+验收锚（不走验收树·直接卷面验收），顺序建议：先 O1/O5 低成本项热身，再 O2/O3 中成本项，O4 最后。
