# SDE 读数卷·tj-1 v1 反查面部署+三态窗（R1/R2/R3+终态 off+七验）

- sourceOfTruth: 本卷（trees/os-deploytest-20261205/sde-tj1-deploy-readings-20261205.md）
- syncMode: write-time
- lastSyncedAt: 卷面时点锚=git commit 时戳（零手打·D-47 增补款正形）
- 执行席: SDE 小布（m-sde）·令源=CTO 定形 f1cae10ab+15:22-15:29 窗令（v1 反查面·CEO 批·今日段三）
- 联合面: STE 判据面（三态探针+真 HTTP 案）·COS 验收

## 部署面

- 部署对象=dev 顶 **`4ca65dcc1`**（含 c9e6036 路由序修+改名三笔+v1.1 微笔+STE 复证件全链）
- rebuild：rc=2·7 errors（既有 TS 债族：cao_approval/S7-ab/Path 等·记 dp009 tsc 批）·dist 码面全 emit（TCOS_TASK_JOURNAL=2·mc_task_journal=5）
- 旧 dist 备份（回滚锚）：`dist.bak-tj1-20261205T072749Z` + `dist.bak-tj1-r2-*`

## 三态窗（每态 daemon restart·drop-in 同文件 `tcos-taskjournal.conf` 改写值+reload）

| 态 | env | pid | 探针读数 |
|---|---|---|---|
| R1 缺省 on | 缺省 | 243423→243879 | GET 查无→**404 `task_not_found`** ✓｜STE：401 无 token ✓／真回调 POST /tasks/result 200+落账／GET 200 **十二字段全齐**／双索引 HTTP 备查 200 ✓ |
| R2 off | `TCOS_TASK_JOURNAL=off` | →244145 | GET 前单→**404 `journal_disabled`** ✓（统一码）｜数据物理保留（STE 库直读：真库=/var/lib/trirmc/mc-store.sqlite·行在） |
| R3 回 on | `TCOS_TASK_JOURNAL=on` | →244692 | GET 前单→**200 `{"status":"ok","task":{…}}` 十二字段逐字一致**=**开→关→开 cycle 闭环** ✓｜on 态查无恢复 404 task_not_found ✓ |
| **终态 off** | `TCOS_TASK_JOURNAL=off` | →244935 | **留关实证**：404 journal_disabled ✓ |

## 七验（终态）

| # | 验 | 读数 |
|---|---|---|
| ① | healthz 双字段（OS 起快验） | `{"ok":true,"service":"tri-company-os","legacy_service":"trirmc-os","port":8714,…}` ✓（起停快验·停后零余） |
| ② | task_journal 终态 | `404 journal_disabled`（留关）✓ |
| ③ | ActiveEnterTimestamp | 12-05 15:33:20 CST（新值）✓ |
| ④ | jobCount | **7**·degraded=true（既有面）✓ |
| ⑤ | 真根零触 | 消费戳=零 ✓ |
| ⑥ | 零扰 | trirmc active ✓ |
| ⑦ | env 终态 | TCOS_TASK_JOURNAL=off ✓ |

## 过程红与修复（R1 首轮探红→退修→重窗全绿）

- 首轮（4bf618d 面）：`GET /tasks/:id`→200 空列（非 404）——**根因=HTTP 路由顺序截胡**（`startsWith('/internal/v1/tasks')&&GET` 列表块先命中 return·`:id` 精确 regex 分支其后不可达）
- CTO 裁 a·FSD 修件 `c9e6036`（`:id` 精确块前移·sed 面实证序）→CTO 微审→合 dev `4ca65dc`→重窗全绿
- 教训入册（CTO 门禁补条）：「**库级绿≠HTTP 通**」=测试态≠部署态家族第三向（build-green-not-runtime-green 同族）·STE 补真 HTTP 案照

## 清理

- 审计卷/起日志 /tmp 面全清（0 件余）·STE driver 其自清·daemon 终态=新码+开关 off（留关）

## 补记（CTO 16:25 判 a·改名窗同源）

- **改名窗=已随 tj 窗合流完成**（CTO 判 a·不采独立门禁卷·卷面锚=其上线确认卷 `trees/20261205-task-journal-v1/cto-launch-confirm-20261205.md` 516d7dca2 §一+本卷七验①）。
- **改名 restart 需求由 BOD 上线 restart（16:17:58）一并覆盖**=「改名窗与上线窗同源」事实照（daemon 现跑新 dist·OS healthz 双字段已实证）。

—— SDE 小布（m-sde）·落款=见收信方 hook 现戳（正形 B）
