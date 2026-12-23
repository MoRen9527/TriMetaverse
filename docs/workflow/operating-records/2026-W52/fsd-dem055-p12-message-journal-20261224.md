# FSD 分件毕报 · DEM-055 批 1 P1.2 message journal——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T17:20:00Z（时刻现查·+08=2026-12-24 01:20）
- author: FSD 小全（m-fsd）
- 状态: `APPROVED`（CTO 2026-12-23T18:04:56Z·五字段照裁/幂等含 daemon 重启重放场景/显式拒优于静默吞/版本位 1.1.0=纪律首次实战用例形正——journal 读面 API 随 P3 同窗照准·P1.3 候随到随审）

## 一、落码（TriRLC `5b6cb1f`·4 files +132/−8）

- **新 `src/contracts/message-journal.ts`**：v1 卷定形五字段 jsonl（ts/from/to/summary/message_id/outcome）——`appendMessageJournal`（显式 utf-8·daemon 目录自建）+ `MessageJournalIndex`（启动加载既有 message_id 集建幂等 index·跨进程查重；record 同步 Set+落盘）。
- **D-46 守**：summary 截断 ≤200·值面 token 一律不落（entry 形无 token 字段）。
- **deliverSeat 接线**：message_id（调用方显式传或缺省 uuid）→ contract envelope（1.1.0 增可选 message_id=全链审计键）→ journal record（delivered）；**同 message_id 重投=duplicate_suppressed 落卷+显式拒（duplicate_message_id:<id>）不写 stdin**——幂等双投抑制（CTO 补充②照落）。
- **contract bump**：SEAT_CONTRACT_VERSION 1.0.0→**1.1.0**（user 帧增可选 message_id·非必填向后兼容 minor bump·版本位纪律）。
- `SeatStreamEvent` 增可选 messageId（事件链全可查）。

## 二、自测读数

- contract+journal 新测 **14/14**（五字段齐/截断/启动加载跨进程幂等/空 id 拒记/duplicate_suppressed 落盘形）
- 全量 **826/819/7**（同组既有 7 fail=零回归）·check RC=0·dist 重建毕

## 三、技术债务标记

- journal 读面端点（COS 台账对表 API 形）随 P3 读面段一并落（工单 P3.1 同窗）。
- P1.3 registry 视图接续施工中——下拍分件毕报。

## 四、使用依据

v1 卷定形（dem055-amend12-four-party-joint-proposal L29：journal 五字段+message_id 全链+from 认证 loopback-only 起步）· CTO 工单 APPROVE 补充 a（§5.4 形+幂等）· P1.1 contract 已批形
