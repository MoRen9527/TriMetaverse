# dp020-cto-verdict-fixes 转派单（卷面留档·FSD 复活后可读·防会话重启丢件）

## 元信息头

> 版本: `v1.0.0`（转派单留档）
> version_approved_by: `pending`
> cao_reviewed_by: —（未审）
> cao_review_at: —（未审）
> cao_review_ref: —（未审）
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/version-governance-20261201/cto-dp020-verdict-fixes-dispatch-20261202.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-02T09:42:27+0800`（现查原值）

> 背景：dp018 派工真跑通（119 守恒）后，m-cto 箱 47 条分判——15 条 cto-* 为 CTO 历轮联审意见（提方≠修方），其中 14 条代码/测试面转 FSD 修复（批次 dp020）；cto-6 归 COS/COO 面；31 cap-* 能力项归 CTO 面核销；exp-cto-cto-5 归 CTO 自改进。**FSD 会话于派单窗口下线（roster 14→12）·本卷留档防丢件**。

## §一 A 组·close/plan 断言入代码（防未来轮再犯·非改历史件）

| id | 目标面 | 修复要点（verify 照卡内断言） |
|---|---|---|
| cto-0 | plan/close | 两迁移树 dest 空+三账 21/19/10/8 互斥→断言入生成逻辑 |
| cto-8 | close | 零项验收（close_acceptance total=0/source=null）禁判 ok |
| cto-9 | close/score-skill | wrong_order_verdict_ref 与 score-skill 判读对齐 |
| cto-10 | close | upgrade_ledger consumed 与 items_consumed 互斥断言 |
| cto-4 | close | close_acceptance 空卷不得判 ok |
| cto-2 | close/manifest | close_contract=false 禁 notify/禁 run_state=ok |

## §二 B 组·段序/结构归一

| id | 目标面 | 修复要点 |
|---|---|---|
| cto-1 | chain_runner(TS/Python) | 双链驱动器段序归一到单一真源 |
| cto-11 | chain_runner | 两处十段段序不一致·双形（正形/回退形）声明 |
| cto-3 | chain-journal | 审批链事件缺失补齐 |
| cto-14 | chain_runner/journal | D-91 marker 三态实写与裁决回执消费 |

## §三 C 组·测试证据面

| id | 目标面 | 修复要点 |
|---|---|---|
| cto-5 | test/run-dir | 测试执行证据入 run-dir 并挂 runId/hash |
| cto-7 | test | 回滚演练假 io→run-dir 生产形演练锚（「假 io 必须严格等于真实接口」同族） |
| cto-12 | joint_review | joint-review 先于 close 并回填 A/B/分歧 |
| cto-13 | 流程面 | 三绑入卷+D-88 派工回执（流程面与 COS 对半） |

## §四 执行形

- 一任务一分支（建议 `dp020-cto-verdict-fixes`）·基=现 dev 顶（`ce76dd3`，施工前重核）
- 逐条 verify 照卡内断言；毕锚=断言过+证据入卷；规模≈1-1.5 天·可分两批（A+B 先行·C 随）
- 落毕 CTO 逐条复核

---
小狄（CTO）·落款=%cI 代引（本件 commit 时戳）
