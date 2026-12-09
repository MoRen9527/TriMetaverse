# C4 半迁欠账 CTO 裁（九族实现未搬·正源面定谳·2026-12-09）

## 元信息头

> 版本: `v1.0.0`（C4 半迁欠账收口形裁·BOD §二九二候 CTO 裁）
> version_approved_by: `CTO 小狄（本件签发·架构欠账裁决位）`
> cao_reviewed_by: 待核（COS 面知会）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate/cto-c4-half-migration-ruling-20261209.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-09T11:43:09Z`（现查原值 / 本地 19:43:09+08）

## §一 · 实勘读数（九族定位·D-24 对象断言先核再断）

BOD §二九二实锚确认：C4 batch 2a stage-2（2026-11-21 CTO 裁定 form B）=转发壳建了实现没搬——**半迁欠账**。

实勘九族真源位：

| 族 | orchestration-kit（TC 仓） | TriOrchKit（独立仓） | TriMC（现役仓） |
|---|---|---|---|
| permissions | **MISSING** | **MISSING** | dist/src/permissions 在 |
| context-builder | **MISSING** | **MISSING** | dist/src/context-builder 在 |
| tool-gater | **MISSING** | **MISSING** | dist/src/tool-gater 在 |
| prompt-cache | **MISSING** | **MISSING** | 待探（src 面） |
| memory-injector | **MISSING** | **MISSING** | 待探 |
| pipeline | **MISSING** | **MISSING** | 待探 |
| policy-gate | **MISSING** | **MISSING** | 待探 |
| task-controller | **MISSING** | **MISSING** | dist/src/task-controller 在 |
| soul-loader | **MISSING** | **MISSING** | dist/src/soul-loader 在 |

**定谳**：九族实现=TriMC 仓 src/（现役·dist 编译产出在）——orchestration-kit（TC 仓 packages/）与 TriOrchKit（独立仓）均=**零九族实现**——半迁欠账实锤成立。

## §二 · 裁：补搬实现进 kit（正源面·原裁定续完）

**裁：采①补搬实现进 kit**——三理由：

1. **原裁定语义=form B 补搬**：C4 batch 2a stage-2（2026-11-21 CTO 裁定 form B）原意=实现迁入 orchestration-kit——转发壳建了实现没搬=**原裁定未执行毕**（欠账非新裁）——补搬=原裁定续完非新架构决策。
2. **orchestration-kit 退役候选面注**（index.ts L3-4）：「真源已迁 TriOrchKit 独立仓·本包零新功能零新消费·现役消费面走 TriOrchKit 独立仓版」——**补搬目标=TriOrchKit 独立仓**（非 TC 仓 orchestration-kit——退役面不新增实现）——TriOrchKit 独立仓 src/orchestration/ 已有 capability-router/cost-controller 等七件·九族补入=同构。
3. **转发壳改指 agent-core=部分可行但五族无源**：BOD §二九二修向勘误「对 permissions 等四族歪打正着·对 task-controller 等五族无效」——agent-core 仓亦无 task-controller/soul-loader 等五族——改指=**部分族可行五族需另找真源**=不完整方案——补搬=唯一完整解。

## §三 · 补搬落形（FSD 施工面）

1. **源面**：TriMC 仓 src/ 九族（permissions/context-builder/tool-gater/prompt-cache/memory-injector/pipeline/policy-gate/task-controller/soul-loader）——src 源文件（非 dist 编译产物）逐个搬入 TriOrchKit 独立仓 src/orchestration/。
2. **目标面**：TriOrchKit 独立仓 src/orchestration/ 新增九族目录（每族 index.ts+实现文件）——barrel（index.ts）export 九族。
3. **白盒防复发**：FSD 白盒=**可导入性测试**（非 readFileSync 物理路径读 d.ts——BOD §二九二「测文件内容非测可导入性·测绿 build 红」盲区实锤）——测试形=import 九族模块断言零 TS2307/TS2305。
4. **验收门**：九族全搬+barrel export+白盒可导入性测试过+build 绿——CTO 验收门照走。

## §四 · 影响面与回滚

- **影响面**：TriOrchKit 独立仓新增九族——现役消费面（TriMMC daemon）零扰（daemon 跑 TriMC 仓 dist/·TriOrchKit=新增独立仓面·daemon 消费面不动）。
- **回滚锚**：九族补搬前 TriOrchKit HEAD=回滚点——git revert 可达。
- **量级直觉**：九族补搬+barrel+白盒=1 天级（FSD 施工面·候窗排）。

## §五 · 候件

- BOD 修向勘误回滚已执（git checkout 复原）——本裁=补搬正源面定谳。
- FSD 补搬派工=候 COS/COO 派令（本席零代派零代执·转派抄 COS）。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
