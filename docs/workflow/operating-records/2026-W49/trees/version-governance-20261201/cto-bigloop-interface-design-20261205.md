# 大循环接驳设计（IPD stage machine ↔ OS 派发 ↔ fade-001 ↔ 回执）·CTO 技术段 v0.1

## 元信息头

> 版本: `v0.1.0`（设计初稿·与 CPO 合出·技术段）
> version_approved_by: `pending`
> cao_reviewed_by: 待核
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/version-governance-20261201/cto-bigloop-interface-design-20261205.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-05T16:35:42+0800`（现查原值）

- 令源：CEO（BOD 转·大循环接驳设计·先出设计·未批不动码）。
- 合出：CPO（产品面）＋CTO（技术面·本段）。

## §一 · 接驳链（五段·时序）

```
[stage machine] stage advance 门过（断言+核签）
   │ ① dispatch 请求（携 stage/项目/任务参数）
   ▼
[OS 派发面] DaemonDispatchExecutor → daemon（8710 /agents message 桥）
   │ ② task_dispatched（OS audit）+ task_journal（daemon 台账·v1 反查）
   │    对账锚：task_id ↔ daemon_task_id 同串（双 id）
   ▼
[fade-001 工作流] daemon spawn（session-bridge）→ fade 十段链起跑（点火）
   │ ③ 十段（preflight/qualify/plan/DCE/build/verify/score/close…）→ 联审/评分
   ▼
[收口回执] close 产物 → 回执三件（close.json / receipt / task_journal 终态）
   │ ④ 回执回 stage machine（dispatch-order 四锚）
   ▼
[stage advance] 收口回执消费 → stage verify 门（每段 verify 机械判）→ advance 至下段
```

- **四接口**：①`stage_advance→dispatch`（请求形：stage/项目/dispatch 参数）②`dispatch→fade`（daemon spawn 形·session-bridge）③`fade→回执`（close 产物三件）④`回执→stage advance`（消费+门核）。
- **三链门分设**：stage 门（verify 机械判）/dispatch 门（端点先验+台账）/fade 门（十段门）——**fail-closed 各链独立**（任一红=停该链·不静默）。

## §二 · ★进化输入前置位（CEO 硬约束·显式标注）

- **正形**：**119 项合并任务书（TC-20261201-002 形）=fade-001 点火前的进化输入**——时序：**任务书成 → 改造（施工）完成 → 才点火（fade 起跑）**。
- **显式位**：进化输入落 **stage machine 的「stage 3（DESIGNING）/任务书沉淀」面 + fade 点火前 gate（round_runner 起跑前读任务书门）**——**点火前置断言**：任务书在（未被消费的进化输入）→ 改造链（build）→ 点火。
- **旧位判错（显式）**：**「轮末任务书」/「loop 尾放进化意见」=错误形**——错因：意见在被测轮之后产生=被测轮无反馈 → 修复延一周期（进化滞后一代）。**设计禁此形**（台账/任务书不得挂 loop 尾）。

## §三 · 门与回执

| 门 | 位 | 判据 |
|---|---|---|
| stage 门 | stage advance 前 | 每段 verify（十段 verify 表·机械判+核签） |
| dispatch 门 | 派发前 | 端点先验（daemon 接件面）+台账在（task_journal 开关态） |
| fade 门 | 点火前 | 任务书前置（§二）+十段门（build/verify 等） |
| 回执门 | advance 前 | 回执三件齐（close/receipt/task_journal 终态·四锚） |

## §四 · 回滚

- **stage**：state revert（`ipd_stage_machine` 状态回退·advance 撤销=设计待补（v0 无撤销·二期））。
- **dispatch**：开关关（`TCOS_TASK_JOURNAL` 类）·不 spawn。
- **fade**：`rollbackLastBuild`（既有）+分支弃置（候选支型）。

## §五 · 未批不动码

- 本卷=设计面·**任何接驳码/窗改动候 CEO 批**。CPO 产品段待合。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
