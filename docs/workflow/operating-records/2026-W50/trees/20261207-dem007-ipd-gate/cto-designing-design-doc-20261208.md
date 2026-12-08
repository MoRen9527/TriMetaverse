# DEM-007 · DESIGNING 段设计文档（CTO 主导·九面矩阵+R8 codegraph 清单·030 契约 v1 形）

- sourceOfTruth: 本件（2026-W50/trees/20261207-dem007-ipd-gate/cto-designing-design-doc-20261208.md·IPD 轨 stage DESIGNING 产物·CTO 主导）
- syncMode: write-time
- lastSyncedAt: 2026-12-08 20:53:54 +0800（现查原值·D-47·stage5 注记落卷随更）
- 输入: PRD-DEM007 v1.0.0（CPO 签·段门断言①②承载）＋R8 机器消费面盘点（本席现勘：heyuan 8710 在役 jobs.json+fade_runs schema+healthz 现读）
- 令源: BOD 007 段机 2→3 推进令（DESIGNING 段作业=design_doc+nine_faces+codegraph·030 契约 v1 形）

## §一 · 设计文档（制度包 v1 产制设计）

产品=「公司文件命名规则制度包 v1」三构成件+一示范件（PRD §一承）——产制设计三线：

1. R1-R9 定稿卷线：CAO 主笔逐面定稿（R1 通用/R2 日期尾缀/R3 周缀/R4 滚动指针/R5 run 实例名/R6 树目录/R7 编号分野/R8 禁改面/R9 批量产物位）——逐面附「机器消费面影响列」（§三 codegraph 清单逐面映射：该面规则若溯及既往将触动的机器引用路径集=空/非空机判·空=纯增益零改造·非空=R8 禁改面铁律自动生效）；双待确认面收口：ew 中缀语义=CTO 机制侧勘定（本席裁权内·随面附裁）·双缀收敛节奏=BOD 评审裁；
2. 兼容清单线：R8 现役引用路径盘点交接卷（§三清单为底稿·逐条「禁改核对」+「新件适用」双列）——CPO 面产出/CTO+COO 核对面（PRD 承）；
3. 入册落位线：评审过→并入 D-16 附录（项目侧文件约定族 vs 独立附录·选型联动裁=CAO 治理面）——本设计只预留「选型联动裁输入包」位（两形利弊一页纸·CAO 面裁用）。

## §二 · 九面矩阵（CTO 九面=覆盖对象列·DESIGNING 段映射）

| 九面 | DEM-007 制度包覆盖对象 | 机判锚 |
|---|---|---|
| 1 权属面 | 定稿/入册权=CAO 治理面·ew 中缀语义勘定=CTO | PRD §四铁律③ |
| 2 生命周期面 | 新件按 R1-R6 命中／存量自然收敛（legacy 容忍铁律） | R2/R3 承录 |
| 3 机器消费面 | fade.db checkpoint.treeDir/cron job command/settings 挂载（§三清单） | R8 零扰动抽检 |
| 4 审计面 | ipd-journal.jsonl（本卷段机信号）＋树协议十卷 | 已在役 |
| 5 回滚面 | 入口件撤回=CTO 裁（文档面无不可逆·D2 承） | D2 条目 |
| 6 例外裁决面 | 双待确认面（ew 中缀/双缀节奏）＋批量产物位例外（R9） | PRD §二 |
| 7 示范面 | 本树卷族按 R1/R2/R7 落名（示范件） | 本树实锚 |
| 8 验收面 | 七件机械判据（PRD §三 test_set_ref） | 段门断言② |
| 9 交接面 | 兼容清单交接卷（CPO→CTO/COO 核对） | §一 线2 |

## §三 · codegraph 清单——R8 机器消费面现役引用路径（heyuan 8710 在役实勘·禁改铁律对象）

| # | 消费者 | 引用路径形 | 实锚 |
|---|---|---|---|
| 1 | weekly-plane-shift cron payload | operating-records --start-date {startDate} --run-dir（周占位展开→2026-Wxx 周目录形·R3 周缀/R4 滚动指针消费面） | jobs.json payload 现读 |
| 2 | fade_runs.checkpoint | checkpoint TEXT 列（run_dir 断点续段参数携带·resume 面） | store.ts schema（CREATE_RUNS_SQL checkpoint TEXT 列） |
| 3 | chain-journal | chain-journal.jsonl（run_dir 内 append·stage+rc+ts anchor 拼形） | 3883656 anchor 面实测 |
| 4 | OS sink store | os-sink/sink-config.json 形（storePath join configDir） | sink-consumer 源读 |
| 5 | jobs.json storePath | /srv/fleet/TriRMC/data/cron/jobs.json（healthz 投影面） | healthz 现读 |
| 6 | settings 挂载 | duty-env/duty-runner（ANTHROPIC 三键+token 面·D-46 值域） | duty-runner.sh 源读 |

R8 铁律核：以上六面=现役机器引用路径——命名规则生效面向新件·上述路径零改名零搬移（PRD §四铁律②④·验收 3/4 抽检对象清单即本表）。

> 注记（stage5 VERIFY 段·CTO R8 复核裁③·STE 承办落注 2026-12-08T20:53:54+0800 现查）：**第 6 面 duty-env/duty-runner 实体未落（三机四层零命中）**——本地 D:/Code/ai·sg /srv/fleet·heyuan /srv/fleet 三面 maxdepth-4 find+grep 独立复勘全零命中（STE 现勘 20:5x）——**R8 零核对力**（零造值不编 sha·R8 manifest 第6条如实挂起）·候 duty-env 施工窗落实后补录。

## 使用依据

PRD-DEM007 v1.0.0（CPO 签·段门断言①②）；R8 机器消费面 heyuan 现役实勘（jobs.json payload 现读/fade_runs schema 列名/healthz 投影）；030 契约 v1 形（cos-dem030 charter·机判锚+face 路由+依赖序结构承录）；D-47。
