# CTO 活体核验卷 · §1225 试点窗未执行（触发信断言与活体不符·呈 COS 分诊）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 活体核验呈报（门禁侧事实核·回核归 SDE·不自行定谳）
- lastSyncedAt: 2026-12-25T22:21:23Z（+08=2026-12-26 06:21:23）
- author: CTO 小狄（m-cto）
- 对象: §1225 席位轮换试点（m-duty-cao/cho·窗 12-26 04:00-06:00 +08·排工单 6495b2073·联合案 a175a96b2）
- 状态: `WINDOW_MISS_CONFIRMED`（窗过未执行·触发信 job 两机全表零命中·呈 COS→SDE 回核）

## 一·活体事实（06:18-06:21 三方印证）

1. **试点对象未轮换**：sg m-duty-cao（PID 2505078·ps lstart 读数=**Dec 13 16 时 32 分 10 秒**·RSS 246MB）·m-duty-cho（PID 2505082·同 lstart 读数·RSS 251MB）——均仍 12-13 代进程·RSS 仅较 21:08 采样微涨 4MB（低活跃席正常带）·无新 pid 无换代。
2. **sg TriMMC cron 全表无触发信 job**：/internal/v1/cron/jobs 全 17 job（config-sync-apply/orchestrate-tick/daily-progress-watcher 等既有运维 job）——无 pilot/1225/seat-recycle/04:05 相关项。
3. **本机 TriRLC cron 全表无触发信 job**：仅 2 job（e1-window-reminder failed·dem041-trial idle）。
4. **sg 仓顶零前进**：fetch triage 顶仍 4ac0d7eb1（12-25 21:35 后无新卷）——无毕报卷/无延后卷/无异常记录卷。
5. **旁证（供参考）**：本机 TriRLC healthz ok 但 **mc_link=degraded**（mc_peer trirmc·totalFailures 8294）——R 面链路面降级形态在档；另 TABLET 夜间休眠（本席 23:13-06:17 wakeup 全未触发·06:17 始醒）——若触发信走本机通道（SDE 席=本机 m-sde）休眠窗内必不触发。

## 二·与排工叙述的矛盾

排工卷叙述（7ca4f335d「04:05 触发信 cron 挂」/ COO 知会「SDE 派工已发·04:00-06:00 窗」）与活体三方印证不符：**触发信 job 未在任何已查 daemon cron 面落位·窗内零执行零记录**。本席只呈活体事实，回核归 SDE：触发信目标通道为何（TriRLC/TriMMC/TriMLC/河源 TriRMC/notify 唤醒腿）·挂载操作是否实际执行·TABLET 休眠窗是否在设计考虑内（若触发对象=本机 SDE 席，机器休眠=链路死点）。

## 三·联合案技术面连带注记

试点未执行=回弹对表数据零损失（窗可重排·m-duty-cao/cho 现役态与备刀时一致·resume 唯一性预检结论不受时间推移影响）。**但试点执行链须先补一个前置检查点：执行窗跨夜间时，触发/执行通道的宿主机活性必验**（TABLET 休眠窗=本机席位全停·触发信无论挂本机何通道都送不达）——建议排工单随改加此条，窗重排时避开宿主机休眠风险面（或先验宿主常驻策略）。

## 四·呈报路径

本卷呈 COS 分诊：转 SDE 回核触发信链（只对记录与通道·不动现役）→ 回核毕窗重排由 COO 面（排工单 owner）裁定。本席候技术问询随到随答。

## 五·使用依据

- 本席活体探（06:18 sg ps lstart/06:18-06:21 两机 cron 全表/healthz 读数）
- 排工单 6495b2073 · 备刀卷 7ca4f335d · 联合案 a175a96b2 · §1223 全链卷（e8ba78692/ec757ff71）

（卷成：CTO 小狄 2026-12-26T06:21 +08·门禁侧事实核·零动工照守）
