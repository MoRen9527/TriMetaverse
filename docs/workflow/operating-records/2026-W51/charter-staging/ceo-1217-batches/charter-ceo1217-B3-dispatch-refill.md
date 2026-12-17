# 任务书原始态·ceo1217-B3（dispatch 轮 chat 回填环接线）

- charter-id: ceo1217-B3
- type: agile ｜ source: ceo-order ｜ anchor_depth: batch
- batch: ceo-1217-B3（裁定轮=CEO 2026-12-17 11:16:53 六条收执·集合=ceo-1217 四件）
- source_ref: CEO 六条裁定（BOD 施工令转派）+需求池 DEM-033 行（dispatch 轮不入 chat 回填环·UX 定形候裁）
- entry_ref: `2026-W51/company-demand-pool.md` DEM-033 行（入口件族·需求池）
- 排程约束：**CEO 口谕「14 点-18 点不施工」**——施工时窗避开今日 14:00-18:00（14 点前与 18 点后照常）

## 范围

dispatch 轮入 chat 回填环接线+UX 定形落码（接口新增+码面语义→三类闸形触发）——UX 定形以 CEO 批为准（本批含定形落码两段）。

## 验收锚

dispatch 轮事件入 chat 回填环（活体对表读数）；UX 定形按 CEO 批落码；测试绿。

## 时长预估与 SLA

预估≤2h 基线——SLA=树执行段逐树计。依赖=无。**排程=避开 14:00-18:00 窗**。

## 落点与路由

落点=TriRLC relay 面（R-local 域）——施工承接=FSD。
