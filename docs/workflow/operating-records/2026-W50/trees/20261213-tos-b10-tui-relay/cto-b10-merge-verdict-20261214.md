# CTO B10 TOS 端到端修复包 合入裁决卷（DEM-024 审批合入）

- sourceOfTruth: 本卷（DEM-024 版本线协作 CTO 审批合入节点·技术面最终门）
- syncMode: write-time
- lastSyncedAt: 2026-12-14T12:05:26Z（2026-12-14 20:05:26 +0800）
- 裁决: **APPROVE 合入**——提审包 TriCode dev tip=3927980 base=56d8f5d（含前序 b9a8bf3/f02f38f 两笔）
- 提审双证: m-fsd 直提审 + BOD 转提审（BOD 验收 PASS·独立复测 TOS relay 健康+本机 wrapper hash 一致）

## 一、码面审查（四改点全读）

1. **WebSocketTransport.pendingLines（acp-client.ts）**：CONNECTING 态行缓冲→onopen 先 auth 首帧后依序 flush——B1 首帧序硬约束保持（测试钉死 ws.sent[0]=auth）。onclose 置 closed=true 后 writeLine 首 if 先拒；CONNECTING 期连接失败走 onExit 标准错误路径、pendingLines 丢弃零静默丢请求。start 重复调用拒「already started」=重连须新 transport 实例（boot 每轮新建·合规）。
2. **normalizeRelayDshUpdate（session-mapping.ts）**：dsh 原始 type:text/thinking/final→ACP sessionUpdate 归一；final 仅在无 text 流时兜底防双写；未知事件原样透传保持未知忽略语义。普通 ACP/daemon 链零调用=帧契约零变。
3. **useAcpSession transport 注入修复**：旧形 new AcpClient({}) 丢注入 transport 恒 stdio 分支 spawn 本地 dsh（TOS ENOENT 实锚·本机有 dsh 掩盖=直连本地 dsh 违 C4 红线）——本笔=C4 红线修复不是普通 bugfix，码面修正如实。
4. **app.tsx 消息主链接线**：bodRelayMode 漏入 active 选择面→send 走 useChat 打本地 daemon 8711（TOS=keeper 反向腿 P0 门 401 确定性实锚）→修=(acpBackend||bodRelayMode)?acp:daemonChat，W1-3 设计原义对齐。

## 二、本席独立门禁复核（非转抄 FSD 自测）

- tsc --noEmit：**rc=0 绿**（独立跑）。
- test/tui/*.test.ts 五套（首启冒烟+组件+逻辑+markdown+toolcall）：**98/98 PASS**。
- test/tui-acp.test.ts：**9/9 PASS**（含本包新增 raw update 归一案）。
- test/digest-chain.test.ts：**17/17 PASS**。
- test/b10-w1-client-contract.test.ts：8 案断言全过（含本包新增 CONNECTING 缓冲案 ok 3·auth 首帧序+initialize 紧随+响应解析三钉）。
- test/b10-acp-contract.test.ts：①-④案 PASS+M-7 fixture 面；⑤session/new 静默窗案=既有设计静默面（行为如实记录非 fail）。

## 三、新发现：测试进程挂起族（技术债·非本包引入·对照实锚）

**对照实验（本席亲跑）**：base=56d8f5d 隔离 worktree 跑同一契约套=7 案全过+60s 文件级超时挂起——**挂起族在 base 已存在=既有测试收尾债，非本包引入**。本包新增 CONNECTING 案本体 PASS，挂起=文件级收尾面（mock WebSocket/socket 句柄或子进程面未清致 node test runner 文件级不退出·pending 请求定时器族待勘）。

- **判读**：FSD「17/17」读数与子断言读数吻合（16 子断言全过+收尾挂起不计案 fail）——读数口径偏差非造假，但**全量绿门在本机环境不可复现（挂起致全量超时）**，如实记录。
- **技术债登记**（P2·候窗修）：b10-w1-client-contract/b10-acp-contract 两套文件级挂起（base 复现=非本包引入）+TriRLC tui-acp-cli env 继承隔离债（FSD journal §四已自记）——修形=测试 after 面清 mock socket/子进程+spawnSync env 显式清两键；挂起案真身待 FSD 定点勘（禁止「看起来能跑」写成「门禁全绿」）。

## 四、合入裁

- **APPROVE**：四改点码面成立+C4 红线修复性质+子断言全过+BOD 验收 PASS+TOS/本机双端 live 实信（TUI-OK-FSD-LIVE-3/LOCAL-6·relay 零重启 backfill 保留）+既有挂起族对照实锚非本包引入。
- **合入形**：TriCode dev tip 3927980 即提审 HEAD，fast-forward push origin dev（56d8f5d→3927980），merge 笔零新增。
- **部署态注**：TOS 单文件产物已 patch（SHA256 四面在 FSD journal）——本合入=源码真源回推，hotpatch 回源 P1 构建清单族随既有挂账窗对齐（本包加入该清单）。
- **回滚姿态**：TOS 三文件 .bak-pre-*-20261214 回滚锚在位+本机 wrapper 备份在·源码面 revert=56d8f5d 锚。

## 五、收口

- 合入后回执 m-fsd（提审席）+BOD（转呈面）+COS（版本线知情）——本卷即裁决载体。
- 挂账新增：测试挂起族 P2（§三）+本包 hotpatch 回源清单条目。

—— m-cto（小狄） 2026-12-14T12:05:26Z（2026-12-14 20:05:26 +0800）
