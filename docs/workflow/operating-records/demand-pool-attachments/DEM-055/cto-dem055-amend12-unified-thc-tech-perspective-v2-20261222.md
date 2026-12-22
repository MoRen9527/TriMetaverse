# CTO 面卷 v2 · DEM-055 增补十二 统一 THC 形态（按 CEO 增补十三四裁点修订·技术面）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/cto-dem055-amend12-unified-thc-tech-perspective-v2-20261222.md
- syncMode: 待审期评估卷 v2（池条附件位·D-116·批前零动工）；v1=同目录 cto-dem055-amend12-unified-thc-tech-perspective-20261222.md（8210e964c）
- lastSyncedAt: 2026-12-22T11:02:27Z（+08=19:02·date 现查原值）
- 依据: CEO 2026-12-22 19:01 口谕（BOD §1066·commit 9feb55882·DEM-055 增补十三「四裁点之裁」）；COS 转办征询（要求按裁修订→落 demand-pool-attachments/DEM-055/→回执 COS·21:00 前）
- 域界: 技术面（命令行分档定形 / 总编排↔域 daemon 职责边界 / 三域分工落法 / 方案 A 退位可提取件 / CFO·CHO 信息面）

## 〇 · 修订说明（v1 → v2 四处变更）

| # | CEO 裁 | v2 技术落法（本卷主体） |
|---|---|---|
| 裁点1 | 命令行分档：`-n`=启动即 14 席常驻 · `--headless`/`-p`=冷席按需 · `--daemon`=守候属性 · `--disable thc`=只有域 | §一 四旗位语义 + 组合矩阵 + 与现 `-n <seat>` 席名短旗的消歧注（候 CEO 一字） |
| 裁点2 | 新加「总编排」：internal/v1/agent、tasks/submit 等归入总编排调度总流程；IPD、FADE 等未来都总编排来做（全公司制度流程）；daemon 负责本域管理（本域识别、席位维护、工作维护、通信维护等）。试点三域：TOS=启用总编排·开域 daemon·关闭 THC + dsh acp；TriRMC=保持（关闭总编排·开域 daemon·关闭 THC）+ dsh headless；TriRLC=关闭总编排·启用域 daemon·启用 THC（域+CLI 都自研） | §二 总编排↔域 daemon 职责边界技术定形（表格 + 接口契约）+ §三 三域分工落法（含工作量重估） |
| 裁点3 | 方案 A（daemon 内会话表）退位；把其中与设计有关有用的提出来（比如拆模块） | §四 方案 A 退位声明 + 可提取设计件 6 条（会话表结构/每回合现读/单飞锁/transcript 档/拆模块/per-turn config 条款） |
| 裁点4 | 域 daemon 功能开启还需要给 CFO、CHO 等提供各域的成本和人力信息 | §五 域 daemon 的 cost/hr 指标面 API 提案（字段表 + 数据源 + 试点计数） |

v1 仍有效部分（seat contract 三帧 / SendMessage 实现路径 / 回滚姿态 / 风险 R1-R10）不改，本卷只做增量修订并重列变更点。

## 一 · 裁点1：命令行分档的技术定形（四旗位）

### 1.1 旗位语义表（技术定义）

| 旗位（CEO 词） | CEO 定义 | 技术语义（建议定形） | 作用于 |
|---|---|---|---|
| `-n` | 启动即 14 席常驻 | **常驻档**：启动器/daemon 启动时即按 roster（source-agents）预拉全部 N 席（N=名册数·现 14），每席一独立命名进程，拉起后不回收（席常驻） | 席位面（launcher/daemon 启动参数） |
| `--headless` / `-p` | 冷席按需 | **按需档**：不预拉·首次 deliver 时拉起（=现 TriRLC seat-sessions 懒拉起形·拉起后保留）；`-p` 子形=一次性跑完即退（冷席单发·不留守） | 席位面 |
| `--daemon` | 守候属性 | **守候旗**（与席档位正交）：进程以域 daemon 形态常驻守候——注册表/心跳/投递/兜底/健康探针；`--daemon --disable thc` 即「只有域 daemon」 | 进程属性（daemon 本身） |
| `--disable thc` | 只有域 | **THC 关断**：不启 THC 席进程（席面不存在）；只启域 daemon（=现 TriMMC/TriMLC/TriRMC 形·或 TOS 试点形） | 席位面总闸 |

### 1.2 组合矩阵（合法性）

| 组合 | 合法 | 席位面 | 说明 |
|---|---|---|---|
| `-n` | ✓ | 14 席启动即常驻（独立命名进程） | 常驻档 |
| `--headless` | ✓ | 冷席按需（懒拉起·保留） | 按需档（默认？候定）|
| `-p` | ✓ | 一次性冷席（跑即退） | 按需档·单发形 |
| `--daemon` | ✓ 正交 | 不影响席档位 | 守候属性 |
| `--daemon --disable thc` | ✓ | 无席 | 只有域（daemon）|
| `--disable thc` + `-n` / `--headless` / `-p` | ✗ 拒（fail-closed）| — | 关断席面时席档位旗无意义 → 启动即报错退出 |

### 1.3 短旗消歧注（候 CEO 一字）

- 现 TriRLC 席命令已有 `-n <seat>`（席名参数：`trirlc chat --headless --agent <a> -n <seat> …`）——与 CEO 裁点1 的 `-n`（常驻档）**同名短旗两义**。
- 建议（技术面）：档位用**长旗/子命令**承载（例 `--residency named|ondemand|once`），`-n <seat>` 保持席名语义；或依 CEO 词把席名改 `--seat <seat>`、`-n` 让给常驻档。
- 先按 CEO 四词落文档口径；实现时二择一候 CEO 一字（记入 §七 候确认点 1）。

### 1.4 与「daemon 级常驻」口径的关系

- `-n` 档 = 启动即全驻（CEO 裁）；`--headless` 档 = 常驻语义（拉起后不回收）但**拉起时机=首次 deliver**。两档都满足 v1 的「daemon 级常驻=生命周期语义」；区别只在「拉起时机」（启动即拉 vs 首次 use 拉）。
- 资源账（v1 §4.2）不改：TOS 实测 7456MB 总 / 6530 可用 / 4 vCPU · dsh acp-board RSS ≈189MB → 14 席全驻估 1.4–2.7GB（19–36% 可用）→ **`-n` 全驻档上线前须先实测单席 RSS**（仍为硬约束）。

## 二 · 裁点2：总编排 ↔ 域 daemon 职责边界（技术定形）

### 2.1 定义

- **总编排（Global Orchestration）** = **全公司制度性流程的调度总流程层**——「提交一段活」的入口与全公司制度流程（IPD、FADE 等）的编排与门禁。**物理承载=启用它的域（试点=TOS 域·不新增第六种 daemon 进程）**。
- **域 daemon** = 本域管理四件（CEO 原词）：**本域识别 · 席位维护 · 工作维护 · 通信维护**。

### 2.2 边界表（技术定形）

| 面 | 总编排 | 域 daemon |
|---|---|---|
| 管什么 | 全公司制度流程（IPD、FADE 等）·跨域任务编排·调度总流程（入口→步骤→域→回执→门禁） | 本域识别（域身份+roster 对表）·席位维护（seat registry/心跳/起停/重启）·工作维护（会话/任务状态·单飞锁·超时·队列）·通信维护（SendMessage 投递·message journal·inbox 持久·notify/seat-wake 兜底）|
| 入口归属 | `tasks/submit`、`/internal/v1/agent` 等「提交一段活/调一段工作」入口 **语义归总编排步骤**（试点期端点物理位置不动·见 2.4） | 域内执行原语：deliver（/internal/v1/agents/{id}/message）·本域 agentLoop/席执行·本域会话档 |
| 跨域 | **一律经总编排**（总编排选域→域 daemon 执行） | 不直接跨域（跨域走总编排或 TOS routes）|
| 状态/数据 | 任务图·阶段状态·门禁留痕 | 席位表·会话档·消息 journal·本域 metrics |
| 管谁 | 全公司 | 本域 |

### 2.3 接口契约（总编排 ↔ 域 daemon·最小）

- 总编排 → 域 daemon：投递/派活用现役原语 `POST /internal/v1/agents/{employeeId}/message`（TOS routes：r-→8711·m-→8713·r-duty-→8710·m-duty-→8712 照旧）+ 既有 dispatch 入口（8708 /v1/dispatch）。
- 域 daemon → 总编排：结果回执（result 帧）·状态查询·**metrics 面（裁点4·§五）**。
- 数据流一句话：**总编排决定「做什么、给谁、走什么流程」；域 daemon 决定「本域怎么认、怎么养席、怎么记活、怎么送信」**。

### 2.4 对既有端点/绕法的技术处置（试点期）

- `tasks/submit`（TriRLC app.ts:3766）与 `/internal/v1/agent`（app.ts:3163-3260）：**语义归总编排**（登记为总编排总流程步骤入口）；试点期**物理位置不动**（零动工原则·D-116），配置面标「总编排启用域」才走总流程。
- TriRLC「/internal/v1/agent 先代转 TriMMC 再本地 fallback」绕法（增补九）：CEO 裁点2 下其归属=总编排选域职责 → 试点里由总编排承担选域；TriRLC 侧该绕法列为**退役候选**（候 CTO 面正式裁·本轮只记方向）。
- 「关闭总编排」的域（TriRLC、TriRMC）：其域 daemon 不含总编排层·入口仅本域工作面。

## 三 · 裁点2：三域分工落法（试点三域）

### 3.1 三域对照表（照 CEO 裁·技术落法）

| 域 | 总编排 | 域 daemon | THC 席 | 席位引擎/形 | 施工量 |
|---|---|---|---|---|---|
| **TOS** | **启用**（总编排宿主） | 开（8708 TCOS） | **关闭**（--disable thc） | **dsh acp**（DEM-054 14 席 acp-<seat> 池 · dsh 0.3.0-rc.4 · 现役） | 总编排归属登记+域 daemon 面 ≈1–2 人日 |
| **TriRMC** | 关闭 | 开（8710 河源） | 关闭 | **dsh headless**（现役形·**保持**） | 0（保持/对照臂） |
| **TriRLC** | 关闭 | 开（8711 目标机） | **启用** | **自研 THC**（trirlc chat --headless CLI·席）·域+CLI 都自研 | ≈2–3 人日（+公共件） |

### 3.2 每域落法要点

- **TOS（总编排宿主·THC 关）**：
  - 总编排层落 TOS 域：`tasks/submit`、`/internal/v1/agent` 等入口登记为总编排总流程步骤；IPD/FADE 未来在此接（本轮只定形·零动工）。
  - 席位面走现役 DEM-054 dsh acp 池（**不启 THC 席**）；零退化锚=DEM-054 现役不打断。
  - SendMessage 主通道不在 TOS 首验（dsh acp 席的收信面=ACP 客户端持有者·DEM-054 T4b relay 候窗）——**SendMessage 主通道首验在 TriRLC**。
  - 总编排→域 daemon→席的投递原语=现役 `POST /internal/v1/agents/{id}/message`。
- **TriRMC（保持臂）**：
  - 不动（关闭总编排·开域 daemon·关闭 THC·dsh headless 现役）；试点期验收=保持回归（healthz 等）·**施工量 0**。
- **TriRLC（THC 自研试点）**：
  - 域 daemon（8711）+ 自研 THC 席进程（`trirlc chat --headless` CLI）+ seat contract（v1 §三：hello/心跳/投递帧/结果帧）+ SendMessage 真投递（v1 §五）+ 命令行分档（§一）。
  - 关闭总编排：入口仅本域工作面（不带总编排层）。
  - 这是「统一 THC 形态」主验域：席独立进程·按名寻址·席间 SendMessage·notify+seat-wake 兜底·daemon 重启席存活/re-attach。

### 3.3 修订后工作量（重估）

- 公共件（seat contract 定稿·SendMessage 端点+journal+inbox·registry·命令行分档规格）≈2–3 人日
- TOS（总编排归属登记·域 daemon 面）≈1–2 人日
- TriRMC 保持 0
- TriRLC（THC 席·独立进程·SendMessage 实锚）≈2–3 人日
- 裁点4 metrics 面 ≈1 人日（可并入公共件）
- **合计 ≈5–9 人日**（FSD 落码+SDE 部署+STE 门禁·不含推广）

## 四 · 裁点3：方案 A 退位与可提取设计件

### 4.1 退位声明

- 增补二·方案 A 本体（daemon 内会话表·agentLoop 在 daemon 进程内·无子进程）**退位**；与增补十二（独立进程形）互斥的处置定谳（同域不可两形并跑）。
- 退位≠删除：作为「非 THC 域的轻形」/历史候选留档（候后续）。

### 4.2 可提取的设计件（6 条·技术面）

| # | 提取物 | 去向（落哪） |
|---|---|---|
| 1 | **会话表数据结构**：sessionName → {sessionId, transcript 文件, 上次活跃} | 复用为 seat registry 的会话字段（seat 名 ↔ sessionId ↔ transcript 档·seat contract hello 帧携带）|
| 2 | **每回合现读配置**（key/端点每回合现读·无 env 快照依赖） | 纳入 seat contract「per-turn config read」条款（与增补四同调：keys/端点每轮吃·模型默认值只对新会话生效）|
| 3 | **单飞锁**（per-session single-flight） | 沿用（现 seat-sessions 已有·不新增）|
| 4 | **transcript 落盘 + 历史装配**（JSONL 档 + resume 续档） | 已现役（agent-core session-history · --resume）·无需新作 |
| 5 | **拆模块**（把 会话表 / turn runner / transcript store / 单飞锁 拆成 agent-core 可组合模块） | 独立模块化：THC 席与将来非 THC 域共用；不落在 daemon 内 |
| 6 | **环境快照痛点 → 约束条款**：席进程 env 快照问题由第 2 条「per-turn config read」解 | seat contract 条款（v1 §三 的 ① 注册帧字段+条款）|

其余方案 A 论述（无子进程/daemon 内 agentLoop 等）随退位归档，不再实施。

## 五 · 裁点4：域 daemon 的成本 / 人力信息面（给 CFO、CHO 等）

### 5.1 定位

- 域 daemon 增加**只读 metrics 面**（loopback + 域 token·fail-closed）→ 给 CFO（成本）与 CHO（人力）及各域读取；不改财务/绩效归属规则（那是 CFO/CHO/公司级制度面）。
- 技术面只定**数据形状 + 数据源 + 采集点**。

### 5.2 提案 API（最小·rollup 形）

`GET /internal/v1/metrics/domain` → JSON：

```
{
  "domain": "TriRLC|TriRMC|TriMMC|TriMLC|TOS",
  "ts": "<iso8601>",
  "seats": { "roster": 14, "resident": N, "active": M,
             "states": { "<seat>": "running|stopped|stale" },
             "ondutySecondsToday": {...} },
  "cost": { "today": { "calls": n, "promptTokens": n, "completionTokens": n,
                       "cacheReadTokens": n, "totalTokens": n, "estCny": n|null },
            "week": {...} },
  "resources": { "procs": n, "rssMb": n, "cpuPct": n|null, "hostTotalMb": n, "hostAvailMb": n },
  "work": { "tasksToday": n, "deliversToday": n, "sendMessagesToday": n }
}
```

（字段名/精度候 CFO/CHO 面给口径·本席给形状。）

### 5.3 数据源（现状盘点）

- **成本**：agent-core loop_end 事件带 `usageSummary`（prompt_tokens/completion_tokens/total_tokens）——**现成数据源但需落盘汇总**（试点补：daemon 侧 usage journal 按席/按日落 JSONL·再从 journal 聚 rollup）；CFO 现役「transcript usage 逐条汇总」口径可对表（同源）。
- **人力**：source-agents roster（名册=CHO 面真源·COO 名册对表）+ seat registry 心跳（在岗/活跃时长）。
- **资源**：域进程快照（RSS/procs·同 TOS ps 读数形）。

### 5.4 试点计数

- 试点期先做：usage journal 落盘（按席按日）+ `/internal/v1/metrics/domain` 一读面 + 席在岗读数。
- 成本口径（estCny 折算/计价）归 CFO 面；人力口径（在岗/工时）归 CHO 面；本席只供原始量。

## 六 · 修订后风险增删（仅列 v2 变动的）

- R11 **命令行短旗歧义**（`-n` 席名 vs `-n` 常驻档）→ 技术面已给消歧建议（§1.3）·候 CEO 一字。
- R12 **总编排↔域 daemon 边界漂移**（实现期抢归属）→ 边界表入卷（§2.2）+ 试点门审形。
- R13 **metrics 数据源缺口**（usageSummary 未落盘）→ 试点补 usage journal（§5.3）。
- R14 **TOS 总编排启用与 DEM-054 dsh acp 池共存** → 零退化锚（不动 acp 池·只在总编排层登记步骤）。
- 其余 R1–R10 照 v1 有效（资源账硬约束/增补二互斥已由裁点1+3 定谳→R3 关闭）。

## 七 · 候 CEO 确认点（本轮修订后）

1. **短旗消歧**：`-n` 常驻档 vs 现 `-n <seat>` 席名参数——采「档位用长旗·席名 -n 照旧」或「席名改 --seat·-n 让给常驻档」哪一形？
2. **常驻默认档**：试点域缺省用哪档（`-n` 全常驻 vs `--headless` 按需）？CEO 裁点1 给两档并存。
3. （保留）总编排层的物理归属=TOS 域 daemon 内置（本轮定形）是否认？

## 使用依据

- CEO 2026-12-22 19:01 口谕（BOD §1066·commit 9feb55882·DEM-055 增补十三 四裁点）
- 四方合流卷（demand-pool-attachments/DEM-055/dem055-amend12-four-party-joint-proposal-20261222.md·d16db97b6）
- v1 CTO 面卷（8210e964c）· COS/CPO/COO 面卷（同目录）
- TriRLC src/orchestration/seat-sessions.ts（spawnSeat：chat --headless --agent -n <seat> --timeout-ms 300000）· app.ts 端点（2609 / 3163-3260 / 3766）· agent-core loop.ts loop_end.usageSummary
- TOS tcos.env TCOS_DAEMON_ROUTES · DEM-054 验收卷 661d3d483（dsh acp 池现役）· SDE 实勘 e73b1ef86
- TOS free -m / ps RSS 现查（2026-12-22 18:43 +08）
