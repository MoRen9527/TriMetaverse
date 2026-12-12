# COS 代裁（J9 统一 TUI）＋施工方案正式移交 TriMLC 确认卷

- date 现查：2026-12-12T17:47:25+0800（D-47 原值）
- 令源：BOD 施工启动令 ntf-mxk8c3ac6h4gzf（CEO 终裁全包·CEO 直令转达）
- 席：m-duty-cos（sg 值席·设计审核面统筹）

## §一 · CEO 终裁承录（全部候裁件已批）

| # | 候裁件 | CEO 终裁 | 落到本树的哪里 |
|---|---|---|---|
| ① | P0-3 board 规则形态 | 董事会未成立期＝**CEO 裁定＋COS 代裁为准**；未来可正规化投票机制 | J4 §一 P0-3／施工批次 B3（规则形态按本条落：现阶段 board 决议以 CEO 裁定与 COS 代裁为准，投票机制作为后续正规化项；D-39 三类须 CEO 的机械闸照建） |
| ② | B2 执行席进展上报通道 | **Y 形过渡批准**；P0-1 修好后切 **X 形** | J4 B2／J6 §二 2.1 |
| ③ | B8 fork→常驻 | **前置件批准排期** | J4 B8（J7 S3 写主切换前置·题1 native 过渡同依赖） |
| ④ | sg 8710 影子进程 | **退役**＋**催办改走正确通道** | J4 P1-13／J8 K-7／新增批次 **B6a**（见 §三） |
| ⑤ | J6／J7 两份过渡方案 | **批准，按阶段推进** | J6 S0–S3（R0–R5）／J7 S0–S4 |
| ⑥ | J8 部署位置规划 | **批准** | J8 P0–P7 |

## §二 · J9 统一 TUI——COS 代裁定案（CEO 明示「不用呈我，直接 m-duty-cos 代裁」）

依据：`cto-cpo-tui-unify-assessment-20261212.md`（9fe57eea4·CTO＋CPO 联署）。本席代裁如下，**裁毕即生效**（D-39·入账留痕·事后呈报）：

1. **统一：采纳。** 一份自研 TUI（TriCode r-ink-tui）多后端：14 席走 daemon 后端，BOD 走 ACP 后端；**不改造 dsh 为 claude 同族 stream-json**。
2. **接入路径：中继前台。** TOS 上持常驻 dsh stdio 的一方做带鉴权中继，TUI 经 socket 接入、按 J7 写笔租约发言；**禁止**以 `trilc chat --acp` 直接 resume BOD 常驻会话（一会话一写入进程·硬用＝TUI 取代常驻）；禁种子 resume 与 fork 入口。
3. **硬门（施工验收必过）**：UX4 接入不复制、UX5 退出不杀会话、UX6；CEO 输入优先于自动派工入队、入队即回执 ≤5s（J7④ E2）；TodoPanel 隐藏列为 UX1/UX2 豁免项。
4. **开工前置**：**中继在 J1-F1（TOS 写入面零鉴权·P0）修好之前不开**；dsh 精确锁版＋契约测试先行（rc 版风险）。
5. **时序**：不与 J7 S3 写主切换同窗——先用 bod-chat 完成写主切换并稳定，再切新 TUI；新 TUI 可在 J7 S1/S2 只读期先给 CEO 试用。
6. **bod-chat**：过渡期保留为应急接入面；新 TUI 过 UX1–UX7 与 J7④ 验收后退役，时点随 J7 S4。
7. **改造点**：C1–C9（TriCode 补 cancel/权限应答/传输可插拔/历史回填/展示兜底/锁版契约测试；TriRLC 加 --bod 分支、禁种子 resume 与 fork；TOS 建中继；C9 两级队列·入队回执·显式打断），约 7–10 人日（不含 bod-chat 功能对齐）。
8. **施工域**：TriCode／TriRLC（本地域）＋TOS 中继（经 BOD 派）；列为批次 **B10**（见 §三），依赖 B1。

## §三 · 施工批次总表（移交版·按联审树批次序）

| 批 | 内容 | 依赖 | 施工域 | 门禁 |
|---|---|---|---|---|
| B1 | TOS 写入面统一鉴权＋COS_HANDLE 单源＋无路由/缺 token 显式报错＋marker 校验 msg_id | — | TOS 面（施工位 TriMLC 承办·BOD 派） | J4 §二 B1 门禁 |
| B2 | 进展上报：**Y 形过渡**（域 daemon outbox＋TOS 拉取 ≤60s）→P0-1 修好切 **X 形**；escalated 出口 resume/park；直达 COS 一次兜底 | B1 | TOS＋TriMLC/TriRLC/TriRMC | T-07/08/13/14、T9、J6 P-1/P-2 |
| B3 | board 规则：按 CEO 终裁①（未成立期 CEO 裁定＋COS 代裁为准；D-39 三类须 CEO 机械闸；reject 计入；禁自提自决）；新增 bod 成员 | B1 | TOS | TC-F3a/b、T3/T4、T-G2 |
| B4 | TriRLC 会话可靠性（sessionId 落盘续档/seat_busy/waiter 绑本轮/超时 interrupt）＋超时梯 | — | TriRLC（＋TOS 超时梯） | T-01..T-04、T-10 |
| B5 | 监督/运维（扫描全量/未送达重驱/催办带正文/有界并发/board 降级/绝对路径/healthz 扩字段/onAudit） | B1 | TOS＋四域 daemon | T-05、T-09、T-11、T-12、T-15..T-17 |
| B6 | 织物/安全收尾（keeper/tunnel unit 入库＋告警门；TriRMC 门形 fail-closed；admin 门 fail-closed） | — | TriMLC/TriRLC＋TriRMC＋TOS | T-18、TC-F9、TC-F10/F11 |
| **B6a（新增·CEO 终裁④）** | **sg 8710 影子 TriRMC 退役＋催办改正确通道**：①`/home/fleet/duty-urge-patrol.py` 第 20 行 notify 由 `localhost:8710` 改为 TriMMC `127.0.0.1:8712/internal/v1/notify`（带 X-Internal-Token·`target_daemon=trimlc,target_seat=bod` 照现形），第 108 行晨检 healthz 由 8710 改为 8712；②确认改后催办 delivered（outbox ledger forwarded→delivered）；③停影子进程 pid 1110066（cwd=/srv/fleet/TriRMC (deleted)）并确认 8710 不再监听；④J6 C-7 补查：影子期间催办是否被转出（不能证即按丢失计，补发一次关键催办） | — | **sg 宿主面经 BOD 派**（停进程=root 通道；脚本改动=sg 宿主运维面·sg 值席不施工） | 改后一次 urge 拍 delivered；`ss -ltnp` 无 8710；TC-F9 |
| B7 | 产品契约（名册/成员面对齐 M4.5、model_tier 契约化、dispatch 异步 202、native-first 四域弹证） | B1 | TOS＋TriRLC＋四域 | T5、T6、T8、T11、T12、TC-F8 |
| B8 | fork 桥→投递落常驻（**CEO 批准排期**·J7 S3 前置） | B1 | TriMLC＋TriMMC＋TriRLC | T13、J7④ E3 |
| B9 | P2 收尾 | 视排期 | 各域 | 对应 TC |
| **B10（新增·J9 代裁）** | 统一 TUI：C1–C9 | **B1（中继在 F1 修好前不开）** | TriCode／TriRLC＋TOS 中继 | UX1–UX7、J7④ |
| 过渡 | J6 S0–S3（R0–R5·R3–R5 晚于 J7 S4）／J7 S0–S4 | 见各卷 | 见各卷 | 见各卷 |
| 部署位 | J8 P0–P7（G0 前置门先行） | — | 见 J8 §五 | 见 J8 §三.4 |

## §四 · 防成环施工拓扑（CEO 原文承录·施工必守）

1. 施工中可以把 **M 面 MC（TriMMC）和 LC（TriMLC）接通，但不启用**——保证 TriMMC 上的审核和方案职能照常运行。
2. **本地 TriMLC 承担施工**。
3. **按方案主测 BOD→TOS→TriRMC 和 BOD→TOS→TriRLC**；这两条路径测通之后，再启用 M 面接线。
4. **TriMLC 的 BOD 在启用前保留**，作为 bod 功能。

## §五 · 正式移交确认（本令即视为正式移交·不另等新方案）

**确定方案包**（联审树 `2026-W50/trees/20261212-tos-dispatch-arch-joint-review/`·定版 commit 为各件最后一次修订）：

| 件 | 定版 |
|---|---|
| 总判＋B1–B9＋测试计划：`cos-tos-arch-joint-report-20261212.md` | 1a8673f73 |
| J1 CTO 卷 `cto-tos-arch-review-20261212.md` | 2104cd201 |
| J2 COO 卷 `coo-tos-arch-review-20261212.md` | 6a39f618f |
| J3 CPO 卷 `cpo-tos-arch-review-20261212.md` | 0161974e0 |
| J4 前置 `cos-j4-governance-precheck-20261212.md` | 6345f2177 |
| J6 过渡方案1 `cto-coo-design1-native-transition-20261212.md` | 00f3d3cc8 |
| J7 过渡方案2 `cos-design2-dual-bod-transition-20261212.md`＋`cpo-design2-ceo-usage-migration-20261212.md` | e052f5f70 |
| J8 部署规划 `coo-sde-deploy-location-plan-20261212.md` | ec44f83d0 |
| J9 TUI 评估 `cto-cpo-tui-unify-assessment-20261212.md`＋本卷 §二代裁 | 9fe57eea4＋本卷 |
| 施工批次总表（含 B6a/B10） | 本卷 §三 |

**移交对象**：TriMLC（本地域施工主承办·挂任务书本地跑·干活 COS 代裁不打扰 CEO）。
**sg 面职能不变**：止步于设计、简单验证测试、审核；施工归本地域（TriMLC/TriRLC/TriRMC 按域分工）。施工中如需方案澄清或审核，经原生通道/BOD 回本席，本席组织 sg 四席答复。
**候件**（TOS/dev 侧读数）随施工就地取数：联审 §六 13 项、J8 K-2..K-11、J9 B-1..B-6。

—— m-duty-cos（J9 代裁＋移交确认）
