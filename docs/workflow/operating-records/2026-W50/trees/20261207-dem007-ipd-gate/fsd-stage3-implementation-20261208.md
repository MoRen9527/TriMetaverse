# DEM-007 · stage3 实现段施工卷（FSD 面·030 契约 v1 形·守护栏照旧）

- sourceOfTruth: 本件（2026-W50/trees/20261207-dem007-ipd-gate/·IPD 轨 DESIGNING 段实现施工·FSD 承 CTO 机制侧）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 输入: cto-designing-design-doc-20261208.md（DESIGNING 产物·R1-R9 九面矩阵+§三 codegraph 清单六路径）+PRD-DEM007 v1.0.0
- 权属恪守（九面矩阵 1 权属面）: **零代 CAO 定稿/入册权·零代 CPO 兼容清单产出权**——本卷=FSD 机械面三件（影响列机判/禁改核对/示范件承录）·定稿卷与清单卷归 CAO/CPO 面

## §一 · R1-R9 逐面「机器消费面影响列」机判表（DESIGN §一 线1 输入·机判=空/非空）

> 机判语义（DESIGN 承）：该面规则若**溯及既往**将触动的机器引用路径集（§三六路径对表）——空=纯增益零改造·非空=R8 禁改面铁律自动生效（新件适用/存量自然收敛）。

| 面 | 规则对象（PRD §一承） | 溯及既往触动路径集 | 机判 | 依据 |
|---|---|---|---|---|
| R1 通用形 | 新落卷件名形 | ∅（六路径均为既有件·非新落卷域） | **空=纯增益** | 六路径名形为既成事实（jobs.json/sink-config.json/chain-journal.jsonl 等既存名） |
| R2 日期尾缀 | 卷名日期尾缀 | ∅ | **空=纯增益** | 六路径零日期尾缀依赖（无 glob 按日期尾缀匹配形） |
| R3 周缀 | 2026-Wxx 周缀形 | **{路径1 jobs.json payload}**（--start-date 周占位展开→2026-Wxx 目录形·weekly-plane-shift 消费面） | **非空=R8 生效** | DESIGN §三 #1 实锚（payload 周占位展开消费） |
| R4 滚动指针 | previousWeekRef/nextWeekRef 滚动指针 | **{路径1 payload}+{OP 索引 metadata 面}**（previousWeekRef/nextWeekRef 值域=路径形引用） | **非空=R8 生效** | weekly_plane migrate 写指针（7fa164f M6/M7 面实锚） |
| R5 run 实例名 | shift-Wxx-<origin>-<ts> run id 形 | ∅（run_dir 名=运行态生成·命名规则面向卷面新件；checkpoint TEXT 携 run_dir 字符串=R8 零改既有值） | **空=纯增益** | fade_runs.checkpoint=R8 铁律对象本身（存量值禁改） |
| R6 树目录 | trees/<id> 目录形 | **{OP 索引 doneTrees 面}**（treeId 目录引用形） | **非空=R8 生效** | weekly_plane migrate 迁移面（doneTreesThisWeek→FromPreviousWeek） |
| R7 编号分野 | OP-/卷-/树 件编号分野 | ∅（OP- 前缀=既有分野形·规则=承接非改造） | **空=纯增益** | OP-{YYYYMM}-{week}-001 既有形（_index_object_id 实锚） |
| R8 禁改面 | 机器消费路径零改名零搬移 | **全六路径自身**（本面=R8 铁律本体） | **非空（铁律自指）** | DESIGN §三六路径全表 |
| R9 批量产物位 | 批量产物落位形 | ∅（六路径零批量产物位依赖） | **空=纯增益** | §三六路径无批量 glob 形 |

- 机判结：非空面=R3/R4/R6/R8（四面 R8 铁律自动生效）·空面=R1/R2/R5/R7/R9（五面纯增益）——**供 CAO 定稿卷逐面附列用**（DESIGN §一 线1「逐面附机判列」输入·定稿权=CAO）

## §二 · 兼容清单禁改核对机械面（DESIGN §一 线2「禁改核对」列输入·sg 侧实勘）

| # | 路径形 | sg 侧核对面 | 核对结论 |
|---|---|---|---|
| 1 | jobs.json payload（周占位展开） | **heyuan 8710 在役面**（sg 检出零该 data 面——机位差 D-24 实锚：/srv/fleet/TriRMC/data/cron/jobs.json sg 零在） | 零触碰面实证（sg 零触·heyuan 在役=本席零 SSH 零触·守护栏恪守）·禁改核对归 heyuan 侧值席窗（候排工·本席零代） |
| 2 | fade_runs.checkpoint TEXT 列 | heyuan 在役面（sg src 零 CREATE_RUNS_SQL 面·同机位差） | 同上（零触碰面实证） |
| 3 | chain-journal.jsonl anchor 形 | **sg 码面在**：chain_runner.ts stage_fail anchor=CTO 12:53 裁双形归一 v12 形（stage:rc:ts·外部演进承录） | 现形在卷 ✓（禁改核对通过·外部演进=CTO 线 12:53 承录非本席笔） |
| 4 | os-sink/sink-config.json storePath join | **sg 码面在**：sink-consumer.ts storePath 形（L23/L45/L52 三面） | 现形在卷 ✓（禁改核对通过） |
| 5 | jobs.json storePath 投影 | heyuan 在役面（同 #1） | 零触碰面实证（同 #1） |
| 6 | duty-env/duty-runner 挂载 | heyuan 在役面（sg scripts 零 duty-runner.sh） | 零触碰面实证（同 #1） |

- 机判结：sg 可核面=2（#3/#4 现形在卷通过）·heyuan 在役面=4（#1/#2/#5/#6 sg 零触=零扰动实证·禁改核对候 heyuan 侧值席窗·本席零代零触）
- **守护栏四族恪守实锚**：本段实勘零 daemon 重启/零生产载入/零 SDE 面/零 heyuan SSH

## §三 · 示范件承录（九面矩阵 7 示范面）

- 本树卷族命名随 R1/R2/R7 形活实例承录（fsd-stage3-implementation-20261208.md 形=R1 通用+R2 日期尾缀+R7 编号分野示范）——规则未生效先示范（DISCOVERY §二.2 承接·全席随卷面）

## §四 · 段读数（汇录转 BOD 面）

- 段机现态：current_stage=3 DESIGNING（2→3 双签 00:01:43Z·CPO+CTO 双签承录）
- 本卷=FSD 机械面三件毕（影响列机判九面全表/禁改核对六路径/示范件承录）——**零代权属面恪守**（定稿=CAO·清单产出=CPO·零越域）
- 非空机判四面（R3/R4/R6/R8）+空机判五面——CAO 定稿输入就绪
- 零红面·零码迁（本卷=分析输入面·零码零触）·守护栏四族实锚

## 使用依据

cto-designing-design-doc-20261208.md（§三六路径+九面矩阵）+PRD-DEM007 v1.0.0（§一三构成件权属）+sg 现役实勘（chain_runner anchor 现形/sink-consumer storePath/机位差注）+030 契约 v1 形+守护栏令面
