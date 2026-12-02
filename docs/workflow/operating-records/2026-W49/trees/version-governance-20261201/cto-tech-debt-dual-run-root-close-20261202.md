# 技术债闭环 · 双 run 根并存（runs/ ↔ fade001-runs/）·2026-12-02

## 元信息头

> 版本: `v1.0.0`（债闭环记录）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（债记件）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/version-governance-20261201/cto-tech-debt-dual-run-root-close-20261202.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-02T23:45:22+0800`（现查原值）

## 一 · 债判（CTO 技术债组合·2026-12-02 核）

- **现状（河源 R-HY `/srv/fleet/TriRMC/`）**：`runs/`=**25 个**（活跃面·v7 系列 ignite 全在此）／`fade001-runs/`=**91 个**（历史面·至 2026-11-26 前后 r48 族）。
- **代码面**：`grep 'fade001-runs' src/ scripts/`=**零命中**——消费面（点火/preflight/evolution_gate/chain_runner）**只认 runs/**。
- **判**：**非「双活父」bug，=「活跃面 + 归档面」两区**——债的实质=命名歧义（两目录名都像 run 根）+无归档注。

## 二 · 闭环动作（本件）

1. **归档注**：`fade001-runs/README-ARCHIVE.md` 已落（归档区声明+新 run 一律 ../runs/+勿新写禁令）。
2. **债态定谳**：归档面（91 个）仅人工考古引用、不入任何消费面；活跃面=runs/ 单父。
3. **无需迁移**（91 个历史 run 零消费引用——迁移=纯风险无收益）。

## 三 · 后续观察

- 若未来需考古历史 run：走 README-ARCHIVE 指针 + 人工路径（不入工具面）。
- 新 run 落错归档区=**违例**（README-ARCHIVE 禁令），发现即报。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
