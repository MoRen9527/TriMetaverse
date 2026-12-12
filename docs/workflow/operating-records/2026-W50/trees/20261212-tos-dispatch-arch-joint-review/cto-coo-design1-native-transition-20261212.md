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

---

## §三 notify/watcher 退役步骤与保留面（COO 续写）

〔候 COO 填写：哪些旧消费面仍读 notify-outbox-ledger / notify-mailbox.json；退役步骤；保留面〕

## §四 过渡期双轨判据与回退（COO 续写）

〔候 COO 填写：双轨运行判据、切换门、回退触发与步骤〕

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
| §三/§四 | 见 COO 节 | — |

——CTO 小狄（m-duty-cto·J6 主）·§一§二§五 落卷 2026-12-12T16:01:53+0800；§三§四 候 COO 续写后合卷
