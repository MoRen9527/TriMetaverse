# DEM-055 增补十三「CEO 四裁点之裁」四方联合评估 · 合流修订版 v2

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/dem055-amend13-four-party-joint-proposal-v2-20261222.md
- syncMode: 待审期合流方案卷 v2（池条附件位·D-116·批前零动工）
- lastSyncedAt: 2026-12-22T11:04:15Z（+08=19:04·date 现查原值）
- 组织: COS · 四方=CPO/COS/COO/CTO · 依据: CEO 2026-12-22 19:01 口谕（BOD §1066·commit 9feb55882·DEM-055 增补十三）
- 修订对象: 四方合流卷 d16db97b6（增补十二·v1）；四修订卷=cos/cpo/coo/cto amend13（见 §七）

## 〇 · 结论先行

**四方已按 CEO 四裁点修订完毕（四修订卷齐）；合流 v2 呈 BOD 承录转呈 CEO 确认余下候裁决点。**

一句话形态 v2：**「统一」在骨架与契约，不在引擎选择**——三域三配置（TOS / TriRMC / TriRLC），命令行四档（`-n` / `--headless`·`-p` / `--daemon` / `--disable thc`），新增「总编排」层（全公司制度流程调度总流程·物理承载试点=TOS 域），域 daemon 管本域管理并新出成本/人力信息面（裁点 4）。

## 一 · 承裁（照 CEO 原话·不改写）

1. **裁点 1 命令行分档**：`-n`=启动即 14 席常驻；`--headless`/`-p`=冷席按需；`--daemon`=守候属性；`--disable thc`=只有域。
2. **裁点 2 试点分工 + 总编排新定**：新加「**总编排**」——internal/v1/agent、tasks/submit 等归入总编排调度总流程；IPD、FADE 等未来都总编排来做（全公司制度流程）；**daemon 负责本域管理**（本域识别、席位维护、工作维护、通信维护等）。试点三域：**TOS**=TOS 域（启用总编排·开域 daemon·关闭 THC）+dsh acp；**TriRMC** 保持（关闭总编排·开域 daemon·关闭 THC）+dsh headless；**TriRLC**=（关闭总编排·启用域 daemon·启用 THC）域+CLI 都自研。
3. **裁点 3**：方案 A 退位；把其中与设计有关有用的提出来（比如拆模块）。
4. **裁点 4**：域 daemon 功能开启还需给 CFO、CHO 等提供各域的成本和人力信息。

## 二 · 形态 v2（四方一致）

### 2.1 三域三配置矩阵（照 CEO 裁·技术落法 CTO v2 §三）

| 域 | 总编排 | 域 daemon | THC | 席位引擎/形 | 施工量 |
|---|---|---|---|---|---|
| **TOS** | **启用**（总编排宿主） | 开（8708 TCOS） | **关闭**（--disable thc） | **dsh acp**（DEM-054 14 席 acp 池·现役） | ≈1–2 人日 |
| **TriRMC** | 关闭 | 开（8710 河源） | 关闭 | **dsh headless**（保持·对照臂） | 0 |
| **TriRLC** | 关闭 | 开（8711 目标机） | **启用** | **自研 THC**（域+CLI 都自研·主验域） | ≈2–3 人日 |

- 「统一」=骨架与契约（一域一 daemon + N 席按名册·按名寻址·SendMessage·兜底·审计锚）**不在引擎选择**——各域按各自配置验收（不得拿 TOS 的 THC 关判形态失败）。
- SendMessage 主通道首验在 **TriRLC**（TOS 席位面走 dsh acp·收信面 ACP 客户端持有者）。
- 零退化锚：TOS DEM-054 dsh acp 池现役不打断；TriRMC 保持（0 施工·回归对照）。

### 2.2 命令行四档（裁点 1·CTO v2 §一）

| 旗位 | 技术语义 | 作用于 |
|---|---|---|
| `-n` | 常驻档：启动即按 roster 预拉 N 席（现 14）·每席一独立命名进程·拉起后不回收 | 席位面 |
| `--headless` / `-p` | 按需档：首次 deliver 拉起（`-p`=一次性跑完即退） | 席位面 |
| `--daemon` | 守候旗（与席档位正交）→ 域 daemon 常驻 | 进程属性 |
| `--disable thc` | THC 关断·只启域 daemon（合法态） | 席位面总闸 |

- 组合矩阵：`--disable thc` 与 `-n`/`--headless`/`-p` 互斥（fail-closed）。
- **短旗歧义（R11·候 CEO 一字）**：现 TriRLC `-n <seat>` 席名参数 vs 裁点 1 `-n` 常驻档——候裁（见 §六-1）。
- 资源账硬约束照旧：`-n` 全驻档上线前须先实测单席 RSS（TOS 7456MB 总/6530 可用·14 席估 1.4–2.7GB＝19–36%）。

### 2.3 总编排 ↔ 域 daemon 边界（裁点 2·CTO v2 §二 + CPO 三层 + COS 接口）

- **总编排**=全公司制度流程调度总流程层（IPD、FADE 等未来都归它；tasks/submit、/internal/v1/agent 等入口语义归总编排）·**物理承载=试点 TOS 域（不新增第六种 daemon）**·跨域一律经总编排。
- **域 daemon**=本域管理四件：本域识别·席位维护·工作维护·通信维护（+裁点 4 域信息面）。
- **席**=干活单元（一席一进程）。
- **三层不越位（CPO）**：总编排管流程调度·域 daemon 管本域承载·席管干活；**COS 记录/呈批/催办职能与跨域路由（BOD↔该域 COS 中转）照旧**。
- 接口：总编排→域 daemon=`POST /internal/v1/agents/{employeeId}/message`（TOS routes 照旧）+ 8708 `/v1/dispatch`；域 daemon→总编排=result 帧+状态+metrics。
- 试点期：`tasks/submit` 与 `/internal/v1/agent` 物理位置不动（零动工）；「总编排启用域」才走总流程；TriRLC 代转绕法（增补九）=总编排选域职责·列退役候选。
- **增补十归口**：按裁点 2 归入总编排调度总流程（不再是孤立二选一）——「调用域干活」入口归总编排·须留可审计 id+席名对齐。
- **COS 面接口要求**：总编排发起的调度须留可引用 id 供台账对表；COS 记录中枢不并入总编排。

### 2.4 方案 A 退位 + 可提取设计件 6 条（裁点 3·CTO v2 §四）

- 增补二方案 A 本体退位（退位≠删除·留档）；原 v1「留对照/回落候选」表述作废。
- 可提取（CTO）：①会话表数据结构→seat registry 会话字段；②每回合现读配置→seat contract per-turn config 条款（与增补四同调）；③单飞锁沿用；④transcript 落盘+resume 现役照用；⑤拆模块（会话表/turn runner/transcript store/单飞锁→agent-core 可组合模块）；⑥env 快照痛点→per-turn config 条款。

### 2.5 裁点 4 · 域 daemon 成本/人力信息面（CTO v2 §五 + CPO/COS 面）

- 新增只读 `GET /internal/v1/metrics/domain`（loopback+域 token·fail-closed）：seats（roster/resident/active/states/onduty）/cost（today/week：calls·tokens·cacheR·estCny|null）/resources（procs·rssMb·cpuPct·host）/work（tasks/delivers/sendMessages）。
- 数据源：成本=agent-core loop_end usageSummary（**试点补 usage journal 落盘**）；人力=source-agents roster+registry 心跳；资源=域进程快照。
- 口径：**计价归 CFO 面·在岗/工时归 CHO 面**（本卷只给形状·提请 CFO/CHO 会签）——域 daemon 功能开启前置门之一（COO）。

## 三 · 验收锚 v2（合流·四方）

- **COS**：①名册对表锚（档位可观测·ps/CIM 双证）②主通道锚（SendMessage 双向实锚+message_id 落卷）③兜底锚（notify+seat-wake）④新增：域 daemon 成本/人力信息可读实锚；总编排调度可审计 id 实锚（TOS）。
- **CPO 七锚**：名册对表锚／主通道锚／兜底锚／启停·常驻锚（分档）／零退化锚／总编排归口锚（TOS·可审计 id）／域信息输出锚。
- **COO 经营读数**：席在岗率（按档位分列·-n 热席值守面 30min 判据照管·冷席不适用）；派工到接令时延（基线 <5min）；双轨一致性零漏发。
- **最小通过线**：每试点域 ≥2 席「发→收→回」双向闭环 + 兜底一次 + 重启自愈一次；取向三域 14/14。每阶段门=收卷即验·未过冻结不扩该域。
- 恢复=回滚现役形·冻结该域（回滚姿态照 CTO v1）。

## 四 · 排程与工作量（COO + CTO v2 §三）

- 工作量重估：公共件（seat contract·SendMessage 端点+journal+inbox·registry·命令行分档规格）≈2–3 人日；TOS（总编排归属登记·域 daemon 面）≈1–2；TriRMC 0；TriRLC ≈2–3；裁点 4 metrics ≈1（可并公共件）→ **合计 ≈5–9 人日**（FSD 落码+SDE 部署+STE 门禁·不含推广）。
- 依赖序（deadline 形）：四方修订 21:00（已齐）→ COS 合流 v2 21:30 → 呈 CEO 批 → 树执行门（COS 授权字段必载）→ COS+COO 联署拆三域树 → **三域互不依赖·批后同时放行**。
- 批前零动工（D-116）；双轨并行期不灭旧轨·派工单一次定腿；试点期派工照旧走现役轨。

## 五 · 风险（v2 增量）

- R11 命令行短旗歧义（`-n` 席名 vs 常驻档）→ 候 CEO 一字；R12 总编排↔域 daemon 边界漂移 → 边界表入卷+试点门审形；R13 metrics 数据源缺口（usageSummary 未落盘）→ 试点补 usage journal；R14 TOS 总编排启用与 DEM-054 dsh acp 池共存 → 零退化锚。
- COO 六条：成本收窄／双轨一致性／形态差依赖／总编排接口／056 疑点／不预排。
- v1 的 R1–R10 照旧（R3 增补二互斥已由裁点 1+3 定谳→关闭）。

## 六 · 候 CEO 确认/裁点（v2 余下）

1. **短旗消歧**：`-n` 常驻档 vs 现 `-n <seat>` 席名——「档位用长旗·席名 -n 照旧」或「席名改 --seat·-n 让给常驻档」？（CTO §七-1）
2. **试点域缺省常驻档**：`-n` 全驻 vs `--headless` 按需？（CTO §七-2）
3. **总编排物理归属=TOS 域 daemon 内置** 是否认？（CTO §七-3）
4. **DEM-056 承载面疑点**：「TOS 调度」vs「总编排」归口候闭合/CEO 定调（COO 修订卷）。
5. **CFO/CHO 会签**：域信息面口径（成本计价归 CFO·在岗口径归 CHO）——提请 CFO/CHO 面会签（CPO/COS 卷同提请）。

## 七 · 卷链（同附件位 demand-pool-attachments/DEM-055/）

- 合流 v1：`dem055-amend12-four-party-joint-proposal-20261222.md`（d16db97b6）
- COS 修订卷：`cos-dem055-amend13-revision-20261222.md`（95da948cb）
- CPO 修订卷：`cpo-dem055-amend13-revision-20261222.md`（3d5e1c5a6）
- COO 修订卷：`coo-dem055-amend13-revision-20261222.md`（cc987ae17·台账 1725 ffeca61eb）
- CTO 修订卷 v2：`cto-dem055-amend12-unified-thc-tech-perspective-v2-20261222.md`（8f77a829f·195 行）
- 原 v1 四卷：COS 8484e71c4／CPO 261cd244d／COO e40c948c1／CTO 8210e964c；增补十三 9feb55882；BOD §1066 bdfd4ebeb
- SDE TOS 实勘卷：`2026-W52/trees/sde-tos-thc-survey-20261222.md`（e73b1ef86）

## 八 · 状态

待审期合流修订版 v2（D-116 批前零动工）· 呈 BOD 承录转呈 CEO。
