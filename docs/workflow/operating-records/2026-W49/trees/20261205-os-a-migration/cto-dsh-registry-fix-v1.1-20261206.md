# dsh 14 席注册面修法 · 方案 v1.1（CTO 定形·SDE/STE 实装验证）

## 元信息头

> 版本: `v1.1.0`（注册面修法方案）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（方案件·按需）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/20261205-os-a-migration/cto-dsh-registry-fix-v1.1-20261206.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-06T10:25:00+0800`（现查原值·同日）

- 问题（BOD 活体探）：daemon agents 注册表 count=1（仅 r-duty-sde）——listAgents 只扫 `~/.dsh/sessions` 深度≤2 JSON；席会话嵌套 `session-<uuid>/`（全深 1537 文件）→13 席扫不到·按席名投递 404·spawn 不带席名补不齐→**IPD 按席派工 1/14**。
- 底座已通：dsh 0.2.0-rc.2 + headless 真探 ok2 + 代码链真接（60a5c39a）。

## §一 · 方案选型（三选→B）

| 案 | 形 | 判 |
|---|---|---|
| A 扫描深度修 | listAgents 扫深 ≤3+ | **不采独用**（1537 文件扫慢·嵌套深度不确定） |
| **B 索引件形（采）** | daemon spawn 后写**扁平索引件** `~/.dsh/sessions/<employeeId>.json`（employeeId→session uuid 映射）+listAgents 扫扁平层 | **采**：确定性·快·不改 dsh·恢复可 backfill |
| C hybrid | B 为主+A 兜底 | 备选（B 上线后观察再定） |

## §二 · B 形设计（实装面）

1. **写点**：TriRMC daemon（`src/server/app.ts` spawn 完成处）——spawn 成功→写 `~/.dsh/sessions/<employeeId>.json`（字段：employee_id/session_id/started_at/daemon_task_id）。
2. **backfill**：一次性脚本（SDE 执行）——扫 `~/.dsh/sessions/` 全深（≤3）session-*/ 内 JSON→按 employeeId 生成扁平件（13 席补齐）。
3. **读面**：daemon `listAgents`/注册表读扁平层（`<employeeId>.json` 直读）——不依赖深扫。
4. **验证**：a `dsh listAgents`=**14 席**（真命令读数）b 按席名投递=200（抽 2 席）c spawn 带席名能起（抽 1 席）。
5. **回滚**：扁平件目录可删（原深扫面不变）。

## §三 · 边界

- 不改 dsh 本体（只写其 sessions 目录约定文件）；daemon 码变=TriRMC 面（循拍后部署窗照）。
- 实装=FAST/SDE；验证=STE（独立读数）；门禁=CTO。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
