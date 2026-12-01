# 环节 5 · 施工（charter build / 席位协作改造面）检查卷 — CPO 主查

- sourceOfTruth: 本件（环节 5 设计/实现/分工三判+施工可执行性断言表+改造单）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 20:56 大令→COS 工作组派（21:06·COO 放行带两必含项）
- 取证面：round_runner.ts 基线 2e3e0ce0b（`runCharterBuild` 调用段/`tryCharterBuild` 本体）·新时序形（`cto-timing-refactor-shape-20261201.md` 改动清单五件）·台账 **1345-1354**（skipped 四原因/十二次起跑九次 preflight/loop-12 45.32/42.45）·r50 验收卷 §三（spawnSync maxBuffer ENOBUFS/SIGTERM 实锤）·COS 收口判据草案（§五之二 三硬项/四判据）

## §一 · 四问（照环节 4 格式）

| # | 问 | 现答（实锚） | 目标答（CEO 20:39 架构令） |
|---|---|---|---|
| **D1** | **谁施工** | **机器 spawn**（`runCharterBuild` 一个 agent 串行做全部·loop 内轮末）——名义 owner=任务书 `owner_seat` 各席，**实现 owner=机器**（名义≠实现·与拾取同病） | **席位协作**：各员工按任务书 `owner_seat` 分工配合改完（批后即可施工·不占 loop 轮） |
| **D2** | **施工什么** | charter items（条目+target+verify）；输入=`pending_charter_ref` | 同（条目不变·改的是执行者与时机） |
| **D3** | **怎么算跑完** | 守卫判 `action=built` + build-report done + worktree 提交 | 各席回执齐（COS 收口四判据）+`overall=ready` |
| **D4** | **跑完怎么证明** | build-report+worker 守卫+journal `charter_build` | 回执三硬项（changed_files/self_test 读数/git 状态）+closeout.json+journal |

**设计判**：现行实现与架构令目标**结构性错配**（D1 机器 vs 席位协作）；D3/D4 判定面在席位协作形下须换（守卫判→收口判），现无收口器（`cos_closeout.py` 不存在·环节 4 同证）。

## §二 · 必含项①：施工可执行性断言表（COO 硬要求·D2 实现度判据实测形）

**原则**：每条断言三要件——**起跑前可判／失败可归因（不混因）／不静默**。今晚 skip 直接病逐条覆盖：

| # | 失败形态（实锚） | 机械可判断言 | 覆盖点 |
|---|---|---|---|
| **A1** | **代理真施工了却被守卫判 skipped**（守卫误判） | 跑前：施工代理可用性探针（CLI 在位+版本）；跑中：**build-report × worktree diff 双证**（有实际 diff 而 report 无 built=矛盾→fail 不 skip）；跑后：产物与 journal 对表 | 守卫判据+报告一致性 |
| **A2** | **buffer 杀**（spawnSync maxBuffer ENOBUFS/SIGTERM·r50 实锤） | 跑前：maxBuffer 配置断言（≥历史峰值×2·峰值从台账取）；跑中：子进程退出信号分类（ENOBUFS/SIGTERM 单列·不混入通用失败）；跑后：stdout 截断检测（JSON parse 失败=截断信号→fail 不 skip） | 进程配置+IO 面 |
| **A3** | **轮次打满**（round_count 达上限→FUSE/早停） | 跑前：当前轮次/上限读数断言（N<上限才允许起跑·达上限须显式报 FUSE 不静默跳过）；report 的 skip 原因须标 `round_exhausted`（不混入其他原因） | 状态机 |
| **A4** | **week 格式双错**（施工步扫 `W48/` 短形·件在 `2026-W48/` 长形·第四原因实锚） | 跑前：**`normWeek` 校验**（CTO 21:07:08 定形：短格式=null→**fail-closed+journal `week_format_invalid`·不猜年**·改四点取 toWeek）＋目标 charter 路径存在断言（长形 `2026-Wxx`）；跑后：施工产物落位=长形周目录 | 路径解析（R3 定形已齐·normWeek 形） |
| **A5** | **施工代理不存在**（河源无 claude CLI·台账 1310 实锚） | 跑前：CLI 探针（which/版本）；**缺=fail-closed 明确报错·不静默 skipped** | 环境前置 |
| **A6** | **空提示不猜闸挡**（build_hint 全零→skipped·零互踩设计） | 跑前：items build_hint 非空断言（或显式确认「无提示不猜」策略）；report 须**区分**「无提示不猜」与真实故障 | 输入面 |

**A1-A6 与今晚 45.32/42.45 的关系**：断言表若在役，A1（真施工误判）→fail 报矛盾；A2（ENOBUFS）→fail 报截断；A3（轮次）→显式 FUSE 不静默；A4（week）→起跑前即拦。**四种 skip 全部变成「可归因的失败」，不再出现静默 skipped+侧面 45 分。**

## §三 · 必含项②：改造单 owner 列（S 单·P 单已在环节 4 卷）

| 单 | owner | 内容 | 验收判据 |
|---|---|---|---|
| **S1** | **CTO 定判 + FSD 施工** | 施工入口重构（形件 §二 改动 1/2）：loop 内机器 spawn 调用移除→`runCharterBuild` 留独立入口；`mountAndDispatch` 独立函数 | 施工可外部调用·loop 内零 spawn·回归绿 |
| **S2** | **CTO 代码 + COS 设计** | 与拾取（P1）咬合：`charter_pickup` 派工后各席施工入口=同一 `runCharterBuild` 独立入口 | 派工→施工入口 真链路一次走通 |
| **S3** | **CTO + COS** | 与收口咬合：`cos_closeout` 四判据接线（回执齐/verify 抽验/冲突列/overall） | 收口判据实跑·ready 才回程序 |
| **S4** | **CTO 定判 + FSD 施工** | **施工可执行性断言集 A1-A6 落码**（§二） | 六断言单测全过·每种失败形态可复现可归因 |
| **S5** | **CTO + FSD** | build-report/守卫判据修订：区分 skip 原因（guard_skip/round_exhausted/no_hint/cli_absent/io_broke） | 原因字段齐·零混因 |

**候单标注（更新·两处定形已齐）**：**R5 断言对象形=文件面**（`charter_pickup.py` 存在即在位·`TRICO_COGNITION_DIR`+existsSync·首版断言=永远不在位→永远不挂=**止损态**·CTO 21:06:40）／**R3 长格式=`normWeek` 转换函数**（短格式=null→fail-closed+journal `week_format_invalid`·不猜年·改四点取 toWeek·CTO 21:07:08）——两单入环节 3 卷序（R5＞R3），定形已齐可直接派 FSD。

**S 单序（COO 审计·COS 采认·2026-12-01T21:08 定版·卷内本版）**：**S4（A1-A6 断言落码）＞S5（skip 归因细分·与 S4 同批）＞S1＞S2＞S3**——理由：断言集=今晚 45 分病的直接解药，**可独立于 S1 架构改造先行**（S1 目标态重构周期长）；先落断言先有防线，再动结构。

## §四 · 分工判

- **D1 错配=根本**：名义 owner（任务书 owner_seat）≠ 实现 owner（机器 spawn）。改造后名义与实现对齐（各席真改），但**须补一条**：任务书 `owner_seat` 须「责任到席到人」且席位真有能力改（否则派了也是空卡）——由 COO 节奏表与 CHO 参与度面保障。
- 收口 owner=COS（环节 4 定案同源）；施工可执行性断言 owner=CTO/FSD（S4）；**我面=判据与验收面，不持施工实现**。

## §五 · 一句话结论

**环节 5 = 架构错配（机器 spawn vs 席位协作）+判定面缺失（无收口器/无断言表）；红线=静默 skipped 无归因。** 施工可执行性断言表 A1-A6 是本环节的入场券（COO 硬要求）：**每一种「跑不起来」都必须有名字**——这是今晚四原因给的产品教训：**静默 skipped 比失败更贵**（它让 45 分有了可乘之机）。

## 使用依据

- round_runner 基线 2e3e0ce0b·形件七节（改动清单五件/ETA/风险）·台账 1345-1354（四原因/十二次起跑九次 preflight/45.32/42.45）·r50 验收卷 §三（maxBuffer 实锤）·台账 1310（河源无 claude CLI）·COS 收口草案（三硬项/四判据）·环节 3/4 卷（R/P 单与 owner 形）

—— CPO 小乔（m-cpo·环节 5 主查）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
