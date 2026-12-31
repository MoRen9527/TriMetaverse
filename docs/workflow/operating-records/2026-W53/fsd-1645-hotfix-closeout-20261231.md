# FSD 0.9.28 ws 腿原生 WebSocket 毕报（fsd-1645-hotfix·红检级速回·CEO 会中）

- 时刻面：2026-12-31 晚窗（UTC+8）·令源=CTO 红检急修令（§1645 终局定谳采·根治主修）
- tip=d42baa1（origin GitHub+sg-server 双腿推成验真 ls-remote）

## 根因终态承接

server 观测 log 实锚：92s 周期超时踢·全程零 pong 收到·text 照常=**TUI 自研 pong 路径死**（自研裸 socket/帧层面零达 server）——终局修形=原生 WebSocket 全替换（根治裁）

## 修形（根治主修·thc-meeting-tui.ts+55/-138 净减面）

- **①建连**：new WebSocket(tuiWsUrl)（node 22 内置·自动 pong/缓冲/协议面全交内置）——自研裸 socket 建连段+帧层净删（encodePongFrame/encodeCloseFrame/parseWsFrames+粘包循环+randomBytes import·净减 138 行）
- **②消息分发适配**：ws.onmessage→JSON.parse(String(msgEvent.data))→三型分派面桥接（council_message/council_chunk/council_activity 照达·外层参名 msgEvent 消 shadow 面实锚修）
- **③error/close 腿态适配**：ErrorEvent.error.code 面（undici 形·零在=零 code=会话断族照守——**隧道/会话二分降级如实注**：原生面 errno 零出=隧道断判面降级·四态文案照守面照守）——wsLegStateLine 照役
- **④重连退避照役**：2^n 封顶 60s（TUI 重连行归零判据=部署后活体面）

## 门禁读数

1. **真 TUI 进程活体轴**：码面毕——活体=**TCOS 位 SDE rebuild 后 spawn 3min+ 长连探随窗**（如实划界——TCOS 位 dist 旧面零 0.9.28 候实锚 §1642 注——TABLET 位=CEO 面重开 TUI 面）
2. **三型事件照达 ✓**：TT-Zb 终局形（onmessage 三型桥接源级全谱）
3. **腿态四态分报照役 ✓**：TT-Zb（wsLegStateLine onclose 消费面照守）
4. **poll 链零回归+全量 ✓**：TUI 族 **38/38**（TT-Za/Zc 随帧层净删·TT-Zb 终局形入列）·全量 **988 面 983/5**（既有五名恒态零新增）·tsc RC 0

## 五要素包

| 要素 | TriRLC（单域） |
|---|---|
| 分支 | dev |
| tip | d42baa1（双腿推成验真） |
| base | d80f54c（0.9.27） |
| diffstat | 3 文件+55/-138（净减面） |
| selftest | 988 面 983/5（既有五名恒态） |
| journal | 本卷 fsd-1645-hotfix |

bump 0.9.27→0.9.28 随窗铸·**回滚形=0.9.27 tgz 在位**照录。

## 技术债务标记

- **隧道/会话二分降级如实注**（原生 error 面 errno 零出——四态文案=会话断族面恒·ECONNREFUSED 判面零达——腿态分报=降级形照守）
- MessageEvent 面=node 内置全局（node 22.4+ stable 面——TABLET node 22.21+TCOS 22.23 在位✓）
- 活体轴=TCOS 位 SDE rebuild 后随窗（spawn 3min+ 长连探·CEO 面重开 TUI 双面照守）

## 候令面

- CTO 门审（0.9.28 patch 红检形）·SDE 推装随令（0.9.28 dist=d42baa1·TABLET 位+TCOS 位 rebuild 面）·spawn 3min+ 长连活体读数=推装毕随窗毕报速回
