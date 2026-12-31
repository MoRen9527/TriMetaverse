# FSD §1642 活体勘毕报（fsd-1642-probe·红检级速回·断点真身定谳）

- 时刻面：2026-12-31 晚窗（UTC+8）·令源=CTO 活体勘令（三实锚承接·断者真身二分判据照令）
- 勘法：TCOS 活体五步（server dist 心跳形+heartbeat 调用点+decode pong 面+TCP churn+多装位全谱+spawn 探）——零推演全实锚

## 根因定谳（断者=server 踢·真身=TUI 进程陈旧）

1. **server 侧照役实锚**：dist ws.js L128-129 heartbeat(30_000, 90_000)=30s ping/90s 超时应真（CTO 读数吻合零变体）——server.js L1304 conn.heartbeat() 挂面在——decode 面 L105-107 ping→pong 回+pong→lastPongAt 记照役——server 踢面形=30s ping 零 pong→90s 超时 close（真断）
2. **60s 节拍定谳（CTO 候选③实锚）**：旧客户端（0.9.26 前进程）零 pong→server 90s 踢（真断·断者=server）→TUI 重连（退避涨 60s 封顶恒）→重连成→30s ping 零 pong→90s 再踢——**循环节拍=90s 踢+60s 退避复合（每 ~60-90s 一断行）**——「重连成功后被断的断者」=**server 超时踢（真断非 TUI 假断）**
3. **根因=TABLET 位 TUI 进程陈旧（修复零生效面）**：CTO 实锚②「TABLET dist encodePongFrame 在位 ✓」=包面在——**进程面零 restart**（0.9.26 部署后 TUI 进程=旧进程照跑·零 pong 面——修复包在进程旧=零生效）——修形=**零码面**（CEO 手动重开 TUI=0.9.26 生效·重连行归零实锚判据）
4. **二分判据应答**：server 踢=真断（30s/90s 形应真+旧客户端零 pong 面）——TUI 假断排除（0.9.26 面 ping/pong 分派面在+idle watchdog 零〔CTO 实锚①〕）

## TCOS 位全谱面（独立面·零关涉如实注）

- TCOS 位=**推装面外六版**（thc CLI 装=0.9.19 dist 12-30 20:09·/srv/fleet/TriRLC git=87b73a3 并行线链面·/srv/fleet/TriRLC/dist 零 cli build 面+/srv/fleet/council-acp-tos 位旧 dist 12-30 20:08——**0.9.20-26 零达 TCOS 位**）——TCOS 位=CLI 装位非 TUI 值守面（零 TUI 跑=零断循环源·零关涉）
- TCOS 位 spawn 探面=起败（dist/cli/cli-thc.js 零在=build 零全·旧 dist 面）——0.9.26 面探=TABLET 位面（CEO 真机零 ssh 面）——如实划界
- server 零 close log=观测缺实锚（wsClients.delete 面 close 回调零 log）——TCP ESTAB 7 连接活面拍一——churn 时距对表=观测面增强候选（server close log 候窗）

## 修形候选（根因明·随裁）

- **候 ①（零码面）=CEO 面重开 TUI**：0.9.26 生效判据=重连行归零实锚（CEO 复测面·三锚照役）——部署活体面照令
- 候 ②=TABLET 位 TUI 进程观测面（CEO 真机面零 ssh——进程 pid/起面读数=CEO 面供读形候）
- 候 ③=TCOS 位推装面对表（0.9.20-26 零达——TCOS 位装面窗候 SDE 面·零急（零值守面））

## 技术债务标记

- **进程陈旧面=部署 SOP 面缺口**（包面在·进程零 restart=修复零生效——TABLET 位 TUI=CEO 手起面（零 systemd 面）——部署后进程 restart 提示面=部署 SOP 候补（0.9.25 dist 陈旧族同源——**src→build→部署→进程 restart 四步链对表**=SOP 面扩形候）
- server close log 观测缺（churn 判读面）——close log 增强候窗
- TCOS 位推装面外六版（装面窗候 SDE 面·零值守零急）

## 候令面

- CTO 裁修形（①②③候选）·CEO 面重开 TUI 判据呈（重连行归零=0.9.26 生效实锚）·TCOS 位装面窗候 SDE 面
