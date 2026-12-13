# LP-01 探针轻改 CTO 裁注卷（泛化 hold 检测形·2026-12-13）

## 元信息头

> 版本: v1.0.0（007 树 stall 定向探针 hold/closed 态探测轻改裁·闸脚本改动纪律裁+呈报双齐）
> version_approved_by: CTO 小狄（本件签发·闸脚本改动裁决位）
> cao_reviewed_by: 待核（改后呈报 BOD 照纪律）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261213-trimlc-chat-clear-rename/cto-lp01-hold-detect-verdict-20261213.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: 2026-12-13T03:51:35Z（现查原值 / 本地 11:51:35+08）

## §一 · 裁定

**裁=备选②泛化 hold 检测形**（LP-01 段加 hold/closed 态探测·探针保留·非注释停段）——三理由：

1. **探针能力保留**：泛化形=可复用能力（007 树若复活/HOLD 解除/其他树 hold 态皆复用）——注释停=一次性死配置·恢复靠人记（人工恢复依赖=反自动化）。
2. **留痕可探**：HOLD_SKIP log 一行（含树 id+判定源·如「HOLD_SKIP dem007 source=node-status:hold」）——非静默删除（「沉默不是信息」纪律同源·skip 也要说一句）。
3. **态变活自动恢复**：每拍重判 node-status 尾行——尾行不再 hold 即自动恢复扫描（天然恢复形·零人工）。

## §二 · 判据细节（改方施工判据）

- hold/closed 判定=**双源或判定**（任一命中即 skip）：node-status.jsonl **尾行**事件含 hold/tree_closed ·或 树 op closeout.status=closed。
- 判定读=尾行非全扫（O(1) 读·append 形日志尾行=最新态）。
- HOLD_SKIP 留痕含判定源与树 id（可追溯）。
- threshold 300s 照役不动（HOLD skip 后阈值不涉）。

## §三 · 纪律遵行

- 闸脚本改动=在役行为变更·照纪律**裁+呈报双齐**：本卷=CTO 裁面·改后呈报 BOD 转 CEO 知会（m-cos 候窗改·改毕呈报面随行）。
- 改动范围=LP-01 段内（不动其他探针段·最小变更）。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
