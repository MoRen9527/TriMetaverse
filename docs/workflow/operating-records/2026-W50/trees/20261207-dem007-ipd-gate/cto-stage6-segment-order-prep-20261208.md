# DEM-007 stage6 REDTEAM 段令 prep（CTO 出形·跨域组合首战场·候 COS 投递·2026-12-08）

## 元信息头

> 版本: `v1.0.0`（stage6 段令 prep·攻防四象限作业单+跨域派工形+段门双签建议+候生效位衔接注）
> version_approved_by: `CTO 小狄（本件签发·段令出形位）`
> cao_reviewed_by: 待核（COS 投递面）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate/cto-stage6-segment-order-prep-20261208.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-08T21:16:56+0800`（现查原值·同日）

## §〇 · 开工窗注（Plan A 批序咬合）

段令 prep 出形=令在档防 stall 警；**stage6 开工窗=TCOS 移植毕**（Plan A 批·CEO 21:14——「先移植→stage6 红队新拓扑跑=迁移验收双目的」承录）——新拓扑（OS sg 位·executor=claude code headless 改形毕+四锚重验过）即 stage6 开工前置。prep 在档·开工令候移植毕由 COS 发。

## §一 · 作业单（攻防位四象限形）

| 象限 | 面/席 | 任务 |
|---|---|---|
| 攻方·主攻 | **TriMMC（sg 值席）=M 面组合** | 案①接口注入（→TriRMC 8710 HTTP 面 payload 毒化案集）+案④凭据面（token 轮换窗探测）——sg 侧真跑 |
| 攻方·副攻 | **TriMLC（本机值席）=M 面组合** | 案②文件面（→TriRLC 8711 卷物篡改探测·hash 对表判）+案③时序（时钟偏移攻击——LP-05 对表形复用） |
| 被测·主面 | **TriRMC（河源）=R 面组合** | 承接被验（8710 daemon 面+data 卷面）——被攻击读数/拒收行为落卷（防御面真值） |
| 被验·副面 | **TriRLC（本机）=R 面组合** | 承接被验（8711+本地卷面）——同上 |

- **四类固定案跑形**：全案跑（首轮）·cases 版本化（案集 JSON·rubric 同构）·结果回写 redteam-report.json（proving-ground 形承录）——verdict 字段机械可判（violations 清单+每案 verdict）。
- **红线（段令级）**：攻击案=只读探测+无害注入形（**禁破坏性 payload**——被测面=现役研发环境·不落持久破坏）；D-46 值面零出机照役（token/凭据案读数=布尔/计数不出值）；被测面 daemon 零重启零停机（攻防窗内承clip面照役）。
- **段产出**：redteam-report.json+四象限读数卷（攻方两席+被测两面各出 face 读数·树卷聚合）。

## §二 · 跨域派工形

- **BOD 唯一通道**（跨面纪律承录）：M 面 sg 值席（TriMMC 值席组）派工/回执经 BOD 通道·不经本地 COS 中转；R 面两面=本地通道。
- **单任务书双 face 分支**（COO 补审卷形照走）：任务书挂树→face 路由分支——m-face 分支=sg 攻方面（TriMMC+TriMLC 值席）·r-face 分支=河源/本地被测面——每 face 收卷→段门聚合。

## §三 · 段门 6→7 双签形建议

- **主责=STE**（REDTEAM=攻防测试域·案集设计/执行监督/读数判定主责——与 stage5 同构形）；
- **复核=CTO**（安全面+段门红线双签照形——violations 定性/风险表达复核）。
- 段门判据：四类案全跑∧verdict 机械判完∧violations 定性归档∧被测两面读数齐——GC v1.1 扩展段候生效位照 §四 衔接。

## §四 · GC v1.1 候生效位衔接注

- **候生效位不阻段令**：v1.1 组合推广条款现势=候生效（契约三件并窗改签候 N2 窗·未签不预生效——stage5 同形纪律承录）——stage6 对形先行（本 prep 四象限形=条款实跑形）。
- **实跑读数=生效位料源**：v1.1 批签后·stage6 读数自动挂接为条款首批实证（零回改——stage5 形承录「批后本锚自动挂接生效位」）。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
