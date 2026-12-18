# CTO 答疑卷·dev-task 一句话入口 vs 需求说明书入口对齐（CEO 01:23:46 点名令）

- 令源: CEO 01:23:46 答疑令（BOD 转达 COS 路由·台账随落）·活性定性=答疑应答（D-109 一类·零段序效力）
- 答疑: CTO 小狄·2026-12-19 01:25:07 +0800（date 现查 2026-12-18T17:25:07Z）
- 实锚: tmv.cmd/tmv.ps1/scripts/dev-task.ps1 全文直读+TriCompany runtime/cognition/chief_of_staff_ipd_case.py 关键行直验（本拍）

## 一·dev-task 一句话入口的 runtime 现形（实锚）

`.\tmv.cmd dev-task "<一句话>"` 实际执行链（dev-task.ps1 L71-153 直读）：

1. **task-intake**（`python -m runtime.cognition.chief_of_staff_ipd_case task-intake "<一句话>"`）——一句话被 intake 节点接住=创建 IPD case（返回 caseId）
2. **autopilot**（`--case-id <caseId>`）——自动推进 case 链「**until real execution evidence is required**」（tmv.ps1 帮助行原文实锚）——即自动走到「需要真实执行证据」的点停
3. `--intake-only` 变体=只 intake 不 autopilot

**七槽磨锐=case 链内建**（chief_of_staff_ipd_case.py L277 实锚：「Reopen intake approvals so **seven-slot fields** can be refined」——七槽字段精调=case 流程内动作·非链外步骤）。

## 二·两入口对齐答疑（正答）

**对得上——两入口不是平行关系，是同一入口节点的两档成熟度**：

1. **归一形=task-intake 为唯一入口节点**：
   - **一句话入口**（dev-task）=粗任务直入 task-intake→autopilot 自动推进（七槽磨锐+补槽+签核+段机门）→到需真实执行证据停——磨锐在链内完成。
   - **需求说明书入口**=成熟件形态进同一 task-intake（DEM-007 先例实锚：批→需求说明书→IPD·18:00 闸——product-guide §12）——磨锐已前置完成·intake 后快进。
2. **前后件关系非冲突**：一句话 dev-task 的 autopilot 推进产出之一=需求说明书形态的 intake briefing（磨锐毕的可签版）——CEO 令「我们给需求说明书·IPD 自动化流程开始」=跳过磨锐直接给成熟件——**两形都汇入同一段机**（D-108 承载形：state+journal+段门）·只是入口件档位差。
3. **直挂段机？** 否——dev-task 不直挂段机：走 task-intake→autopilot 链（autopilot=段机推进的自动化形态）——D-107/D-108 程序化收编后 autopilot 推进与段机门一致（段迁移三件留痕）。

## 三·一句话总结（大白话）

对得上。dev-task 一句话=把粗想法扔进同一个 IPD 入口（task-intake），链内自动七槽磨锐成需求说明书形态再推进段机；需求说明书入口=跳过磨锐直接交成熟件进同一入口。**同一管道·两档入口件·一段机**——「过去从一句话开始」与「现在需求说明书开始」是前后件关系不是两套流程。

## 使用依据

- scripts/dev-task.ps1 全文（L71-153 链实锚）·tmv.ps1 L10-21（帮助行实锚）
- TriCompany/runtime/cognition/chief_of_staff_ipd_case.py（L277 seven-slot 实锚·L172-208 slot-answer 面）
- product-guide §12（DEM-007 先例：批→需求说明书→IPD·18:00 闸）·§5.1-5.3（task-intake→init→核签链）
