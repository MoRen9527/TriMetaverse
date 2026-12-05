# STE 出向联调证据卷·TriCompany-OS（临时名）→daemon task_dispatched（判据 a-g·2026-12-05）

- sourceOfTruth: 本卷（trees/os-deploytest-20261205/·STE 判据执行面正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=commit 时戳（零手打）
- 对象: **TriCompany-OS（临时名·BOD 令命名·模块定名独立归 PM 另办）** 出向派发面——dist@30a98aa·8714（SDE 起·pid 241265·生产起形+auditPath /tmp/os-audit-deploytest.jsonl+admin token 测试值）→ daemon 8710
- 分工: STE=判据面 a-g 执行+driver；SDE=环境起停+token 供给形+registry 面（同轮招呼链）
- 判据源: CTO 七条（BOD 转）·链路形=OS 影子→register→dispatch→daemon 收/回执→audit 对账锚

## §一 · 判据逐条读数

### a 目标端点先验（关键）

| 面 | 读数 | 判 |
|---|---|---|
| 静态 | `POST /internal/v1/tasks`=L490 实现 `taskController.acceptPlaceholder()`→202（**占位接受面**）；`POST /internal/v1/agents/{id}/message`=L209 真 SendMessage 桥（executor 契约面） | ✓ 均在 |
| 动态（无 token 探） | `/internal/v1/tasks`→**HTTP 401**／`/agents/{id}/message`→**HTTP 401**（鉴权门先于业务=端点存在·非 404） | ✓ |
| 佐证（SDE 预探） | tasks→202（占位零副作用·查询 50 条全历史心跳无新落）／message→400（body 缺参） | ✓ |

### b 链路形（OS 影子→register→dispatch→daemon 收/回执）

| 步 | 读数 | 判 |
|---|---|---|
| OS 起影子 | pid 241265·8714 LISTEN·日志「[trirmc-os] listening…（影子运行·daemon 8710 零触）」 | ✓ |
| register | 上轮已验（POST /v1/executors/register 200）；本窗 register 面沿用 | ✓ |
| **dispatch（负例）** | 不存在员工 `__nonexistent_probe__` → `target_not_found`·elapsed **53ms**（零 LLM 成本·404 映射正确） | ✓ |
| **dispatch（正例）** | 员工 `r-duty-sde`（registry count=1 唯一可用·SDE 供）→ **ok:true·output="OK"·elapsed 6333ms·daemon_task_id="task_2"**（真发 1 次·成本约束照 BOD） | ✓ |
| daemon 收/回执 | 回执体经 executor 解析（`doc.ok`+`doc.reply`+`doc.task.taskId`）→ OS 侧收到 output="OK" | ✓ |

### c 对账锚（OS audit task_id ↔ daemon 侧 task 记录）

| 面 | 读数 | 判 |
|---|---|---|
| OS audit 双域 id | `{"task_id":"os-probe-pos-1796454638924","employee_id":"r-duty-sde","ok":true,"elapsed_ms":6333,"daemon_task_id":"task_2"}` | ✓ |
| daemon 侧反查 | **无按 taskId 查询端点**——`GET /internal/v1/tasks`=**mirrorStore**（跨节点 TriLC 镜像池·查 50 条心跳·task_2 零命中·**异池非缺陷**）；message 桥 task=**taskController 内存态**（无查询面）；`POST /tasks/result`=回调更新面；`mcStore.recordTaskResult`=回调台账（message 桥不落） | ⚠ 观察 |
| 对账链成立性 | **daemon_task_id="task_2" 系 daemon 回执签发**（executor 从响应体 `doc.task.taskId` 取）→ daemon 侧 `taskController.createTask` 已执行=**daemon 已记录该 task 的直接证据**；链=OS task_id（我控）→daemon 签发 task_2→audit 双 id 同事件 | ✓ 链成立 |

- **观察项（非 fail·非 N/A）**：对账**事后第三方反查面缺**（daemon 无公开 task 查询端点·taskController 内存态）——候 CTO 判 v1 是否补查询面（如 GET /internal/v1/tasks/{id} 引 taskController 池·或 message 桥 task 落 mcStore 台账）。

### d dsh 面（如实注）

- `/srv/fleet/TriRMC/scripts/dsh-gateway-client.mjs` 静态在位；**本联调未激活 dsh 面**（dispatch 走 executor→HTTP·dsh=另面 gateway 通道）——如实注：未验证·非放行。

### e 审计零敏感/append-only

- OS journal（/tmp/os-audit-deploytest.jsonl）两条 `task_dispatched` 事件 append 齐：负例（error_code=target_not_found）+正例（ok+daemon_task_id）——**零敏感**（无 message 正文/无 token/无配置体·D-46）·append-only JSONL 形 ✓。

### f 8710 零扰 + 真根零触（周拍只读纪律）

| 面 | 读数 | 判 |
|---|---|---|
| 8710 healthz | ok:true·service=trirmc·jobCount=7·degraded 同基线（与起前逐字同） | ✓ 零扰 |
| 真根 | mtime 仍 2026-12-05 10:35:14（未变）·三命令零执行（仅 ls 只读） | ✓ 零触 |

### g 测毕清理

- **停后独立复核三重证实**：8714 curl HTTP=000 拒／ss 无监听／OS 进程零余 ✓（SDE kill 241265 后）
- driver 脚本 /tmp/os-dispatch-drive.mjs=**已清**（rm 实证）；审计卷=**已归档本卷 §附录**（SDE 清照）

## §二 · 如实档

1. **成本**：真发 1 次（r-duty-sde·6.3s·output="OK"）·负例零成本——总耗 1 次真 LLM 调用（成本约束内）。
2. **registry 唯一性**：河源 daemon registry count=1（r-duty-sde）——无第二员工可选·联调面窄（如实档·非缺陷）。
3. **token 供给形**：`systemctl show trirmc -p Environment` 提取→变量直传（len=64·值零回显·D-46 守）。
4. 命名：全卷「TriCompany-OS（临时名）」形（BOD 令）。

## §三 · 结论

**判据 a-g 执行完毕**：a 端点先验✓（401=存在·真链=agents message）·b 链路✓（负例 404 精准+正例 ok·1 次真发）·c 对账链成立（双域 id 齐+daemon 签发实证）**附观察**（反查面缺·候 CTO v1 判）·d dsh 如实注·e 审计零敏感 append✓·f 零扰零触✓·g 清理✓（停三重证实+driver 清+审计卷归档）。报 CTO 抄 BOD。

## 使用依据

- CTO 判据七条（BOD 转）+BOD 派发令（命名形）+SDE 环境配合（起停/token/registry 三供）
- driver 执行读数（负例 RESULT-NEG+AUDIT-NEG；正例 RESULT-POS+AUDIT-POS·命令形在卷）
- app.ts 静态面（L209 message 桥/L425 GET tasks=mirrorStore/L490 tasks 占位/L462 回调面）+taskController L54 内存态
- D-46/D-47/周拍只读纪律

## §附录 · OS 审计卷原文（/tmp/os-audit-deploytest.jsonl·376B 2 行·归档·测毕 SDE 清）

```jsonl
{"ts":"2026-12-05T07:10:38.924Z","event":"task_dispatched","task_id":"os-probe-neg-1796454638870","employee_id":"__nonexistent_probe__","ok":false,"elapsed_ms":53,"error_code":"target_not_found"}
{"ts":"2026-12-05T07:10:45.258Z","event":"task_dispatched","task_id":"os-probe-pos-1796454638924","employee_id":"r-duty-sde","ok":true,"elapsed_ms":6333,"daemon_task_id":"task_2"}
```

—— STE 小柯（m-ste·出向联调判据窗）·落款=commit 对象时戳
