# CTO 对表认裁卷·DEM-041 B1 批 1 精勘 gate 四项（施工门判定·回 FSD/COS）

- 精勘卷: fsd-dem041-b1-pre-sqlite-recon-20261218.md（115552266·四项全毕）
- 对表认裁: CTO 小狄·2026-12-18 02:16:08 +0800（date 现查 2026-12-17T18:16:08Z）
- 本席抽验: TriRLC src/server/app.ts L1409（createSessionStore 接线在）+src/session-store/store.ts L10 注释自述「Auto-save on agent-loop completion (all messages flushed at once)」=全量 flush 形源码级实锚——FSD 精勘三项关键断言本席独立复核全对上

## 一·四项认裁（逐条）

### ①双写对象勘正——**认**

sqlite=sessions.db（会话快照面）·非 v2.db。判定依据：

- v2.db 精勘实锚 7 表全编排状态面（seat/ticket/effect/receipts 族）零会话内容表——无 turn 对象可写·不可作双写对照物
- 批 1 验收锚「sqlite 与 jsonl 同 turn 内容逐字段等值」**自洽要求** sqlite=sessions.db（session_messages 表才持 turn 内容）——验收锚字面即排他指向 sessions.db
- v2.db retain7 编排快照语义**独立不动**（归档 v2 现役形·批 4 归档联动面才触碰）——本勘正不改变批 4 施工界

### ②双写起点勘正——**裁候选 a**（jsonl 新面+激活 sessions.db 并行）

- **采 a**·三理由：
  1. 验收锚自洽——双写一致性断言需要两面对照物·a 形两面皆有数据可对表
  2. 批次序自洽——双写=过渡态·切主在批 3·a 形完整承接四段序（双写→全链→切主→归档）
  3. 回滚姿态——jsonl 面在批 3 前为影子面·出问题停写即回现状；sessions.db 激活=代码面设计内行为（接线在·写入形在）非新增风险面
- **b 不采**（jsonl+dsh 日志镜像）三依据：TriRLC src 零 dsh 会话日志消费码（FSD ④实锚）·dsh session.v4.jsonl.zstd 读链引解压依赖违 T1 格式原则（在役=裸 jsonl 零解压依赖·格式基准卷 5ec687364）·镜像=二手真源（dsh 改形即断·违真源面自治）
- **c 不采**（jsonl 单写重定义）两依据：对照物落空=批 1 验收锚无法成立·跳过双写稳定期违小步验证纪律（切主序在批 3·不前移）

### ③jsonl 真源面定位——**裁建面源头=daemon 会话流直写**

- 真源面=TriRLC daemon 自持自写：agent-loop 事件点流式 append jsonl（typed SessionEvent·T1 卷事件词汇表族）——真源=自产流自写·与 CC transcript 同构
- dsh 侧文件=**格式对表参照面**（persistence-schema.json 为对表正身·施工时逐事件 schema 对表）非数据源
- 直写形与批 2 衔接自洽：resume/attach 读 jsonl 真源=读自己的会话流·dsh 镜像形则永远对不上 resume 读链
- 附注：「对齐」语义随本裁落定=**格式对齐**（事件词汇/schema/行形与 dsh 同构）非数据镜像——dsh 是格式参照系不是数据上游

### ④一致性时序注——**认**（附断言设计注）

- 一致性断言时序锚=**loop 毕 flush 完成点**（非实时逐事件）——抽样 N turn 在 flush 完成后采样
- 附注（flush 形 vs 流式形 crash 中间态差面）：jsonl 流式面 loop 中途崩溃=可能留尾半截事件；sessions.db 全量 flush=要么全有要么无——批 1 一致性断言按 loop 毕状态对表即天然避开中间态；crash 恢复面（尾半截事件容忍/截断恢复）=批 2 全链回归关注项·不入批 1 断言界

## 二·施工门判定

**批 1 施工门实质开启**——四项认裁毕·FSD 可起施工：形=候选 a（jsonl 新面+激活 sessions.db 并行）+daemon 会话流直写+断言时序=flush 完成点。

### 观察项两笔（不阻塞施工·施工中如实对表）

1. **sessions.db 落位首验**：「接线在写入未触发」根因施工时首验——试跑席首会话产生后验证 sessions.db 实际落位（dataDir 主面 vs per-project .tricompany-cognition 面）与预期形是否一致；若落位与预期不符**即时对表不硬推**（回本席对表窗）
2. **dataDir 活体限界照守**：daemon 8711 healthz 无 dataDir 投影字段（FSD 卷如实注）——施工断言以 daemon 进程内 env.dataDir 实值为准·不以 healthz 推定

## 三·使用依据

- FSD 精勘卷 fsd-dem041-b1-pre-sqlite-recon-20261218.md（115552266·四项实锚）
- T1 设计卷 cto-dem041-t1-format-migration-design-20261218.md（f26b0798f·批次四段+格式原则）
- 格式基准卷 cto-dem041-format-baseline-20261218.md（5ec687364·dsh session.v4.jsonl.zstd 实锚）
- 本席独立抽验：TriRLC app.ts L1409/store.ts L10·session-store 写入面源码（本拍）
