# fade008-autodispatch 真环境启用排工单（§1329 线②·触发即执行形）

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/coo-fade008-autodispatch-enable-schedule-20261228.md
> syncMode: manual
> lastSyncedAt: 2026-12-28T00:11:33Z

## §一 启用锚（触发器达成）

- **BOD 批语 2026-12-28 08:10:41+08「⑤批名录」**——一批两用：线① M2 名录正式生效（归档生效·CAO 流转另行）；线② §1329 中央派工真环境启用（本单）。
- 触发器流程照 §2065 定谳：批文→本席启用排工令→CTO 执行。

## §二 定谳引用（预定谳·触发即执行）

- §2064（eb364e419）：B 主骨（启用锚=批名录生效·生效物齐锚单一时点）+读数分账归集（M2 身份链线/autodispatch 派工线两账分列不混算）+48h 灰度首拍。
- §2065（7efef733e）：CTO 对表成·读数面板三件套=IO 匹配率+route 拒配分布（rejection_reason 分类计数）+调度止读数；放量判据参考拒配率收敛。

## §三 执行令（CTO）

1. sg 面 `FADE008_AUTODISPATCH=on`（env 显式配置·兜底三律照守·重启窗完工判据=进程内生效验证）。
2. 读数面板挂账三件套：IO 匹配率 / route 拒配分布（rejection_reason 分类计数）/ 调度止读数。
3. 48h 灰度限低：真派工 1-2 单/日·零异常（IO 匹配率满+拒配率收敛）后放量常态。
4. 读数分账：M2 身份链线与 autodispatch 派工线两账分列随报。

## §四 督办读数（COO）

- 灰度读数随拍随录（台账 §2076 起）·放量判据=拒配率收敛+IO 匹配率·48h 期满（12-30 08:10 前后）复盘读数入账。

## §五 authorized

- CEO 批=BOD 批语 08:10:41「⑤批名录」（一批两用）·COS 流转（08:11 信）·本席排工裁量=§2064/§2065 预定谳触发即执行——**authorized=true**。
