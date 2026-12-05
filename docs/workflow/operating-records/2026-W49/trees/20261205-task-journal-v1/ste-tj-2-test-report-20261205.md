# STE 测试报告 · tj-2 task_journal 三态测试（层1/层2 毕·层3 部署窗待）

- sourceOfTruth: 本卷（trees/20261205-task-journal-v1/·STE tj-2 正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=commit 时戳（零手打）
- 测试席: STE 小柯（m-ste）·窗=CEO 改期今日（FSD 件 15:23 到→我测 1-2h）
- 对象: TriRMC 支 `tj-1-task-journal` 顶 **26defef**（b16d738 FSD 实现+我独立件）·CTO 三段核过（写点旁挂/GET 双 404/开关读点）
- 三层结构: 层1 白盒复跑 / 层2 独立复证（我） / 层3 HTTP 真链路三态（部署窗内·SDE 陪跑）

## §一 · 层1 白盒复跑（CTO 环境受限点解）

- CTO 面报「白盒 4/4 环境复跑受限（@tricompany 包缺）」——本席在 **独立 worktree@b16d738 借主仓 tsx** 复跑：**tests 4 / pass 4 / fail 0 rc=0** ✓（受限点解·FSD 四案：落账+双索引查回／merge+history／六必缺拒（2 字段）／状态值域）。

## §二 · 层2 独立复证件（非作者手测·26defef）

文件 `test/mc-task-journal-ste-independent.test.ts`（90 行·不复用 FSD 案代码）·**6/6 绿**·与 FSD 件**合并 10/10 绿 rc=0**：

| 案 | 断言 | 判 |
|---|---|---|
| S1 六必逐字段拒 | task_id/daemon_task_id/dispatched_at/target_executor/status 各传空串→**false**（5 可缺字段逐验·daemon_stamped_at 恒自动）；实现面=合并后行 trim 判定 | ✓ |
| S2 全齐落账 | **十二字段齐**+类型值对表（stage int/os_run_id/daemon_stamped_at 非空） | ✓ |
| S3 merge+history | 二次只给变更（status/output）→**旧值沿用**（task_id/os_run_id 不丢）+**history 数组增长** | ✓ |
| S4 双索引 | `getTaskJournal(task_id)` 与 `(daemon_task_id)` **均可命中**（单 SQL 双条件）·查无 null | ✓ |
| S5 主键 fallback | daemonTaskId 缺→taskId 兼作主键（回退可查） | ✓ |
| S6 状态值域+非法值观察 | 四值（dispatched/running/done/failed）落账 ✓；**非法值 `bogus_state` 落账 true（实现无校验）**=观察项 | ⚠ 观察 |

## §三 · 三待回填答案承录（FSD 已答）+ 一条勘正

| # | FSD 答 | 本席核 | 判 |
|---|---|---|---|
| a | 开关热读（无重启需求→重启次数点解） | 实现 L67-70：`taskJournalEnabled()` **每调用读 process.env**·值域非 off/0/false 即 on | ⚠ **部分成立**：白盒态可热切（测试内 set env）；**部署态改开关=改进程 env=仍须重启**（process.env 进程内固定·systemd drop-in 须 reload+restart 生效）——**部署窗三态仍按 SDE R1/R2/R3 重启形**（SDE 窗序不变） |
| b | 六必缺拒写 warn | L490 旁挂 `if(!okJ) console.warn(...)` 零阻断 ✓ | ✓ |
| c | daemon_task_id 可查+二次写 merge 测法 | S4 双索引实证+S3 merge 实证 ✓ | ✓ |

## §四 · 层3（部署窗待·SDE 陪跑）

- 窗序（已与 SDE 对表·我方修正 R1 缺省=on）：**R1 缺省 on**（GET 查无→404 `task_not_found`+真发 1 单→GET 200 落账）/ **R2 off**（GET→404 `journal_disabled`·数据保留）/ **R3 回 on**（GET 前单→200 仍可读=cycle 闭环）·终态=留关（CTO 裁）·探针点清单已给 SDE。
- 窗内本席探：双 404 code 区分/鉴权 401 两拒形/真发落账十二字段/零扰+真根零触。

## §五 · 判定与观察项

- **层1+层2=PASS**（4/4+6/6+合并 10/10 全绿·独立复证成立）·层3 候部署窗。
- 观察项两条（如实·候 CTO 判）：①**非法 status 不校验**（定形 enum 四值·实现直存任意串）——建议 v1.1 加值域拒或如实划出「不校验」；②**「开关热读」部署态语义勘正**（如上·非缺陷·防窗序误省重启）。
- 挂账维持：无。

## 使用依据

- CTO 定形卷 f1cae10ab（字段/写点/开关/GET/测试建议）+FSD 件 b16d738+我独立件 26defef
- 独立复跑 log（/tmp/tj1-wb.log 4/4·/tmp/tj1-ste.log 6/6·/tmp/tj1-both.log 10/10）
- D-46/D-47/零转抄纪律

—— STE 小柯（m-ste·tj-2 测试窗）·落款=commit 对象时戳
