# 大循环接驳·联合设计（CPO 产品段 + CTO 技术段·呈 BOD 转 CEO）

## 元信息头

> 版本: `v0.1.0`（联合设计·呈 CEO 批·未批不动码）
> version_approved_by: `pending（候 CEO 批）`
> cao_reviewed_by: 待核
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/bigloop-interconnect-20261205/bigloop-joint-design-20261205.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-05T16:38:02+0800`（现查原值）

- 令源：CEO（大循环接驳设计·BOD 转·先出设计·**未批不动码**）。
- 两段：CPO 产品语义段（`cpo-bigloop-semantics-20261205.md`·58af3de27）＋CTO 技术段（`cto-bigloop-interface-design-20261205.md`·c8d044a1d）——本卷=联合框架。

## §一 · 拓扑（三段式·两段同构）

- **项目主链（IPD 锁序）**：stage machine 十段·只许顺序推进·门+核签双件（CPO §A / CTO §一）。
- **执行引擎（fade-001）**：段内工作流（十段链/联审/评分）——OS 派发触发·收口回执。
- **进化环（独立）**：**输入口唯一=任务书**／**输出口唯一=验证证据**（CPO §A）——与执行环分离（防「loop 产意见」）。

## §二 · 接驳五链对位（CPO §D ↔ CTO §一）

| CPO 接驳点 | CTO 接口面 |
|---|---|
| IPD→OS 派发 | stage_advance→dispatch 请求（①） |
| OS→fade 点火令（**须带改造完成凭证·无凭证拒点火**） | dispatch→fade spawn（②）+**点火 gate 断言 `ignition_refused_no_change_evidence`**（增补 a） |
| fade→IPD 证据回写 | fade→回执三件+**task_journal 终态**（增补 b·对账锚双 id） |
| 下沉复用 DEM-028 三件套 | manifest 三件套+两层分界（已收·DEM-028 卷） |
| 异常面（失败=证据回流不产意见） | 回执 fail 形（证据链·非意见面） |

## §三 · 进化输入前置位（硬约束·两段同判）

- **正形**：119 合并任务书（TC-20261201-002 形）=**点火前入力**→改造完成 gate（fail-closed）→**才点火**。
- **凭证形（增补 a）**：改造完成凭证=**改造链收口三件**（build 六族绿+施工卷+门过）。
- **旧位判错（显式）**：「轮末任务书」/「loop 尾放进化意见」=**错误形**（被测轮无反馈·修复延一周期）——**废止·loop 只跑验证**。

## §四 · 阶段边界三锁（CPO §C / CTO 三链门）

- 阶段门（能不能前进=stage verify+核签）／fade 窗口（跑得好不好=十段门）／OS 派发（脑不替门=端点+台账）——**互不越权·fail-closed 各链独立**。

## §五 · 回滚

- stage=state revert（v0 无撤销·二期）；dispatch=开关关；fade=`rollbackLastBuild`+分支弃置。

## §六 · 处置

- **未批不动码**——本卷呈 BOD 转 CEO 批后，COO 拆树（接驳实装）·CTO 门禁·STE 测。

---
CPO 小乔（产品段署）·小狄（CTO·技术段署·合卷）·落款=本件 commit 时戳（%cI 代引）
