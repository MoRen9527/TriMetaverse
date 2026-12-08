# DEM-007 stage7 QA 段令 prep（CTO 出形·跨域组合推广续段·候 COS 投递·2026-12-08）

## 元信息头

> 版本: `v1.0.0`（stage7 QA 段令 prep·跨域组合推广+M 面执行 R 面承接+CI/CD/E2E 承载面）
> version_approved_by: `CTO 小狄（本件签发·段令出形位）`
> cao_reviewed_by: 待核（COS 投递面）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate/cto-stage7-segment-order-prep-20261208.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-08T23:19:58+0800`（现查原值·同日）

## §〇 · 开工窗注（Plan A 批序咬合）

stage6 REDTEAM 段已闭（redteam-report 四案全 PASS violations 零·STE+CTO 双签·advance 721d759af）——stage7 QA 段=跨域组合推广续段（M 面组合执行验证·R 面组合承接被验·CEO 20:45 定谳续段）；CEO 20:34 (A) CI/CD+E2E 接线面首次落地段。**开工窗=TCOS 移植毕**（Plan A 批序·CEO 21:14——新拓扑 executor=claude code headless 改形毕+四锚重验过为前置·同 stage6 形）。段令在档防 stall·开工令候移植毕由 COS 发。

## §一 · QA 段作业单（跨域组合推广形）

### 1.1 跨域组合分工（M 面组合执行验证·R 面组合承接被验）

| 象限 | 面/席 | 任务 |
|---|---|---|
| 验证·主面 | **TriMMC（sg 值席）=M 面组合** | QA 执行面：回归测试集跑（stage1-6 全量读数面+既有失败独立验）·GitHub CI/CD 触发（build-tricade.yml 先例形·push tag→MSI/ZIP+Release）·CI 绿读数回收 |
| 验证·副面 | **TriMLC（本机值席）=M 面组合** | QA 副面：本机回归（agent-core 族既有测试面）+线上端到端案（部署后真链路验证——UI 交付渲染验证门同族·真 reload boot 链第四型案含） |
| 承接·主面 | **TriRMC（河源）=R 面组合** | QA 被验面：daemon 健康读数（healthz+heartbeat+state 面）+部署后真链路承接（deploy 段前置探活） |
| 承接·副面 | **TriRLC（本机）=R 面组合** | QA 被验面：本机 daemon 读数+回归承接 |

### 1.2 QA 段判据（四件全过=段门绿）

1. **全量读数回收**：stage1-6 全量读数面（IPD 十段前 6 段全过门·redteam-report 四案 PASS 在案）——QA 段=全量回归面·非新案（复用既有测试集）。
2. **既有失败独立验**：dsh 回归 6/10（4 fail=既有 mock 形 Windows 态·TM4 改形前同值非本笔引入）——QA 段独立复验既有失败面（mock 形 POSIX-only skip 如实标不假绿）。
3. **GitHub CI/CD 承载面**：build-tricade.yml 触发（push v* tag→MSI/ZIP+Release）——CI 绿读数回收（Release 产物在位+install 脚本可执行）。
4. **线上端到端案**：部署后真链路验证（真 reload boot 链——第四型跨刷新持久案含）——E2E 读数回写 qa-report.json。

### 1.3 段产出

qa-report.json（四件判据读数+violations 清单+段门判定）+四象限读数卷（验证两面+承接两面各出 face 读数·树卷聚合）。

## §二 · 跨域派工形

- **BOD 唯一通道**（跨面纪律承录）：M 面 sg 值席（TriMMC 值席组）派工/回执经 BOD 通道·不经本地 COS 中转；R 面两面=本地通道。
- **单任务书双 face 分支**（COO 补审卷形照走）：任务书挂树→face 路由分支——m-face 分支=sg 攻方面（TriMMC+TriMLC 值席）·r-face 分支=河源/本地承接面——每 face 收卷→段门聚合。

## §三 · 段门 7→8 双签形建议

- **主责=STE**（QA=测试域·回归测试集设计/执行监督/读数判定主责——与 stage5/6 同构形）；
- **复核=CTO**（质量面+段门红线双签照形——CI/CD 接线质量/E2E 案设计强度复核）。

## §四 · GC v1.1 候生效位衔接注

- **候生效位不阻段令**：v1.1 组合推广条款现势=候生效（契约三件并窗改签候 N2 窗·未签不预生效——stage5/6 同形纪律承录）——stage7 对形先行（本 prep 四象限形=条款实跑形）。
- **实跑读数=生效位料源**：v1.1 批签后·stage7 读数自动挂接为条款第二批实证（零回改——stage5/6 形承录）。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
