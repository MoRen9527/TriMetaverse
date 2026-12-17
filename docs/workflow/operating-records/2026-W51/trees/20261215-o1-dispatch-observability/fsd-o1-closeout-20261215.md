# FSD 施工收口卷 · O1 dispatch 可观测闭环（根因归档+三态日报·毕报）

- author: FSD 小全（m-fsd）
- 令源: BOD O1 派工令（2026-12-15 22:01 收·CEO「01批」·候决 1 补派）·方案依据=survey 卷 §六 O1（bod-tos-r-chain-survey-20261214.md 6efc741a8 系）+CTO 审阅卷（cto-chain-survey-review-20261214.md「采·优先级高」）；§三七七=BOD 指涉补答（bod-duty-ledger.md 面域勘正笔·TriMLC=施工面照准）
- 接令回执: 2026-12-15 22:01（D-15）；§三七七 指涉缺口已呈报·BOD 22:03 补答确认照准
- 落卷时刻: 2026-12-15T14:12:01Z / 22:12:01+0800（date 现查原值）
- 状态: `done`（两件毕·验收锚三条全落·毕报回 BOD）

## 一、件① escalated 根因细勘收线（根因归档）

### 1.1 数据面（只读·零在役变更）

- journal 实位=TOS 39.108.232.105 `/var/lib/tri/tricompany/dispatch-journal.jsonl`（TCOS_DISPATCH_JOURNAL env 现查·/proc/148851/environ；tcos.service WorkingDirectory=/srv/deploy/tricompany/current·User=fleet）
- 只读副本拉取：155 行·239,494 B·落本地探针目录 `TriCompany/.probe-o1-dispatch-20261215/dispatch-journal-copy.jsonl`（验收产物不进生产位）；journal 末次写=12-14 22:43+0800·tcos.service restart=12-15 02:50:46 CST（ExecStart 现查）→重启后零新派工·在途归零
- 解析：撕裂尾 0·解析失败 0·行谱全可读

### 1.2 终态谱（21 任务·后行胜）

| 终态 | 件数 | 附注 |
| --- | --- | --- |
| delivered_native | 3 | 原生直投成功 |
| delivered_bridge | 11 | 含 3 件 NATIVE_UNSUPPORTED→桥兜底（§1.4） |
| **escalated** | **7** | 12-12~12-13 窗·末件 12-13T19:09Z·其后零新增 |
| in_flight | 0 | 重启后归零 |

事件谱：dispatch_created 21·escalated 18（含 route_history 事件）·delivered_bridge 11·native_first_requested 9·bridge_fallback_started 9·nudge_sent 17·**nudge_failed 12**·escalated_sent 9·**escalated_failed 2**·delivered_native 3·heartbeat 5·submitted 5·closed 2·task_parked 1·bod_notify 2。

### 1.3 escalated 七件分族读数+逐族根因

| 族 | 件数 | 任务（域显示=TD-024 标准键归一） | 逐族根因 |
| --- | --- | --- | --- |
| auth_401 | 2 | bod-terverify-1797076696（r-cos@rlc·12-12 11:58·direct_cos 形）·takeover-probe-1（r-cos@rlc·12-12 21:10） | TOS→域 daemon 投递面 `daemon dispatch returned 401`——12-12 恰=B1 写入面统一鉴权上线窗（b1-writeauth 判据卷同日落），TOS executor 持 token 与 daemon 门值面错位窗（运维配置窗·非码面逻辑）；**12-13 后零复发=配置对齐自愈**，与 CTO 审阅卷「401 log 形 P3 债同族」定性互证 |
| unreachable_route | 5 | f3dc99c5（r-cos@rlc·12-12 13:59）·takeover-probe-2（r-cos@rlc·12-12 21:15）·bod-b8-4-verify-1797139683（m-cfo@mlc·12-13 05:28）·e0f241e4（r-duty-sde@rmc·12-13 18:59）·1b67d3d9（r-duty-sde@rmc·12-13 19:09） | `daemon unreachable: fetch failed` 连接层——隧道/路由链 12-12~12-13 窗未就绪段（rlc 隧道腿/rmc 直连段/mlc 本机段三向皆现=路由面系统性窗·非单点）；**12-14 route-restart 后 dispatch 复通**（survey 卷 §五实锚「escalated→delivered_bridge 翻转」+12-14 20:12 fsd-b10-auth-r-cos 案 delivered 旁证）——时间相关性闭环 |
| 席不存在 | 0 | — | 窗内无 SEAT_NOT_FOUND/NATIVE_NO_TARGET 族 |
| 超时 | 0 | — | 窗内无 NATIVE_TIMEOUT/TASK_TIMEOUT 族 |

**收线结论**：escalated 根因族=**鉴权 rollout 窗配置错位（401·2 件）+路由链未就绪窗（fetch failed·5 件）**，两者皆为 12-12~12-13 过渡窗运维面状态·12-14 route-restart 收口后零复发（escalated 末件 12-13T19:09Z·至今 0）；旧挂账线（B10 期「候 COO/CTO」）自此收线归档，无在役缺陷遗留。

### 1.4 相邻观测（非 escalated·同观测族）

- **NATIVE_UNSUPPORTED→桥兜底 3 件全成功**（b1-t3@rmc 12-12·52b60b18@rmc 12-13·2ed7890d@rmc 12-13）：rmc 域 dsh 形无原生 SendMessage 能力=M2 native-first 设计内形态（native 先行→显式 unsupported→桥兜底一次）——**零丢失零缺陷**，bridge 兜底面健康实证。
- **nudge_failed 12 件**与 escalated 同源同窗（supervisor 催办走同 executor 投递链·12-12~12-13 窗·takeover-probe-3 四连失败 12-12 21:53~23:55 时任务本体已 delivered_bridge=催办失败不影响主投递终态）；escalated_failed 2 件同窗。

### 1.5 缺陷单候选（照令只列候裁·不抢修）

| # | 类型 | 事实 | 候选修形 | 窗 |
| --- | --- | --- | --- | --- |
| D-OC-1 | 观测缺口 | direct_cos 形 escalated 事件无 reason_code 字段（bod-terverify 谱 `{event:"escalated",direct_cos:true,error:...}`）——分族需 error 文本兜底 | escalated 事件补 reason_code 字段（native-first-router direct-cos 路径小改·src/os 面） | TD-024 P2 release 窗后另窗候裁 |
| D-OC-2 | 观测缺口 | nudge_failed 事件 payload 零细节（{}）——失败因不可观测 | nudge 失败事件补 error/reason 摘要（task-supervisor 面） | 同上候裁 |
| — | 闭环确认 | B10-③① bridge-leg marker 形（11-29 实锚族）本窗 155 行零复发 | 无（已闭环确认） | — |

## 二、件② 三态日报·脚本面（读数可拉取）

- **脚本路径**: `TriCompany/scripts/dispatch-journal-daily-report.mjs`（分支 o1-dispatch-observability·tip 28d8c01·base dev f1e630a·1 file +149——零 src/os 触·TD-024 P2 窗避让照令）
- **用法**: `node scripts/dispatch-journal-daily-report.mjs [journalPath] [--threshold N] [--pretty]`——缺省路径=env TCOS_DISPATCH_JOURNAL→TOS 现役位；输出单 JSON（三态计数/在途/近 24h 窗/escalated 五族分族/逐件清单/超阈告警/supervisor 事件读数）；可 ssh 拉（`ssh fleet@39.108.232.105 "node ..."`）或本地对副本跑
- **告警族**: ESCALATED_THRESHOLD（escalated 总数>阈·缺省 1）·STALE_IN_FLIGHT（在途>24h）·ESCALATED_LAST_24H（近 24h 新增 escalated>0）
- **自测双验**:
  1. 真数据实跑（在役 journal 只读副本·--threshold 5）：states=3 native/11 bridge/7 escalated/0 在途·families=auth_401 2+unreachable_route 5+席不存在 0+超时 0·**告警触发正确**（ESCALATED_THRESHOLD 7>5）·supervisor 读数=nudge_failed 12/escalated_failed 2/bod_notify 2·parse_failures=0——样例输出=`.probe-o1-dispatch-20261215/sample-output-real.json`
  2. 合成 fixture（`.probe-o1-dispatch-20261215/fixture-alerts.jsonl`）：STALE_IN_FLIGHT（53h 在途）+ESCALATED_LAST_24H+auth_401 分族三路径全触发·撕裂尾容忍 parse_failures=1 rc=0
- **域键显示**: TD-024 旧/新键双读归一显示（r-hy→rmc 等自含表·与 cos-handles 同表对齐·历史旧行落盘零触——TD-024 release 后读面自然全标准键）

## 三、验收锚对表（照令三条）

| 锚 | 落点 | 状态 |
| --- | --- | --- |
| ①根因归档卷（分族读数+逐族根因+缺陷单如有） | 本卷 §一（分族表+逐族根因+缺陷单候选 2 条候裁） | ✓ |
| ②日报读数可拉取（脚本路径+样例输出） | §二（脚本 28d8c01+真数据样例+fixture 自测） | ✓ |
| ③零在役变更（本窗） | journal 只读拉取·零 src/os 触·零写面（scp 只读副本到探针目录） | ✓ |

## 四、版本面与后续

- O1 脚本=独立版本件：分支 `o1-dispatch-observability`·tip `28d8c0183a9ca0ff377df14348d83efc206cb50b`·base f1e630a（dev 顶）·diffstat 1 file +149·selftest=真数据+fixture 双验（§二）——**禁直推 dev·五要素随毕报转呈 CTO DEM-024 窗审批合入**（scripts 面新文件·与 TD-024 分支零交集）
- 定时巡检挂窗（cron/schtasks 化）=后续窗候裁（本窗只交脚本面·拉取形已可入日报链）
- 缺陷单候选 D-OC-1/D-OC-2 候 COO/CTO 裁（TD-024 窗后）
- next_agent: BOD（毕报验收）+CTO（脚本五要素审批合入）

## 使用依据

- BOD O1 派工令（2026-12-15 22:01·含 §三七七 补答 22:03）；survey 卷 §五/§六（6efc741a8 系）；CTO 审阅卷 O1 行
- TOS 活体现探：/proc/148851/environ（journal 路径）·ExecStart（restart 时点）·journal 只读副本 155 行实勘
- TD-024 closeout 卷（域键归一显示对表·fsd-td024-closeout-20261215.md 2bda4e6c7）；B1 判据卷（401 族窗期旁证 b1-writeauth 同日）
