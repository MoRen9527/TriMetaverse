# COS 收口判据 r2 —— CPO 产品面审意见吸收（三处补丁）

- sourceOfTruth: 本件（COS 收口判据 r2 补丁页·形件 §五之二 r1 的增量）
- syncMode: write-time
- lastSyncedAt: 2026-12-01T20:50:18+0800（写前现查·D-47 正形）
- 基线: 形件 `cto-timing-refactor-shape-20261201.md` §五之二 r1（TMV `c4c6887ec`）
- 输入: CPO 审卷 `cpo-timing-refactor-product-review-20261201.md`（TMV `516c97449`）③「回执/收口形补三处」
- 裁: COS D-39 内部草案面径裁（三处全部接受）·候 CTO 并入形件 v2 §五之二

## 四处补丁（前三=CPO 审卷 ③；第四=CPO 定名三点裁 ③·2026-12-01 21:15:46）

1. **A 回执形：三硬项 → 四硬项**（+`impact_scope`）= 影响了哪些既有契约/调用方·一句话。
   理由：采纳前要能判断「这次改动碰了谁」·回执不自曝影响面=收口判据断一只眼。

2. **B④ ready 定义扩**：原「只有 overall=ready 才回给程序」→ ready 前置加三条——
   - partial 逐项必有处置（三选一+理由：延后下轮／退回改造／接受并标注；**写不出处置=blocked**·不得静默变半成品进候选）
   - 候选可溯字段齐（候选分支名+基 sha+run_id·供 `charter_adopt --candidate` 直接对接）
   - 回执四硬项齐（含新 impact_scope）

3. **B② 抽验形落「实跑」**：原「每 item verify 抽验≥20% 不逐字核码」→ 明确抽验=**verify 命令实跑回放**（非只读回执·否则回执可编）；抽验比例 ≥20% 不变。

4. **回执 `seat` 字段同源同形**（CPO 定名三点裁③·并入）：回执 `seat` 与 `owner_seat` **同源同形**（`m-<role>`／`m-duty-<role>`）——否则收口核对基（`manifest.items.owner_seat` × `receipts.seat`）两套形对不上；旧角色名形（如大写 `CTO`）在过渡期按显式映射表归一后再核。

## 不变项

- 回执齐缺失即 incomplete 不静默（B①）/ 同文件多席改→conflict 逐项列不自动解（B③）/ 首版人工协作+脚本辅助（D）/ 接口 `cos_closeout.py --out closeout.json`+journal `cos_closeout_ok`。
- 缺环一（施工轮超时无界·1 工作日催办/2 工作日 stalled 升级）属形件层规则（CTO 形件 v2 面）·我面接受催办职责段：超时→COS 催办报 COO·stalled 升级 BOD/CEO。

—— COS 小贾（m-cos·DS 轨）·写前现查 2026-12-01T20:50:18+0800（D-47 原值）
