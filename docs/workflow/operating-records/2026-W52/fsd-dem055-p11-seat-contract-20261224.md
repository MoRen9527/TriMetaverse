# FSD 分件毕报 · DEM-055 批 1 P1.1 seat contract 正形——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报（在途链有卷有报文纪律）
- lastSyncedAt: 2026-12-23T17:05:00Z（时刻现查·+08=2026-12-24 01:05）
- author: FSD 小全（m-fsd）
- 令源: 批 1 工单（0e5661fdb·CTO APPROVE 2026-12-23T17:51:44Z·P1 编码即起照准）
- 状态: `APPROVED`（CTO 2026-12-23T17:57:59Z·diff 直核——合同面分层正确/fail-closed 照四款/版本位同调/接线零行为变+字节形保持不回退/读数全过——P1.2/P1.3 接续照工单随到随审）

## 一、落码（TriRLC `428023a`·3 files +317/−36）

- **新 `src/contracts/seat-contract.ts`**（185 行）：双向帧 schema 正形——
  - 上行六族判别联合（system:init / assistant / stream_event / tool_call / tool_result / result——handleProtocolLine 现役六族 schema 化·可选字段随形）
  - 下行两构造（buildUserEnvelope 四键正形 / buildInterruptEnvelope 三键）
  - `parseSeatUpstreamFrame` fail-closed 解析（empty/invalid_json/unknown_type/schema_mismatch 四 reason 显式·禁静默吞）
  - `SEAT_CONTRACT_VERSION='1.0.0'` 版本位（帧 schema 变更走版本位·谁改谁签——CTO 域配置纪律同调）
- **接线（行为零变重构）**：handleProtocolLine 改走 parseSeatUpstreamFrame（日志面/噪声容忍/事件 fanout 全保持）；deliverSeat/onTurnTimeout 下行改 build*Envelope（字节形 UTF-8 直写保持——RLC 编码修形①正形不回退）。

## 二、自测读数

- contract 新测 **11/11**（六上行族正形/四拒形/schema 缺字段/宽容形/下行构造字节一致/版本位）
- 接线回归：contract+可靠性+策略三件 **50/50**
- 全量 **823/816/7**（同组既有 7 fail=零回归）·`npm run check` RC=0·dist 重建（contract 符号 seat-sessions.js ×4 + seat-contract.js ×2 命中）

## 三、技术债务标记

- TD：外引擎（dsh/claude-code）适配器面=只落接口位+协议实勘卷（CTO 裁·实现体候窗）——P2.5 随批带。
- P1.2（journal §5.4 形+message_id 幂等）/P1.3（registry 视图）接续施工中——下拍毕报。

## 四、使用依据

批 1 工单卷（0e5661fdb）·CTO 工单 APPROVE+两裁答复（17:51:44Z）·handleProtocolLine/deliverSeat 现役帧族实勘（handleProtocolLine L336-427）
