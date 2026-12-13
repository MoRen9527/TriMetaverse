# B8-3 桥投递接线段卷（M-2/M-3/M-4/M-5 四合一·端到端真链路案）

- **tree**: 20261213-tos-b8-resident-bridge（BOD 三裁①前置·施工段 2026-12-13T12:59-13:11+08·落卷时点见尾戳）
- **operator**: FSD（小全·m-fsd）
- **码锚**: TriMLC 仓 **63801ee**（resident-dispatch.ts 176 行+keeper v3 扩 78 行+test 112 行·365 insertions）

## 四件读数（单测 5/5+keeper 零伤 5/5+端到端真链路案）

### M-4 · 身份链+信封+去重
- 信封 `[TCOS_DISPATCH msg_id nonce source_seat]`（J6 形·build/parse 双向单测 PASS）。
- **msg_id 去重 map**：重复投递返原回执·**stdin 零重写**（单测 sent=1 断言+端到端 E2E-2 `duplicate:true` 实锚）。
- journal JSONL：`delivery_form=resident-stream`+`session_id`+`turn_seq`+priority+event 五段全记（accepted→sent→result 事件链单测 deepEqual 断言）。

### M-5 · 输入仲裁队列（与 B10 共用层单独立件照准）
- per-seat 独占序 **CEO(0)>人工(1)>任务(2)>催办(3)**——优先级插序+同序 FIFO。
- **busy=入队受理非拒**（倒退防单测 PASS——remind 排任务后 position=1·CEO 插队 position=0）。
- 泵序实证：t1(task)→c1(ceo 插)→t2→r1(remind)——四件全清 queueDepth=0。

### M-2 · 投递确认两段形（202 口径·B7 同源）
- 受理段：`accept()` 即回 `delivered_resident`+`queued_position`（HTTP 202 形）。
- 结果段：result 行到达→`onResult` 异步回写（`B8_RESULT_CALLBACK_URL` env·POST {seat,msgId,result,delivery_form,session_id}）+journal result 行。
- **候面如实注**：daemon 侧 `/v1/dispatch` 同步等改 202 转发=daemon 改码面（纯加法 resident 路由·重启窗激活·零触现役照守）。

### M-3 · interrupt 接线（协议真值勘正形照守）
- waiter 240s 缺省（accept opts 可注·T-10 内层语义）——超时→`control_request/subtype=interrupt` 帧写→**result（error_during_execution 真值）到才释放**→泵下一件（串轮防单测 PASS——aborted result 后 next 即发+busy 面断言+全清断言）。

## 端到端真链路案（UI 交付渲染门家族照守·新端点真链路）

| 步 | 读数 |
|---|---|
| keeper v3 HTTP 起（独立测试席 b8-probe-disp·口 18719 候勘空闲） | 口文件落+live 册 pid=25988 idle |
| POST /deliver e2e-1 | **202 `delivered_resident:true` queued_position=0** |
| 真 stdin→真 result | journal 三段链：accepted 05:09:20→sent→**result "E2E-OK" 05:09:23（3.2s 回）** |
| 重复投递同 msgId | **202 `duplicate:true`**（去重返原·stdin 零重写实锚） |

## 勘障如实（三笔）

1. accept 缺省 waiterMs 未用构造 opts（interrupt 单测首败真因）——`this.opts.waiterMs ?? DEFAULT` 修。
2. queueDepth 断言面：next 已发=current 占 depth=1 正常（非挂）——断言改 busy+全清两段。
3. 测试 require 残（ESM）——import 形修。

## 零触现役照守

- m-rdt 常驻零扰（pid 7288 在役未触）——端到端面=独立测试席 b8-probe-disp（孤儿清毕·live 册零 probe 残留）。
- daemon 改码面=纯加法（resident 席才走 keeper 新链·fork 席行为零变）——**激活=重启窗即生效·候灰度窗合排**（如实注）。
- 过渡期现役 m-rdt 的 TOS 派工=旧 fork 旁路（实证 1 B 形可达·旁路写权面·接线毕切新链）。

—— 小全（FSD·m-fsd）·落卷时点=2026-12-13T13:11:2x+0800（date 纪律·commit 时戳为准）
