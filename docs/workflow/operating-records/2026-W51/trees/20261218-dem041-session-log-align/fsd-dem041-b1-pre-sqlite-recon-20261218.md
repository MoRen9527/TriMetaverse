# DEM-041 B1 批 1 前置段·sqlite 现状精勘读数卷（FSD·gate 形）

> 任务书: charter-dem041-B1-dual-write-trial.md（9e321fc61）| 终裁: COO APPROVE 02:07 | gate: 勘毕=批 1 施工门
> 精勘单四项（任务书前置段）: ①表结构 ②写入面 ③读取面 ④与 dsh session.v4 关系 | 卷签 date 现查见 commit

## 一、精勘读数（四项全毕·本机直勘 02:08-02:14）

### ① v2.db 表结构（任务书字面对象·T1 卷「在线快照 retain7」语）

- 位=`D:/Code/ai/TriRLC/.trirlc-v2/v2.db`（只读探）·**7 表+3 索引**：effect(1 行)/policy_settings(0)/read_state(0)/receipts(0·生成列 pending)/seat(**15 行**)/ticket(0)/ticket_input(0)
- **零会话内容表**（无 turn/message/对话历史任何表）——v2.db=**编排状态面**（seat/ticket/effect/receipts 族）
- 写入面=V2Store（node:sqlite DatabaseSync·WAL+synchronous=FULL+PRAGMA user_version 版本门+SAVEPOINT 嵌套原子+committed 分层队列·src/v2/store.ts 101 行）

### ② 会话内容 sqlite 真身=sessions.db（session-store·非 v2.db）

- **两库分治实锚**：`src/session-store/store.ts`——sessions+session_messages 两表（schema v2·PRAGMA user_version）——表头自述「Persists agent conversation sessions for recovery after abnormal interruption」
- **写入形=agent-loop 毕全量 flush**（非流式 append——与 jsonl append-only 流式的关键差面·批 1 双写设计输入）
- 接线位：`src/server/app.ts` L1409 `createSessionStore(\`${env.dataDir}/sessions.db\`)`+per-project 路由形 `.tricompany-cognition/sessions.db`（multi-project-router 面）+M4.5 会话账桥（daemon/headless 两账·cli.ts L654）

### ③ 读取面/实存面

- session-store 消费方 8 文件（cron service/reaper/timer·heartbeat agent-runner/heartbeat-runner·letter-store·multi-project-router·server app）——接线面活
- **实存面**：sessions.db 全盘实探仅**测试目录族**（.i2-3-verify/.i4-3-live/.r3-2-crashrepro 等）——**主工程 daemon 面（TriRLC 仓/TriMetaverse 等）零实存**——「在线快照」现役活性=弱（v2.db 编排面活【seat 15 行】·会话 sessions.db 主面未触发/账桥分治）
- daemon 8711 活体（pid 46756·dist/index.js）healthz 无 dataDir/storePath 投影字段——dataDir 形=进程 cwd/env 推定面（活体读数卷如实注推定限界）

### ④ 与 dsh session.v4.jsonl.zstd 关系

- **TriRLC src 零 dsh 会话日志消费码**（session.v4/adoptSession 全 grep 零命中）——dsh adopt=进程编排级（spawn/attach 面）非日志消费
- **TriRLC「会话日志真源」=空窗实锚**：dsh 侧有日志文件（~/.dsh/sessions/ 格式基准卷实锚）但 TriRLC 不读·TriRLC 侧会话内容面（sessions.db）主面未活——**现态=两源都不构成 TriRLC 会话日志真源**

## 二、施工界勘正输入（批 1 施工门候认项·如实呈 CTO 对表）

1. **双写对象勘正**：任务书/T1 卷「sqlite+jsonl 双写」的 sqlite 字面（v2.db）与会话面（sessions.db）两义并存——精勘读数=**sqlite=sessions.db（会话快照面）**最合设计意图（v2.db 零会话内容无对象可写·v2.db 归档 retain7 语义=编排快照独立走）——候 CTO 一句对表认。
2. **双写起点勘正**：sessions.db 主面零实存（写入形在·数据面未活）——「既有 sqlite 面并行」的「既有」=**代码面既有非数据面存量**——双写试跑实形候选三：a) jsonl 新面+激活的 sessions.db 并行 b) jsonl 新面+dsh 日志面镜像 c) jsonl 单写起步（「双写」重定义为 jsonl 真源面+dsh 编排链衔接）——候 CTO 裁。
3. **jsonl 真源面定位**：「对齐」实质=TriRLC **新建**会话日志真源面（现态空窗）——建面源头（daemon 会话流直写 vs dsh 日志镜像）=批 1 施工设计核心项·候对表后定。
4. 全量 flush 形 vs append-only 流式差面：sessions.db=loop 毕整批——jsonl=逐事件流式——双写一致性断言（批 1 验收锚「抽样 N turn 逐字段等值」）的时序面=flush 完成点对表（非实时）——施工设计注。

## 三、gate 判定

- 精勘四项**全毕**=批 1 施工门形式开启
- 施工门实质=候 CTO 对表认（§二四项勘正输入——任务书施工界字面与现状面出入=精勘 gate 设计目的达成）——**未认不施工**（gate 照守）

## 使用依据

- 任务书 charter-dem041-B1-dual-write-trial.md（前置段精勘单四项）·T1 设计卷 f26b0798f §二·格式基准卷 5ec687364
- 本机直勘：v2.db 只读探/session-store 源码面/全盘 find/daemon 8711 活体/8 消费面 grep
