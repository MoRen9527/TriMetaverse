# IPD×fade-008 重述·CTO 面梳理卷（CEO 20:22 令·四席联审·B 技术面+A 技术项·2026-12-08）

## 元信息头

> 版本: `v1.0.0`（回滑语义+fade-008 通用化+N2 修订+五点明签·CTO 面）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（COS 主笔合流）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate/cto-ipd-fade008-review-20261208.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-08T20:24:22+0800`（现查原值·同日）

## §一 · CEO 五点逐条技术面评估（问④·明签·五点原文=台账 2619 照录勿改写）

| # | CEO 五点 | 本席签 | 技术面理由 |
|---|---|---|---|
| ① | fade-008=通用挂接拾取·IPD 仅其一 | **认可** | fade-008 现役=plan skill 拾取/预审段族（plan_scope/plan_skill_spawn）+ADE 周平面挂树拾取（weekly_plane/tree_op）本就是通用形——IPD 只是挂接其上的编排形态之一。两层分离正确：TCOS stage-order 契约管 IPD 段序·fade-008 管通用拾取——契约面各自独立不互套 |
| ② | coding=标准工作流外壳内嵌 fade-008 | **认可** | CODING=IPD 十段第 4 段·外壳（门+核签+卷物·SO-06 形）不变·段内执行体调 fade-008 通用拾取——与 GC-05（DCE 确定执行段）现役承接形同构 |
| ③ | 分叉承接规则移入 fade-008 | **认可+技术注** | 分叉承接（简单/复杂 spec 分流）=拾取层规则非 IPD 段规则——移入=正确层次归位。技术注：**分叉判据必须机械化**（可数形·见 §三）——判据不可机械化=裁留席（CTO 会诊复杂度）·防「简单/复杂」印象判渗入机械拍 |
| ④ | IPD 任一阶段不过滑动回前面任意阶段直至全通过 | **认可·B 核心新原语** | 现契约 advance-only（SO-06 单向·拒收形四）——回滑=新原语须契约勘正。语义形见 §二（门签要求随回滑距离分级） |
| ⑤ | 通用两头通吃 | **认可+技术注** | 简单 spec 直链+复杂 spec 多树=fade-008 统一入口两端——两头通吃≠两形混装（分流靠机械判据·CB 同形裁留席条款照带） |

## §二 · stage machine 契约回滑语义形（问①·B 核心）

**现契约基线**：stage-order.contract.json SO-06=advance `--to N`（门断言+核签+卷物三齐·拒收形四：跳段/门缺/核签缺/坏态）——单向 advance-only，回滑（to<from）现落拒收形「跳段」兜底拦=**设计内缺位非缺陷**（v1 首版只答前进语义）。

**回滑新原语义形（本席裁形）**：

1. **两种子形分开**：
   - 严格回滑（to<from）：`kind:"rollback"`——history append 一条 `{at, from, to, signer, kind, reason, assertions, artifacts_ref}`（SO-06 history 形扩 kind+reason 两字段）
   - 同级重跑（to==from）：`kind:"replay"`——非回滑·卷物覆盖语义须显式（append-only 历史线照 SL-02 守·不改写只追加）
2. **门签要求随回滑距离分级**：
   - 回滑一格（to==from-1）：值席核签+reason 必填——核签**不可豁免**（防静默回滑）
   - 跨多格回滑（to<from-1）：值席核签+COS 会签（跨段回滑=大动作·门断言可豁免——目标段是已过段·但理由+核签不可缺）
   - 机械判据：kind∈{rollback,replay}∧reason 非空∧signer 在→append 合法；缺任一=拒收（**SO-06 拒收形扩第 5：回滑无核签/无理由**）
3. **状态账语义**：current_stage=to·history append-only 照 SL-02 承录零改写；回滑后再前进=目标段门断言重跑（「直至全通过」=CEO④语义照实现——每段过门一次才可 DELIVERY）。
4. **归批**：**契约勘正归 N2（契约先行纪律照 030 §三）·实现归 N3**——stage machine 回滑实现（advance 命令扩 kind 分支）是码面=N3 段活。
5. **契约 v1 即勘正候裁项：是**——stage-order.contract.json v1.0→**v1.1**（SO-06 扩回滑条款+拒收形第 5）+state-ledger.contract.json v1.0→**v1.1**（SL-01 history 形扩 kind/reason）——改文重签流程（CTO 复核+CAO 会签）·零码迁抽取形不变·**候四席联审+CEO 裁后动**（候裁不预改）。

## §三 · fade-008 通用化技术形（问②）

- **通用拆解分工形**：fade-008 拾取层出 spec 分类→简单 spec=直链派工（fsd/ste/cto 三席直链·单树单节点形）→复杂 spec=多树拆解（前端+后端+数据库+测试+审核多节点·COO 拆树 D-27 形照走）。
- **实现位**：fade-008 plan skill 族（plan_scope/plan_skill_spawn）扩分叉承接规则——**分叉判据机械化形**：spec 复杂度=可数判据（触域数/接口数/交付物类型数·阈值 env/card 可覆·兜底三律）——超过阈=复杂多树·未超=简单直链；判据边缘=裁留席（CTO 会诊）。
- **IPD 挂接形**：IPD case=fade-008 拾取的编排形态之一（CEO①照实现）——CODING 段外壳内嵌 fade-008（CEO②）·其他编排（周拍/DEM 系）同层多形态。

## §四 · N2 范围与验收锚修订技术意见（问③）

- **原 N2**（拾取/收口语义上收）**修订扩面**：+通用化（§三 分叉承接形）+分叉承接移入 fade-008+CODING 外壳形验证（IPD 段内嵌真跑）。
- **A-N2 验收锚修订意见（四锚扩形）**：
  1. fade-008 拾取契约件（分叉判据机械化·CB 同构形·裁留席条款自带）
  2. 回滑契约勘正件（§二·stage-order v1.1+state-ledger v1.1·N2 内契约先行）
  3. CODING 外壳内嵌真跑案（IPD case 经 fade-008 拾取→CODING 段执行→**回滑案触发一次→门签在案**=端到端四步案）
  4. 简单/复杂 spec 分流各一案（两头通吃实证·两案全过=锚绿）
- **量级直觉**：N2 原量级+回滑契约 0.5 天+通用化形 1 天——终量级候联审合流表。

## §五 · 大白话候裁项单列（转 CEO 面）

1. **回滑要门签**：现契约只准前进——建议回滑也要核签+写理由，回滑跨多段还要 COS 加签（防静默回滑）——候裁。
2. **契约升版**：stage-order+state-ledger 两契约 v1.0→v1.1（加回滑条款）——候四席联审后裁。
3. **简单/复杂怎么分**：建议用可数判据（触几个域/几个接口/几类交付物·阈值可配）分流转——候裁。
4. 知情注：007 duty-env 设计面挂起项与本卷无关不混装（同段门排程另行照役）。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
