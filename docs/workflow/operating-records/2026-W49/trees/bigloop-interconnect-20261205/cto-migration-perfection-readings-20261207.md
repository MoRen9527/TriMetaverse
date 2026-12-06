# 迁移完美性·技术验收读数面（W49→W50 完美迁移·rc.2 与周拍线合流·CEO 定谳）

## 元信息头

> 版本: `v1.0.0`（迁移完美性读数面·合流目标·C9 件扩）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（读数面件·按需）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/bigloop-interconnect-20261205/cto-migration-perfection-readings-20261207.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-07T00:11:21+0800`（现查原值·同日）

**CEO 定谳**：补拍不用·续测 fade-001·**完美标准＝把 W49 完美迁到 W50**——rc.2 测试线与周拍线在此合流。**合流前置**=路由卡三处修+探针 done→周拍 preflight 八断言全绿（供给线=两线共用底座）。

## §一 · 迁移完美性读数面（七读数·机械判·供 rc.2 真跑与 12-13 周拍双验）

| # | 读数 | 判据（机械） | 落点（C9 件范围） | 现状（rc.1/周拍） |
|---|---|---|---|---|
| M1 | **五必迁件齐** | W50 面五件（OP index／任务总表／需求池／unresolved-items／daily-progress）全在+run_id 带 | `weekly_plane.py`/`plan_scope.py` | 部分（OP 刷 1 行·任务总表 6 行·需求池同哈希=未真刷） |
| M2 | **幂等 skip 面** | W50 已建时 shift→`pass+skipped: already_exists`（errors []）+journal 留痕 | `weekly_plane.py` create_weekly_plane（4d2c63b 在） | ✓（幂等件已落） |
| M3 | **rollback 段在** | 快照含 pre-image+rollback_anchor（W49 索引原地退休可回） | `dce_steps.py`/`plan_scope.py` | 缺（cho/cao 意见指） |
| M4 | **execution_diff 纳 .shift-ade** | diff 含 .shift-ade 两处实变更（非只 OP） | `dce_steps.py` | 缺（意见指） |
| M5 | **快照 dest_sha** | migration-pre-snapshot 每件 path+sha256_16+size+dest_sha+run_id+captured_at | `dce_steps.py` snapshot 面 | 缺（4 件无 dest_sha/check_time） |
| M6 | **OP 随迁移刷新** | W50 OP index 随迁移真刷（activeTrees 对 keep/migrate 实数·非 0）+W50 任务总表行数对表+需求池哈希变 | `plan_scope.py`/`weekly_plane.py` | 缺（activeTrees=0·哈希同 W49） |
| M7 | **W49 索引原地退休** | W49 OP 状态 closed+pre-image 留痕（可回滚） | `weekly_plane.py` | 部分 |

**判**：M1–M7 **全绿=「W49 完美迁到 W50」**（机械判·非人裁）；现缺 M1/M3/M4/M5/M6/M7 六面=**C9 件施工范围**（已在归并清单 C9·内容扩=本面七读数）。

## §二 · 双验形

- **rc.2 真跑验**：rc.2 dce 段 execution_diff+snapshot 面按 M1–M7 断言（C9 施工后入 STE 门）。
- **12-13 周拍验**：周拍链 dce 段同读数（两线共用 C9 件=合流点）；周拍 preflight 八断言全绿=前置（路由卡修后）。

## §三 · 合流前置（两线共用底座）

1. **供给线通**：路由卡三处修（active 生产策略/默认 rule DS/local_config 默认名）+GLM entry 启用+8460 端点（裁 a）→探针 done→**周拍 preflight 八断言全绿**。
2. **C9 施工**（M1–M7 读数面入 dce/plan 段·sg 任务书）。
3. **rc.2 八项前置**（B17/七条/A15/首份成束/STE+COS/CFO 件/spawn 实证/runner-state 归零）照。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
