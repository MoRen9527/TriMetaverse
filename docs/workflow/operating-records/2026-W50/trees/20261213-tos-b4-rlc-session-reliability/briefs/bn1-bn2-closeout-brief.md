# B4 两件收口 brief（BN1/BN2）

- tree: 20261213-tos-b4-rlc-session-reliability
- author: FSD 小全（m-fsd）
- date: 2026-12-12T17:30:32Z（落卷时点现查原值）
- 交付锚: TriRLC **01a38ad**（sg 腿推讫 ls-remote 对表 ✓·9de5169..01a38ad 快进）+ TriCompany **d3b18d2**（sg 腿推讫对表 ✓·GitHub 腿候网窗挂账）

## BN1·TriRLC 会话可靠性四件 — done（src/orchestration/seat-sessions.ts）

| # | 件 | 机械形 | 判据 |
|---|---|---|---|
| ① | sessionId 落盘续档 | `<dataDir>/daemon/seat-sessions.json`——init 行持久化+deliver 拉起回读（内存态优先·落盘兜底 daemon 重启 Map 空形）·try/catch 零阻断坏档退化空表 | T-01 |
| ② | 单飞闸 seat_busy | deliver 在途轮未结清=显式拒 `seat_busy:<seat>`（不排队不写 stdin）——管理器层第二道·CLI 内层 busy 拒（chat-headless 现役）第一道双层形 | T-02 |
| ③ | waiter 绑定本轮 | busyTurn 单 waiter 形替代广播队列——settleTurn 幂等结清本轮+无主迟到残响忽略（串轮结构性消除） | T-03 系 |
| ④ | 超时 interrupt→kill 梯 | timer 到→stdin interrupt 帧（CLI turnAbortRef.abort 现役通道·control_request 形）→宽限 5s 仍 in-flight=kill 硬清+显式结清（CLI abort 后不保证回 result 实锚·kill 兜底必须） | T-04 系 |

**开工勘基线**（派工令要求）：TriRLC HEAD=9de5169；**工作区有他席并行在途笔**（M cli.ts 内部 token header+契约人格注入+M seat-sessions.ts 日志可见面三落点）——BN1 走 **worktree 施工**（B1 W1 先例·基底 9de5169 干净形·主检出在途笔原样零触碰）·收口后 worktree 已清（junction 断链先于 remove·PS 穿链接教训防）。

## BN2·TOS 超时梯 — done（TriCompany src/os/trilc-executor.ts）

- **TIMEOUT_LADDER 单源 export**：`cli 240s < daemon 270s < executor 285s < tos 300s`（示例形·**值面候 CTO 定形**照 COO 联署注）——层间隔 15s≥10s 竞态边防线。
- **接线**：fetch AbortSignal=executor 层 285s（原 300s）·body timeoutMs=daemon 层 270s（**原内外同 300s=T-10 违形竞态边实锚**·本笔退役）。
- **env 覆盖口**：`TCOS_TIMEOUT_CLI/DAEMON/EXECUTOR/TOS`（非法值忽略保缺省）——值面 CTO 定形后部署段 env 切。
- TriRLC 侧 cli/daemon 两层值（240/270）=TriRLC 仓部署段随批（本件 TC 仓不动 TriRLC——异仓边界照派工令）。
- tos 层=上限声明（executor signal 已保证 285s 内回·监督面 T-09 消费）。

## 自测

- **BN1 白盒** `test/seat-sessions-reliability.test.ts` **7/7 三连稳**（协议层直测 fake proc 零真 spawn：落盘值面+坏档退化/回读优先序/单飞闸 stdin 零第二笔/settleTurn 幂等+无主忽略/超时梯 interrupt 帧+kill+优雅 abort 不 kill/daemon 目录共存）——调试实录：fake proc exitCode:0 被判已退出真 spawn+kill spy 函数级跨案污染，两处 fixture 修正；grace 固定 sleep 改轮询稳形
- **TriRLC 全量 740 案零新增 fail**（4 既有=qa-json-runtime-stub dedup 族·**主检出 HEAD 同案独立归因在案**非转抄）
- **BN2 白盒** `test/os/b4-timeout-ladder.test.mjs` **4/4**（梯形数值关系/行为正=内层到点外层完整收执 X3 现役形/接线断言 daemon 提示值/env 口在位）
- **TriCompany os 全族快照 65/66**（余 1=M1 环境形既有 fail·B2/B3/G1 基线在案非本笔）·双仓 build RC=0

## 技术债务标记

1. 梯值面=示例形（240/270/285/300）候 CTO 定形——定形后部署段 env 切（码面零改动）
2. TriRLC cli/daemon 两层值（240/270）未随本批改 TriRLC 仓现役（现役 CLI --timeout-ms 300s+deliver 300s 同值竞态边仍存）——部署段随批形·本批 TC 侧已把 daemon 提示值改 270s（daemon 侧消费与否候 daemon 实现面核）·**此处为跨仓梯对齐候办**
3. 无主 result 忽略形（settleTurn busyTurn=null 时）——极端形下 CLI 主动 error（如内层 busy 拒）无 waiter 可依·现役双层闸下不可达·记录在案
4. GitHub 腿：TriRLC 01a38ad+TC d3b18d2 均经 sg 腿推讫·GitHub 腿候网窗补推（TriRLC 双 pushurl 首腿败即断拓扑实锚二次）

## next_agent

BN3 STE 门禁（deps 两件毕·已解锁：T-01..T-04 正负+T-10+双仓快照）；部署段（TriRLC daemon 8711 重启 keeper 在役+TOS 侧 J8 复用）候 BN3 绿；主测候 BOD 窗。
