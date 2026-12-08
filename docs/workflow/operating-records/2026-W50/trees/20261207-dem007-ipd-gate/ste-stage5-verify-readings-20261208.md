# DEM-007 stage5 VERIFY-INTEGRATION·STE 主责验证读数卷（段令四件·段门 5→6 双签形前件·2026-12-08）

## 元信息头

> 版本: `v1.0.0`（stage5 verify 段 STE 主责件·四件作业全读数）
> version_approved_by: `STE 小柯（本件签发·STE 主责段）`
> cao_reviewed_by: 待核（CTO 复核签形照段门红线双签）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate/ste-stage5-verify-readings-20261208.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-08T20:55:24+0800`（现查原值·D-47）

- 段令源：`cto-stage5-segment-order-prep-20261208.md` §一（CTO 出形·COS 投递 20:48·STE 候领确认即开工）。
- 承接基线：stage4 R8 门复核毕（da8671545·CTO 三件全采 12:09+COO 667fb1af6 核对面签）——ipd-state `current_stage=5` 现读对表。
- 核对器：`TriCompany/runtime/cognition/naming_rules_anchors.py` r8_manifest_check（a394987 族·本机 HEAD=b1c4d4d 同顶含 a394987·sg 检出 b1c4d4d 同顶含 a394987 现勘对表）。

## §一 · 件① R8 manifest 六路径核对跑（sg face 工具真跑+heyuan face 等价核对）

**喂入**：`r8-manifest-20261208.json` 正式补录版（ba4427a23·CAO 定稿 12:08:30 CONFIRM）。**核对形**：sg face=裁剪件（face=sg-code 2 条）→ scp `/tmp/ste-r8-verify/` → python3.11 anchors 工具真跑（sg python3 默认 3.6.8 缺 `__future__ annotations`——python3.11.13 在位改用·如实注）；heyuan face=shell 等价核对脚本（heyuan TriCompany 检出 bc00ba98 零 anchors 工具·与 check_plan 定形一致·python3.12.3）。

**逐条判定（STE 独立复跑·非转抄）**：

| # | face | 路径 | 判定 | 读数 |
|---|---|---|---|---|
| 1 | sg-code | /srv/fleet/TriRMC/src/fade001/chain_runner.ts | **PASS** | r8_manifest_check 真跑：`ok=true·checked=2·violations=[]·code=r8_intact·RC=0` |
| 2 | sg-code | /srv/fleet/TriRMC/src/config/sink-consumer.ts | **PASS** | 同上（同卷 2 条全检） |
| 3 | heyuan-runtime | /srv/fleet/TriRMC/data/cron/jobs.json | **PASS（结构面判）** | path_exists=true·top_keys=[$schema,jobs,version] 对表 ✓·jobs_container=dict ✓·job_count=7（与快照同值）·job 九键形 match ✓——sha=勘时快照形照 CTO 12:09 门签采信（活体运行时面铁律对象=路径+结构·活写漂移设计内） |
| 4 | heyuan-runtime | /srv/fleet/TriRMC/src/comm/mc-store.ts | **PASS（sha 硬判）** | sha256[:16]=c82091b89517db94=manifest 值·match=true（勘正① 载体基线形） |
| 5 | heyuan-runtime | /healthz 投影 storePath | **PASS（投影存证）** | `$.storePath=/srv/fleet/TriRMC/data/cron/jobs.json`+`$.mcLedger=ok`——与 manifest projection_attested 同值（与第3条同实体路径） |
| 6 | heyuan-runtime | duty-env/duty-runner.sh | **挂起（零核对力）** | 实体未落——三机四层独立复勘全零命中（见 §二）·零造值不编 sha·候 duty-env 施工窗落实后补录 |

**退出码族**：sg face RC=0（工具真跑 r8_intact）·heyuan face RC=0（四判脚本全过）——GC-06 同族 0/2 形落卷·全卷=0。

**D-46 注**：jobs.json payload 含 token 值面——结构探针机内执行只回传 keys/计数/布尔·值面零出机；healthz 只递归抽 storePath/mcLedger 两目标键·零整卷回传。

## §二 · 件② duty-runner 勘正面注记执行（§三 第 6 面加注）

- **落注位**：`cto-designing-design-doc-20261208.md` §三 R8 铁律核段后（锚定第 6 面）——注记全文照段令：「实体未落（三机四层零命中）·R8 零核对力·候 duty-env 施工窗落实后补录」（CTO R8 复核裁③·stage5 窗内顺手落注）。
- **独立复勘实证（STE 现勘·非转抄勘正②）**：三面 maxdepth-4 find `duty-runner.sh`+grep `duty-runner`（*.sh）全零命中——heyuan 面随 §一 第④判脚本连勘（duty_runner_hunt find_hits=[]·grep_hits=[]）·sg 面与本地 D:/Code/ai 面随即两连勘（heyuan 判读毕→落注 20:53:54+0800 锚前窗内）·三面同日同窗连勘。
- lastSyncedAt 随落注现查更（20:53:54+0800）。

## §三 · 件③ 判据5 入册锚挂接（GC v1.1 组合推广条款·候生效位如实标）

- **条款**：REDTEAM 跨域组合推广逻辑=**M 面组合执行验证/攻击·R 面组合承接/被验**（CEO 20:45 攻防矩阵定谳·GC v1.1 门判据扩展段统一条款）——条款正身锚=`cto-supplement-redteam-id-20261208.md` §1.1「组合推广逻辑（v1.1 GC 门判据扩展段载入条款）」。
- **本段对形**：verify 段执行体=R8 核对跑按组合推广逻辑跨域组合——**M 面（sg TriCompany a394987·anchors 工具真跑）执行验证 × R 面（heyuan shell 等价核对）承接被验**——两 face 分工即组合推广形在本段实证（非同面互打·M/R 各归其位）。
- **生效位如实标**：GC v1.1 勘正批后生效（N2 契约先行窗并窗·候四席联审+CEO 裁）——**条款现势=候裁未批·本段对形先行非条款预生效**（v1.1 批后本锚自动挂接生效位·零回改）。

## §四 · 件④ 判据1-2 生效周对表（真跑不抢跑）

- **对表读数**：判据1（新件命中率·「规则生效周起」）+判据2（存量收敛只降不升·legacy 计数单调降）真跑面=候规则生效周——**生效周锚位三件互证**：①PRD §三 判据1 原文「规则生效周起」②设计 §一 线3 入册落位线（D-16 附录选型联动裁输入包·CAO 治理面）③CAO 定稿卷 gate 字段「stage5 VERIFY·R1-R9 定稿（CAO 定稿权域）」——三件一致：**生效周=入册后首周·锚位零矛盾**。
- **现势对表**：规则=CAO 定稿 CONFIRM（rules-manifest-candidate-20261208.json·12:16:30）**但未入册**（D-16 并入候裁·选型联动未裁）→**生效周未起**→真跑留规则生效窗不抢跑（段令④原文照办）。
- 挂起性质：段令设计内候窗项·非本段缺陷——真跑件（抽检器 per-file 形+计数器快照对表）工具面已备（a394987 白盒 17/17）·生效周起即跑。

## §五 · 段门读数汇总（STE 主责判定）

| 断言 | 值 | 承载 |
|---|---|---|
| r8_six_path_check_run | true | §一 六路径逐条判定（5 PASS+1 挂起）·退出码族 0 |
| duty_runner_note_landed | true | §二 注记落卷+三机复勘零命中 |
| judge5_crossdomain_anchor_attached | true | §三 组合推广锚挂接（候生效位如实标） |
| judge12_effective_week_aligned | true | §四 生效周锚位三件互证·真跑挂起候窗（不抢跑） |
| path6_suspended_claim | true | 第6条挂起=如实态（零核对力·候补录） |

**STE 主责判定**：`PASS`（段令四件全毕·段门断言五件全 ok）——**挂起两项**（R8 第6条候 duty-env 施工窗补录·判据1-2 真跑候规则生效周）均系段令设计内候窗项·非本段缺陷·如实列于断言内。

**段门 5→6 双签形**：本卷=STE 主责前件→CTO 复核签（红线双签形·复核毕 FSD 执行 advance·journal receipt 照先例）。

## §六 · 使用依据

- `cto-stage5-segment-order-prep-20261208.md`（段令四件·STE 位排窗明示）
- `r8-manifest-20261208.json`（ba4427a23·CAO 定稿·六路径+structure_snapshot+check_plan）
- `cto-designing-design-doc-20261208.md`（§三 六路径清单+本段落注位）
- `cto-supplement-redteam-id-20261208.md` §1.1（判据5 组合推广条款正身锚·GC v1.1 载入位）
- `naming-rules-requirement-spec-20261207.md` §三（判据1-5 原文）+§四（存量不回改铁律）
- `rules-manifest-candidate-20261208.json`（CAO 定稿 12:16:30·R1-R9 全卷+gate）
- `cto-ipd-fade008-review-20261208.md` §二（GC v1.1 契约勘正候裁位·回滑语义）+`cos-ipd-fade008-joint-review-20261208.md` L65（GC v1.1 并窗归批）
- `fsd-stage4-checkpoint-hold-20261208.md`（锚工具族 v1.1 七件·判据面语义）+`fsd-stage4-judge3-run-20261208.md`（判据3 终读数·零例外成立）
- ipd-state.json（current_stage=5 现读）

——小柯（STE·m-ste）·落款=本件 commit 时戳（%cI 代引）
