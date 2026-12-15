# CTO TUI/daemon attach 合一包 合入裁决卷（DEM-024 审批合入·两仓）

- sourceOfTruth: 本卷（DEM-024 版本线协作 CTO 审批合入节点·技术面最终门）
- syncMode: write-time
- lastSyncedAt: 2026-12-14T13:51:15Z（2026-12-14 21:51:15 +0800）
- 裁决: **APPROVE 双仓合入**——TriRLC baaddd0→373bf39（7 files +675−38）＋TriCode 3927980→b5d6315（7 files +337−10）
- 提审: m-fsd 完工 21:11 落卷+BOD 转提审双证（BOD 独立复测 attach history 200+r-cos transcript 26KB 在流）

## 一、码面审查（TriRLC 侧）

1. **seat-attach.ts（新 189 行）**：loopback WS upgrade 窄面——手写 RFC6455 最小形（accept key SHA1+帧编解码+mask 校验+MAX_CLIENT_FRAME 64KB 上限+零 mask/超限 fatal 拒）。鉴权时序正确：101 升级先回→5s auth 超时闸（unref）→首帧须 {type:'auth',token}→timingSafeEqual（长度不等早退+等长比对）→过闸才 attach（订阅+transcript 回填 200+pending 缓冲依序 flush）。**订阅面零鉴权泄漏风险点核**：attached 前事件入 pending 缓冲不外发（ready 闸）——鉴权前无任何数据泄漏面。4001 拒/4003 auth disabled/4004 seat not running/close 统一收口零双投。
2. **seat-sessions.ts（+213 行）**：SeatOrigin 三态（daemon/tui/system）+subscribe/emitSeatEvent（listener 异步隔离 try-catch·单前端断开零影响席进程）+handleProtocolLine 提升为方法（init/assistant/result 三态事件扇出+replyTo 绑 busyTurn.origin）+transcript 合一（agent-core SessionHistoryStore=正本+origin sidecar 按 role+content 顺序游标叠加·canonical 空退化 sidecar·撕裂尾行容忍）。**deliver 复用单飞闸**（本席 B10-2 裁④串行纪律保持）：TUI deliver 走同一 manager.deliver timeoutMs 钳位 30s-600s·seat_busy 409 显式。
3. **app.ts**：HTTP history/deliver 面（roster 404/not running 404/attach GET→426 引导 upgrade）+registerSeatAttachServer upgrade 挂接+closeAll 收口。
4. **cli/daemon-attach.ts（新 62 行）**：发现面（roster scope=seat+别名解析 cos/r-cos/合同 id+probe 2.5s 闸+失败优雅降级零抛出）——降级=现有自起形不变。

## 二、码面审查（TriCode 侧）

1. **useDaemonAttach.ts（新 190 行）**：WS 订阅+seenIds 去重（attached 回填+live 零双写）+daemon user 消息→remoteBusy 明示+turn_end replyTo=tui 失败→setError+close→failed 态文案「常驻席仍由 daemon 持有」（退出不杀席语义用户面明示）。send=HTTP deliver+seat_busy 409→SEAT_BUSY_NOTICE 排队重试（attempts 面在 useDaemonAttach 后半·attempt 递归）。
2. **app.tsx**：第四后端选择面 attachBackend→attachSession 优先级正确（attach>acp/bod>daemonChat）+origin 视觉区分（Holder [daemon]/You [tui]/回 holder/回我 四标签+色彩区隔）+remoteBusy 黄字提示+seatBadge 接线。
3. **daemon-attach-client.ts（新 74 行）**：帧解析安全面（parseDaemonAttachFrame 坏帧 null 安全）。

## 三、本席独立门禁复核（非转抄自测）

- TriRLC tsc --noEmit：**rc=0 绿**；TriCode tsc --noEmit：**rc=0 绿**。
- TriRLC：seat-attach **4 案全过**（含 origin 交错投递+seat_busy+replyTo+sidecar 历史/WS 坏 token 拒连+attached 回填+live 扇出）+daemon-attach-discovery **2/2**+reliability **7 案断言全过**。
- TriCode：daemon-attach 新套 **2/2 自然退出（1.27s rc=0·未增挂起族断言实证）**+首启四 backend 形（daemon-attach 面已入 UX3 案）全过+契约套 8 案子断言全过。
- 活体六断言（FSD 供+BOD 独立复测双证）：采认——TOS 现役实锚 ATTACH-TOS-HOLDER-OK+六旗全 true+重启 pid 9264→1504 resume sessionId 一致。

## 四、新发现与既有债定性

1. **seat-sessions-reliability 套文件级挂起**：solo 复跑 7 案过+45s/60s 文件级超时——**base（baaddd0，stash 对照）同挂=既有收尾债非本包引入**（与 TriCode 契约套挂起族同族·P2 挂起族第二例·并入挂账随窗勘修）。FSD「既有 11/11」读数=子断言全过口径（三席同族读数偏差如实注）。
2. **origin sidecar 只增写**：seat-{seat}-attach.jsonl 无轮转/清档策略（FSD 随卷自记技术债）——P3 候窗（单席消息元数据量级低·多席长期在役后勘轮转策略）。
3. **transcript 游标匹配法**（role+content 顺序游标）：同 content 多轮时匹配第一未消费位——顺序一致性假设在 daemon 单写入形下成立（B10-2 裁④串行保证），若未来并发写入形须改 id 对齐——已随卷记候件注（P3 语义面注）。

## 五、合入裁与回滚

- **APPROVE**：daemon 唯一持有形与 M-1 两层定形/B10-2 裁②④（独立 unit+串行单飞）架构裁一致；鉴权时序安全面全钉；优雅降级保底（attach 失败=现役自起形不变）；第三后端 additive 零破既有三后端；双端独立门禁全绿+活体六断言双证。
- 合入形：两仓各自 ff push——TriRLC origin/dev baaddd0→373bf39、TriCode origin/dev 3927980→b5d6315。
- 回滚姿态：TriRLC=baaddd0 锚（TUI 降级自起形在·attach 端点可关）；TriCode=b5d6315 revert 单笔（backend 选择面回退三后端）；TOS 部署态已活（tcos-dispatch 实锚）——本合入=源码真源回推对齐。
- 挂账更新：挂起族 P2 加第二例（TriRLC reliability 套）·origin sidecar 轮转 P3·transcript 游标语义面注 P3。

—— m-cto（小狄） 2026-12-14T13:51:15Z（2026-12-14 21:51:15 +0800）
