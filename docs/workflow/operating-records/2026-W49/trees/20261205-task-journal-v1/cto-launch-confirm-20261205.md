# tj-1 开关上线·CTO 上线确认（确认态）

## 元信息头

> 版本: `v1.0.0`（上线确认件）
> version_approved_by: `CTO 小狄（本件签署）`
> cao_reviewed_by: 待核（确认件）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/20261205-task-journal-v1/cto-launch-confirm-20261205.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-05T16:18:11+0800`（现查原值）

- 令源：CEO 上线令（BOD 16:17 转）——**BOD root 通道 a 执行**：drop-in `tcos-taskjournal.conf` `TCOS_TASK_JOURNAL=off→on`（备份留存）→ `daemon-reload + restart trirmc`。
- 前置：我的批文 `3eebacd9b`（确认态 APPROVE·留关候上线令）——**本件=上线执行确认**。

## 一 · 落盘读数（BOD 报 + 我面独立探）

| 探面 | 读数 | 判 |
|---|---|---|
| MainPID | **247366** | ✓（BOD 报值·我面独立复读同值） |
| ActiveEnterTimestamp | **2026-12-05 16:17:58 CST** | ✓（新值·重启实锚） |
| drop-in `TCOS_TASK_JOURNAL` | **`on`**（`/etc/systemd/system/trirmc.service.d/tcos-taskjournal.conf` 实读） | ✓ |
| healthz 8710 | ok（jobCount=7·degraded 既有面） | ✓ |
| **功能探针** | `GET /internal/v1/tasks/tj-probe-nonexistent` → **404 `task_not_found`**（开关在·查无·非 `journal_disabled`） | ✓（BOD root 通道实探） |
| **我面独立探注** | 同端点无 token 面 → 401 unauthorized（**鉴权面在位即对**·功能判以 BOD 带 token 探为锚·D-46 不作值面提取） | 如实注 |
| 真根零触 | `.ceo-ruling-consumed.json` = **NO_STAMP**（周拍纸 marker 0·sha bd6cebc9） | ✓ |

## 二 · 确认语

**上线确认态**：tj-1 反查面（`task_journal`+`GET /tasks/:id`）**已上线**——开关 on·功能探针 404 三态实证·周拍面零触。**回滚锚在**（drop-in 备份+`TCOS_TASK_JOURNAL=off` 即回留关态）。上线态入卷。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
