# sg 面 TriRMC 检出退役定界件（CEO 令 2026-12-06·CTO 面+会同 COO）

## 元信息头

> 版本: `v1.0.0`（退役定界件·急件）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（定界件·按需）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/20261205-fe2-ipd-construction/cto-sg-tirmc-retire-scope-20261206.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-06T11:28:00+0800`（现查原值·同日）

## §一 · sg TriRMC 检出用途确认（①）

- **sg `/srv/fleet/TriRMC`=纯版本检出（duty 副本）**：`chain_marker.ts` L9 自注「sg /srv/fleet/TriRMC=独立 duty 副本」——**无服务依赖**（TriRMC 服务面=河源 8710·sg 面仅静态检出/参考/误跑面）。
- **duty 施工面**：M 面 duty 用途=M 面仓（TriMMC/TC 等）·**TriRMC（R 面仓）检出不在 duty 依赖链**（R 面产线=河源）——**判：无依赖**。

## §二 · fade-001 件清单（sg /srv/fleet/TriRMC 内·②）

- `src/fade001/`（全目录：chain_runner/round_runner/chain_marker/charter_*/ipd_bridge 等）
- `scripts/fade001-ignite.ts`
- `fade001-runs/`（运行残留·含 12-05/12-06 sg 误跑遗留）
- 其面引用：`package.json` scripts（fade001 面行）/文档头注（fade-001 相关）

## §三 · 裁（③）

- **整检出退役**（sg `/srv/fleet/TriRMC` 全目录）：理由=纯检出无服务依赖（§一）·CEO 令「sg 上没有必要部署跟 fade-001 有关的功能」——**整退役比部分移除干净**（部分移除留残壳仍需维护）。
- **形**：备份 tar（`/srv/fleet/backups/tirmc-sg-retire-<TS>.tar.gz`）→校验（解列对表）→删目录（`rm -rf` 前断言路径精确 `/srv/fleet/TriRMC`）→回执清单。

## §四 · 红线（④）

- 删前备份不裸删（tar+解列校验先于删）。
- 不触 M 面 duty 用途（TriMMC/TC 等 M 面仓不动）。
- 不触 125008Z 真根（=河源 cron/runs 面·sg 面操作不涉）。
- sg fade001-runs 残留=随检出一并备份（其面误跑遗留=可回溯）。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
