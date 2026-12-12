# J9 · BOD TUI 统一评估（CTO 主笔 + CPO 副笔 合卷）

> **候 CEO 批**——评估稿，sg 只设计不施工、不动现役。

- 令源：BOD ntf-mxk7qdikar58hj（CEO 直令）→ 值席 COS 原生派工；CTO 主笔 ①②④，CPO 副笔 ③ 并从用户面补 ②（副笔段原文=同树 `cto-cpo-tui-unify-assessment-20261212-sec-cpo.md`，本卷摘要引用，原文作合卷附件）
- 起笔 2026-12-12T17:32:32+0800
- 材料（只读）：TriRLC 快照 `/srv/fleet/_audit/tos-20261212/TriRLC`（bare dev `9de5169`）；TriCode bare `/srv/git/TriCode.git` dev `597fe7d`（r-ink-tui 实体所在）；dsh `/srv/fleet/dsh-sg`（`@deepseek-ai/dsh` 0.2.2-rc.2，含 `dsh-acp`/`dsh-acp-app` 包及 docs）；M4.5 卷；J7 两卷（COS 主卷、CPO ④卷）
- bod-chat 源码 sg 不可见=候件（第六节列明要取的读数）

---

## 结论（先讲判断）

1. **统一：是，方向成立**——统一的落点是 **TriCode r-ink-tui 一份 TUI + 多后端**（14 席走 daemon 后端，BOD 走 ACP 后端），**不是**把 dsh 改造成说 claude 同族的 stream-json/CLI 旗标。
2. **路径：「中继前台」形**——由 TOS 上持有常驻 BOD dsh 进程的那一方，把该进程的 ACP 会话复用给 TUI 客户端（带鉴权、单写入租约）；TUI 只是常驻会话的前台，不拥有会话、不另起 dsh 进程。现成的 `trilc chat --acp`（TUI 自己 spawn dsh、自己管会话）**不能直接用在 BOD 上**：dsh 一个会话只允许一个写入进程，常驻 BOD 在线时 TUI 根本 resume 不进去；硬要用，就变成「TUI 取代常驻进程」，违反 J7 常驻单例。
3. **bod-chat**：过渡期保留为应急/只读接入面，新 TUI 过 CPO UX1–UX7 + J7④ 验收后退役；退役时点跟 J7 S4 走，**不与 J7 S3 写主切换同窗**（CPO §四 同判）。
4. **工作量**：TriCode ACP 客户端补缺 S 级；中继前台 M–L 级（主要量在 TOS 侧中继）；总量约 7–10 人日（施工域 FSD 口径，未含 bod-chat 功能对齐量，因其清单是候件）。
5. **风险最高的三项**：dsh 是 rc 版且 ACP 被官方定位为「仅自动化」协议（人用的展示面缺失）；ACP resume 不回放历史（接入即白屏）；中继新增一个能写 BOD 的入口（必须在 J1-F1 鉴权修好之后才开）。

---

## §一 技术路径（CTO）

### 1.1 现状：已经铺好一半

| # | 事实 | 证据 |
|---|---|---|
| T1 | trilc chat 的 TUI 不在 TriRLC 里，在 TriCode 共享包 `r-ink-tui`（11-04 自 TriRLC 平移收编） | TriRLC `src/cli.ts:680` import `@trimetaverse/tricode/r-ink-tui/render.js`；TriCode `b0ad344` |
| T2 | r-ink-tui 已是**多后端**：`useChat`（daemon SSE）、`useAnthropicSSE`、`useAcpSession`（dsh ACP）三个 hook，后端在 `startTUI({backend})` 处选择；UI 只吃统一的 ContentBlock（`acp/session-mapping.ts` 把 ACP `session/update` 映射过来） | TriCode `src/r-ink-tui/hooks/*`、`acp/session-mapping.ts` |
| T3 | 已有 dsh 后端：`trilc chat --acp` → TUI spawn `dsh --profile acp`，自写 JSON-RPC 帧层（initialize / session/list / new / resume / prompt / close），启动时「有段 resume 最新、无段 new」，卸载即 close | TriRLC `src/cli.ts:66,123-127,516-520`；TriCode `acp/acp-client.ts`（288 行）、`hooks/useAcpSession.ts`（188 行） |
| T4 | 14 席常驻形 = `trirlc chat --headless`（agent-core 进程内 loop，claude 同族 stream-json：`system/init→assistant→result`，`--session-id/--resume/--fork-session/-n` 同族语义） | TriRLC `src/cli/chat-headless.ts` 头注 |

### 1.2 dsh 侧的硬事实（决定路径）

| # | 事实 | 证据（dsh 0.2.2-rc.2 随包文档） |
|---|---|---|
| D1 | **单写入**：一个会话同时只能有一个写句柄，另一进程 `open(id,'write')` 直接抛 `SessionAlreadyOwnedError`；只读观察者可以读 | `docs/subsystems/persistence.md:112,193` |
| D2 | ACP `session/resume` 只接受**已持久化的非活跃会话**，且**不回放历史**（只恢复日志，不重放旧 update） | `dsh-acp/README.md:68`；`dsh-acp-app/README.md:36` |
| D3 | ACP 被定位为「**仅自动化**」协议：不提供标题、todo、plan、终端视图、elicitation 等展示面；`session/load`、fork、删除都不支持；acp profile 关闭了模型生成标题 | `dsh-acp/README.md:12,32,82`；`dsh-acp-app/README.md:27` |
| D4 | ACP 支持 `session/cancel`、`session/request_permission`（一次性允许/拒绝） | `dsh-acp/README.md:72,74` |
| D5 | 能让「客户端挂到在跑进程上」的是 **web profile**（Web 持有 RPC 与流，Session-follow 适配器是 live 流唯一远端消费者），但那是 dsh 私有 Web RPC，不是 ACP | `docs/architecture.md:23,53,108` |
| D6 | ACP 走 stdio：一个 ACP 服务进程只服务 spawn 它的那一个客户端 | `dsh-acp-app/README.md:12,27` |

### 1.3 「claude 同族语义对 dsh 是否成立」逐项答

| 语义 | 对 dsh 成立？ | dsh 侧对应 | 对统一 TUI 的含义 |
|---|---|---|---|
| stream-json 双向 | **不成立** | ACP JSON-RPC（newline 帧）+ `session/update` 语义更新 | 不改 dsh；在 TUI 后端层适配（T2 已有映射层） |
| `--resume` | **部分成立** | `session/resume`，但只限非活跃会话（D2）、不回放 | BOD 常驻在线时 resume 不进去 → 必须走中继前台（1.4） |
| `--fork-session` | **不成立** | ACP 不支持 fork（D3） | 正好与 J7④「禁 fork 形入口」一致，BOD 面本来就不该有 |
| `-n` 标题 | **不成立** | acp profile 关标题（D3） | 席位名由中继层/TUI 状态条显示，不依赖 dsh 标题 |
| `--session-id` 强制新会话 | 不适用 | `session/new` 由服务端发 id | BOD 不新建会话，只接常驻那一个 |

**结论**：统一点在 **TUI 后端抽象**，不在 CLI 旗标。claude 同族语义继续只服务 14 席（T4）；BOD 走 ACP。

### 1.4 推荐路径：中继前台（满足 J7④ 接入点甲 + CPO UX4/UX5 硬门）

```
CEO 终端 ── trilc chat --bod（r-ink-tui·ACP 后端·socket 传输）
              │  经 dev→TOS 加密通道（与 bod-chat 现用接入通道同路·候件）
              ▼
TOS：BOD 中继（board 侧常驻进程的一部分；127.0.0.1 监听；board 成员头鉴权）
              │  唯一持有 stdio
              ▼
常驻 BOD：dsh --profile acp（单写入·会话常驻·TOS 派工也走它）
```

- **单写入不破**：只有常驻 dsh 进程写会话（D1）；TUI 发的消息经中继排成常驻会话的一个 prompt。
- **前台语义**：TUI 退出 = 断开中继连接，常驻会话照旧（UX5）；接入不复制、不 fork（UX4）。
- **多客户端**：同时可挂多个 TUI，**只有一个持「输入租约」**可以发 prompt/答权限，其余只读跟随；租约与 J7「单写笔租约」同一套 epoch（不另造一套）。TOS 自动派工同样经中继入队。
- **CEO 输入优先**（CPO 联署注记 1·J7④ E2）：中继队列分两级，租约持有者的输入排在所有待跑自动件之前；正在跑的自动件**不自动打断**，CEO 可显式「打断」——中继发 `session/cancel`，被打断的自动件由 TOS 以同 msg_id 重新入队（不丢件）。入队即回执：TUI 5s 内显示「排队中·前面 N 件」或「已开始」，不静默等待。
- **历史回填**（解 D2 不回放）：中继维护最近 N 条 update 的环形缓冲，并可走 dsh 只读观察面读持久日志；TUI 接入时先回填再跟 live（UX6）。
- **权限请求**（D4）：`session/request_permission` 由中继路由给租约持有者；无租约持有者时按 fail-closed 拒绝（与 dsh 自身「无人回答即 unavailable」一致）。

**不推荐的两条：**

| 方案 | 为什么不选 |
|---|---|
| 直接用 `trilc chat --acp`（TUI 拥有进程） | 常驻 BOD 在线时 resume 抛单写入错（D1/D2）；若改成「CEO 开 TUI 时常驻让位」，就成了每次接入都要租约交接 + 白屏，且 TUI 关闭期间 BOD 不常驻——违反 J7 单例常驻 |
| BOD 改跑 dsh web profile、TUI 走 Web RPC | 能挂在线进程（D5），但要为 dsh 私有 Web RPC 再写一个 TUI 后端，协议面比 ACP 大且不标准；r-ink-tui 已有 ACP 后端可复用 |

### 1.5 改造点清单

| # | 改造点 | 所在 | 量级 | 备注 |
|---|---|---|---|---|
| C1 | ACP 客户端补 `session/cancel`（现在 abort 只是本地置 idle，进程不停） | TriCode `useAcpSession.ts:161-166` | S | 14 席外的所有 dsh 用法都受益 |
| C2 | ACP 客户端补 `session/request_permission` 应答（现在没有处理器） | TriCode `acp-client.ts` | S | 接 InteractionPrompt 组件（已有） |
| C3 | AcpClient 传输层可插拔：stdio（现有）+ socket（新增） | TriCode `acp-client.ts`（spawn 已是注入点） | S | — |
| C4 | `--bod` 接入分支：socket 后端、禁种子 resume（CPO K3）、禁 `--fork-session` | TriRLC `src/cli.ts` chat 分支 | S | 负路径：对 BOD 用种子 resume 必须报错 |
| C5 | 历史回填协议（接入时先拿缓冲/只读日志再跟 live） | TriCode（客户端）+ TOS 中继（服务端） | M | 解 D2 白屏 |
| C6 | **BOD 中继**：持有常驻 dsh 的 stdio、socket 监听、board 成员头鉴权、输入租约、update 扇出、权限请求路由、TOS 派工入队 | TOS 面 | M–L | 主要工作量；与 J7 租约同批 |
| C7 | 展示面缺口兜底：ACP 不给 todo/plan/标题（D3）→ TodoPanel 对 BOD 隐藏、状态条显示席位名与 M-001 五要素 | TriCode | S | 与 bod-chat 现有展示对比后定（候件）。**UX1/UX2 对表豁免**：ACP 不提供的展示面（todo/plan/标题/终端视图）在 BOD 侧缺失属预期差异，验收对表时列为豁免项，不判不一致（CPO 联署注记 2） |
| C8 | ACP 帧契约测试 + dsh 版本锁（0.2.2-rc.2 精确钉，禁 ^） | TriCode 测试 + TOS 部署清单 | S | rc 版协议漂移防线 |
| C9 | 中继两级队列 + 入队回执 + 显式打断（见 §1.4「CEO 输入优先」）。验收案 Q-1：自动件在跑时 CEO 发消息，5s 内收到入队回执且排在全部待跑自动件之前；Q-2：CEO 显式打断，自动件被 cancel 并以同 msg_id 重新入队，journal 不丢件、不双投 | TOS 面（并入 C6） | S | 量并入 W2 |

---

## §二 与 bod-chat 的关系（CTO 技术面 + CPO 用户面）

**技术判断：统一后退役，过渡期保留为应急接入面。**

| 判断点 | 技术理由 |
|---|---|
| 长期不并行 | Python Rich 与 Ink 两套渲染栈并行演进，渲染/输入/权限交互要做两遍、验两遍；两个前台都能写 BOD，增加 J7 写面唯一性负担 |
| 过渡期保留 | 中继前台未过验收前，bod-chat 是唯一已知可用的 TOS BOD 前台；拆掉等于 J7 fallback 少一级 |
| 保留形态 | 应急发令同样走中继、受输入租约约束（若 bod-chat 现在直接写 BOD 会话或 board_event_log，过渡期须先改为经中继——取决于候件 B-2） |
| 退役条件 | 新 TUI 过 CPO UX1–UX7、J7④ E1/E2/E5/E6；并行期无回退；与 J7 S4 同窗或之后 |

**CPO 用户面（摘自副笔段 §三）**：同判——退役 bod-chat 作为 CEO 主入口，过渡期降为只读/应急；bod-chat 若有新 TUI 未覆盖的 CEO 专用功能须先补齐再退役。

---

## §三 体验一致性收益（CPO 副笔摘要）

原文见副笔段 §二。要点：G1 一套交互习惯（收益高——CEO 是唯一两边都用的人）；G2 一套渲染规范；G3 一套会话管理（前提是先解决会话归属）；G4 一份维护；G5 体验验收只建一套。**不构成收益**：派发时延（同步 HTTP+LLM 回合问题）、fork 桥问题（投递层）——统一 TUI 都不改善。验收项 UX1–UX7（其中 UX4 接入不复制、UX5 退出不杀会话、UX6 历史保真=本卷 §1.4/C4/C5 的验收锚）。

---

## §四 工作量与风险分级（CTO）

### 4.1 工作量（施工域 FSD 口径，粗估）

| 段 | 内容 | 估 |
|---|---|---|
| W0 | C1+C2+C3+C8（TriCode ACP 客户端补缺 + 契约测试） | 2 人日 |
| W1 | C4+C7（TriRLC 接入分支 + 展示兜底） | 1–1.5 人日 |
| W2 | C5+C6（TOS 中继 + 回填） | 4–6 人日 |
| W3 | 验收（UX1–UX7 + 负路径）+ bod-chat 功能对齐 | 1 人日 + 对齐量（候件 B-3 定） |
| 合计 | 不含对齐量 | **约 7–10 人日** |

### 4.2 风险

| 级 | 风险 | 缓解 |
|---|---|---|
| **高** | **R1 dsh rc 版 + ACP「仅自动化」定位**：协议与能力面可能变，展示面（todo/plan/标题）官方明确不提供（D3） | 精确锁版（C8）；ACP 帧契约测试进 CI；升级窗=契约测试全过方升；展示缺口在 TUI 侧兜底（C7） |
| **高** | **R2 新增 BOD 写入口**：中继是一个能向 BOD 发 prompt 的 socket，等于新的写面 | **J1-F1（TOS 写面鉴权）修好之前不开中继**（守 J1 §六发布姿态）；仅 127.0.0.1 监听；board 成员头鉴权（复用 S-P1 已验证的 timingSafeEqual 形）；输入租约 |
| **中** | R3 历史不回放（D2）→ 接入白屏、CEO 误判上下文丢失 | C5 回填；UX6 验收 |
| **中** | R4 单写入被绕过：有人在 TOS 上直接 `dsh --profile acp` resume BOD 会话 | dsh 自身单写入会拒（D1），这是好事；中继启动时自检会话写句柄归属；运维纪律禁直连 |
| **中** | R5 与 J7 S3 同窗切换 → 出问题分不清是写主层还是前台层 | 顺序：S3 用现役 bod-chat 完成并稳定 → 再切新 TUI（CPO §四-2） |
| **低** | R6 Ink TUI 在 CEO 终端的宽度/中文排版问题 | CPO UX3；r-ink-tui 已在 14 席用 |
| **低** | R7 TriRLC 数据根 trilc/trirlc 两目录、两本账（CPO K3/K4） | 14 席面问题，BOD 面因禁种子 resume 不受影响；并轨归 TriRLC 自身排期 |

---

## §五 与 J7④ 对齐

| J7④ 要求 | 本方案对应 |
|---|---|
| 接入点甲＝CEO 直连 TOS BOD 常驻会话 | 中继前台：TUI 接到常驻进程，不另起进程（§1.4） |
| 禁任何 fork 形入口 | ACP 本身不支持 fork（D3）；C4 对 BOD 禁 `--fork-session` 与种子 resume |
| 单写笔租约 | 输入租约复用 J7 租约 epoch，不另造 |
| E1–E10 / UX1–UX7 | 新 TUI 是承载面；UX4/UX5/UX6 是本方案技术锚 |
| 不阻塞 S3 | 新 TUI 不是 S3 前置；S3 后再切 |

---

## §六 候件（sg 不可见·经 BOD 取读数·不推断补值）

| # | 要取的读数 | 用途 |
|---|---|---|
| B-1 | bod-chat 源码位置、版本、Python 依赖 | 评估对齐量与退役影响 |
| B-2 | bod-chat 怎么接 BOD：经 8709 HTTP、直连 dsh 进程、tmux，还是直接写会话/board_event_log | 决定过渡期是否要先改为经中继（写面唯一性） |
| B-3 | bod-chat 现有功能清单（斜杠命令、动议/投票界面、历史滚动、多行输入、附件、权限确认） | W3 对齐量；C7 展示兜底范围 |
| B-4 | TOS 上常驻 BOD 的启动形：`dsh --profile` 哪个 profile、谁持有 stdio、8709 board 侧进程与 dsh 进程关系 | C6 中继挂在哪个进程上 |
| B-5 | CEO 从 dev 到 TOS 的现用接入通道（SSH 隧道/其他） | §1.4 传输路径 |
| B-6 | TOS 上 dsh 实际版本 | C8 锁版对表 |

---

## §七 实施归属（sg 不施工·COS 回执 BOD 统一派工）

| 条目 | 目标施工域 | 备注 |
|---|---|---|
| C1 C2 C3 C5（客户端侧）C7 C8（契约测试） | **TriCode**（r-ink-tui 共享包），经 BOD 派 | W0 可先行，零现役风险 |
| C4 `--bod` 接入分支 | **TriRLC**（cli），经 BOD 派 | 依赖 C3 |
| C5（服务端）C6 BOD 中继 | **TOS 面**（施工位由 BOD 指派），经 BOD 派 | **J1-F1 修好后才开**；与 J7 租约同批 |
| C8 dsh 锁版 | TOS 部署清单 | 候件 B-6 对表 |
| bod-chat 降应急/退役 | **TOS 面**，经 BOD 派 | 时点跟 J7 S4；依赖候件 B-2/B-3 |
| UX1–UX7 验收执行 | 随对应施工域；sg 只出案和判据 | — |
| 「统一与否」与路径批准 | **候 CEO 批** | 本卷是评估，不是施工件 |

**联署**：CTO 小狄（m-duty-cto·主笔 ①②④）·落卷 2026-12-12T17:33:55+0800；CPO 小乔（m-duty-cpo·副笔 ③② 用户面·副笔段 17:32:03 落卷）**联署确认**（2026-12-12T17:34:22+0800 原生回执·两条非阻断注记已并入 §1.4 与 C7/C9）。
