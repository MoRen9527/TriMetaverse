# B5-3 门禁读数卷（TOS B5 监督/运维九件·STE 主刀·独立重测+第二方法交叉验证·2026-12-13）

## 元信息头

> 版本: `v1.0.0`（B5-3 门禁全量读数·B5 验收锚逐项判定）
> version_approved_by: `STE 小柯（本件签发·B5-3 门禁主责）`
> cao_reviewed_by: 待核（COS 收口核·CTO 复核面）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261213-tos-b5-supervision-ops/briefs/b5-3-gate-readout-20261213.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-13T06:12:41+0800`（现查原值·D-47）

- 派工=COS（B5-1/B5-2 毕解锁·树 20261213-tos-b5-supervision-ops·W 锚=TC d8d9b9f+TMV 8a331aa35）。
- 判据正身=B5 验收锚（T-05/09/11/12/15/16/17）+b5-closeout-brief 九件表。
- 纪律照族形：独立重测+第二方法交叉验证·「既有」定性独立验·全量读数回报。
- 对象断言：本地 TC HEAD=d8d9b9f（B5 顶）现勘 ✓·工作区施工净。

## §一 · 门禁逐项判定（B5 验收锚全量）

| 判据 | 方法 | 读数 | 判 |
|---|---|---|---|
| T-05（r-local 催办域 COS 形） | 白盒案独立重跑 | employeeId=r-cos（域 COS 形·案 5——T-09 断言面修正同形自证承录） | **PASS** |
| **T-09（扫描全量+截漏告警）** | 白盒案独立重跑 | 1001 件中最旧 dispatched 件被催办（list 硬顶 1000→100000·**count 对表截漏告警**面）——案 1 | **PASS** |
| **T-11（重驱一次性+催办正文）** | 白盒双案独立重跑 | 超 redriveMs 同 msg_id 重发一次（redrive_used 一次性闸·二 sweep 不再驱）+nudge description 含「—— 原任务正文 ——」段 task.message 全文——案 2/3 | **PASS** |
| **T-12（有界并发）** | 白盒案独立重跑 | 6 件慢执行器总耗时远小于串行形（worker 池 maxConcurrency=4·TCOS_WATCH_MAX_CONCURRENCY）——案 4 | **PASS** |
| **T-15（坏 JSON 降级）** | 白盒案独立重跑 | board loadMembers 坏 JSON try/catch（空表+degraded 标志）+dispatch 不炸+healthz board:degraded 消费面——案 6（防挂 daemonRoutes 伪键形承录） | **PASS** |
| **T-16（绝对路径）** | 白盒案独立重跑 | resolve 绝对形+无 env 告警面（cwd 派生绝对路径打印·不静默带空账——告警形选型·拒启形候 CTO 域裁）——案 7 | **PASS** |
| **T-17（onAudit 接线）** | 白盒双案独立重跑 | 缺省构造 executor onAudit→audit journal task_dispatched 落痕（对账锚双域 id·D-46 零正文）+**mock daemon 真执行形**（真网络零触）+healthz supervisor/build 段（last_sweep_at/interval_ms/startup_grace/git_commit）——案 8/9（undici keep-alive 零挂实证承录） | **PASS** |
| **快照 os 全族不退化** | 独立重跑 15 件 | B5 白盒 **9/9**+全族 **74 pass+1 fail=M1**（fsd 自报 74/75 同值复现：b1 12+b2 6+b3 11+b4 4+b5 9+g1 6+board-store 2+nfr 6+task-supervisor 6+STE 五件 11+seat-registry 1）——**B5 diff 面=board-store/dispatch-journal/server/task-supervisor 四文件·seat-registry 不在**——M1 blob 法照形续立 | **PASS（不退化）** |

## §二 · 补案评估（白盒案谱对表·如实注）

- **B5 白盒 9 案=判据谱全覆盖**（T-05/09/11×2/T-12/T-15/T-16/T-17×2——九件机械形逐案承载）。
- **第二方法面成立形**：白盒案内双形互证（T-17 接线案+缺省形案）+**复证件链续证**（前批 STE 驱动件 11 案全绿=B1/B2/B3/ghost/G2 兼容链在本笔零退化续证）+协议层/端点层混形独立本质（fake proc/mock daemon 零真网络）。
- **STE 独立驱动件本批免铸**（照 BN3 形如实注：白盒全谱+复证件链满足交叉验证形——**基底对照法不适用本批**：B5=新增功能件非修 bug·无「修前」对照面）。
- fsd 调试实录参考四形（config 解构缺/boardDir mkdir/create 解构面/T-09 断言面修正）——本件复测未遇同形（白盒 9/9 一次过）。

## §三 · 门禁判定（B5-3）

**门禁判定=PASS**（B5 验收锚全量：T-05/09/11/12/15/16/17 逐项 PASS+快照 os 全族 74/75 不退化（M1 实锚续立·B5 diff 面四文件不含 seat-registry））。

- violations=零·技术债四条沿 brief 照录（lastSweepAt 内存面/list 硬顶 100000/T-16 选型告警形候裁/GitHub 腿候网窗）。

## §四 · 使用依据

- B5 收口 brief=b5-closeout-brief.md（九件表+自测谱+调试实录+技术债）
- 判据正身=B5 验收锚（总判卷系·T-05/09/11/12/15/16/17）
- 本地 TC 仓 d8d9b9f（HEAD·sg 快进对表）·STE 复证件链 11 案（前批五驱动件）
- node-status 回写=B5-3 done

—— 小柯（STE·m-ste）·B5-3 门禁读数卷·D-47 落款原值=commit 时戳锚
