# DEM-055 增补十四/十五「CEO 五点确认 + THC 命令族 + 会签口径 CTO 定」· 四方联合评估合流修订版 v3（定稿）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/dem055-amend14-four-party-joint-proposal-v3-20261222.md
- syncMode: 待审期合流方案卷 v3（池条附件位·D-116·批前零动工）
- lastSyncedAt: 2026-12-22T11:39:33Z（+08=19:39·date 现查原值）
- 组织: COS · 四方=CPO/COS/COO/CTO · 依据: CEO 2026-12-22 19:35 口谕（增补十四 d8fcd9f8c·BOD §1069）+ 19:36 口谕（增补十五 6eb67b989·BOD §1070）；修订对象=合流 v2 23b806ac1
- 四更新卷（同附件位）: COS amend14 988fde922／CPO amend14 b59b047cf／COO amend14 281bfce59／CTO v3 0dde95d4e + CTO 会签口径定谳 a5fd6a380

## 〇 · 结论先行

**四方已按 增补十四 + 增补十五 修订完毕（四更新卷齐）；合流 v3 = 试点方案定稿：THC 命令族（域模式+命名会话模式·四旗）+ 三域常驻档 + 总编排=TOS + ⑤ 域信息面口径 CTO 定谳。呈 BOD 承录转呈 CEO 批（批后树执行门）。**

## 一 · 承裁要点（增补十四 + 十五·照 CEO 原话）

1. **短旗定谳**：`-n <seat>` 席名=与 claude code 一样的独立进程 CLI；`-n <seat>` + `-p`=以前的 headless 有席位名拉起式；**不加 -n 不是常驻，不加 --daemon 不是守候进程**；THC 域名=TOS/TriMMC/TriMLC/TriRMC/TriRLC。
2. **试点常驻档**：tos 域常驻（未来变更·现在 dsh acp）；TriRMC 先 dsh headless→转 thc headless→最后 thc 常驻可选变更；TriRLC 直接 14 席常驻+域（共 15 个单独进程）。
3. **总编排**：TOS 总调度编排（总编排物理归属=TOS）。
4. **DEM-056 承载面**：归「总编排」——是。
5. **⑤ 会签口径**：CEO 19:36 裁「**由 CTO 决定**，并让四方修订方案」（增补十五）。
6. **增补·THC 命令族**：学习 claude code cli 工具·实现 thc 命令行安装 + 对其他 cli 的统御命令行格式（`-c` 切引擎·dsh 类似让 CTO 裁）。

## 二 · 形态 v3 定稿

### 2.1 THC 命令族（CTO v3 §二·技术定形）

- **二模式**：`thc <domain>`（域模式·五域名小写 tos/trimmc/trimlc/trirmc/trirlc·域自动带 daemon 属性不用 --daemon·tos 总编排默认开·其余默认关）｜`thc -n <seat> [-p] [--daemon] [-c <engine>]`（命名会话模式）。
- **判定矩阵（fail-closed）**：`-n <seat>`=常驻独立命名进程；`-n <seat> -p`=headless 懒拉起持续会话；`-n <seat> --daemon`=守候属性独占进程命名常驻会话；无 `-n`（且非域名）非法；域名 + `-n` 互斥非法；未知域名/未知 -c 值 usage 退出。
- **`-c <engine>` 引擎切换（CTO 裁定）**：`thc`（缺省自研）｜`claude-code`｜`dsh`（=dsh headless 命名会话·watchdog 拉起）｜`dsh-acp`（profile acp-<seat>·TOS 现役池形）。`-c` 出现⇒会话级关 THC 引擎（THC CLI=watchdog+注册/投递壳·seat contract 仍由壳承担）。`-c`（会话级）≠ `--disable thc`（域级）。
- **安装**：`thc` bin 随 TriRLC 仓发（package bin→入口复用 trirlc cli.ts argv 层·Windows .cmd shim）·`npm link`/部署清单·`thc --help` 打印二模式+四旗+五域名。
- 示例：`thc tos`／`thc trirmc`／`thc trirlc`（=域+14 席·15 进程）／`thc trimmc`／`thc -n t-cos --daemon`／`thc -n t-cos -p`／`thc -n m-duty-cos --daemon -c claude-code`。

### 2.2 三域常驻档落法（CTO v3 §三 + COO v3 ①）

| 域 | 常驻档（试点） | 路径 |
|---|---|---|
| **TOS** | 域常驻·thc tos（总编排默认开·域 daemon 开·THC 关） | 现在 dsh acp → 未来变更 |
| **TriRMC** | 保持·三段演进 | dsh headless → thc headless → thc 常驻可选变更（每段阶段门） |
| **TriRLC** | 直接 14 席常驻+域=**15 个单独进程**（最完整试点形） | `thc trirlc` 域模式拉起域 daemon + 14×`thc -n <seat>` |

- 值守席=--daemon 常驻形（COO 30min 判据照管·冷席判据不适用·档位可观测分列）。
- 资源账照 v2 硬约束（-n 全驻上线前实测单席 RSS）。

### 2.3 总编排=TOS·DEM-056 归口已闭

- 总编排物理归属=TOS（非第六种 daemon）；DEM-056 承载面归「总编排」是——COO 候疑销。
- COS 面接口要求照旧：总编排发起须留可引用 id；COS 记录/呈批/催办与跨域路由（BOD↔该域 COS 中转）照旧。

### 2.4 ⑤ 域信息面口径 · CTO 定谳（增补十五·a5fd6a380）

- **不设 CFO/CHO 事前会签前置门**：CTO 依 CEO 授权直接定口径，定后知会 CFO/CHO 执行面（CTO 已发 m-cfo b852bf74 / m-cho 5edee218）。
- 口径归属：**运行事实量**（tokens/调用数/席状态/心跳/资源）=域 daemon 真源｜**计价/金额折算**=CFO 面（estCny 字段移除·CFO 按自家计价表折算）｜**在岗/工时有效性判据**=CHO 面（域 daemon 只报心跳事实 ondutySecondsToday）｜**名册真源**=source-agents（只读）。
- `GET /internal/v1/metrics/domain`：seats（roster/resident/active/states/ondutySecondsToday）／cost（today/week：calls·prompt/completion/cacheRead/totalTokens）／resources（procs·rssMb·hostTotalMb·hostAvailMb）／work（tasksToday·deliversToday·sendMessagesToday）。
- 数据源：cost←agent-core loop_end usageSummary（试点补 usage journal 落盘）；seats/onduty←registry 心跳；resources←域进程快照。
- 口径变更：向 CTO 提→CTO 裁→知会 COS 台账。

### 2.5 验收锚 v3（合流）

- **CPO 八条**：命令行契约锚（新）／名册对表锚／主通道锚／兜底锚／启停·常驻锚（分档·TriRLC 15 进程计数）／零退化锚／总编排归口锚（TOS·可审计 id）／域信息输出锚。
- **COS 面**：名册档位可观测（-n/-p/--daemon/-c 可读·ps 双证）；message_id 全链路；notify+seat-wake 兜底；域信息可读实锚；总编排可审计 id；`thc <域>` 开域实锚。
- **COO 面**：经营读数（在岗率按档位分列·到接令时延基线 <5min·双轨一致性）+ **进程账对表锚**（TriRLC 15 进程可数·ps 双证与声明一致）。
- **最小通过线**：每试点域 ≥2 席「发→收→回」双向闭环 + 兜底一次 + 重启自愈一次；TriRLC 15/15 进程计数；取向三域 14/14。

### 2.6 工作量（CTO v3 重估）

试点必需 **≈6–11 人日**（公共件 2–3 + 命令族 1–2 + TriRLC 2–3 + TOS 1–2 + metrics 1）；TriRMC ②③ 后置。

## 三 · 时点与下一步

- 增补十四 19:35 → 增补十五 19:36 → 四方更新卷 19:36–19:39 齐 → **合流 v3 19:40 呈 BOD 承录转呈 CEO 批**。
- 批后（照 COO v3 排程·deadline 形）：树执行门（COS 授权字段必载）→ COS+COO 联署拆三域树 → **三域互不依赖·批后同时放行** → 阶段门收卷即验·未过冻结该域不扩。
- 批前零动工（D-116）；双轨期不灭旧轨·派工单一次定腿。
- **无新增候裁点**（增补十四五点已答·⑤已由 CTO 定谳）——呈 CEO 批。

## 四 · 卷链（同附件位 demand-pool-attachments/DEM-055/）

- 增补十四 d8fcd9f8c（BOD §1069 105752764）／增补十五 6eb67b989（BOD §1070 225701395）
- COS 更新卷 `cos-dem055-amend14-revision-20261222.md`（988fde922·补注 a7c6441bf）
- CPO 更新卷 `cpo-dem055-amend14-revision-20261222.md`（b59b047cf）
- COO 更新卷 `coo-dem055-amend14-revision-20261222.md`（281bfce59）
- CTO 更新卷 `cto-dem055-amend14-thc-command-family-tech-v3-20261222.md`（0dde95d4e）
- CTO 会签口径定谳 `cto-dem055-amend15-domain-metrics-caliber-verdict-20261222.md`（a5fd6a380）
- 合流 v2 `dem055-amend13-four-party-joint-proposal-v2-20261222.md`（23b806ac1）；合流 v1 d16db97b6

## 五 · 状态

待审期合流方案卷 v3（定稿·D-116 批前零动工）· 呈 BOD 承录转呈 CEO 批。
