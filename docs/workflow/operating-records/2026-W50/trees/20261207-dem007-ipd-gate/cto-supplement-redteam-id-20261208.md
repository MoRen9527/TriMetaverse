# 补审卷·CTO 面（CEO 20:34 两条增补·四席联审 v1.1 补审段·2026-12-08）

## 元信息头

> 版本: `v1.0.0`（(A) REDTEAM 跨域联合+(B) IPD 实例 ID 体系·技术面）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（COS 主笔合流）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate/cto-supplement-redteam-id-20261208.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-08T20:35:59+0800`（现查原值·同日）

## §一 · (A) REDTEAM 跨域联合测试技术草案

### 1.1 跨域联合形（★v1.1 勘正·CEO 20:45 攻防矩阵定谳）

- **攻防矩阵（M 面组合打 R 面组合=真形）**：攻击方=**TriMMC（sg 8712）+TriMLC（本机 8713）=M 面组合**·被攻击方=**TriRMC（河源 8710）+TriRLC（本机 8711）=R 面组合**——M 面组合执行攻击·R 面组合承接被验（v1.0 草案「TriRLC 攻击代理打 TriRMC」系同面互打·**方向勘正废**）。
- **攻击代理席**：攻击方组合内 spawn（TriMMC sg 面代理形·kind=probe 探针席·roster-registry 候形·最小权限面）——跨机攻击通道=sg→河源内网/跳板形（-J 跳板现役通道承录）。
- **红蓝轮换窗**：角色互换=独立轮（攻/守互换后重跑全案——两向覆盖·非单轮内混跑）。
- **组合推广逻辑（v1.1 GC 门判据扩展段载入条款）**：verify-integration 等其他阶段同按此跨域组合设计——**M 面组合执行验证/攻击·R 面组合承接/被验**（段级组合推广=stage machine 各段执行体跨域组合形·门判据扩展段统一条款）。
- **攻击面四类固定案**（真实攻击面模拟·cases 版本化 rubric 同构）：①接口注入（HTTP 面 payload 毒化案）②文件面（卷物篡改探测——hash 对表判）③时序（时钟偏移攻击案——LP-05 对表复用）④凭据面（token 轮换窗口探测案）——每轮全案跑或抽样·结果回写 redteam-report.json（proving-ground 形承录·verdict 字段机械可判）。
- **门判据**：REDTEAM 段门=violations 零∧复验案过（GC 形扩·机械可判——GC v1.1 扩条目位）。

### 1.2 QA/DEPLOYMENT/ASSURANCE 引入 GitHub CI/CD+线上端到端

- **QA 段**：CI 触发形（现役先例=build-tricade.yml：push v* tag→MSI/ZIP+GitHub Release）——段门=CI 绿读数+覆盖率阈（env/card 可覆）。
- **DEPLOYMENT 段**：GitHub Release→install 脚本→线上探活链（verify-trilc 稳定性测试形）+**线上端到端案**=部署后真链路验证（UI 交付渲染验证门同族·真 reload boot 链第四型案含）。
- **ASSURANCE 段**：assurance-scorecard（proving-ground 形）=**指标聚合面**——CI 读数+E2E 读数+redteam 读数汇总评分（阈值形·机械可判）。

### 1.3 归批建议

- **契约 v1.1 段语义不含·拆两层**：门判据面=**GC v1.1 扩四段门条目+组合推广条款**（轻·REDTEAM/QA/DEPLOYMENT/ASSURANCE 四段门判据+「M 面组合执行验证/攻击·R 面组合承接被验」跨域组合推广逻辑统一条款·N2 契约先行窗并窗）；执行编排面=**独立施工件**（联合 redteam 编排+CI/CD 接线+E2E 案集——重）。
- **量级直觉**：redteam 联合形 2-3 天+CI/CD 接线 2-3 天+E2E 案集 1-2 天=**5-8 天独立批**（候 N4/N5 侧或新批·不塞 N2——N2 已扩回滑+通用化）。
- **风险注**：攻击面代理席=最小权限+D-46 值面零出机；线上 E2E=真实供应商消耗（cost_preauth 闸照走·cap 面照 GC-08）。

## §二 · (B) IPD 实例 ID 体系

### 2.1 契约 v1.1 并入判断：**是·现勘正是时机**

回滑原语已扩 history kind/reason（上卷 §二）——实例 id 与回滑计数耦合（r 轮次）在同一勘正窗并窗（一次 v1.1 两处改：stage-order 回滑条款+id 编制条款·state-ledger 同窗扩）——**避免 v1.1/v1.2 两轮改文重签**（改签成本最小化）。

### 2.2 id 编制形建议

`ipd-<实例slug>-r<round>`：
- 实例 slug=项目短名（与 PRD branch 同源·命名规则锚可机械验——naming_rules 工具族现役形承录）
- round=**累计门签轮次计数**（初过=r1·回滑后重过=r2 递增）——与回滑原语耦合=**history append 计数机械可验**（SL-01 history 行数→round 值对表·id 末段与账面 diff=机械判）

### 2.3 与 007 现役 id 兼容性：**兼容成立·两族并存**

- 007 现役 id 形（DEM-007-naming-rules 现役·anchors 工具族 r8_manifest_check 先例）=`dem<NNN>-<name>` 族=**任务书 id 族**（DEM-024/030/007=charter id）
- ipd 实例 id=**新族**（ipd-*）——两族不互套：dem id→charter_ref→ipd 实例=**引用链**非 id 改写——现役 dem id 零动·新 IPD 实例用新族（兼容=零迁移）

### 2.4 身份链全关联技术形（TR-01 扩字段意见）

- **四点一线**：`tree-registry.tree_id → charter_ref → ipd_ref → stage machine state.project`——机械对表=diff job 形（CB8 LS-03 两面对表同构·批 3 对表 job 承载）。
- **TR-01 扩字段**：tree-registry 条目（八字段形）扩 `ipd_ref`（ipd 实例 id·**可空**——非 IPD 树=空值合法·kind 字段候 roster-registry 同步扩）——空值语义=显式「非 IPD 树」非缺字段（schema 校验区分）。
- 候裁项：id 编制形+TR-01 扩字段=候联审裁后并入 v1.1（tree-registry v1.0→v1.1 同窗三件改）。

## §三 · 大白话候裁项单列

1. 跨域 redteam=两台机互相攻防测试（一轮全案跑·报告可机器判）——独立施工件 5-8 天候批。
2. CI/CD+线上端到端=QA/部署/保证三段接 GitHub 流水线——同上独立批。
3. IPD 实例编号=「ipd-项目名-r第几轮」·回滑一次轮数加一·机器可对账——与 007 现役编号并存不冲突。
4. 契约 v1.1 三件并窗改（stage-order 回滑+id 编制+state-ledger·tree-registry 扩字段）——一次改签·候裁。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
