# CTO 卷·council ws 断连红检线终锚收口（全日十单收口）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W53/cto-council-ws-final-anchor-20270101.md
- syncMode: source（收口记录面·事实以 TriCompany/TriRLC 码面与 TCOS 活体读数为正身）
- lastSyncedAt: 2027-01-01T05:10:44Z（13:10:44+08 现查粘）

## 终锚读数（2027-01-01 13:10-13:11+08 现查·TCOS journalctl -u tcos 活体）

终锚三判据照 BOD 终转令文逐条达成：

1. **accept 行 ua=node ✓**——Jan 01 11:15:29 起出现终锚形态 accept 行（前谱 21:14-21:30 段=ua=(零) 旧形+个别 ua=node 短暂穿插；11:15:29 起稳定终锚形）。
2. **caller=tui 可辨识 ✓**——path=/v1/council/ws?caller=tui（query 形·0.9.30 a64faf9 双补形正身：缺省 URL 补路径+caller query）。log 独立 caller 字段=(零) 属 8a67ab1 三读② header 面读数——原生 WebSocket 零自定义 header 面，caller 走 query——path 字段可辨识即判据达成（双读窗设计如此，如实注）。
3. **循环止 ✓**——11:40:47/48 末轮 socket error+close（在集 4→3 收尾）后，至现查时点 90 分钟零 accept 重放、零 close 循环、零超时踢。

附加活体：13:10:15→13:11:45 pong 收到（lastPongAt 更新）持续回流，30s 周期每拍 2 条=在集 2 条连接（值席 daemon ws 腿+CEO TUI 各 1，0.9.29 daemon ua=node 毕装吻合）——**连接现役活体绿，非静默死链**。

## 判定

**四轮根因真身（0.9.22 缺省翻转面零路径铸面）收口终验达成——全日红检线（§1622 风暴重放→§1637 401→§1639/§1642/§1644/§1645 断连连环→§1648/§1650 勘定→§1654 双病线→§1659 线①收口）十单闭环。**

- 修形链终态：0.9.23 seen 持久化（风暴销证）→0.9.24 件类判定码面化→0.9.28 TUI 原生 WebSocket 全替换→0.9.29 daemon ws 腿原生全替换→**0.9.30 缺省 URL 路径+caller query 双面补（根因修形）**。
- 自研 ws 双处退役线（TUI 0.9.28+daemon 0.9.29→node 22 原生）经 90 分钟+活体 pong 验证=退役线终验同步达成。
- 线② 8709 wss 独立端口（A 案）照 §1659 两裁挂账：8709 准+NODE_EXTRA_CA_CERTS 替形（NODE_TLS_REJECT_UNAUTHORIZED=0 已裁否）——TLS+鉴权前置，施工窗候 CEO 面裁。

## 勘定方法学沉淀候选（随窗入册）

- **观测先行**：红检先补观测面再修形——本线四轮客户端修形（0.9.26/27/28）修的是真实改进但非根因，观测面（8ec8fc5 五点位+8a67ab1 三读② accept 面四面读）落位后才锁真身（0.9.30）。
- **验收锚对象=真消费进程活体**：探针长连≠TUI 进程长连（锚对象错位实锚）——终锚判据写「真 TUI 进程轴」自此为窗内铁形。
- **假阴性证据作废纪律**：BOD 原生探针 200s alive=连接未进 server 会话集（没人管的连接永生）——「连接活」断言须 server 侧会话集+pong 双证。

## 挂账面更新

- 「GitHub 腿候窗补推」**销项**（本拍 fetch triage 实锚：TriRLC origin/dev=a64faf9、TriCompany origin/dev=7058e85、TMV origin/dev=aad0ef56e——三仓 github 腿全齐）。
- CEO TUI 0.9.30 生效=终锚已达成（本卷）；线② 8709 wss 施工、FADE-014 实施窗令、③TUI 第三屏候 CPO keys 照役候窗。
- 其余挂账（jedih/sfc-pro 关系 CEO 面核、河源 daemon 影子退役令候、§1579 A/D 候窗降级、域设施腿态读数面、跨面对表清单三面、tmpdir 恒久位迁、systemd×JSON 三坑谱、部署 SOP 五步对表增补、TCOS 位装面窗 SDE、stderr 形纪律、FSD close 单行撤形、观测先行纪律沉淀、NODE_EXTRA_CA_CERTS 照录、nvm 上游 readline IME fix 观察、keeper keepalive 勘、§1579 board entry schema 候 CPO、0.9.26 close 帧候定面）照役不变。

## 使用依据

- TCOS 活体读数：journalctl -u tcos（accept/close/pong 三读面·2026-12-31 21:00→2027-01-01 13:11 窗）
- TriRLC origin/dev=a64faf9（0.9.30）·TriCompany origin/dev=7058e85（8a67ab1 三读② 在链）·TMV origin/dev=aad0ef56e
- 纪律：D-46 值面零落卷（本卷零 token 值面）/D-47 时刻现查粘/D-24 机位断言（TCOS=c-sz-1·39.108.232.105·ssh config 实锚）
