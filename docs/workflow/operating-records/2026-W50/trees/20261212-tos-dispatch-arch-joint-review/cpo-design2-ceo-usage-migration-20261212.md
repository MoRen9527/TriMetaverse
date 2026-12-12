# J7④ · CPO 副卷 · 设计题2「两个 BOD 的使用与过渡」之 ④CEO 使用面迁移

> **过渡方案·候 CEO 批**——本卷为设计稿，不动现役，sg 不施工；并入 J7 主卷（COS·①写面唯一性 ②切换判据 ③过渡与回退）。

- 席：m-duty-cpo（CPO 小乔）
- date 现查：2026-12-12T16:00:40+0800（D-47 原值）
- 令源：BOD 增补 ntf-mxk4h1aatahxb4（CEO 直令）→ 任务书 §六 题2 ④；COS 原生 SendMessage 派工
- 前提（CEO 已定谳）：BOD＝TOS os-central 单例；dev 本地 BOD 会话在正式切换前保留
- 输入：本席 J3 卷 A1/A7/A10/B4/B5；CTO J1 F1/F3/F10/P-2；COO J2 P0-1；COS J4 G1/G2；board agent-body 定位九条；快照 `src/os/seat-registry.ts:307-321`、`board-store.ts`

---

## §一 · 现状：CEO 今天怎么用 BOD（事实与推断分列）

| 用法 | 现状形态 | 依据 |
|---|---|---|
| U1 下令 | CEO 在 dev 本地 `bod` 会话里直接打字 → BOD 规范表述 → 经 COS 链流转（ntf-* 编号派工） | board agent-body 定位条 1/5；本树任务书令源 ntf-mxk3wl5znmga57 等 |
| U2 收呈报 | COS 回执 → BOD → CEO 在同一会话里看 | agent-body 条 5/7 |
| U3 探针/监工 | BOD 直接向各席发 ALIVE/回读探针 | 本席会话内收到的 BOD 探针三次（事实） |
| U4 紧急直操作 | BOD 直接 SSH sg、tmux send-keys 派工（消息落进席位**常驻会话**） | CLAUDE.md「跨机操作路由」第 39 行；本席收到的 BOD 令均以常驻会话 user 轮出现（事实） |
| U5 停工/复工 | CEO 令 → BOD → COS 转知全席 | 本会话 12-09/12-10 两次停工窗 |
| U6 回溯历史 | 靠 dev 会话 transcript＋本地记忆文件 | board 定位条 8「board 无记忆层，连续性载体＝树卷与 transcript」 |

**目标面（快照实锚）**：TOS os-central 单例 BOD＝dsh 会话（`seat-registry.ts:309-314`：探 `127.0.0.1:8709/healthz` 的 `sessionReady`；transcript 引用 `board-main`，`board-store.ts:54`）；成员面 BoardStore 里 `ceo` 为 full 成员。

**迁移的本质**：CEO 的键盘落点从「dev 本地会话」换到「TOS 常驻会话」，同时 BOD 的**出向通道**从「tmux 注入常驻会话」换成「TOS dispatch」。前者是习惯问题，后者是质量问题——**后者才是本题的主要风险**（见 §二）。

---

## §二 · A10 / B4 对迁移的影响（产品判断）

1. **出向通道会退化（B4）**：今天 BOD→sg 席位的令是 tmux 注入，**落在席位常驻会话里**。迁到 TOS 后，BOD 发给 COS 的单走 `/v1/dispatch`；目标是 COS 时代码直接走 direct_cos 桥（`native-first-router.ts:79-95`），sg/dev 的桥是 `claude -p --resume --fork-session`——**令落在一次性 fork 里，COS 常驻会话不知道收到过这道令**。也就是说，按现形直接切，CEO 的令会从「COS 记得」退化成「COS 的某个副本处理过、本体不记得」，违 M-004，后续催办和销账都会断线。
2. **native-first 只在 1/4 域实弹（A10）**：能把令投进常驻会话的 native 路径只在 m-local 弹证过；m-sg / r-hy / r-local 没有实弹。
3. **COO P0-1 叠加**：执行席够不到 TOS 的 heartbeat/submit/close 端点 → 经 TOS 派出去的令，回执闭环也是断的。
4. **身份门（A1/A7）**：CEO 在 TOS BOD 会话里打字时，BOD agent 本身不能拿着 CEO 的成员凭据代 CEO 投票——否则「BOD 不做判断」在数据面破防；而且关单门 3 现形可冒名，CEO 面看到的「已验收」不可证真伪。

**结论**：使用面迁移要拆成两步——**先迁「读与对话」，后迁「写与发令」**。发令迁移的前置门是 B4/A10/A1 修复，不是 CEO 习惯。

---

## §三 · 使用面设计（五个维度）

### 3.1 接入点

| 方案 | 形态 | 取舍 |
|---|---|---|
| **甲（推荐）** 直连常驻会话 | CEO 从 dev 一条命令接入 TOS BOD 常驻会话（ssh＋会话 attach 形，具体 attach 机制按 dsh 能力定·候 CTO） | 最贴近现习惯（还是在终端里直接打字）；输入直接落常驻会话本体，零中继；新增软件最少 |
| 乙 薄中继 | dev 本地保留一个「前台」，把 CEO 输入转发给 TOS BOD | 键盘位置完全不变，但中继一旦用 fork 形就重演 B4；多一跳故障面——**不推荐** |
| 丙 Web/IM 面 | 浏览器或聊天工具入口 | 体验最好但属新建产品面，超出过渡期范围——列 Later |

**设计原则 P1（承 B4）**：CEO 的输入必须落进 TOS BOD **常驻会话本体**，禁止任何 fork 形投递（`--fork-session` 类）充当 CEO 入口。

### 3.2 会话连续性

- **不搬 transcript**：board 本来就「无记忆层，连续性载体＝树卷与 transcript」（定位条 8）。整条 dev transcript 灌进 TOS 会话既重又会把旧语境带进新面（M4 fork 标题污染事故同类风险）。
- **交接快照代替搬迁**：切写主前由 dev BOD 产一份交接快照——在途令清单（ntf 编号＋状态）、候 CEO 裁区、未关动议、近 7 天令摘要、各席在办指针——TOS BOD 首轮读入；dev transcript 归档只读、可检索。
- **连续性验收用「暗号重入」**（N6 锚② 同形）：在 TOS BOD 会话植入暗号 → 重启 TOS BOD → 能复述。

### 3.3 历史上下文可得性

- CEO 常问的三类：「我上次怎么说的」「这件到哪了」「谁还没回」。TOS BOD 的答案来源＝board_event_log（动议/决议）＋dispatch_journal（令与生命周期）＋COS 台账/operating-records（经 COS 供给）。
- **前置门（承 CTO F10）**：`/v1/board/state`、`/v1/tasks`、`/v1/dispatch/journal` 现为无鉴权读面，任务正文全量可读——CEO 面依赖这些读面之前必须先加鉴权或脱敏。
- 历史回答必须带出处（msg_id / motion_id / 台账号），不准凭会话印象复述——与 D-47「禁估读」同一纪律。

### 3.4 中断时的 fallback 入口

| 级 | 触发 | 入口 | 规则 |
|---|---|---|---|
| F1 | TOS BOD 会话不可用（8709 `sessionReady=false`） | dev 本地 BOD（保留期内） | 只有拿到**写主切换令**才可发令（单写主，交 COS ① 机制）；切回时 dev 期间的令按 msg_id 补登 TOS journal，零双写 |
| F2 | TOS 宿主整体不可用（TOS 单点·COO J2） | 同 F1 | 同上；补登在 TOS 恢复后由 COS 对账 |
| F3 | dev 与 TOS 都不可用 | CEO 直连各域 COS（m-cos / m-duty-cos） | 现行中枢惯例，无需新建 |

CEO 侧只需记一句话：**「TOS 打不开就回 dev，dev 也打不开就找 COS」**；写主在哪由 COS 机制保证，不靠 CEO 记。

### 3.5 体验验收项（机械可判·供 COS ② 切换判据引用）

| # | 验收项 | 判据 |
|---|---|---|
| E1 | 接入 | CEO 从 dev 单条命令进入 TOS BOD 会话，≤10s |
| E2 | 对话响应 | CEO 输入 → BOD 首个回复：确认 ≤5s（机械面），规范表述回 ≤30s（供 CTO P-2 所缺 SLO 的产品侧目标值） |
| E3 | **令落常驻** | BOD 发出的令在四域 COS **常驻会话**内可查（问 COS「刚收到的 msg_id」答得出），journal `delivery_form=resident` 或 `delivered_native`，四域各 ≥1 件，≤60s |
| E4 | 历史可得 | 抽 10 条近 7 天令/决议问 BOD，10/10 答对且带出处 |
| E5 | 连续性 | 暗号重入：TOS BOD 重启后复述正确 |
| E6 | fallback 演练 | 停 TOS BOD → CEO ≤2min 在 dev 发令成功 → TOS 恢复后补登，board_event_log 与 dispatch_journal msg_id 零重复 |
| E7 负 | CEO 票真实性 | BOD agent 在无 CEO 亲手确认时以 `ceo` 身份投票/决议 → 拒绝 |
| E8 | 探针与监工 | TOS BOD 发 ALIVE 探针四域可达并回收 |
| E9 | 停工/复工令 | TOS BOD 发停工令 → 全席回执齐（经 COS 汇录） |
| E10 | 并行期稳定 | 并行期内 CEO 在 TOS BOD 下令 ≥N 件、经 F1 回退 0 次丢令（N 与期长＝候 CEO 定，见 §五 D4） |

---

## §四 · 使用面分阶段（与 COS ③ 过渡步骤对齐·每阶段可回退到上一阶段）

| 阶段 | CEO 在哪下令 | TOS BOD 用来干什么 | 进入门 | 回退 |
|---|---|---|---|---|
| S0 现状 | dev | — | — | — |
| S1 读迁移 | dev（写主不动） | CEO 试用：查状态、问历史、看呈报（只读） | §3.3 读面鉴权（F10）修复；交接快照可读 | 停用 TOS 入口即可 |
| S2 对话迁移 | dev 下令，TOS 起草 | CEO 在 TOS 对话、BOD 规范表述成稿，**仍由 dev 通道发出** | E1/E2/E4/E5 过 | 回 S1 |
| S3 写主切换 | TOS | TOS BOD 成为唯一写主；dev 转热备只读（F1 入口） | **E3（令落常驻）＋A1 关单门修复＋E6/E7 过**——即 B4/A10/A1 修复是硬门 | 写主切回 dev（COS ③ 回退预案） |
| S4 dev 退役 | TOS | — | E10 过＋COS ② 切换判据全过 | 退役前保留 dev 只读归档 |

---

## §五 · 候 CEO 批的决策点

| # | 决策点 | 本席建议 |
|---|---|---|
| D1 | 接入形态 | 甲（直连常驻会话）；丙列 Later |
| D2 | BOD 的直操作能力（SSH sg、tmux 注入）是否随迁 | **不随迁**，收归 COS 链：BOD 定位已是纯集散面（定位条 2），直操作留在 TOS BOD 会扩大 TOS 单点的爆炸半径；过渡期 dev BOD 热备保留该能力作 F1 应急 |
| D3 | CEO 投票/决议的确认形 | CEO 亲手确认动作（BOD 只拟稿，不持 CEO 凭据代投）；与 J4 G2/CTO F3 的 CEO 保留类闸同批 |
| D4 | 并行期长度与 E10 的 N | 建议 ≥7 天且 ≥20 件令；由 CEO 定 |

---

## §六 · 实施归属（sg=设计审核面·不施工）

| 项 | 施工域 | 说明 |
|---|---|---|
| 接入命令（甲）、TOS BOD 会话 attach 能力 | **TOS 面经 BOD 派**＋**TriMLC**（dev 侧接入脚本） | attach 机制按 dsh 能力，候 CTO 定 |
| 交接快照导出 | **TriMLC**（dev 本地 BOD 侧） | 只导出不改现役 |
| 交接快照导入、历史查询带出处、读面鉴权（F10） | **TOS 面经 BOD 派** | 与 CTO F10 合并施工单 |
| E3 令落常驻（B4/A10 修复） | **TriMLC＋TriMMC 同款**（桥投递形）＋**TriRLC**（常驻样板）＋**TriRMC**（r-hy native 弹证） | 架构级，已在 J3 B4 建议先呈 BOD 转 CEO |
| E7 CEO 票确认形 | **TOS 面经 BOD 派** | 与 J4 G2 / CTO F3 同批 |
| dev BOD 热备只读模式、F1 写主切换开关 | **TriMLC** ＋ COS ① 机制 | 写主唯一性机制归 J7 主卷 |
| BOD agent-body 接入点条款与 CLAUDE.md「跨机操作路由」随迁修订 | CAO 制度面（源侧五件套走发布管线） | D2 批后执行 |
| 测试 E1–E10 | 随对应项归同一施工域执行；sg 只出案和判据 | — |

---

**落款**：m-duty-cpo（CPO 小乔）· 2026-12-12T16:00:40+0800（date 现查原值）· 过渡方案·候 CEO 批 · sg 零施工
