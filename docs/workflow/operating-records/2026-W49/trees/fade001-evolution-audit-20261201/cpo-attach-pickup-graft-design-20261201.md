# CPO 卷 · fade-001 挂载拾取工作流嫁接设计（TriMMC 实践 × fade-008 PACE·CEO 21:27 令）

- sourceOfTruth: 本件（三面对照表+嫁接设计·=charter_pickup 设计输入·接 P1/P2）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 2026-12-01 21:27 原话「TriMMC 上挂在拾取是成熟的…CPO 去取过来，在咱们这设计成工作流和程序化的东西，也就是 fade-001 嫁接上 fade-008」（BOD 勘正：挂载拾取实例=**fade-008**·fade-007=上下文水库）
- 取证面（真读）：fade-008 `docs/execution/fade-008-governance-loop.md` §2/§3/§4/§5 全文 · TriMMC 本地检出 `src/orchestration/employee-scheduler.ts`（5 态机）+`docs/engineering/employee-orchestration-design.md` §3.3（调度器设计）+`src/task-controller/`+`src/fade/`（closing-gate/driver/store/state-machine）· 本审计环节 3/4/5 卷（fade-001 现状）· **如实注：TriMMC sg 运行面实测未取**（BOD/值席通道可转读数·本卷基于本地码面+设计卷）

## §一 · TriMMC 成熟实践摘录（工作流层面·样本+机制）

| 面 | TriMMC 做法（实锚） |
|---|---|
| **挂载承载** | `src/fade/`（store/driver/state-machine/closing-gate）——任务记录程序面落 store，driver 驱动状态机；非「复制文件到某目录」形 |
| **拾取** | `Employee Scheduler`：**5 态机 `queued → assigned / escalated → running / accepted / rejected → done`**（sub-task 递归调度）——拾取=从队列取并被调度器分配（程序面·全自动） |
| **派工** | `RoutingDecision → DispatchRequest → DispatchResult{assignedTo: employeeId}`——派工结果**指名到人（employeeId）** |
| **拆树** | sub-task 递归调度（任务可再分派子任务） |
| **校验/护栏** | 每员工并发上限（默认 1·CTO/CPO 2-3）／全局并发上限（默认 10·防 token 爆炸）／优先级队列 P0 抢占>P1>P2／超时 30min→**自动 ESCALATE 上级**／失败重试 2 次→第 3 次**切换备选员工** |
| **SLA** | 任务级超时 30min→escalate（**无「拾取校验 ≤1h」类显式 SLA**——对照缺口） |

## §二 · 三面对照表（挂载/拾取/派工/校验/SLA）

| 面 | TriMMC 实践 | fade-008 PACE 设计 | fade-001 现状（今晚环节 4 实锚） | 判 |
|---|---|---|---|---|
| **挂载（A）** | 程序面 store 落记录（自动） | 备料登记周平面登记面（charter-id+原始态件+台账挂行·**三锚齐=备料毕**·跨域五素信封）——人机协作面 | mount 复制到 `trees/`·**无消费者**（全仓零读取）·双路分裂（trees vs staging） | **参考面不同**：TriMMC 存程序面·fade-008 挂周平面·fade-001 挂了个没人读的树目录（fail） |
| **拾取（C）** | 调度器从队列取→路由→assign（5 态机·全自动） | **拾取三校验**（①原始态在周平面②charter-id 幂等查重③执行域值在四面矩阵·任一缺=fail-closed）+四面路由矩阵+**分野**（服务域全自动/本地域值守·部署脚本层封装） | **功能零存在**（代码/消费面/owner 三空缺） | fade-001 缺；**fade-008=规范、TriMMC=程序**——恰好互补 |
| **派工** | DispatchRequest→DispatchResult{assignedTo}·任务分到员工（employeeId） | 拆树权=**执行域**（charter-id:tree-id=1:n）·复核=COO·同工禁双树 | 机器 spawn 一体（无派工面） | TriMMC 指名到人=成熟；fade-001 直接「一人全做」（环节 5 错配） |
| **校验** | 并发上限/超时 escalate/重试 2 次切备选/优先级队列 | 拾取三校验+**幂等键=charter-id（登记面主键）**+同工禁双树 | 链外零段门管辖（A1 无对应段·环节 9） | 三层各有一套·**fade-001 最薄（无）** |
| **SLA** | 任务超时 30min→escalate | 备料→登记=当日·G1 分流≤当日·**拾取校验≤1h** | 无界（仅今晚我卷 6 补了回执 1 工作日界） | fade-008 最完整·TriMMC 缺拾取面 SLA |

**一句话**：**TriMMC=程序面成熟（5 态机/并发/超时/重试全在）·fade-008=工作流面成熟（三校验/四面路由/分野/SLA 全有）·fade-001=两缺**——CEO 令的「嫁接」=把两者拼起来落下。

## §三 · 嫁接设计（fade-001 挂载拾取工作流+程序化件·=charter_pickup 设计输入）

### 工作流六步（fade-008 C 面落形）

1. **挂载登记（A）**：mount 产 `mount-manifest.json`（R1）→ 登记面（charter-id+原始态指针+台账挂行）——**三锚齐才可拾**（fade-008 A 面对位）。
2. **拾取触发**：按**分野**——服务域（`M-service`/`R-service` 路由值）=**全自动**（DAEMON/cron 触发）；本地域（`M-local`/`R-local`）=**值守拾取**（值席）。分野封装=部署脚本层（CTO 三层合同照采·不混入契约）。
3. **拾取三校验（fail-closed）**：①原始态在周平面（manifest/charter 件在且非空）②**charter-id 幂等查重**（已拾=拒·与 P2 dup 拒咬合）③**执行域值在四面矩阵内**（`M-service|M-local|R-service|R-local` 枚举）——任一缺=**不拾取**+journal `pickup_rejected{charter_id, reason_code}`（每拒有名字·同「拒因可分」）。
4. **派工**：按 `owner_seat`（m-xxx·定名裁已结）拆任务卡（P1）→投递（P3 通道·notify 后必跟唤醒）→**DispatchResult 形=指名到席**（TriMMC 成熟形移植）。
5. **拆树**：拆树权=**执行域**（charter-id:tree-id=1:n）·同工禁双树（canonical tree-id）·复核=COO。
6. **留痕**：`charter_dispatched` journal（每席一条）+P4 回执起点（回执 seat 与 owner_seat 同源同形）。

### 程序化件（接 P1/P2 单）

- **状态机对齐（P2·在施）**：fade-001 pickup 态机建议按 TriMMC 5 态对齐命名——`queued(待拾) → dispatched(已派) → running/accepted/rejected → closed`——**不新造第二套态名**（两套=对表失基）；幂等键=`charter-id`（登记面主键·与 P2 dup 拒咬合）。
- **并发/超时护栏（P1 附带）**：每席并发上限、全局上限、拾取校验超时（**SLA≤1h**·fail 后 escalate 到 COS）、派工失败重试 2 次后切备选席——TriMMC §3.3 参数形照采（值候 CTO 定）。
- **落点**：`TriCompany/runtime/cognition/charter_pickup.py`（COS 面已定）+ 状态机持久位随 R1 manifest 同源。

### 与 COS 面咬合（COS 21:27 要求）

- 拾取输出=**派工单/通知**（COS 收口面同链）；三校验输入与 r2 收口判据/manifest 消费同源（禁两套权威）；拾取 audit（P5）=COS 台账。

## §四 · ETA（改造形）

| 段 | 内容 | ETA |
|---|---|---|
| 本卷（设计形） | 三面对照+六步工作流+程序化件形 | **今晚交卷=本卷** |
| P2 状态机（在施） | FSD 今晚在施→按本卷态名对齐（如未对齐=返工点） | 今晚核 |
| P1 实现 | 候 R1（manifest）+R2（双路合一裁向）→ FSD 落码 | 依赖齐后 ~半天 |
| 三校验+分野 | 随 P1 同批（fail-closed 拒绝码五分类） | 随 P1 |

## 使用依据

- CEO 21:27 令原话（BOD 勘正 fade-008）·fade-008 §2/§3/§4/§5（三校验/四面矩阵/分野/幂等键/拆树权/SLA）·TriMMC employee-scheduler.ts+design §3.3（5 态机/并发/超时/重试/DispatchResult）·本审计环节 3/4/5 卷

—— CPO 小乔（m-cpo·挂载拾取嫁接设计）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
