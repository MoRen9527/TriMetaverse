# TUI 与 daemon 常驻席 attach 合一收口简报

- sourceOfTruth: 本简报（CEO 2026-12-14 attach 形施工令及 origin 补笔的 FSD 实现/验证记录）
- syncMode: write-time
- lastSyncedAt: 2026-12-14T13:11:12Z（2026-12-14 21:11:12 +0800）
- 状态: READY_FOR_REVIEW；专项白盒+真实 TUI/TOS holder 活体断言 PASS
- 代码锚: TriRLC `373bf39`（base=`baaddd0`）+ TriCode `b5d6315`（base=`3927980`），均未推送

## 一、根因与实现

- 根因：手开 TUI 与 daemon `SeatSessionManager.spawnSeat` 各自持有进程/session，缺少 attach 总线，故 holder 投递与 TUI 互不可见。
- daemon 仍是唯一会话持有者：
  - `SeatSessionManager` 增加订阅、事件扇出与 transcript 回填；holder 默认 `origin=daemon`，TUI 输入显式 `origin=tui`，席回复 `origin=system` 并带 `replyTo`。
  - 会话正本仍用 agent-core SessionHistoryStore；`seat-<seat>-attach.jsonl` 仅保存 origin/replyTo 元数据，attach 时按 role+content 叠回正本，不复制第二份会话。
  - loopback WS `/internal/v1/seats/{seat}/attach`：token 首帧鉴权（与 X-Internal-Token 同值同源），attached 先回填再 live，pending+事件 id 去重。
  - HTTP history/deliver 均位于既有全局 X-Internal-Token 门后；deliver 直接复用原单飞闸，holder 既有 `/agents/{id}/message` 路径不改。
- TUI：
  - 新增 `daemon-attach` 第三后端；`--agent cos`/合同 id 先发现并预检运行中常驻席，无 token、停席、发现或预检失败均回现有自起形。
  - WS 只收事件，输入走 HTTP deliver；409 seat_busy 时保留原文、本地每秒重试并显示“席忙·排队中”，接受后才由 daemon 扇出正式 `origin=tui` 消息。
  - Holder 输入=`▎ Holder [daemon]`，本 TUI 输入=`▎ You [tui]`；席回复分别标 `Seat · 回 holder` / `Seat · 回我`。
  - TUI 退出只关闭 WS/本地重试，不调用 seat.stop，不杀席；正式 attach 后断连会明示错误，绝不静默自起第二会话。

## 二、白盒与构建

- TriRLC check/build 绿；attach+discovery+既有 seat 可靠性 **11/11**。
- TriCode check/build 绿；attach+四后端首启 **5/5**；既有 ACP/components/B10 契约 **47/47**。
- 两个新增测试文件均以**不带 `--test-force-exit`** 自然退出，未新增 CTO 刚登记的文件级挂起族。
- WS 白盒含坏 token close=4001、attached 历史、live origin、取消订阅不杀席；manager 白盒含 holder/TUI 交错、seat_busy、replyTo、sidecar 历史。

## 三、活体六项断言

1. **holder→TUI 实时可见**：先以本机 holder API，再以 TOS 现役 `tcos-dispatch --employee r-cos` 各跑一次；TOS 轮 `HOLDER_RESULT={ok:true, reply:ATTACH-TOS-HOLDER-OK}`，TUI 同轮出现 Holder 标签与输入/回复。
2. **TUI→常驻席→回 TUI**：收到 `ATTACH-TOS-HOLDER-TUI-OK`，与 holder 使用同一 r-cos pid/sessionId。
3. **退出不杀席**：每次 TUI `/exit` 后 r-cos 均 `status=running/pid=33376/sessionId=3c60212b-6931-4924-bc71-11dd66cbac7c`。
4. **重开续历史**：reopen 捕获中 Holder/You[tui]/回 holder/回我及两条回复全部仍在，sidecar+canonical 合并生效。
5. **降级零回归**：discovery 白盒覆盖无 token、停席、无 sessionId、probe 失败均返回 null；普通 daemon/acp/bod 标签与首启回归过，既有 47 案全绿。
6. **交错+来源+忙时提示**：本机 holder 与 TOS holder 两轮 `ATTACH_FLAGS` 均为 `holderLabel/tuiLabel/replyHolderLabel/replyTuiLabel/busyNotice/holderReply/tuiReply=true`、`attachError=false`；TUI 显示“席忙·排队中→已投出”。

## 四、部署/生命周期证据

- TriRLC 优雅重启：`/shutdown=200`→8711 port FREE→旧 headless pid 36100 自然退出→计划任务冷起；daemon **9264→1504**，无双 holder。
- r-cos 懒拉起后 pid=33376、parent=1504、resume sessionId 与重启前一致；holder/relay/TOS 配置未改。

## 五、提审包与债务

- TriRLC：branch=dev／tip=`373bf39`／base=`baaddd0`／diffstat=**7 files, 675 insertions(+), 38 deletions(-)**。
- TriCode：branch=dev／tip=`b5d6315`／base=`3927980`／diffstat=**7 files, 337 insertions(+), 10 deletions(-)**。
- selftest/journal=上文及本简报；两仓均未直推 dev。
- 技术债：origin sidecar 当前只增写，需后续轮转/容量策略（正本 transcript 与回填 limit=200 不受影响）；WS 客户端输入面刻意只承载小 auth 帧，分片客户端帧拒绝，TUI 输入统一走 HTTP deliver。
