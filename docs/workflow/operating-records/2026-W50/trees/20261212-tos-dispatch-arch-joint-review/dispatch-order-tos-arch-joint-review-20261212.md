# dispatch-order · BOD→TOS→四域 调度架构 4 席联审任务书（已实施质量审核＋优化方案＋测试计划）

- date 现查：2026-12-12T15:45+0800（D-47 原值·开树时点）
- 令源：BOD 派工 ntf-mxk3wl5znmga57（CEO 直令转派·进度包+任务书·07:41:49Z）＋BOD 补充令 ntf-mxk42hvoxjlywd（联审边界·07:46:25Z）
- 统筹：m-duty-cos（值席·发起+分工+汇总联署+回执 BOD）
- 联审四席：m-duty-cos / m-duty-coo / m-duty-cpo / m-duty-cto（sg·Opus 5.5 档）
- 树：`2026-W50/trees/20261212-tos-dispatch-arch-joint-review/`（sg 面·树协议）

## §〇 · 硬边界（BOD 补充令·CEO 直令·最高约束）

1. **sg 四席只做设计、简单验证测试、审核**——**不出施工件、不改现役代码/路由/token/隧道**。
2. **施工归本地域 TriMLC、TriRLC 与 R 面 TriRMC**（BOD 统一派工执行）。
3. 优化方案落地时由 COS 回执 BOD，BOD 统一派工到对应域施工。
4. 所有产出件（审核报告/优化方案/测试计划）**必含「实施归属」节**：sg=设计审核面；施工=本地域（TriMLC/TriRLC）+R 面（TriRMC）——逐条标注目标施工域。
5. 重大架构变更先呈 BOD 转 CEO。

## §一 · 审核对象（已实施质量·非纸面设计复审）

统一编排链：BOD→TOS（8708 统一调度位）→四域 daemon→session-bridge→CLI headless。

- 四域：R-HY TriRMC 8710（dsh·r-duty-*）／M-SG TriMMC 8712（claude·m-duty-*）／dev TriMLC 8713（claude·m-*）／dev TriRLC 8711（trirlc chat 自研常驻·r-* 14 席）
- TOS 路由表（最长前缀优先）：r-duty-→8710 直连／r-→8711 隧道（TCOS_TOKEN_RLC）／m-duty-→18712／m-,mlc-→8713／rlc-→8711（遗留）
- 隧道织物：TOS→sg systemd 隧道×2＋dev→sg 反向 18711/18713（trilc-wake-tunnel keeper）
- 里程碑：M1 名册 desired/live／M2 原生优先路由+dispatch_journal／M3 任务监督闭环（关单三门）／M4 统一 BOD 成员面（BoardStore）／M4.5 trirlc chat --headless 常驻席位+seat-sessions+session-history

**审核材料（只读快照·sg 本地）**：
- 权威文档：`/srv/fleet/_audit/tos-20261212/TriCompany/docs/engineering/`——tcos-seat-registry-m1.md／tcos-native-router-m2.md／tcos-task-supervision-m3.md／tcos-unified-bod-m4.md／tcos-chat-headless-m45.md（快照=bare dev 8171a71·四笔 2496b8e/1e547d4/8171a71/1403fad 均∈HEAD 亲核）
- 代码面：快照 TriCompany 全仓（src/os 等）＋`/srv/fleet/TriRLC`（3d796c7/9de5169 在库）＋`/srv/fleet/TriMLC`（254d200 在库）
- 实测面（只读探针·禁写）：sg 本地 `127.0.0.1:18711`（dev TriRLC 反向隧道·healthz ok）／`127.0.0.1:18713`（dev TriMLC·healthz ok）／`127.0.0.1:8710`（trirmc·healthz ok）／`127.0.0.1:8712`（TriMMC 本域）——**TOS 8708 sg 侧不可直达**（如需 TOS 侧实测读数，列为候件经 COS 转 BOD 取）

## §二 · 分工（维度归属）

| 节点 | 席 | 审核维度 | 产出卷（落本树） |
|---|---|---|---|
| J1 | **CTO** | ①路由正确性（r-/r-duty-/rlc- 与 m-/m-duty-/mlc- 前缀族最长前缀边界案）＋③安全面（daemon token 门/board 成员鉴权/600 凭据/dispatch_journal msg_id 幂等防重放）＋④性能技术面（四域派发时延实测 vs 目标/常驻会话内存） | `cto-tos-arch-review-20261212.md` |
| J2 | **COO** | ②可靠性（懒拉起 vs 常驻权衡/崩溃 --resume 重连/watcher 阈值与 escalated 旁路态）＋⑤运维面（隧道 keeper 活性/daemon 重启恢复/TOS 单点/排障可诊断性：seat 日志/协议 tee） | `coo-tos-arch-review-20261212.md` |
| J3 | **CPO** | ④成本与质量杠杆（模型档位 Opus 5.5 对任务质量的杠杆/时延对用户面体验）＋产品契约一致性（M1 名册分型/M3 关单三门验收语义/M4 BOD 成员面——已实施 vs OS 最终方案确认稿 v1.0 落地偏差·含 notify 词条分装） | `cpo-tos-arch-review-20261212.md` |
| J4 | **COS** | 治理合规面（D-39 分权制/「OS 是工具非权柄」/BOD 纯集散面在 M4 BoardStore 与 M3 关单门中的落地）＋**汇总联署**：①4 席联署审核报告②优化方案 P0/P1/P2③测试计划（含负路径案） | `cos-tos-arch-joint-report-20261212.md` |
| J5 | **COS** | 回执 BOD（优化方案落地派工清单按施工域分装：TriMLC/TriRLC/TriRMC） | 回执信＋本树 node-status |

## §三 · 各席审核卷格式（统一）

1. **审核结论**（维度逐条：已证实缺陷 / 风险 / 通过）——**每条必引实证**（文档节号/代码 file:line/实测读数原值/commit）
2. **分级建议**（P0=阻断或安全面立即级 / P1=可靠性运维近期级 / P2=优化级）
3. **测试案建议**（每缺陷/风险≥1 案·含负路径·给出机械判据）
4. **简单验证读数**（如做：只读探针/本地快照内复现·读数原值）
5. **实施归属节**（逐条标注施工域：TriMLC / TriRLC / TriRMC / TOS 面经 BOD 派——sg=设计审核面不施工）

## §四 · 红线

- 只读：零改码零推现役仓（审核快照目录 docs 已只读化）·零动现役路由/token/隧道·零 daemon 重启
- D-46：token/凭据值零显示（只布尔/计数/sha16）
- D-47：落款与读数时刻 date 现查原值
- 「简单验证测试」限：只读探针（healthz/status 类 GET）·快照内静态复现·本地临时目录单测（零现役触面）
- 缺 TOS 侧实测读数=如实标候件·不推断补值

## §五 · 时序

- 审核+方案先行（J1/J2/J3 并行→J4 汇总→J5 回执）
- 优化实施与测试随方案经 BOD 批后由 BOD 派工本地域/R 面展开（sg 不施工）

## §六 · BOD 增补设计题×2（ntf-mxk4h1aatahxb4·CEO 直令·2026-12-12T15:58:25+0800 并入）

产出并入联审报告设计章·**标注「过渡方案·候 CEO 批」**·不动现役·sg 不施工。

**题1·M-SG 14 席 notify→bridge→TOS→BOD 平滑过渡**：①sg 域内派工/回执原生 SendMessage 化（m-duty-* 间 claude 原生通道现状盘点+缺口）②TOS→m-duty-cos native-first 实弹验收案（delivered_native/native_failed+reason_code 回执协议在 sg 落地）③notify/watcher 退役步骤与保留面（哪些旧消费面仍读 notify-outbox-ledger）④过渡期双轨判据与回退——分阶段可切可回·不破坏现役派工链。
- 分工：**J6=CTO 主**（①盘点+②验收案协议）+**COO 副**（③退役步骤+④双轨判据回退）
- 值席实锚（COS 开题时现查）：ListAgents 列 sg 13 席同机 peer 全可寻址（uds 原生通道·m-duty-cos [a14560]）；入向已实证（本联审 COO 毕报即经原生通道达 COS）；出向=本题开题起 COS 派工改走原生 SendMessage（试点）——现役 notify/watcher 链照旧不动

**题2·两个 BOD 的使用与过渡**（CEO 已定谳 BOD=TOS os-central 单例·dev 本地会话正式切换前保留）：①双 BOD 期写面唯一性（dispatch/裁决/台账销账/board_event_log 不双写·写主 vs 只读转呈）②正式切换判据（TOS BOD 达哪些验收项后 dev 本地退役）③过渡步骤与回退预案④CEO 使用面迁移（直连习惯/接入点）。
- 分工：**J7=COS 主**（①②③）+**CPO 副**（④CEO 使用面迁移）

## §七 · BOD 新任务：部署位置统一规划（ntf-mxk6vwj8bbnjtr·CEO 直令·2026-12-12T17:05:50+0800 并入）

撤回「/srv/fleet/TriCompany 即部署位」定谳（/srv/fleet/<模块>=代码仓工作区）；D-100 闸件部署位选址暂停单点施工（现状保持可用·非定稿）。
**J8=COO+SDE 主办·COS 统筹**：①部署位与代码仓目录分离方案（命名/层级规范·四域+TOS 一致可推广）②部署过程规范（bare→部署位同步链路·定版本/记录/回滚锚）③现役消费面迁移清单（D-100 hook 等直接指代码仓的点位盘点）与迁移步骤④与历史部署位（TriCompany-deploy/TriCompany-sgb-deploy）关系处理。
产出 coo-sde-deploy-location-plan-20261212.md·COO+SDE 联署·**标注候 CEO 批**·CEO 批后按域施工（TriMLC/TriRLC/TriRMC）·sg 不施工。

## §八 · BOD 新评估题：BOD TUI 统一为 trilc chat TUI（ntf-mxk7qdikar58hj·CEO 直令·2026-12-12T17:30:01+0800 并入）

评估是否把 BOD 的 TUI 统一成 trilc chat 的 TUI（一份自研 TUI 保体验）：BOD（TOS 常驻董事会控制面）=trilc chat TUI＋dsh cli；TriRLC（14 席）=trilc chat TUI＋自研 cli（trirlc chat headless 常驻形）。
维度：①技术路径（trilc chat 的 Ink TUI 与 dsh 会话面如何对接·渲染/会话管理复用可行性与改造点）②与 bod-chat（TOS 现役 Python Rich TUI）的关系（退役或保留为接入面之一）③体验一致性收益（交互习惯/渲染规范/会话管理跨 BOD 与 14 席）④工作量与风险分级。
**J9=CTO 主（①②④）＋CPO 副（③·②的用户面）·COS 统筹**。产出 cto-cpo-tui-unify-assessment-20261212.md·标注候 CEO 批·sg 只设计不施工。
材料：TriRLC 只读快照 /srv/fleet/_audit/tos-20261212/TriRLC（bare dev 9de5169·src/cli/chat-headless.ts、vendor/cc-tui、src/cli.ts 'chat' 分支；sg 工作树 /srv/fleet/TriRLC 停在 10-23 旧版勿用）；M4.5 卷 tcos-chat-headless-m45.md；dsh=/srv/fleet/dsh-sg（@deepseek-ai/dsh ^0.2.2-rc.2）；bod-chat 源码 sg 不可见=候件经 BOD 取。
