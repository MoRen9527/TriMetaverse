# 大循环接驳·联合设计 v0.2（修订·CEO 勘正照落·呈 CEO 批）

## 元信息头

> 版本: `v0.2.0`（修订卷·CEO 勘正照落·未批不动码）
> version_approved_by: `pending（候 CEO 批）`
> cao_reviewed_by: 待核
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/bigloop-interconnect-20261205/bigloop-joint-design-v02-20261205.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-05T16:38:56+0800`（现查原值）

- v0.1（`bigloop-joint-design-20261205.md`·b30053dcd）＋CEO 勘正（BOD 转）。
- **勘正核心**：v0.1 §三/§B「禁 loop 尾产意见／loop 只跑验证」=**对 CEO 原意的误读·本卷废止**。

## §一 · 拓扑（三段式·v0.1 保留）

- 项目主链（IPD 锁序）/执行引擎（fade-001 段内）/进化环（输入口=任务书〔需求说明书形〕·输出口=验证证据）。

## §二 · ★进化环（正环·勘正后全写）

```
[fade-001 loop 尾] 7 席联审 → 意见集
   │ ① COS 合并成任务书（debug 态·待 CEO 批）——「任务书」降级为【需求说明书】（≡白皮书形）
   ▼
[IPD 入口] 需求说明书 → 进 IPD（白皮书位）→ 产出 PRD → 技术施工方案
   │ ② 走完 IPD 标准十段（DISCOVERY→…→DELIVERY）——**施工改造对象 = fade-001 本体**
   ▼
[IPD 收口] 符合 IPD 施工收口 → 任务毕
   │ ③ 转 CEO 批
   ▼
[点火] CEO 批 → fade-001（已进化）点火 →（下一轮 loop 尾联审…）
```

- **要点**：①**loop 尾联审产意见=正常环**（v0.1 误读废止）——任务书降级「需求说明书」不改其产生位；②需求说明书→**IPD 白皮书位**（标准入口）；③IPD 十段**改造对象=fade-001 本体**；④改造完成（IPD 收口+CEO 批）才点火。
- **119 合并任务书=该环的「进化的输入」**（需求说明书形）——改造完成才点火（与此前令一致·在 IPD 标准流程内实现）。

## §三 · 接驳五链（v0.1 保留·衔接位勘注）

| 接驳点 | 接口面 |
|---|---|
| IPD→OS 派发 | stage_advance→dispatch 请求 |
| OS→fade 点火令（**改造完成凭证**：IPD 收口+CEO 批·无凭证拒点火 `ignition_refused_no_change_evidence`） | dispatch→fade spawn |
| fade→IPD 证据回写 | 回执三件+task_journal 终态（对账锚双 id） |
| 下沉复用 DEM-028 三件套 | manifest 三件套+两层分界 |
| 异常面（失败=证据回流不产意见） | 回执 fail 形（证据链） |

## §四 · 阶段边界三锁（v0.1 保留）

- 阶段门（能不能前进）／fade 窗口（跑得好不好）／OS 派发（脑不替门）——互不越权·fail-closed 各链独立。

## §五 · 回滚（v0.1 保留）

- stage=state revert（二期）；dispatch=开关关；fade=rollbackLastBuild+分支弃置。

## §六 · 处置

- **未批不动码**；呈 CEO 批后 COO 拆树·CTO 门禁·STE 测。

---
CPO 小乔（产品段）·小狄（CTO·技术段·合卷）·落款=本件 commit 时戳（%cI 代引）
