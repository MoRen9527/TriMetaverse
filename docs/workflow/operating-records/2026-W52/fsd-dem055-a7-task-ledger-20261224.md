# FSD 分件毕报 · DEM-055 批 2 A7 任务账本最小面（tasks/submit 总编排承载·登记形）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T17:56:00Z（时刻现查·+08=2026-12-24 01:56）
- author: FSD 小全（m-fsd）
- 状态: `READY_FOR_REVIEW`（A6 已 APPROVED 闭环 · A7 毕 · A1 大件接续）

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
