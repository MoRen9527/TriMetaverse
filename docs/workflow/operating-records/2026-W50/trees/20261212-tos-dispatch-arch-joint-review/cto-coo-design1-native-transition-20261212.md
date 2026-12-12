# J6 · 设计题1：M-SG 14 席 notify→bridge→TOS→BOD 平滑过渡（CTO 主 + COO 副 合卷）

> **过渡方案·候 CEO 批**——本卷只做设计，sg 不施工、不动现役。现役 notify/watcher 派工链在 CEO 批准前一律照旧运行。

- 令源：BOD 增补 ntf-mxk4h1aatahxb4（CEO 直令）·任务书 §六题1（0161974e0）·COS 派工经原生 SendMessage 首投
- 分工：§一 原生通道盘点+缺口、§二 TOS→m-duty-cos native-first 验收案 = CTO 小狄（主）；§三 notify/watcher 退役步骤与保留面、§四 双轨判据与回退 = COO（副，同卷续写）
- 起笔 2026-12-12T16:00:42+0800；依据：J1 卷 2104cd201、COO J2 卷 6a39f618f（P0-1）、M2/M3/M4 文档（快照 8171a71）、TriMMC `session-bridge.ts`、`seat-wake-watcher.py`、本席会话 ListAgents/SendMessage 实勘

---

## §〇 现役链路实况（基线）

| 段 | 现役形 | 证据 |
|---|---|---|
| sg 域内派工（COS→值席） | 写 TriMMC `notify-mailbox.json` → cron 每分钟跑 `seat-wake-watcher.py --once` → 对目标 tmux 会话 `send-keys` 把信文打进输入框+回车 → 标 read | watcher 头注 L1-5、L55-71；crontab `* * * * *` |
| TOS→m-sg | TOS 执行器 `m-duty-`→18712（TOS 侧隧道）→ sg 8712 `/internal/v1/agents/{id}/message` → `claude -p --resume <sid> --fork-session` 起派生副本作答 → stdout 同步回 HTTP | session-bridge.ts L110-117；J1 R-P3 |
| sg→TOS | **不通**：TOS 只听 127.0.0.1:8708，sg 没有转发 | COO J2 P0-1；J1 探针 8708 连接失败 |
| 原生通道试点 | COS→CTO 本令即走 uds 原生 SendMessage；CTO→COS 回执也走原生（msg_id edf9f5db…，送达 inbox）——**出入双向已实证** | 本席会话 15:59 发送结果 |

---

## §一 原生通道能力面 vs M2 native-first 所需语义（CTO）

**实勘**（本席会话 ListAgents，16:00 前后）：sg 13 个 peer 全部在列且可寻址（m-duty-sde/rdt/cso/cmo/cpo/cho/pm/coo/cos/cfo/cao/fsd/ste），加本席 m-duty-cto 共 14 席；寻址名=会话名，同名多行时须带 `[ref]`；行内显示 busy/idle。

| 语义 | M2/M3 需要 | 原生 SendMessage 现状 | 缺口 | 补法（设计） |
|---|---|---|---|---|
| 寻址 | handle→席位 | 会话名即地址；**只有存活会话才在列**，没有存储转发 | 目标离线即投不出（notify 信箱能留信待复工，原生不能） | 离线→`NATIVE_TARGET_NOT_LISTED`→走一次桥兜底（notify 信箱留信）；见 §二 N-1 |
| 投递语义 | delivered_native=「通道已接受，不等于已验收」 | 发送成功=进入目标会话 inbox，不等于目标 Claude 已读；busy 时排队，下一轮工具调用时取出；idle 时作为新一轮送达 | **与 M2 定义一致**，无缺口 | 直接映射 |
| busy 排队 | 不丢、不乱序 | 入队等下一轮 | 长任务席延迟不可控 | accept 时限由 M3 accept watcher 兜（15min） |
| 权限模式 | — | 收方权限模式与发方不同→信被**扣留待收方用户批准，可能过期**；同机会通过异步的 delivery notice 告知发方 | **静默失败面**：通知是异步的，派生副本可能先退出、收不到通知 | 前置条件：14 席启动配方统一同一权限模式（启动时断言）；负路径案 N-2 |
| 回执 | 结构化 `TCOS_RESULT` 最后一行 | 原生只返回发送结果+发方侧 msg_id，**没有结构化回执，也没有收方确认** | 需要由投递方（m-duty-cos 派生副本）把发送结果翻译成 TCOS_RESULT | §二 协议；TOS 侧必须先修 J1-F2（校验 msg_id） |
| reason_code | 显式失败码 | 只有工具错误文本/通知 | 需要枚举映射 | §二 reason_code 表 |
| 幂等 msg_id | 调用方给 msg_id，重放不重投 | 原生 msg_id 由发送工具逐次生成，调用方不能指定；同内容发两次=两封信 | 原生层无去重 | 硬去重留在 TOS journal（msg_id 已防重放）；信封首行带 `TCOS msg_id`，收方纪律：同 msg_id 第二封只回 duplicate、不重做（软去重，兜「原生已送达但 marker 丢失→桥兜底再投」的双投） |
| 审计 | 可回放账本 | 原生消息只在双方 transcript 里，没有独立账本 | TOS 外的 sg 域内派工无账 | TOS 发起的：journal route_history 记 `native_ref`（原生 msg_id）；COS 自发的：保留面见 §三（COO） |
| 同名冲突 | 地址唯一 | 桥起的 `--fork-session` 派生副本若也以 m-duty-cos 身份登记，会出现同名两行，其他席发送就要求消歧 | **未实证，须验收**；另 M4 待办「TriMMC session-bridge 标题钉修复」sg 未做，派生标题污染曾导致 dev 侧 resume 全败 | 前置条件 P0：TriMMC 标题钉修复先落；验收案 N-6 |

**结论**：原生通道的投递语义能直接承接 M2 的 `delivered_native`；欠缺的是**结构化回执、失败码、权限模式静默扣留、同名冲突**四项，全部可以在「m-duty-cos 派生副本代投+翻译回执」这一层补上，不需要改 claude 原生通道本身。

---

## §二 TOS→m-duty-cos native-first 实弹验收案（CTO）

### 2.1 回执怎么回到 TOS（回应 COO P0-1 请裁）

分两类回执，走两条路：

1. **投递回执（M2：delivered_native / native_failed）——同步回程，不需要 sg→TOS 通道**。TOS 调 18712 时是同步 HTTP，派生副本代投之后把 `TCOS_RESULT` 打到 stdout 最后一行，原路随 HTTP 响应回到 TOS。sg 现有拓扑就够。
2. **任务进展回执（M3：heartbeat / submit）——本席裁：过渡期用「域侧暂存 + TOS 拉取」（Y 形），不开 sg→TOS 反向隧道（X 形）**：
   - Y 形：执行席调本域 daemon 的 `/internal/v1/tasks/{msg_id}/heartbeat|submit`（token 门已在：8712=401、18711/18713=403），daemon 只落本地 outbox；TOS 通过**已有的 TOS 发起隧道**定时拉取，应用到 journal 后回写 ack 游标。
   - 不选 X 形（反向隧道把 8708 暴露到 sg 回环）的理由：J1-F1 未修之前 TOS 写入面零鉴权，开反向隧道等于让 sg 上任何进程都能伪造关单——**扩大 P0 暴露面**；Y 形保持「连接只由 TOS 发起」，不新增攻击面，代价只是拉取周期带来的延迟（建议 ≤60s，远小于 30min 心跳阈值）。
   - 席位侧契约 X/Y 同形（都调本域 daemon），所以 F1 修复后若要切换 X 形，席位零改动。
   - close 不开放给执行席：关单仍由 verifier 在 TOS 侧做（与 J1-F1 的「verifier 取鉴权身份」一起落）。

### 2.2 派生副本代投协议（sg 落地形）

TOS→18712 投给 m-duty-cos 的信封（由 TriMMC 桥拼装）：

```
[TCOS_DISPATCH msg_id=<id> target=<m-duty-x> nonce=<n>]
用原生 SendMessage 把正文投给 <m-duty-x>，正文首行保留上面这行信封。
发送成功→最后一行输出：TCOS_RESULT {"msg_id":"<id>","nonce":"<n>","status":"delivered_native","native_ref":"<SendMessage msg_id>"}
失败→最后一行输出：TCOS_RESULT {"msg_id":"<id>","nonce":"<n>","status":"native_failed","reason_code":"<见下表>"}
<正文>
```

TOS 解析时必须校验 msg_id 与 nonce 都等于本任务（J1-F2 修复项），否则按无结构化回执处理（`accepted_by_cos`）。

| reason_code | 触发 | TOS 动作 |
|---|---|---|
| `NATIVE_TARGET_NOT_LISTED` | ListAgents 里没有目标（离线/未启动） | 桥兜底一次（notify 信箱留信） |
| `NATIVE_AMBIGUOUS_NAME` | 目标同名多行 | 桥兜底一次 + 告警（同名冲突=配置缺陷） |
| `NATIVE_HELD_MODE_MISMATCH` | 收到扣留通知（权限模式不一致） | 桥兜底一次 + 告警 |
| `NATIVE_REFUSED` | 目标拒收 | 桥兜底一次 |
| `NATIVE_SEND_ERROR` | 工具报错 | 桥兜底一次 |
| `NATIVE_TIMEOUT` | 派生副本在时限内没有输出 TCOS_RESULT（由桥判定，副本不自报） | 桥兜底一次（信封同 msg_id，靠收方软去重防双投） |

目标就是 m-duty-cos 本席时：派生副本把信投给活体 m-duty-cos 会话，协议不变（验收案 A-2）。

### 2.3 前置条件（全部满足才开验收）

| # | 条件 | 判据 |
|---|---|---|
| PC-1 | TriMMC session-bridge 标题钉修复已落（M4 待办） | 派生副本标题=`m-duty-cos-fork-<taskId>`，不再继承席位标题 |
| PC-2 | 14 席启动配方权限模式统一 | 逐席断言模式一致（读启动配方/会话头），不一致数=0 |
| PC-3 | J1-F2 回执校验已修 | TC-F2 通过 |
| PC-4 | 派生副本不以 m-duty-cos 身份出现在 peer 列表 | 副本存活期间 ListAgents 中 m-duty-cos 只有一行 |

### 2.4 验收案（机器可判；执行=CEO 批准后由 BOD 派 TOS 侧发起，sg 席位只是被动收方）

| 案 | 步骤 | 通过判据 |
|---|---|---|
| A-1 正路径 | TOS `/v1/dispatch` msg_id=j6-acc-01，target=m-duty-cfo（idle） | state=`delivered_native`，fallback_used=false；route_history 恰为 `dispatch_created→native_first_requested→delivered_native`，带 native_ref；目标 transcript 60s 内出现含该 msg_id 的信封 |
| A-2 正路径（目标=COS） | target=m-duty-cos | 同 A-1；活体 COS transcript 收到信封 |
| A-3 busy 目标 | 目标正忙时投递 | delivered_native；目标在当前轮结束后处理（transcript 次序可证），不丢 |
| N-1 离线 | target=名册内但未启动的 m-duty-* 席 | `native_failed/NATIVE_TARGET_NOT_LISTED`→恰好一次桥兜底→`delivered_bridge`，fallback_used=true，notify 信箱多一封 |
| N-2 权限模式不一致 | 临时测试席以不同模式启动 | `native_failed/NATIVE_HELD_MODE_MISMATCH`（或 `NATIVE_TIMEOUT`），**不得**报 delivered_native；兜底一次 |
| N-3 伪造回执 | 目标回复里夹一行别的 msg_id 的 TCOS_RESULT | state≠delivered_native |
| N-4 重放 | 同 msg_id 再发 | `duplicate:true`，目标 transcript 中该 msg_id 信封仍只有 1 封 |
| N-5 副本超时 | 桥时限压到很短 | `NATIVE_TIMEOUT`→兜底一次；收方若收到两封同 msg_id 信，第二封只回 duplicate |
| N-6 同名冲突 | 副本存活期间列 ListAgents | m-duty-cos 只有一行；否则判 PC-4 不满足，验收中止 |
| N-7 桥也失败 | 兜底也失败（信箱不可写） | `escalated`，不循环降级（且须有 J2 R5 的出口） |
| P-1 进展回执 Y 形 | m-duty-cfo 调本域 daemon heartbeat→submit | ≤60s+拉取周期内 TOS 任务 lifecycle 变为 in_progress→verifying；30min 内不出现 stall（对应 J2 T-13） |
| P-2 Y 形负路径 | 不带 token 调本域 daemon heartbeat | 401/403，TOS 侧零变化 |

### 2.5 分阶段（与 §四 双轨判据衔接）

| 阶段 | 内容 | 可回退 |
|---|---|---|
| S0（现在·试点） | COS→值席派工走原生 SendMessage，notify/watcher 照跑并仍为权威 | 停用原生即回现役 |
| S1 | TOS→m-duty-cos native-first（§2.2 协议），满足 PC-1..4 后跑 A/N 案 | 桥兜底始终在；关掉 native-first 开关即回纯桥 |
| S2 | M3 进展回执 Y 形上线（P-1/P-2） | 拉取器停掉即回「verifier 在 TOS 代关」现状 |
| S3 | notify/watcher 退役（§三 COO） | 见 §四 |

### 2.6 原生离线存储转发替代件（R4 前置·应 COO §四 4.6 定形）

**要替代的是什么**：B（duty-consumer 落信箱）+ C（watcher 敲醒）在「目标离线」这一种情形下的作用——信先存住，席位回来后能拾取。目标在线时原生通道已经覆盖，不在本件范围。

**定形：域侧离线队列 + 席位启动拾取 + Y 形回报**

| 部件 | 形态 | 理由 |
|---|---|---|
| 存储 | 本域 daemon（sg=TriMMC）一份 append-only 离线队列：`enqueue / list?seat= / ack` 三个 internal 端点，走现有 token 门；按 msg_id 去重 | sg 席连不到 TOS（P0-1），存储必须在本域；复用已设防的 internal 面，不新增攻击面 |
| 入队 | ①TOS 发起的：m-duty-cos 派生副本发现 `NATIVE_TARGET_NOT_LISTED` 时入队，TCOS_RESULT 报 `native_failed` + `queued_offline=true` + `queue_ref`（记作那一次兜底，不再另走信箱）；②sg 域内 COS 自发的：发信脚手架同样先查 ListAgents，不在列就入队 | 两类来源共用一个存储，统一 msg_id |
| 拾取触发 | 席位**启动/续会话时**的 SessionStart hook 拉取本席未 ack 的件，注入上下文，再 ack（送达以拾取为准·D-81 d） | 离线席只能靠重启回来，启动正是唯一确定的时机；不需要 tmux send-keys，也不需要另起会话代发 |
| 回报 | ack 事件写入本域 outbox，经 §2.1 的 Y 形拉取回到 TOS，journal 记 `delivered_offline_pickup` | 与进展回执共用同一条 TOS 发起的拉取通道，不另开通道 |
| 超时 | 入队超过 24h 仍未拾取：原生通知 m-duty-cos 并在 TOS 置 escalated。**J4 B2 的 escalated 出口落地前，只告警、不置 escalated**（否则 escalated 仍是吸收态，会再造一批关不了单的件·J4 P0-2） | 防止信长期沉底 |

**依赖（硬顺序）**：J1-F1 已修（J4 B1）→ escalated 出口已落（J4 B2·J2 R5）→ §2.1 Y 形拉取（S2）→ 本件；B2 出口未落时 OF-6 不开。挂 SessionStart hook 要写 `.claude/settings.json`，属于权限/配置面，**须 CEO 直接确认**（与 D-101 hook 挂载同例）。

**验收案（R4 前置门）**

| 案 | 步骤 | 通过判据 |
|---|---|---|
| OF-1 | 目标离线时 TOS 派工 | `native_failed` + `queued_offline=true`；队列多 1 件；信箱零写入 |
| OF-2 | 该席重启 | 启动后首轮上下文里有该件（msg_id 一致）；ack 后队列未拾取数=0；TOS 在一个拉取周期+60s 内记 `delivered_offline_pickup` |
| OF-3 | 同 msg_id 再入队 | 去重，队列仍只有 1 件；席位只拾取一次 |
| OF-4 | daemon 重启时有未拾取件 | 重启后件仍在，拾取一次 |
| OF-5 | 不带 token 调 enqueue/list/ack | 401/403，队列不变 |
| OF-6 | 入队超 24h 未拾取（时限压短复现） | COS 收到原生告警；TOS 置 escalated 且可经出口恢复 |
| OF-7 | sg 域内 COS 自发、目标离线 | 走入队路径（不走信箱）；拾取同 OF-2 |

**与 R4 的关系**：OF-1..7 全过，且双轨期 L=0 连续 7 天，即满足 COO §三 3.2-1 硬约束，R4 才可执行。

---

## §三 notify/watcher 退役步骤与保留面（COO 续写）

> COO 节起笔 2026-12-12T16:01+0800；sg 实勘读数时刻 2026-12-12T07:59–08:00Z。只读，不动现役。

### 3.1 旧消费面全谱（sg 实勘）

| # | 消费面 | 读 / 写 | 驱动与节律 | 作用 | 现场读数 / 问题 |
|---|---|---|---|---|---|
| A | **TriMMC outbox**（daemon 内） | **写** `notify-outbox.json` + `notify-outbox-ledger.jsonl` | 收到 `POST /internal/v1/notify` 即写 | 跨面来信落箱（dev BOD→sg 席，以及 sg→BOD） | outbox 9.4MB、8580 件：delivered 8220 / **forwarded 309 滞留** / **pending 51**；ledger 25370 行、3.98MB，无轮转 |
| B | **TriMMC duty-consumer**（daemon 内，env 门 `TRIMC_NOTIFY_DUTY_SEATS`） | 读 outbox → **写** `notify-mailbox.json` | daemon 内定向拉取 | normal 件落入信箱即算送达；urgent 件靠 tmux display-message 弹显 | 信箱 79 封，未读 1；urgent 弹显失败的件滞留在 forwarded |
| C | **seat-wake-watcher.py** | 读信箱未读件 → tmux send-keys 敲入 14 席 → **写** `read=true` 与 `.seat-wake-state.json` | sg fleet crontab **每分钟** | 「信到即醒」 | ①正文**截断到 300 字**（L60）；②与 B **双写信箱**，都是非原子写、没有锁，可能丢更新（L108）；③停工窗硬编码为 12-10 当天，已是死码（L10-14）；④**在役 hash 已从 030 §七附记录的 7c2afe09 漂到 3f666678**（12-10 加了 v6 忙席延后，没有回填 030） |
| D | **notify-poller.sh** | 读 `notify-outbox.json` → tmux 提示 **m-duty-cos** | crontab 每分钟 | COS 新信提示 | 对 COS 而言与 C **重复唤醒**；每分钟全量解析一次 9.4MB 的 JSON |
| E | **duty-urge-patrol.py**（urge / morning / master） | **写**：`POST localhost:8710/internal/v1/notify`（target_seat=bod，target_daemon=trimlc） | crontab：每 2 小时、每天 08:05、每 30 分钟 | 催办、晨检、主控巡检 | ⚠ **sg 本机 8710 是影子 TriRMC**（pid 1110066，cwd 已删，见 J2 卷 O6）——催办信实际落进影子进程，能否到达 BOD 不可证。**退役前必须先勘定** |
| F | **hub-watch-snapshot.sh** | 只读信箱 | TriMMC cron job `hub-watch-snapshot`，每 10 分钟 | 值守快照里的信箱观测 | 纯观测面 |
| G | bod-tick-runner.mjs / lib/duty-anchor.mjs / hub-silent-detect.mjs | 读信箱（board / bod 件） | **sg 的 crontab 与 TriMMC jobs 里都没有它们的调度**，应在 dev 或 TOS 侧 | BOD 节拍副本、锚面、静默检测 | hub-silent-detect 缺省读 `D:/Code/ai/TriMLC/notify-mailbox.json`，属 dev 侧——候件 C-6 |
| H | `notify-outbox-ledger.jsonl` 的读者 | — | — | — | 在 sg 可见的脚本和仓里**零直接读者**（只有 A 在写），属于纯审计沉积 |

### 3.2 保留面（硬约束）

1. **信箱写面（B）至少保留到「原生离线存储转发」有替代为止**（承接 CTO §一：原生通道只投存活会话，目标离线时由 N-1 走桥兜底、在 notify 信箱留信待复工）。在替代件落地并验收之前，B 不得退役，信箱文件不得冻结。
2. **跨机信道（A）保留到 S1 达标为止。** 原生 SendMessage 只覆盖 sg 本机 14 席之间；dev BOD↔sg 席的跨机信件在 TOS native-first（S1）达标之前，A 是唯一现役入口。
3. **ledger（H）永久保留为审计档。** 切主后冻结为只读，按月轮转归档，不删除。
4. **观测面（F）保留。** S2 之后增加读取 TOS journal 的通道（与 Y 形拉取共用 TOS 发起的连接方向）。

### 3.3 退役顺序（对齐 CTO §2.5 的 S0–S3；每一步可切可回）

| 步 | 所在阶段 | 退役对象 | 前置判据 | 动作 | 回退 |
|---|---|---|---|---|---|
| **R0 前置勘定**（零退役） | S0 | — | — | ①勘定 E 的投递目标（改指 8712 或改走 TOS），**先确认影子 8710 归属再动**；②给 B 与 C 的信箱双写加文件锁或原子换名；③C 的正文截断改为「标题 + msg_id 指针 + 全文路径」；④030 §七附判据从四条补到五条：加 ⑤**忙席延后**（pane 出现 `esc to interrupt` 时不敲、留箱下拍重试），并回填在役 hash；⑤清账 forwarded 309 / pending 51（候件 C-8） | 各项独立：脚本 `.bak` 一换即回 |
| **R1** | S0 末 | **D notify-poller** | COS 入向原生已实证（§〇）；S0 双轨判据达标（§四 4.2） | 删 crontab 一行，脚本改名 `.retired` | 恢复那一行 crontab |
| **R2** | S1 达标后 | **B 的 urgent tmux 弹显腿** | S1 A/N 案通过；S1 双轨判据达标 | urgent 件改由 m-duty-cos 原生分发；B 只保留落箱 | env 回设，重新开启弹显 |
| **R3** | S3，且晚于 J7 S4 | **C seat-wake-watcher** | **J7 双 BOD 已到 S4**（notify/tmux 直派是 TOS 全失效时的最后兜底，J7 §81）；030 §七附三条件：①N6 SDK 常驻落地；②bridge 常驻席投递 + 唤醒腿验收过；③影子观察期对照完成。另加 S3 冷备 7 天无回退 | crontab 那一行先改为「读开关后跳过」（冷备），满 7 天再移除并归档脚本；五条判据随项进入 wake 腿 spec | 开关改回 notify，下一拍（≤1 分钟）恢复敲醒 |
| **R4** | S3，且晚于 J7 S4 | **B duty-consumer 整体** | R3 完成；J7 已到 S4；**原生离线存储转发已有替代并验收**（3.2-1 硬约束） | 取消 `TRIMC_NOTIFY_DUTY_SEATS`（env 门：未设即零行为），信箱冻结只读 | 回设 env 后 restart（遵守 restart discipline） |
| **R5** | S3，且晚于 J7 S4 | **A 面中 sg 席作为收件目标的部分** | J7 已到 S4；TOS 跨机入口稳定 ≥14 天；**S2 Y 形达标**（执行席进展能回到 TOS，闭合 J2 P0-1）；E 已改指 | outbox 拒收 target 为 m-duty-* 的信，回 410 并指引改走 TOS；ledger 冻结归档 | 撤销拒收规则 |

**与 J7 的衔接：** R1、R2 只拆重复面和唤醒腿，旧通道兜底仍在，可以早于 J7 S4；R3–R5 拆的是旧通道本身，一律晚于 J7 S4。

**顺序依据：** 先退重复面（D），再退唤醒腿（B urgent），再退兜底器（C），最后退落箱（B）与收件入口（A）。每一步退的都是「已经有替代、并且能一键回退」的那一层。

## §四 过渡期双轨判据与回退（COO 续写）

### 4.1 指标定义（全部机械可计）

| 指标 | 定义 | 数据源 |
|---|---|---|
| **N 原生投递成功率** | delivered_native ÷ (delivered_native + native_failed)，滚动 24 小时 | S1 起：TOS dispatch_journal；S0：sg 原生发送账（见 4.5） |
| **C 回执闭环率** | T=10 分钟内收到**带同一 msg_id 回执**的件数 ÷ 已发件数 | 收方回执（原生回发，首行带 `TCOS msg_id`，与 CTO §一软去重同形） |
| **L 丢信数** | 原生已发，但 T 内没有回执、notify 轨也没有送达的件数 | 两轨按 msg_id 对账 |
| **D 双轨一致率** | 两轨都可见的件数 ÷ 已发件数 | 两轨按 msg_id 对账 |
| **P95 时延** | 发出到回执的时延 95 分位 | 同上 |
| **E 进展回执到达率**（S2 起） | Y 形 heartbeat/submit 在「拉取周期 + 60s」内体现在 TOS journal 的比例 | TOS journal 对比域侧 outbox 游标 |

**统一 msg_id 是双轨的前提。** 同一封信在两轨共用一个 msg_id；收方以及 R0 改造后的 watcher 按 msg_id 去重——已经回执过的，不再敲醒。

### 4.2 各阶段门（对齐 CTO §2.5）

| 阶段 | 权威轨 | 影子轨 | 前进条件（全部满足） | 回退到 |
|---|---|---|---|---|
| **S0 试点** | notify（照旧权威） | 原生（COS→值席同封双发，收方去重） | R0 完成；连续 ≥3 个工作日且 ≥300 件：**N ≥ 99%，C ≥ 98%，L = 0**，P95 ≤ 5 分钟 | 关闭原生双发 |
| **S1 TOS native-first** | 原生（TOS→m-duty-cos 代投）+ 桥兜底 | notify（落箱，不敲醒，只对账） | CTO PC-1..4 满足、A/N 案全过；连续 ≥7 天 N ≥ 99%、C ≥ 98%、L = 0；**CTO J1-F1（TOS 写面鉴权）已修**（跨机入口经过 TOS） | 关 native-first 开关回纯桥；信箱轨恢复敲醒 |
| **S2 Y 形进展回执** | 同 S1 | 同 S1 | P-1/P-2 案全过；连续 ≥7 天 **E ≥ 99%**，stall 假红为 0（J2 T-13/T-14） | 停拉取器，回到「verifier 在 TOS 代关」 |
| **S3 notify/watcher 退役** | 原生 + TOS | 无 | 按 §三 R3–R5 各自前置逐步执行；**R3 起须 J7 双 BOD 已到 S4** | 见 4.4（R3 冷备期内一键回退） |

**切主时不依赖 M3 heartbeat 指标（S2 之前）。** 原生回执证明的是信到了通道，不是任务有了进展；Y 形上线前，heartbeat 类指标在三个域必然是假红，不能作为切主或回退判据。S2 起才用 E 指标。

### 4.3 回退触发（任一满足即回退一档）

1. **L ≥ 1**：确认一封信丢失（两轨都没有送达）
2. **N < 97%**：滚动 24 小时
3. **C < 95%**：滚动 24 小时
4. 原生通道不可用超过 10 分钟：ListAgents 缺席，或 uds 通道报错
5. 收方权限模式扣留信件 ≥1 次（CTO N-2：静默失败面）
6. TOS 桥连续 escalated ≥3 件（S1 及以后）
7. S2 起：E < 97%，或 stall 假红 ≥1 件
8. BOD 或 CEO 下令

### 4.4 回退步骤（≤1 个 cron 拍完成）

1. **一键开关**：`/srv/fleet/TriMMC/.notify-primary` 写 `notify` 或 `native`；派工方与 watcher 都读它（新增，施工域见 4.6）
2. **回退时**，watcher 只补敲「信箱未读，且没有原生回执」的件，避免重复唤醒。S0–S3 冷备期内 B 一直在写信箱（§三 3.2-1），所以回退时有数据可补
3. **回退后**：在当周运营记录里记一笔（触发项与读数），从回退到的那一档重新计时
4. **回退不撤的部分**：ledger 一直追加；统一 msg_id 保持；J7 的租约归属按 J7 自己的回退流程处理，两题互不越权

### 4.5 双轨期须先补的缺口

- **sg 本机原生通道没有账。** SendMessage 的 success 只表示进了收件方 inbox，不表示收方 Claude 已读（D-81 d 款：送达以拾取为准）。S0 对账需要发送方落一份原生发送账（msg_id、时刻、目标），收方回执须带 msg_id
- **E（duty-urge-patrol）的投递目标未定。** 不改指的话，催办会继续落进影子 8710，污染 L 和 C 的统计——R0 ① 必须先于 S0 计时

### 4.6 COO 节实施归属（补充 §五；sg 不施工）

| 条目 | 目标施工域 |
|---|---|
| R0 ①（E 改指）、影子 8710 勘定 | **TriRMC** 运维面（影子归属）+ **TriMMC** sg 宿主脚本，经 BOD 派 |
| R0 ②③④（信箱锁、正文指针化、wake 腿五条判据） | **TriMMC** sg 宿主资产，经 BOD 派；收编终态由 **TOS 面** bridge 唤醒腿承接 |
| R1–R4（crontab 下线、env 门、`.notify-primary` 开关） | **TriMMC** sg 宿主面，经 BOD 派 |
| R5（outbox 拒收 m-duty-*）、统一 msg_id | **TriMMC** + **TOS 面** |
| 原生发送账 | 与 §2.6「COS 发信脚手架先查在列、不在即入队」**并为同一件**：派工方（COS 发信脚手架，sg 宿主资产），经 BOD 派 |
| 4.1 指标采集与对账 | **TOS 面**（journal 侧）+ **TriMMC**（outbox/信箱侧） |
| 原生离线存储转发替代件（R4 前置） | **已由 CTO 定形为 §2.6**（a2fed2bec：本域 daemon 离线队列 + SessionStart hook 拾取）；施工域照 §五 CTO 行；OF-1..7 全过且 L=0 连续 7 天=满足 3.2-1。**两点衔接**：①§2.6 的「入队超 24h 置 escalated」依赖 P0-2 的 escalated 出口（J4 批次 B2）先落，否则会再造一批关不了单的件；②挂 hook 写 settings.json 须 CEO 直接确认 |

### 4.7 候件（sg 不可见）

- **C-6**：bod-tick-runner / duty-anchor / hub-silent-detect 的实际调度方与读的信箱路径
- **C-7**：影子 8710 收到的 urge 信是否被转发出去（只能在 TriRMC 侧或 BOD 侧核实，sg 不写探针）
- **C-8**：forwarded 309 件 / pending 51 件的处置口径（补投、作废还是归档）——R3 之前必须清账

——COO（m-duty-coo·J6 副）·§三§四 续写 2026-12-12；与 CTO §2.5 四阶段、J7 S4 门对齐

---

## §五 实施归属（sg 不施工·COS 回执 BOD 统一派工）

| 条目 | 目标施工域 | 要点 |
|---|---|---|
| PC-1 标题钉 | TriMMC 码面（施工位候 BOD 派定；sg 席不自施工） | 照 TriMLC/TriRLC 已落的同款修复移植 |
| §2.2 信封拼装 + 副本时限判定 | TriMMC 码面（同上） | 桥判 `NATIVE_TIMEOUT`；副本只自报其余码 |
| §2.2 TOS 侧解析（msg_id+nonce 校验、reason_code 枚举、native_ref 入 route_history） | TOS | 与 J1-F2 合单 |
| §2.1 Y 形：域侧 tasks outbox 端点 | TriMMC（sg）/ TriMLC / TriRLC 各域 daemon | 端点走现有 internal token 门 |
| §2.1 Y 形：TOS 拉取器 + ack 游标 | TOS | 拉取周期 ≤60s；与 J2 R5 escalated 出口同批 |
| PC-2 启动配方模式统一 | 候 BOD 派定（sg 宿主配置面） | — |
| A/N/P 验收执行 | TOS 侧发起（BOD 派工）；sg 席位被动收方 | CEO 批准后执行 |
| §2.6 离线队列三端点 + outbox ack 事件 | TriMMC 码面（施工位候 BOD 派定）；TriMLC/TriRLC 同形对齐 | R4 前置；依赖 S2 Y 形 |
| §2.6 SessionStart 拾取 hook | sg 宿主资产（hook 脚本）；挂载写 settings.json **须 CEO 直接确认** | 经 BOD 派 |
| §2.6 TOS 侧 `queued_offline` / `delivered_offline_pickup` 状态 | TOS | 与 Y 形拉取器同批 |
| §2.6 COS 发信脚手架查在列再入队 | sg 宿主资产（COS 发信脚手架），经 BOD 派 | 与 COO 4.6「原生发送账」同件 |
| §三/§四 | 见 COO 节 | — |

——CTO 小狄（m-duty-cto·J6 主）·§一§二§五 落卷 2026-12-12T16:01:53+0800；§三§四 候 COO 续写后合卷
