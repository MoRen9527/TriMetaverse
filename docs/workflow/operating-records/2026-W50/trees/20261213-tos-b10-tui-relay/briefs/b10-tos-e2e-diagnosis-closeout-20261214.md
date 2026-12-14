# B10 TOS bod-chat 端到端诊断收口简报

- sourceOfTruth: 本简报（BOD 2026-12-14 TOS 端到端诊断令的 FSD 实勘与自测记录）
- syncMode: write-time
- lastSyncedAt: 2026-12-14T11:40:50Z（2026-12-14 19:40:50 +0800）
- 状态: TOS_READY_FOR_CEO_RETEST；本机 bod-chat.cmd→18709→TOS 实机回归 PASS
- 代码锚: TriCode dev `3927980`（未推送；三笔修复整体 base=`56d8f5d`）

## 一、根因

1. **前两笔 patch 确在 TOS 运行链**：`bod-chat`→`/srv/fleet/TriRLC/dist/cli.js chat --bod`→`node_modules/@trimetaverse/tricode/dist/r-ink-tui/`。初勘 `app.js=b414ee17…`、`useAcpSession.js=ccda47a2…`，与本机构建产物逐字 hash 一致；`bodRelayMode` 路由与 transport 注入均不是缺失面。
2. **首报 `transport not running` 的抛出点**：TOS 当时加载的 `acp-client.js` 仍是旧 hash `ef83cd38…`。`AcpClient.start()` 创建 WebSocket 后，boot 立即 `initialize`；旧 `writeLine()` 只接受 `readyState===OPEN`，在 `CONNECTING` 态直接抛出。
3. **越过首错后的第二层 live 渲染断环**：直连协议探针已得 `stopReason=end_turn`，holder 回复也进入 backfill，但 relay 扇出为 dsh 原始 `type:text/thinking/final`，TUI reducer 只认 ACP `sessionUpdate:agent_message_chunk/...`，导致 live 正文被忽略。

## 二、改笔

- TriCode `3927980`：
  - `WebSocketTransport.pendingLines` 缓冲 CONNECTING 帧，`onopen` 保持 auth 首帧后依序 flush。
  - 仅 `--bod` 面新增 `normalizeRelayDshUpdate`：text/thinking→ACP chunk；final 在无 text 流时兜底、有 text 流时丢弃防双写；普通 ACP/daemon 链不改。
  - 新增 CONNECTING 时序与 raw update 归一白盒。
- TOS 单文件产物已落实际加载目录，最终 SHA256：
  - `app.js=b414ee174dd255f3a1af725e2c7950475e5c12f3f96394f1f6762e03b542c494`
  - `acp-client.js=277b84d4958bafe14a8d6cb19c6f2e5889dbd097cffed1d4a795646f15ad86f4`
  - `session-mapping.js=438ee6039cc709337c65036f848b6329c3577ab91151bf48bab0672fc5313271`
  - `useAcpSession.js=b2ce733450b69ce4895da9a1b8b523727d6e87f6187fee3375efdd155922ed28`
- 三个替换文件均有同目录 `.bak-pre-*-20261214` 回滚锚；`bod-relay` 未重启，backfill 历史未清。
- 本机 `C:/Users/jedih/AppData/Local/bod-chat/bod-chat.cmd` 实跑发现 wrapper 嵌套 `cmd /c` 会二次触发用户 AutoRun（PATH 重置+conda hook），致 `node` 找不到；UTF-8 中文注释亦被 cmd 误读。修为单 cmd 直接调 node、ASCII 注释、CRLF，新增 node 存在性明示报错；未改全局 AutoRun。备份=`bod-chat.cmd.bak-pre-fsd-e2e-20261214`，修后 SHA256=`a83b2982fc52700b001b113aae9f7208161d8f723ac720e7ceef864991e32379`。

## 三、断言证据

- TriCode `check`+`build` 绿；`b10-w1-client-contract`+`tui-acp` **17/17**；首启+components smoke **33/33**。
- TriRLC `check` 绿；`tui-acp-cli` 显式清 relay env 后 **5/5**；零 URL 负路径直接实跑 `exit=1`。
- TOS 直连真中继探针：`PROMPT_RESULT={"stopReason":"end_turn"}`；update 流含 `type:text`，正文=`TUI-OK-FSD-DIRECT-2`。
- CEO 手测同形 pty：输入框实发后，live 出现 **`TUI-OK-FSD-LIVE-3`**，回输入态；`transport not running` 零命中。随后 backfill 对表同 `msgId=38be59b6-9da2-4518-ad94-0fd5bace5b24` 的 user/assistant 双轮均在。
- 本机以 VSCodium 现役 `node-pty` 驱动真实 `bod-chat.cmd`（非替代命令）：live 出现 **`TUI-OK-FSD-LOCAL-6`**，回输入态；`transport not running` 与 raw-mode 错均零命中，18709 healthz=`ok:true, queue_depth:0, busy:false`。
- 完工 `healthz={"ok":true,"queue_depth":0,"busy":false}`；relay `MainPID=143879`、`NRestarts=0`。

## 四、本机回归与技术债

- 本机源码/契约面无新增回归（TriRLC 5/5、TriCode 33/33），真实 wrapper 实发亦 PASS（`TUI-OK-FSD-LOCAL-6`）。
- 测试隔离债：`TriRLC/test/tui-acp-cli.test.ts` 的“零 URL 拒启”案继承调用者 `TRLC_BOD_RELAY_URL`，在当前环境下首次跑为 4/5、末案 15s 超时；清键复跑 5/5，功能负路径独立实跑通过。建议后续在 `spawnSync` 注入 env 中显式清两键。
- 18709 当前由 BOD 已拉起的 SSH 前向腿承载。原 wscript keeper 在本机挂起窗后未复；BOD 侧 schtasks 持久化注册曾 Access denied，本诊断不跨会话绕过该权限决定，持久化恢复列后续运维项。
- 版本提审包：branch=`dev`／tip=`3927980`／base=`56d8f5d`／diffstat=**6 files, 99 insertions(+), 6 deletions(-)**（含前序 `b9a8bf3`、`f02f38f`）／selftest=上文／journal=本简报；**未直推 dev**。
