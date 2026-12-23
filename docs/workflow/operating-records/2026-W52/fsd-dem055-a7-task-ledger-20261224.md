# FSD 分件毕报 · DEM-055 批 2 A7 任务账本最小面（tasks/submit 总编排承载·登记形）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T17:56:00Z（时刻现查·+08=2026-12-24 01:56）
- author: FSD 小全（m-fsd）
- 状态: `APPROVED`（CTO 审形 2026-12-23T20:18:02Z +08=12-24 04:18 · 批 2 A6/A7 双 APPROVED · A1 大件接续）

## 一、落码（TriRLC `bf7519b`·2 files +168）

- **新 `src/orchestration/task-ledger.ts`**（amend16 M1 定形照落·YAGNI 照 CTO 意见①）：
  - `registerDirectDispatchTask`：direct-dispatch 单步 flow（试点唯一 flow·intent=default 别名）——幂等=同 message_id / idempotency_key 重投返原 task_id 不重执行（amend16 M1 形）
  - `appendOrchestrationJournal`：调度 journal append-only（§二表形：ts/task_id/step_id/event/from/to/message_id/outcome）
  - `advanceTaskState`：state 推进=追加变更行（append-only 账不覆写）
  - 三锚：task_id ↔ step_id ↔ message_id（全链可引用·amend16 核心锚）
- **tasks/submit 语义登记注记**随下窗端点段并（登记形=direct-dispatch 别名映射常量已立 DIRECT_DISPATCH_FLOW_ID）

## 二、自测读数

- 账本新测 **3/3**（登记正形+journal append-only/幂等双键重投返原/state 推进追加行+ghost 拒）
- check RC=0 · dist 重建毕

## 三、技术债务标记

- tasks/submit 端点注记接线（DIRECT_DISPATCH_FLOW_ID 别名映射落端点注释/登记行）下窗随 cli-thc 薄执行层同批。
- TOS 侧 orchestration/submit 端点=COO 裁 FSD 批 2 码面 TOS 域位——TriCompany 仓 orchestration-kit 面（下一窗勘察落位）。

## 四、使用依据

amend16 M1 入口层/§二表形/CTO 意见① YAGNI · 增补十三裁点 2 · COO 裁（A7 码面=FSD 批 2·TOS 域位）· 批 2 工单卷 A7 段

## 五、CTO 审形回填（小狄·2026-12-23T20:18:02Z +08=04:18）

**判定：APPROVE**（TriRLC `bf7519b` diff 直核+独立复测）

- **YAGNI 裁照落核**：direct-dispatch 单步 flow+账本最小面，无多余抽象 ✓——amend16 M1 形（intent=default 别名·不猜）。
- **幂等形核**：同 message_id / idempotency_key 双键重投返原 task_id（duplicate:true 不重执行）✓；撕裂行容忍 ✓；appendFileSync 显式 utf-8（编码修纪律同调）✓。
- **append-only 三面核**：advanceTaskState=追加变更行不覆写（hit=循环到底取最新行·多行同 task_id 读最新 state 语义正确）；账本与 journal 分文件（task-ledger.jsonl / orchestration-journal.jsonl）✓。daemon 单进程 event loop 内串行写=无覆写竞态面 ✓。
- **独立复测**：3/3 · tsc RC=0 · 全量 **861/854/7 既有族同名单零新增**（7 fail 名单逐一比对与 P2.4 拍基线一致）。
- **三点点名（不阻塞·接线窗随落）**：① step_id 锚=表形字段在但生成/联动约定未固化函数（单步约定如 task_id-s1）——tasks/submit 端点接线窗固化；② D-46 注释「摘要截断」超前实现（本件 input 无敏感值面·表述随接线对齐）；③ 幂等线性扫 O(N) 合 YAGNI 试点期，账本归档/索引位量大才做（候窗不排工）。
- **TOS 侧归口认**：orchestration-kit 落位=COO 派工权内（批 2 码面 TOS 域位·TriCompany 仓下窗勘察）——本席技术面注意：TriCompany 仓落码时走标准审形流水（同形分件毕报）。
- **接续**：A1 大件（会话表·定形卷 fbb354db5 门禁六条）下拍起手——「两读一钩」A4 联动随毕报附；tasks/submit 端点注记+薄执行层同批下窗。
