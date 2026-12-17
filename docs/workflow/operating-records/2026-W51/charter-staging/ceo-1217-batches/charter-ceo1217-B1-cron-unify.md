# 任务书原始态·ceo1217-B1（四 daemon cron API 统一）

- charter-id: ceo1217-B1
- type: agile ｜ source: ceo-order ｜ anchor_depth: batch
- batch: ceo-1217-B1（裁定轮=CEO 2026-12-17 11:16:53 六条收执·集合=ceo-1217 四件）
- source_ref: CEO 六条裁定（BOD 施工令 11:18:14 转派·五进施工一留池）+需求池 DEM-030 §cron 统一面章（CEO 三档裁定 12-07 既定方案）
- entry_ref: `2026-W51/company-demand-pool.md` DEM-030 行（入口件族·需求池）

## 范围

四 daemon cron API 统一（CEO 三档裁定 12-07 既定方案落地·多条目归组改造）——TriRMC/TriRLC/TriMMC/TriMLC 四域 cron 接口面统一。条目=DEM-030② cron 统一面章全部。CTO P 段复核照守。

## 验收锚

四 daemon cron addJob/query API 形一致（contract 对表读数）；既有 job 存量兼容（cron-job-state-hygiene 纪律照守·nextRunAtMs 禁抹族）；测试绿+tsc 绿。

## 时长预估与 SLA

多条目归组改造（预估>2h 候 COO 拆树复核）——SLA=树执行段逐树计。依赖=无。

## 落点与路由

落点=TriCompany（跨域 cron 契约面·M 面主）——施工承接=FSD（CTO P 段复核）。
