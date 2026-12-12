# J3 · CPO 审核卷 · BOD→TOS→四域调度架构（已实施质量）

- 席：m-duty-cpo（CPO 小乔·sg·Opus 5.5 档）
- date 现查：2026-12-12T15:56:23+0800（D-47 原值·落卷时点）；探针读数时点 2026-12-12T15:53:34+0800
- 维度：④成本与质量杠杆（模型档位对任务质量的杠杆／四域时延对用户面体验）＋产品契约一致性（M1 名册分型／M3 关单三门验收语义／M4 BOD 成员面——已实施 vs OS 最终方案确认稿 v1.0 的落地偏差·含本席 CONFIRM 备注 b notify 词条分装）
- 材料：只读快照 `/srv/fleet/_audit/tos-20261212/TriCompany`（bare dev 8171a71）tcos-*.md 五卷＋src/os；sg 现役 TriMMC 检出（42f1040）只读；sg 只读探针；快照源码拷贝至本席 scratchpad 临时目录做静态复现（零现役触面）
- **对表基线声明（如实）**：确认稿 v1.0 原稿正身在 sg 侧未找到落盘件（全仓 grep 零命中）——本卷以本席 2026-12-11T14:53Z CONFIRM 逐节承录（COS 台账 2853＋m-duty-cos 会话原文）为对表基线；凡需原稿逐字核的项标「候原稿」，不推断补值。

---

## §一 · 审核结论（逐条·每条附实证）

### A. 产品契约一致性（确认稿 v1.0 落地偏差）

| # | 契约项（CONFIRM 节） | 结论 | 实证 |
|---|---|---|---|
| A1 | **关单三门·verifier≠executor**（④「源席验席分离纪律升格架构条款」） | **已证实缺陷**：第三门只是字符串比较，verifier 是请求体自报字段，`/v1/tasks/{id}/close` 没有任何身份鉴权，所以执行席自报 `verifier:"bod"` 就能关自己的单。M3 文档 §「关单三门」第 3 条宣称的防伪语义**在实现层不成立** | `task-lifecycle.ts:86`（`input.verifier === task.target_seat` 唯一判据）；`server.ts:165-178`（tasks 事件路由无鉴权头校验，对照 board 路由 `server.ts:130-133` 有 member token 门）；复现 R1：执行席 m-cto 自报 verifier=bod → `lifecycle=closed`。另：M3 watcher 的催办文案本身就要求执行席自己去调 TOS heartbeat/submit/close 端点（`task-supervisor.ts:108`），可见执行席能触达关单端点 |
| A2 | **七主态＋六旁路**（④「审计语义干净」） | **已证实偏差**：实现是 5 主态（dispatched/accepted/in_progress/verifying/closed）＋5 旁路（nudged/stalled/escalated/failed/parked）＋1 个声明了但永远到不了的 `submitted`。其中 `failed`/`parked` 在全 src/os 没有任何写入点，`submitted` 也从不被赋值（submit 直接跳 verifying）→ 实际在跑的只有 5 主＋3 旁。具体缺哪两个主态、哪个旁路要等原稿逐字核 | `task-lifecycle.ts:4-15`（LifecycleState 11 个值）；`task-lifecycle.ts:69`（submit→verifying）；grep `'parked'`/`'failed'` 赋值点＝零（只出现在 includes 判定里）；M3 文档 §生命周期 写的也是 5 主＋5 旁 |
| A3 | **escalated 出口**（④ 审计语义） | **风险**：escalated 是终态，没有任何回到主链或人工裁决的出口（close 要求 verifying；heartbeat/submit 对 escalated 抛错）→ 一件被升级的任务即使事后真做完了，也没法如实关单，只能永远挂着 | `task-lifecycle.ts:47,67,85`；`task-supervisor.ts:57` |
| A4 | **M1 名册分型·kind 防污染**（②） | **已证实缺陷**：live 面对没匹配上 desired 的会话一律兜底标 `kind='registry'`（只特判 probe 和 `bod`）。M4 的标题钉修复会持续生成 `<seat>-fork-<taskId>` 会话；一旦被域枚举到，就会被标成 registry 类孤儿——人格派生件被分进非人格实体类，而且噪声随派发量线性增长 | `seat-registry.ts:207`；复现 R4：`m-cos-fork-mlc-task-123` → `kind=registry`、orphan=1；M4 文档 §2「fork 标题钉」 |
| A5 | **M1 名册 r-local 面 vs M4.5 实施** | **已证实偏差**：desired 里 r-local 还是 `enabled:false`＋`r-duty-*` 句柄＋`agent-core` cli；M4.5 实际在跑的是 14 席 `r-*`（r-cos/r-cto…）trirlc chat。结果是 r-local 14 席对 M1 计数/漂移完全不可见；如果直接 enabled=true，句柄公式会算出 14 missing＋14 orphan 的假漂移 | `seat-registry.ts:126`；M4.5 文档 §1「名册 14 席注册」、§2「COS_HANDLE r-local→r-cos」；M1 文档 §漂移语义「r-local 当前 enabled=false」 |
| A6 | **「14 员工」计数**（CONFIRM 备注 a） | **通过**：employee_count 由 roster 派生＝14（含 product-manager），派生值权威生效，备注 a 闭合 | `seat-registry.ts:332`；快照 `docs/registry/employee-roster.json` employees=14 亲读 |
| A7 | **统一 BOD 面·「OS 是工具非权柄」**（①） | **已证实缺陷（治理定级候 J4）**：BoardStore 的批准规则是「任一 full 成员投 approve」即可 approved，**reject 票不参与计算**；任一 full 成员都能自己提案、自己投票、自己 resolve。bootstrap 把 CEO＋4 个域 COS 都设成 full → 单个域 COS 可以在 CEO 投反对的情况下独自把动议决成 approved；模型里也没有决议类别字段，所以 D-39「CEO 只裁三类」的保留权在数据面无从落地 | `board-store.ts:164`（`motion.votes.some(vote==='approve' && full)`）；`scripts/board-bootstrap.mjs:14-18`；复现 R2：CEO reject＋m-sg-cos approve → `verdict=approved, decided_by=m-sg-cos` |
| A8 | **决议 implementation_ref 防伪**（M4 §2） | **风险**：只校验 msg_id 在 journal 里存在，不校验该任务 `lifecycle=closed/accepted` → 决议可以引用一件 escalated 或尚在 dispatched 的任务当作「已实施」凭据 | `server.ts:151-153` |
| A9 | **BOD 成员面名册 vs M4.5** | **偏差**：r-local 成员 seat_ref 还是 `rlc-cos`（M4.5 已退役该薄席，r-local COS 现为 r-cos），且 enabled=false；`director` 类型定义了但没有任何成员——BOD「CEO 与董事意见集散」的董事面在成员模型里是空的，成员面实际等于「CEO＋COS 议事会」（概念定性归 J4） | `board-bootstrap.mjs:18`；M4.5 §2「claude 版 rlc-cos 薄席退役」；`board-store.ts` BoardMember.kind |
| A10 | **通信优先级 native-first**（③） | **风险（证据面薄）**：M4 GO 门四域四件全部 `delivered_bridge`——代码里目标是 COS 时直接走 direct_cos 桥路径，**根本不尝试 native**。所以 GO 门「四域全通」证明的是桥通，native-first 真实弹证只有 M2 的 m-local 一域（1/4） | `native-first-router.ts:79-95`（`task.target_seat === cos` 分支）；M4 文档 §3 四行 state 全为 delivered_bridge；M2 文档实弹案 m2-live-native（m-local） |
| A11 | **notify 词条分装**（CONFIRM 备注 b） | **未分装（偏差）**：快照内 tcos 五卷／src/os 里 `notify-mailbox`／`ops-alert` 词条零命中，也没有词条表。而且「notify」的现役语义已经从两义变成四义：①`POST /v1/notify`＝配置「立即拉」提示（`server.ts:15,277`）②探针契约 `escalation.notify`＝运维告警（`liveness-probes`/`three-layer-probes.contract.json`）③`trilc-executor.notifyResult`＝执行回调 ④chain-driver `notify_done` 段。退役面只有 dispatch-journal 注释和 M2 文档里一句「不是席位轮询信箱」的否定式说明，没有正向词条 | grep 实证（`mailbox|ops-alert` 仅命中 `dispatch-journal.ts:2` 与 M2 文档 §dispatch_journal） |
| A12 | **监督覆盖 r-local**（M3×M4.5 交界） | **已证实缺陷**：supervisor 的 COS_HANDLE 只有 r-hy/m-sg/m-local 三域，没有 r-local → r-local 任务的 accept_timeout／verify_overdue／escalated 催办目标是 `undefined`，监督对 r-local 静默失效（router 已加 r-local，supervisor 没跟上） | `task-supervisor.ts:27-31` vs `native-first-router.ts:21-25`；复现 R3：r-local 任务 accept 超时 → 催办 employeeId=`[null]` |

### B. 成本与质量杠杆（维度④）

| # | 项 | 结论 | 实证 |
|---|---|---|---|
| B1 | **模型档位不是契约字段** | **风险**：「Opus 5.5 档」在 M1 desired（DesiredEntity 没有 model/tier 字段）、路由表、桥参数（TriMMC session-bridge 不传 `--model`）里都没有定义，实际档位取决于拉起时的环境：sg 用户 settings `model=opus`，交互 shell 环境却是 `ANTHROPIC_MODEL=claude-sonnet-5-5`；8712 daemon 进程 env 里没有 ANTHROPIC_MODEL 键 → 桥 fork 走 settings 默认（opus），但从带该 env 的 shell 重启的席位会被静默降成 Sonnet。同一个「席」在常驻会话和桥 fork 之间可能跑不同模型 | `seat-registry.ts:19-29`（DesiredEntity 字段）；`TriMMC/src/orchestration/session-bridge.ts:117`（无 --model）；只读探针：`/home/fleet/.claude/settings.json` model="opus"、本席 shell `ANTHROPIC_MODEL=claude-sonnet-5-5`、pid 3733661（:8712）env 键名中无 ANTHROPIC_MODEL（20 键·只列键名零值面）；本会话 `/model` 回显「ANTHROPIC_MODEL is set to Sonnet 5.5 — new sessions use that」 |
| B2 | **四域档位异构但路由不感知** | **风险**：m-sg/m-local=claude（opus 默认）、r-local=GLM `glm-5.3-flash`（M4.5 §3.1）、r-hy=dsh（档位候件）。TOS 只按句柄前缀路由，没有「任务类别→档位」维度：判断／审核／验收类任务落到 flash 档的域还是 Opus 档的域，全看派单时选了哪个前缀，质量杠杆是隐式的 | M4.5 §3.1；`native-first-router.ts:28-35`（inferTargetDomain 纯前缀） |
| B3 | **成本账面断线** | **已证实缺陷**：`cost-controller.ts` 三层预算＋档位策略存在，但没有接进 dispatch 主链（server.ts/native-first-router 零引用），且模型目录已经过期（`claude-4.5`/`gpt-5.1`）；dispatch_journal 不记 model_used／tokens／时延分解 → 无法回答「一单花多少、值不值 Opus」 | `cost-controller.ts:15-35`；`server.ts` import 段（无 cost-controller）；`dispatch-journal.ts:15-40` 字段表 |
| B4 | **fork 桥的质量与成本代价** | **已证实设计缺陷（P1·架构级）**：sg/dev 桥用 `claude -p --resume <id> --fork-session` 投递——每单都会把整条席位会话重载一遍（成本随席龄增长；值席有 cacheR>40M 轮换律在案），而且活是在**一次性的 fork 里干的，常驻席的上下文里没有这件事**；后续催办也会再开新 fork，前后 fork 之间互不记得。这违反 M-004「活干在谁会话，经验上下文积累在谁」，M3 期待执行席自己发 heartbeat/submit 的前提也在 fork 形态下落空。只有 r-local（trirlc chat 常驻 stream-json）是消息落进常驻会话的 | `TriMMC/src/orchestration/session-bridge.ts:110-117`（注释自述「副本语义」）；TriMLC 254d200 `session-bridge.ts:3,77`；M4 文档 §4.1「16+ m-cos 派生件」污染事故；M4.5 §2 seat-sessions 常驻形 |
| B5 | **用户面时延** | **风险**：`POST /v1/dispatch` 同步等桥跑完整个 LLM 回合才返回（`server.ts:187-191` await routeDispatch）。M4 实测 m-sg 59.0s vs r-hy 6.8s（8.7×），m-local 44.6s、r-local 25.4s；M4.5 r-local 21.8s／r-cto 1.8s。对 BOD/CEO 面来说，「我派出去了」的确认被绑在了「对方回完话」上——确认延迟＝回复延迟。59s 的分解（隧道／fork 重载／Opus 回合）没有在 journal 里留痕，**分解读数列候件** | M4 文档 §3 时延列；M4.5 §1；`server.ts:187-191`；TriMMC 42f1040「per-message timeoutMs 长任务投递」（长任务已在撞超时） |
| B6 | **native 中继税** | **风险**：native-first 路径在每单前面插一个 COS LLM 回合，只为了让 COS 去调 SendMessage——在 Opus 档上，这是用判断档付中继费；native 失败时还要再叠一个桥回合（关键路径上两个 LLM 回合） | `native-first-router.ts:97-121` |
| B7 | **懒拉起首单冷启动** | **风险（轻）**：r-local 14 席懒拉起，首单要付 spawn 成本；M4.5 自列「12 席暖机」待办。产品面要求：冷/热时延在 BOD 面分开显示，不混成一个数 | M4.5 §2、§4 |

---

## §二 · 分级建议

| 级 | 项 | 建议 |
|---|---|---|
| **P0** | A1 关单自报 verifier | close 端点绑定验收者身份（沿用 board 的 member-token 形或 TOS 侧签发的验收凭据），verifier 从鉴权身份取，**不收请求体自报**；三门里第三门改成「鉴权身份≠target_seat」 |
| **P0（治理定级候 J4）** | A7 单席 approve 越过 CEO reject | 批准规则显式化（明确 quorum/多数/否决权），reject 票参与计算；决议加 `category` 字段，CEO 保留三类必须有 CEO approve 才能 approved；规则正文入 M4 文档 |
| P1 | A12 supervisor 缺 r-local | COS_HANDLE 改为与 router 同源（单一常量导出），防双表漂移 |
| P1 | A5/A9 名册与成员面没跟上 M4.5 | M1 desired r-local 面改为 `r-*` 句柄＋trirlc chat cli＋enabled 跟随实况；board 成员 r-local seat_ref→r-cos |
| P1 | A10 native-first 证据 1/4 | GO 门补「非 COS 目标」的四域 native 弹证各一件，桥通与 native 通分列 |
| P1 | B4 fork 桥违背上下文积累原则 | **架构级·先呈 BOD 转 CEO**：方向是让投递落进常驻会话（r-local 的常驻 stream-json 形是现成样板），fork 只做降级兜底，并在 journal 显式记 `delivery_form=fork|resident` |
| P1 | B1/B2 档位不是契约字段 | DesiredEntity.domain_targets 加 `model_tier`（judgment/balanced/fast）；拉起与桥参数显式传 model，不依赖环境默认；验收席（verifier）固定 judgment 档 |
| P1 | A3 escalated 无出口 | 补「人工裁决出口」：escalated→parked（挂候）／→in_progress（重开），出口动作需鉴权并入 journal |
| P1 | B5 同步派发 | `/v1/dispatch` 改 202＋msg_id 即回，完成态走 lifecycle 查询/SSE；BOD 面 UX 目标：确认 ≤5s（机械面），回复时延按域按档分列 |
| P2 | A2 状态集 | 删掉或接通死状态（submitted/failed/parked）；状态集与确认稿逐字对齐（候原稿） |
| P2 | A4 kind 兜底 | 未匹配会话新增 `unmanaged` 类型，`*-fork-*` 识别为 `fork_derivative`，不得兜底成 registry |
| P2 | A8 implementation_ref | 校验引用任务 `lifecycle=closed && closure.verdict=accepted` |
| P2 | A11 notify 词条 | 在 tcos 文档加词条表：notify-mailbox（退役）／ops-alert（保留）／config-pull-hint（`/v1/notify`）／exec-callback（notifyResult）——四义各给正名 |
| P2 | B3/B6 成本账面 | dispatch_journal 增 `model_used/tokens_in/tokens_out/latency_breakdown`；cost-controller 要么接线并更新模型目录，要么标退役；native 中继改机械投递或降 fast 档 |

---

## §三 · 测试案建议（含负路径·机械判据）

| 案 | 对应 | 步骤 | 机械判据 |
|---|---|---|---|
| T1 负 | A1 | 用执行席身份调 close，body 自报 verifier=bod | HTTP 4xx＋`lifecycle` 仍为 verifying；journal 无 `closed` 事件 |
| T2 正 | A1 | 用独立验收身份（非 target_seat）合法关单 | `closed`＋`closure.verifier`＝鉴权身份（不是 body 字段） |
| T3 负 | A7 | CEO reject＋COS approve，COS 调 resolve approved | 拒绝（`approval_rule_violated` 类错误码）；board_event_log 无 motion_resolved |
| T4 负 | A7 | category=CEO 保留类动议，无 CEO approve 即 resolve | 拒绝 |
| T5 负 | A12 | r-local 任务 accept 超时 | 催办目标 = r-cos（非 undefined）；journal `nudge_sent` 而不是 `nudge_failed` |
| T6 | A5 | `/v1/seats/summary` 在 r-local 14 席在线时 | r-local 计入 live；missing=0、orphan=0（不出 14+14 假漂移） |
| T7 负 | A4 | 喂入 `m-cos-fork-*` 会话 | kind≠registry；不计入 registry 类 |
| T8 | A10 | 四域各派一件非 COS 目标单 | 各域 state=delivered_native 至少一件；fallback_used=false |
| T9 | A3 | escalated 任务走人工出口 → in_progress → submit → close | 能正常闭环；出口动作鉴权＋留痕 |
| T10 负 | A8 | resolve 引用 escalated 任务做 implementation_ref | 拒绝 |
| T11 | B1 | 从带 `ANTHROPIC_MODEL=sonnet` 的环境重启一个 Opus 档席位 | 席位实际模型＝契约 model_tier（会话 init 行模型名对表） |
| T12 | B5 | POST /v1/dispatch 计时 | 响应 ≤5s 且返回 msg_id；完成态经 lifecycle 查得 |
| T13 | B4 | 桥投递后到常驻席问「刚才收到的 msg_id 是什么」 | 常驻形答得出；fork 形在 journal 标 `delivery_form=fork` |
| T14 | A11 | grep tcos 文档词条表 | 四义词条齐全、各有正名 |

---

## §四 · 简单验证读数（只读·原值）

**sg 只读探针**（2026-12-12T15:53:34+0800）：

| 端点 | HTTP | 耗时 | 摘要 |
|---|---|---|---|
| 127.0.0.1:18711/healthz | 200 | 0.298s | service=trilc·mc_link=connected·mc.totalFailures=8·lastFailureAt=2026-12-12T07:28:19.544Z |
| 127.0.0.1:18713/healthz | 200 | 0.371s | service=trimlc·mc_link=connected·activeTasks=0·queueSize=0 |
| 127.0.0.1:8710/healthz | 200 | 0.001s | service=trirmc·cron.enabled=true·jobCount=0 |
| 127.0.0.1:8712/healthz | 200 | 0.001s | service=trimc·cron.jobCount=16·consecutiveFailures=1 |
| 127.0.0.1:8708/healthz | 000（不可达） | — | 与任务书 §一「TOS 8708 sg 侧不可直达」一致 |

**快照内静态复现**（源码拷至 scratchpad，`node --experimental-transform-types`，零现役触面）：

```text
R1 forged-verifier close by executor: {"lifecycle":"closed","verifier":"bod"}
R2 CEO-reject+COS-approve resolve: {"verdict":"approved","decided_by":"m-sg-cos"}
R3 r-local accept_timeout nudge target employeeId: [null]
R4 fork-session classified: [{"h":"m-cto","kind":"persona"},{"h":"m-cos-fork-mlc-task-123","kind":"registry"}]
R4 orphan count: 1
```

**环境读数**（D-46：只列键名与模型名，零凭据值）：settings.json `model="opus"`；本席 shell `ANTHROPIC_MODEL=claude-sonnet-5-5`；:8712 daemon pid 3733661 env 20 键，键名中无 ANTHROPIC_MODEL。

**候件（如实·不推断）**：
1. TOS 侧 dispatch_journal 的 route_history 时间分解（59s 拆分：隧道／fork 重载／LLM 回合）——经 COS 转 BOD 取；
2. r-hy dsh 实际模型档位；
3. 确认稿 v1.0 原稿正身（A2 状态集逐字对表用）；
4. 每单 token 消耗读数（journal 现无此字段，需 provider 侧或 CLI 用量面）。

---

## §五 · 实施归属（sg=设计审核面·不施工）

| 项 | 施工域 | 说明 |
|---|---|---|
| A1/A3/A7/A8/A12/A2/A4/A10(代码面)/B3/B5/B6 | **TOS 面经 BOD 派**（TriCompany src/os·TOS 8708 部署） | tcos 服务端代码与 board/task 路由 |
| A5 名册 r-local 面 | TOS 面（seat-registry.ts）＋**TriRLC**（seats-rlocal.json 名册口径对齐） | 句柄/cli/enabled 三字段双端同源 |
| A9 board 成员 r-local | TOS 面（board-members 600 env／bootstrap 重签） | 成员凭据只在 TOS 侧落 |
| B4 投递落常驻 | **TriMLC＋TriMMC 同款**（session-bridge 改投递形）＋**TriRLC**（常驻形样板复用） | 架构级，先呈 BOD 转 CEO；sg 的 TriMMC 改动同样归 BOD 派工（sg 四席不施工） |
| B1/B2 档位契约化 | TOS 面（DesiredEntity.model_tier）＋**TriMLC/TriRLC/TriRMC**（拉起与桥参数显式传 model） | 四域各自施工 |
| A10 native 弹证 | TOS 面＋四域（**TriMLC/TriRLC/TriRMC**）各出一件 | 测试执行在施工域 |
| A11 词条表 | TOS 面 docs（tcos-*.md）——文档面，CAO 词条会签 | 非代码 |
| 测试案 T1–T14 | 随对应项归同一施工域执行；sg 只出案和判据 | — |

---

**落款**：m-duty-cpo（CPO 小乔）· 2026-12-12T15:56:23+0800（date 现查原值）· 只读审核零施工零改现役
