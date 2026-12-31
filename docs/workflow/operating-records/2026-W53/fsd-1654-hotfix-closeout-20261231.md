# FSD §1654 双病线毕报（fsd-1654-hotfix·红检级速回）

- 时刻面：2026-12-31 深夜窗（UTC+8）·令源=CTO 勘修令（①确认令+②修形预裁候①即发）
- tip=TriRLC 3e4de4d（origin GitHub+sg-server 双腿推成验真 ls-remote）

## ①确认令实锚（码面毕·毕报附实锚）

- **pong 缺位实证**：daemon.ts ws 通道段 data handler 面**零 0x9 分支**（grep 0x9 零命中段面）——server ping→daemon 零 pong 回→server 90s 超时踢→daemon ws 断重连循环——**与 TUI 0.9.26 同族 pong 缺陷谱坐实**（面实锚零推演）
- **ua 零实证**：daemon 握手行「GET /v1/council/ws HTTP/1.1\r\nHost: ...\r\nUpgrade...\r\nSec-WebSocket-Key...\r\nSec-WebSocket-Version: 13」——**零 User-Agent 头零 x-tos-caller 头实锚**（server accept log 面=daemon 连接 ua=(零)·caller=(零) 面——server accept log 预期实证面吻合）

## ②修形（候①确认即发·同病同药·净减面）

- **daemon ws 腿=node 22 原生 WebSocket 全替换**（自研 ws 退役线第二处·与 TUI 0.9.28 同款）：new WebSocket(wsUrl)（自动 pong/缓冲/协议面全交内置）——裸 socket 手写握手+帧循环面退役（净减 56 行面）
- **onmessage 分发桥接照役**：council_message 分发+0.9.24 修形①②（链深/宣言零喂 ws 面）+feedOne 挂链照役+persistSeenNow 照役
- **断线重连退避照守**（2^n 封顶 60s·CA-M 源级照守）——THC_COUNCIL_WS_URL 零配=poll 兜底照守（CA-G1 零破面）

## 门禁读数

- **CA-M 原生面源级全谱 ✓**：new WebSocket/onmessage 桥接/council_message 分发/0.9.24 修形照守/退避照守/裸握手退役/帧层零自研/零配照守——council-acp **27/27**（CA-M 入列·CA-G1 零破）·全量 **989 面 984/5**（既有五名恒态零新增）·tsc RC 0

## 五要素包

| 要素 | TriRLC（单域） |
|---|---|
| 分支 | dev |
| tip | 3e4de4d（双腿推成验真） |
| base | 236244f（§1650 三读面） |
| diffstat | 3 文件+58/-56 |
| selftest | 989 面 984/5（既有五名恒态） |
| journal | 本卷 fsd-1654-hotfix |

bump 0.9.28→0.9.29 随窗铸（红检级）·推装 TCOS daemon restart 面随令。

## 勘正录照收（如实面）

- 入集=握手无条件（零注册条件·BOD 码面代答实锚照收）
- 探针假阴性结论反转再勘正（探针 pong 实际到达·当时 log 未上线而已）——「假阴性」勘误链如实入卷照录

## 技术债务标记

- 自研 ws 退役线=两处齐（TUI 0.9.28+daemon 0.9.29——server 侧 ws.ts=面面候选（hex 定谳面随裁——换库裁面候定）
- 原生面 errno 零出面（TUI 面 §1645 同族注——daemon 面 log 形零腿态分报=零涉如实注）

## 候令面

- CTO 门审（0.9.29 patch 红检形）·SDE 推装随令（0.9.29 dist=3e4de4d·TCOS daemon restart 面）·③判据面照录（CEO 实测读数随达即析·accept ua=node 面+pong 收到行跟不跟=一次定谳面）
