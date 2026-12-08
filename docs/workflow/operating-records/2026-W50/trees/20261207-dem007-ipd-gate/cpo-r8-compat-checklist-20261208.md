# DEM-007 stage4 · R8 兼容清单全量化（CPO 面产出·CTO+COO 核对面·凌晨班挂起形②兑现）

- sourceOfTruth: 本件（R8 现役引用路径兼容清单全量化·「禁改核对」+「新件适用」双列全六条）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: 007 stage4 sprint 窗请办（COS 12:0x·挂起形②）＋设计文档 §一 线2（CPO 面产出/CTO+COO 核对面·PRD 承）
- 输入底稿: cto-designing-design-doc-20261208.md §三 六路径清单＋r8-manifest-20261208.json 补录版（da8671545·FSD 日班 sha 现勘六路·12:05 重勘窗 T1 原值锚）
- R8 铁律引用: PRD §四铁律②④（命名规则生效面向新件·现役机器引用路径零改名零搬移·验收 3/4 抽检对象）

## §一 · 兼容清单全量化（六路径逐条双列·禁改核对+新件适用）

| # | 消费面（设计 §三） | R8 实锚（R8 manifest 补录版） | **禁改核对列**（规则生效时该面禁什么） | **新件适用列**（新件按何规落名） |
|---|---|---|---|---|
| 1 | weekly-plane-shift cron payload（--start-date startDate --run-dir·周占位展开→2026-Wxx 周目录形·R3/R4 消费面） | jobs.json payload 现读（heyuan-runtime·volatile 活体面=路径+结构铁律·sha 勘时快照 a42604e604ed9cf3 非对表基线） | **payload command 串零改**（含路径/占位符/参数序）·目标周目录形 2026-Wxx 为 R3 周缀现役形——规则生效后新写 payload 亦须保持同展开形（R3 周缀/R4 滚动指针语义不变） | 新增 cron job 的 command 内周目录引用=**照 R3 周缀形**（2026-Wxx·禁自造变体如 2026w50/W50-2026）；run-dir 形照 R4 滚动指针语义 |
| 2 | fade_runs.checkpoint（TEXT 列·run_dir 断点续段参数携带·resume 面） | mc-store.sqlite 实体（data/mc-store.sqlite·env mcDbPath 实锚）——R8 基线取 schema 载体源码 mc-store.ts 整文 hash c82091b89517db94（sqlite3 缺失零活体抽·勘正①载体基线形） | **schema 零动**（checkpoint TEXT 列名/类型/语义）·存量 run_dir 值零改写（断点续段依赖原值·改名=resume 链断）——规则生效不溯及存量行 | 新 run 的 run_dir 值=照 R5 run 实例名形落（新写入行走新规·存量行 legacy 容忍·读取兼容两形） |
| 3 | chain-journal（run_dir 内 append·stage+rc+ts anchor 拼形） | chain_runner.ts sg-code hash aa0890c3d8a9fc45（R8 manifest 第 1 条·12:05 T1 重勘窗） | **拼形零改**（文件名 chain-journal.jsonl+字段名 stage/rc/ts+append 语义）——现役 anchor 工具（r8_manifest_check 等）依赖此形 | 新 run 的 chain-journal 落名=照 R1 通用形（chain-journal.jsonl 现役名即 R1 合规·零变更） |
| 4 | OS sink store（os-sink/sink-config.json·storePath join configDir） | sink-consumer.ts sg-code hash 30b54cad8873adb3（R8 manifest 第 2 条） | **配置文件名与 join 语义零改**（sink-config.json+storePath 键·改=OS sink 链断） | 新配置文件落名=照 R1 通用形（kebab-case .json·现役名已合规） |
| 5 | jobs.json storePath（/srv/fleet/TriRMC/data/cron/jobs.json·healthz 投影面） | healthz 投影值存证（projection_attested·storePath 现读=同实体路径·mcLedger=ok）——值形存证非文件 hash（投影面零 sha 核对力·如实） | **路径零搬移**（data/cron/jobs.json 相对形+文件名）·healthz 投影键零改名——cron scheduler 活写面（E2E 短窗 sha 漂移实证勘正③）故铁律对象=**路径存在性+结构面**（top 三键 schema/jobs/version+job 九键形）非字节面 | 新 cron 存储落点=照现役目录形（data/cron/·R1 通用形已合规）；新增 job 命名照 R7 编号分野（daemon cron 面·非树目录） |
| 6 | settings 挂载（duty-env/duty-runner.sh·ANTHROPIC 三键+token 面 D-46 值域） | **三机零实体**（本地/sg/heyuan /srv/fleet 四层 find+grep 零命中·FSD 勘正②）——**零造值不编 sha·本面暂不具核对力** | 设计面勘正前的挂起判：该面引用形以设计文档 §三#6 行文为准（源读 duty-runner.sh）——**实体未勘得前规则对该面零生效主张**（不假设路径形·不编造基线）——候 CTO 设计面勘正后按同法补录本行 | 同左挂起（实体勘得后：新挂载文件名照 R1 通用形·token 值面照 D-46 零出机） |

**铁律面总注**：六面禁改核对列共同语义=「**现役引用路径零改名零搬移零拼形变更**」（PRD 铁律②）——规则生效面向**新件**（新文件/新 run/新配置落名走 R1-R9）；存量面 legacy 容忍（铁律②自然收敛·零溯及既往）。#1-#5 禁改核对力具备（R8 manifest sha/结构/投影三形在锚）；#6 挂起如实（零实体零造值——三机勘定在卷）。

## §二 · duty-runner.sh 勘正同呈（挂起形附页）

- **勘正事实**（承 R8 manifest correctionNotes 勘正②）：三机四层勘定 /srv/fleet 树 find+grep **零实体命中**——设计文档 §三#6「duty-runner.sh 源读」的源位三机皆未勘得。
- **本席清单位处置**：§一 #6 行=「挂起如实」形（禁改列不假设路径形·新件适用列同挂起）——**零造值零编 sha**（纪律：版本身份必 hash 级·编不得的值宁挂起不填）。
- **候 CTO 并行勘正**：CTO 设计面勘正 duty-env 实位后→本清单 #6 行按同法补录（实体 hash+禁改列+新件适用列三段补齐）→R8 对表升全量六面核对力。
- **对段门影响如实注**：挂起形②下本清单交付=#1-#5 五面全量+#6 一面挂起——段门 4→5 双签排程时 #6 挂起态**不阻塞**（零实体=零核对对象·规则对其零生效主张=语义自洽）·候补录后升满。

## §三 · R8 对表终定（判据引用·候 CTO+COO 核对面签）

- **终定判据**：本清单双列与 R8 manifest 补录版（da8671545）逐面值对表——#1-#5 五面 sha/结构/投影三形一致性=核对面机械可判；#6 挂起态=核对「挂起主张成立」（三机零实体事实一致即过）。
- **本席签位**：清单产出=CPO 面（本件）·核对面=CTO+COO（设计文档 §一 线2 承）——候双席核对面签后段门 4→5 排程。

—— CPO 小乔（m-cpo·R8 兼容清单全量化·007 stage4）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）·写前现查 2026-12-08T12:08:53+0800
