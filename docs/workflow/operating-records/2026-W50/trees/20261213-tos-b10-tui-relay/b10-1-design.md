# B10-1 统一 TUI 中继设计卷（C1-C9 三域·J9 代裁定案落地·设计先行）

- **tree**: 20261213-tos-b10-tui-relay（B10-1·COS-AUTH-20261213-B1001+COO 联署 14:00:38+08）
- **date**: 2026-12-13（落卷时点 2026-12-13T14:02:15+0800·date 现查原值）
- **operator**: FSD（小全·m-fsd）
- **正身亲读**: 代裁卷 cos-ruling-j9-and-handoff-to-trimlc-20261212.md §二+评估卷 9fe57eea4（cto-cpo-tui-unify-assessment·§1.4 中继前台/§1.5 C1-C9 清单/§三 UX/§四 工作量）——设计卷=照评估卷骨架展开细节面
- **J9 裁五条照载**: ①TriCode r-ink-tui 一份自研多后端（14 席 daemon 后端·BOD 走 ACP 后端·不改造 dsh）②中继前台带鉴权（dsh 单写入/ACP resume 不回放/J7 写笔租约）③UX4/UX5 硬门+CEO 优先 ≤5s ④不与 J7 S3 同窗 ⑤bod-chat 过渡保留退役随 J7 S4

## §〇 · 架构总形（§1.4 中继前台·照载）

```
CEO 终端 ── trilc chat --bod（r-ink-tui·ACP 后端·socket 传输）
              │ dev→TOS 加密通道（与 bod-chat 同路·候件）
              ▼
TOS：BOD 中继（board 常驻进程一部分·127.0.0.1 监听·board 成员头鉴权）
              │ 唯一持有 stdio
              ▼
常驻 BOD：dsh --profile acp（单写入·会话常驻·TOS 派工同走）
```

- 单写入不破（D1）：唯一写者=常驻 dsh；TUI 消息=中继排成常驻会话一个 prompt。
- 前台语义：TUI 退出=断中继连接（UX5）·接入不复制不 fork（UX4）。
- 多客户端：多 TUI 可挂·唯一「输入租约」持有者可发 prompt/答权限——**租约与 J7 单写笔租约同一套 epoch（不另造）**。
- 不推荐两条（评估卷 §1.4 表照载）：`trilc chat --acp` 直 resume（单写入错+TUI 关闭期 BOD 不常驻违 J7 单例）——dsh web profile+Web RPC（私有协议面>ACP·r-ink-tui ACP 后端可复用）。

## §一 · TriCode C1-C9 补全设计（域=本地仓 TriCode）

| 点 | 设计面 | 锚（评估卷实锚） | 验收面 |
|---|---|---|---|
| C1 | ACP 客户端补 `session/cancel`：abort 现状=本地置 idle 进程不停——补 cancel 请求发送+进程级 abort 语义（收到 dsh ack 才置 idle） | TriCode `useAcpSession.ts:161-166` | 显式打断链（§三 Q-2）客户端端 |
| C2 | 补 `session/request_permission` 应答处理器：路由到租约持有者 UI（InteractionPrompt 组件已有）·**无租约=fail-closed 拒绝**（与 dsh 自身 unavailable 一致） | `acp-client.ts` | 权限应答链·UX 面 |
| C3 | AcpClient 传输层可插拔：`Transport` 接口抽象（stdio 现有实现保留+socket 新实现）——spawn 注入点已备·socket=WebSocket/TCP 二选候 B10-2 裁（设计面：默认 WebSocket·127.0.0.1 监听面同构） | `acp-client.ts` | C6 中继接入面 |
| C4 | TriRLC `--bod` 接入分支（§三详） | TriRLC `src/cli.ts` chat 分支 | 负路径测试（种子 resume 必报错） |
| C5 | 历史回填协议（双向）：客户端接入时先 `backfill_request`→中继返环形缓冲+只读日志段→渲染毕再 subscribe live（先回填后跟 live·UX6） | TriCode（客户端）+TOS 中继（服务端） | D2 白屏消·UX6 |
| C6 | **BOD 中继主体**（TOS 域·§二详） | TOS 面 M–L | UX4/UX5/E2 主锚 |
| C7 | 展示兜底：ACP 不给 todo/plan/标题（D3）→TodoPanel 对 `--bod` 分支隐藏+状态条显示席位名与 M-001 五要素——**UX1/UX2 对表豁免形**（ACP 缺失展示面在 BOD 侧缺失属预期差异·CPO 联署注记 2·验收列豁免不判不一致） | TriCode | UX1/UX2 豁免表 |
| C8 | ACP 帧契约测试+dsh 版本锁（§四详） | TriCode 测试+TOS 部署清单 | rc 版漂移防线 |
| C9 | 中继两级队列+入队回执+显式打断（§三详·量并入 C6） | TOS 面 | Q-1/Q-2 验收案 |

## §二 · TOS BOD 中继设计（C6·带鉴权·dsh 单写入）

### 2.1 进程形与鉴权（B1 中间件族复用）

- **宿主形**：board 侧常驻进程一部分（**非临时进程形**——TOS systemd unit 面·tcos 附属 unit 候裁形）；127.0.0.1 监听（socket 面·零外露）。
- **鉴权形=B1 中间件族复用**：`X-Internal-Token` 门（token 于请求期读 env·fail-closed 缺省全拒——TriMLC gate 形同款）+**board 成员头鉴权**（请求头 `X-Board-Member: <seat>`+签名面——B1 marker 校验 msg_id 同族·token 分席发放照 TCOS_CALLER_TOKENS 形）——零路由/缺 token=显式报错（B1 形三件套照）。
- **dsh 单写入**：中继=唯一 stdio 持有方（spawn dsh --profile acp 常驻·Restart=on-failure）——TUI/派工/权限应答全经中继排程——**ACP resume 不回放**（中继永不对 dsh 发 resume——会话=常驻进程内存态+持久日志只读面（观察）——resume 零用=D2 不回放面根除）。

### 2.2 两级队列+入队回执+显式打断（C9）

- **两级**：L0=租约持有者输入（CEO 人工面）·L1=自动件（TOS 派工）——L0 恒排 L1 前（CEO 优先·J7④）。
- **入队即回执（E2 ≤5s）**：入队响应 `{queued:true, position:N, msg_id}`——TUI 5s 内显示「排队中·前面 N 件」或「已开始」——**不静默等待**。
- **正在跑的自动件不自动打断**；CEO 显式「打断」→中继发 `session/cancel`（C1 客户端端+中继端 `session/cancel` 转发 dsh）→被打断自动件 **同 msg_id 重新入队**（journal 不丢件不双投——Q-2）。
- **验收案**：Q-1 自动件在跑时 CEO 发消息 5s 内入队回执且排全部待跑自动件前；Q-2 显式打断 cancel+同 msg_id 重入队+journal 对表。

### 2.3 历史回填+update 扇出（C5/C6 服务端）

- 环形缓冲（最近 N=200 条 update·内存）+dsh 只读观察面读持久日志（两源）——接入时 `backfill_request` 先回填再 live。
- update 扇出：dsh stdout 协议行→中继解析→广播全部挂接 TUI（只读跟随面·租约持有者面同流）。

### 2.4 J7 写笔租约接线

- 租约=J7 单写笔租约同套 epoch（**不另造**）——中继租约面=J7 epoch 的 BOD 侧持有面（acquire/renew/release 同 API 族）——TOS 派工自动件=无租约写面（L1 队列经中继排）·权限请求=路由租约持有者·无租约=fail-closed。

## §三 · TriRLC `--bod` 分支设计（C4·禁种子 resume 与 fork）

- 分支形：`trilc chat --bod`→r-ink-tui+ACP 后端+socket 传输（C3）——**负路径双禁硬门**：
  1. **禁种子 resume**：`--bod` 与 `--resume <id>` 同传=启动即报错（「BOD 分支禁种子 resume——会话属主=常驻 dsh（J9 裁②）」）·**实现面=startup 断言（非运行时静默忽略）**。
  2. **禁 `--fork-session`**：同上断言报错。
- C9 客户端面：入队回执渲染（`queued/position` 5s 内）+显式打断 UI（打断按钮→`session/cancel` 经中继）+只读跟随态标示（无租约时）。
- 零触现役：`--bod` 分支=纯加法（现有 chat 面零变·14 席 daemon 后端照旧）。

## §四 · dsh 精确锁版+契约测试先行（C8·J9 裁④）

- **锁版**：dsh `0.2.2-rc.2` 精确钉（**禁 ^/~**——TOS 部署清单形+npm/pip 锁面照 deploy-modules 形）——rc 版协议漂移防线。
- **契约测试先行**（施工前置）：ACP 帧契约测试套（session/prompt、session/cancel、session/request_permission、update 事件形四族帧·固定 fixture 断言）——**跑绿才开 C1-C7 施工**（先行形·rc 面防线）——测试位=TriCode 测试+TOS 部署清单双落。
- 版本升级姿态：dsh 升版=契约测试重跑绿+灰度面（照 claude 升级滚动形）。

## §五 · UX1-UX7 验收映射表（硬门逐条）

| UX | 面 | 设计对应 | 门禁形 |
|---|---|---|---|
| UX1 | 展示一致性 | C7 兜底+**ACP 缺失面豁免形**（CPO 注记 2·todo/plan/标题/终端视图缺失=预期差异） | 对表+豁免表 |
| UX2 | 同上（标题/状态条） | 状态条=席位名+M-001 五要素 | 同上 |
| UX3 | 渲染规范 | r-ink-tui 现有渲染面（一份自研） | jsdom 首启冒烟 |
| **UX4** | **接入不复制不 fork** | 中继前台形（零 resume 零 fork）+`--bod` 负路径双禁断言 | **硬门**·负路径测试 |
| **UX5** | **退出不杀会话** | TUI 退出=断中继连接·常驻 dsh 照旧（进程存活断言） | **硬门**·退出后 dsh 活体探 |
| UX6 | 历史保真（回填） | C5 双源回填（环形缓冲+只读日志） | 接入回填对表 |
| UX7 | 交互习惯 | 租约面/打断面/回执面 | 非作者手测 |
| J7④ E2 | 入队回执 ≤5s | C9 两级队列入队即回执 | **E2 实测**（Q-1） |

## §六 · 门禁/风险/请裁项

- **B10-4 门禁面**：UX1-UX7 逐条+UX4/UX5 重点+E2 ≤5s 实测+dsh 锁版契约测试+非作者手测+jsdom 首启+真链路案（UI 渲染门家族照守）。
- **风险**：rc 版协议漂移（§四锁版+契约先行）；中继=主要工作量（W2 4-6 人日）；7-10 人日总估（不含 bod-chat 功能对齐——候裁定向拆分控粒）。
- **请裁项（B10-2 CTO）**：①socket 传输形（WebSocket vs TCP）②中继 unit 形（tcos 附属 vs 独立 unit）③backfill N 值与只读日志格式④施工分段裁（W0/W1/W2 拆序）⑤dsh 锁版部署面归 TOS 面 BOD 派序。
- **跨域分卷**：TriCode/TriRLC=本地域卷·TOS 中继=域经 BOD 派（分卷落线防混照 B8 形）。
- **零触现役**：常驻 5/13 在役零扰（`--bod` 分支纯加法·中继=TOS 面新 unit·daemon 改码零涉——TriRLC chat 分支=纯加法分支）。

—— 小全（FSD·m-fsd·B10-1 主刀）·落卷时点=2026-12-13T14:02:15+0800（date 现查原值）
