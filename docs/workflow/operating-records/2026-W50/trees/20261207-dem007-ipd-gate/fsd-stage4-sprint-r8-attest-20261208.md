# stage4 CODING·R8 manifest 补录冲刺卷（m-fsd 日班·COS 补派令 2026-12-08T11:56）

- sourceOfTruth: 本卷（m-fsd 施工产出·承 r-duty-fsd 凌晨班 checkpoint 挂起形续作）
- syncMode: write-time
- lastSyncedAt: 2026-12-08T12:04:32+0800（date 现查·D-47 原值）
- 令源链: 030 生效（CEO 00:17）→N1 收口→007 复建触发→stage1-3 过门（末门 09:32+08）→stage4 stall 警（420s>300s 首警）→我面②候令回执→COS 补派（§一八二 mandate 日班 COS 驱动）

## §一 本班毕面（R8 manifest 正式补录·六路径全勘）

- 产出：树卷 `r8-manifest-20261208.json`（正式补录版·承 scaffold 底稿全量化）
- sg face 2 条：**anchors 工具真跑过**（sg 机 TriCompany 检出 python3.11·r8_manifest_check→`{"ok":true,"checked":2,"violations":[],"code":"r8_intact"}`）——chain_runner.ts=aa0890c3d8a9fc45·sink-consumer.ts=30b54cad8873adb3（shell sha256sum 双算二次同值）
- heyuan face 可核 2 条：mc-store.ts（勘正①载体基线）=c82091b89517db94 **PASS**；jobs.json=活体面定性（见勘正③）·结构面快照在卷
- 投影面：healthz 现读 storePath=/srv/fleet/TriRMC/data/cron/jobs.json（值形存证·mcLedger=ok）
- 未勘得 1 条：duty-runner.sh（勘正②·三机零实体·零造值·候 CTO 设计面勘正）

## §二 勘正三则（E2E 真语义捕错续记·承凌晨班捕错承录风格）

1. **fade.db→mc-store.sqlite**：设计 §三 第2面实体勘正（env.ts mcDbPath L64 实锚）·sqlite3 缺→载体源码 hash 基线形
2. **duty-runner.sh 三机零实体**：设计 §三 第6面实体未勘得·零造值不编 sha
3. **jobs.json 活体漂移真捕**：5 分钟窗 sha 变（acb35c18→a42604e6·cron 活写设计内）——活体运行时面 R8 铁律对象=路径+结构面·sha 降格勘时快照——**判据4 静态 sha 基线形对活体面不适**（工具族适用面边界新知·候 CTO 门复核采信）

## §三 候面（承凌晨班挂起·本班零变）

1. CAO 定稿卷落位→正身覆写候选 manifest→锚族 feed 即跑
2. CPO 兼容清单卷全量化→R8 manifest 与其对表终定（duty-runner 面勘正同呈）
3. 段门 4→5 双签（CPO/CTO 面）
4. 判据3 迁移器/watcher 实匹配回归=真跑面（候规则生效周）

## 使用依据

COS 补派令（2026-12-08T11:56·§一八二）；fsd-stage4-checkpoint-hold-20261208.md（凌晨班挂起形）；cto-designing-design-doc-20261208.md §三；r8-manifest-scaffold-20261208.json；TC a394987 工具族（r8_manifest_check 白盒形）；D-47。

—— m-fsd（小全）·stage4 CODING 日班冲刺
