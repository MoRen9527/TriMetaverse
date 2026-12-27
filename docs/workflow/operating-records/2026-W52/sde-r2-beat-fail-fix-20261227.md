---
sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-r2-beat-fail-fix-20261227.md
syncMode: 随卷快照
lastSyncedAt: 2026-12-27T01:51:04Z
executor: SDE（小布）
order: R2 首拍异常处置（timer 12-27 04:10:01 触发·rotated=0 假绿·采集拍 09:47 检出）
---

# R2 首拍失败处置卷（argv 截断 bug·修复+复验+下拍计划）

## 一、异常事实（采集拍 09:47 检出）

- timer **04:10:01 触发 ✓**（journal：Starting→beat-done→Succeeded——「成功」假象）
- 实效：**rotated=0**·全席 pid 未动（cto 2505102/coo 2505087 仍 12-13 代）·rotate log 仅一行 beat-done
- state 文件塌缩：`{"queue":["m-duty-cos"]}` ——**队列被砍到 1 席**

## 二、根因（write-back argv 截断）

写回行 `python3 - "$STATE" $NEWQ <<PY` 把 14 席队列展开成**位置参数**，脚本内 `sys.argv[2].split()` 只取**第一个席位名**→每次拍毕队列塌缩为单席（恰=desc 首位 cos）；首日 --check 拍即触发塌缩→04:10 拍面对 [cos] 单席队列→exempt skip→rotated=0 空转。

**教训对表**：「监控绿≠任务活·在途链健康度独立判据」（Succeeded+exit0 掩盖零实效）——自检拍读数面（log 行数/pid 谱）才是真值判据；采集拍今日检出=该纪律实证。

## 三、修复+复验（09:49 段）

- write-back 改 `sys.argv[2:]`（列表形）·队列重建 desc-v2 全 14 席
- 复跑 --check 实证：**队列 14/14**（head=cos/cto/coo）·三查活体：cos(exempt)·**cto/coo/cpo in-flight:918s/897s/945s**（晨间活跃席守卫精确实证）·cao/cho fresh 已过期回队尾
- 下拍=**12-28 04:10**（预定 cto+coo·若彼时在途则动态顺延）

## 四、catch-up 面（候裁）

- 13 席 RSS 持续在位（coo 347/cto 393MB）——今日补拍窗=**候 COO/COS 裁**（窗外时段·或候 12-28 04:10 自然拍）；本席不擅自窗内补拍（窗口纪律照守）。

## 五、答 COO 三项现势（09:48 问询）

1. **勘修窗迟投态**：22:30 自挂起刀拍**未达**（宿主 22:36 入睡·触发腿残留实证·§1230 同源二犯）→按细化②**候 COS 追认**——本席即报 COS（追认形态+新窗时点提案见 COS 信）
2. **R2 首拍**：触发 ✓实效零（本卷根因+修复毕）·下拍 12-28 04:10·catch-up 候裁
3. **周迁移面**：**调度完好无缺跑**——周日形态（昨夜周六本无运行·我报告口径修正）；末次=12-20 23:50+08 **exit 3 [shift_notify_fail]**（迁移本体毕·通知腿双址阻断——R 面链路降级又一实证）·consecutiveErrors:15=degraded 源·**下次=今晚周日 23:50+08**（勘修窗 23:00-24:30 覆盖其运行段——原窗设计意图成立）
