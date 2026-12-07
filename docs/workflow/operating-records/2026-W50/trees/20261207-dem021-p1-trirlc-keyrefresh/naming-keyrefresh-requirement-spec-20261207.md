# DEM-021 P1 · TriRLC(8711) 密钥刷新修复需求说明书（IPD 十段形·≢施工指令）

## 元信息头

> 版本: `v1.0.0`（需求说明书·DEM-021 P1 开卷）
> version_approved_by: 待核（CTO 修复任务书形生产·COS 验收面）
> cao_reviewed_by: —（技术设施件·非公司文件治理面·CAO 域外注记）
> cao_review_at: —
> cao_review_ref: —
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-dem021-p1-trirlc-keyrefresh/naming-keyrefresh-requirement-spec-20261207.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-07T20:0x+0800`（现查原值）

- 令源：CEO 令·BOD 转（18:02 批次件·DEM-021 P1·挂 W49→W50·owner=m-duty-cto 修复任务书形）。

## §一 · 问题陈述

TriRLC（R 面本地域控制器·daemon 8711）**密钥刷新机制失效态**：

1. **TriRLC 8711 现役=inactive**（heyuan R-HY 实测 `systemctl is-active`=inactive·零监听）——daemon 本身未起，密钥刷新无从运行；
2. **密钥刷新机制面实锚**（src/config/key-cache.ts）：Tier1 卡面 pull（TriModel card URL·Bearer apiToken）+15min 周期（KEY_REFRESH_INTERVAL_S_DEFAULT=900）+401/403=pull_denied 归因——刷新源/周期/归因族三面在码；
3. **同族失效先例**（CTO 11-29 根因卷 mc-link-degraded-rootcause-20261129）：本机 TriMLC→sg TriMMC 链九天断线=**令牌漂移（sg 侧注入引入·本机持有位未同步）**+healthz 总开关不反映该链路——同族单点持有位风险在 TriRLC 面同构存在；
4. **需求**：TriRLC 密钥刷新机制修复到「**可运行·可刷新·可对表·可告警**」四态——daemon 起、刷新 pull 通、卡面值对表、失败可告警不静默。

## §二 · 范围（P1 修复·本周）

1. TriRLC 8711 daemon 可起（fleet 域形·TRIRLC 端口矩阵=8711）；
2. 密钥刷新链路修通：key-cache pull→Tier1 卡面值→对表；
3. 刷新失败可观测（pull_denied/超时→日志或告警面·零静默——11-29 根因卷教训②心跳失败静默同族防再犯）；
4. 白盒：key-cache pull 归因族测试（401/403/非 ok/缺字段四案+成功一案）。

## §三 · 非范围

- TriRLC 本体功能演进（R 面业务面）；TriMLC/TriMMC 侧改动（先例卷已闭环者不动）；生产载入/daemon 常驻编排（daemon 起停编排=运维窗另行）；河源以外主机面。

## §四 · 验收判据（IPD 内细化）

1. 8711 daemon active（fleet 域形可接受·root unit 链候 BOD 另行）；
2. key-cache 刷新至少一次成功 pull（或归因明确卡面缺省=如实档）；
3. 失败注入→告警/日志可读（零静默实证）；
4. 白盒全绿+零回归（既有测试族）。

## §五 · 树链（IPD 入口→十段）

- **D 前置（本卷=需求说明书·CTO 修复任务书形）**→**IPD 入口（ipd_stage_machine init·sg TC 在役件·DEM-007 先例形）**→IPD 十段（INTELLIGENCE→…→DELIVERY）。
- 施工对象仓=**/srv/fleet/TriRLC**（heyuan R 面·source-only 检出现状=待勘）；owner=m-duty-cto/m-duty-fsd（修复任务书形）。

## §六 · 权属与护栏

- **定稿权**：本卷=CTO 修复任务书形（技术设施件·非公司文件治理面）；**密钥值面零回显零落卷**（D-46 全程）；
- **护栏**：零 daemon 生产编排改动（8711 起停=本修复核心面·fleet/root 通道=执行面另行）；河源 TriRMC 8710/TriMMC 8712 零触；D-46 全程。

## §七 · ≢施工指令

本卷不含修复代码/迁移方案——IPD 流程内产出面归 stage 流程。
