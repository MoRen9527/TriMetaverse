# 任务书原始态·ceo1217-B2（holder 原生投递工具面补齐）

- charter-id: ceo1217-B2
- type: agile ｜ source: ceo-order ｜ anchor_depth: batch
- batch: ceo-1217-B2（裁定轮=CEO 2026-12-17 11:16:53 六条收执·集合=ceo-1217 四件）
- source_ref: CEO 六条裁定（BOD 施工令转派）+需求池 DEM-032 行（holder 会话原生投递通道工具面缺口）
- entry_ref: `2026-W51/company-demand-pool.md` DEM-032 行（入口件族·需求池）
- 排程约束：**CEO 口谕「14 点-18 点不施工」**——施工时窗避开今日 14:00-18:00（14 点前与 18 点后照常）

## 范围

holder 会话原生投递通道工具面补齐——dsh send 子命令等工具面补齐（接口新增→三类闸形触发）。注：TD-015 鉴权部分 12-14 已修（8713 token 名错位修毕）不重做；native 腿 fallback 合同现役照守。

## 验收锚

dsh send 子命令可用（真链路案·活体投递回执）；工具面缺口清单（SendMessage/ListAgents/dsh send 族）逐项补齐消解；测试绿。

## 时长预估与 SLA

预估≤2h 基线——SLA=树执行段逐树计。依赖=无。**排程=避开 14:00-18:00 窗**。

## 落点与路由

落点=TriRLC/dsh 面（R-local 域）——施工承接=FSD。
