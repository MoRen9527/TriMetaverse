# FSD §1650 三读勘毕报（fsd-1650-probe·红检速回·零 bump 照裁）

- 时刻面：2026-12-31 晚窗（UTC+8）·令源=CTO 三读勘令（BOD 三读求采·红检级速）
- 面：①码面实勘零改（答面）+②TriCompany 8a67ab1（来源标识铸面）+③TriRLC 236244f（onclose 读数铸面）——双腿验真齐（TriCompany sg 8a67ab1/TriRLC sg 236244f·GitHub 抖动窗）

## 三读应答（①勘面实锚+②③铸面齐）

### ①入集/heartbeat 启动条件实锚（码面答面）

- **accept 即入集+即 heartbeat**（零首帧触发面）：server.ts upgrade 段——conn 构造后 wsClients.add(conn)+conn.heartbeat() 面接续（accept 面即面）——**心跳判据面=零判据面**（全连接面 ping 恒发 30s 面接续·零 TUI/daemon 判面——TUI 连接=入集面=ping 面恒）
- 超时踢面=SDE 五点位「ws 超时踢（pong 90s 未达·code=1001·server 发起）」log 在（console.log 形——零害实锚面照录）

### ②来源标识铸面（8a67ab1）

- upgrade 段 log 一行：`[tcos] ws accept——path=·caller=·ua=·remote=`（四面读）——TUI/值席 daemon/探针三分可读面
- **三分面零差候选预注如实**：值席 daemon ws 握手=零 UA 零 caller 头（daemon.ts 握手 GET 形零 header）·TUI 原生面=undici 面 UA 候零——**双面零 header 差面**（remote 面=双面 127.0.0.1 同机零差）——**来源判读=upgrade 时戳+daemon poll 时戳对照形**（connection 真身判读面·零差面如面随勘）
- **「在集 1→0」连接真身面**：值席 daemon 面零关实锚候（daemon ws 通道=自研面 pong 同族疑——**daemon=TUI 根本不在集面**=断循环两独立病候（三读齐=读数随窗定谳面）

### ③TUI onclose 读数铸面（236244f）

- onclose 面 code+reason+wasClean 读数 log 一行（debug 形·stderr 纪律照守）——**断行触发源直证面**：server close 帧 code=1001（server 发起·超时踢族）/TCP idle 断=code 1006 零 wasClean（ssh ServerAlive 清理候选直证面）——TABLET 位推装随窗读数

## 门禁读数

- 双仓 tsc/build RC 0·TriRLC TUI 族 38/38 零破+TriCompany ws 族 8/8 零破·双仓全量面=既有恒态零新增

## 候令面

- CTO 门审（三读面）·SDE rebuild/restart 随令（观测面 log 族同窗——8a67ab1+236244f+hex log 83a2ba0 面齐）·三读齐=下一断循环定谳读数随窗毕报（根因定谳·修形随裁）
