# dsh 14 席注册面修法 · 方案 v1.4（b 面第五层·HOME/runAsUser 基准）

## 元信息头

> 版本: `v1.4.0`（b 面第五层·home 基准修）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（方案件·按需）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/20261205-os-a-migration/cto-dsh-registry-fix-v1.4-20261206.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-06T10:42:00+0800`（现查原值·同日）

- **第五层实锚**（STE 定谳·零新增）：`seatWorkspacePath` home 基准=`o.runAsUser ? /home/${runAsUser} : process.env.HOME`——**daemon PID HOME=/root·env.runAsUser 未设→home=/root**→cands 不存在→undefined→`?? bridgeOptions.cwd` 回落 `/srv/fleet`。**v1.3 注入链形对·home 基准面错**（真位在 `/home/fleet/.dsh-workspaces`）。

## §一 · v1.4 修点（双修·c+a）

1. **c（主·码面）**：`seatWorkspacePath` 候选改**三阶**：`runAsUser 显式→process.env.HOME→/home/fleet 硬锚`——**真位形不依赖运行用户 HOME**（兼容双形）。码面改=TriRMC 面（拍后/即刻窗照）。
2. **a（辅·env 面）**：app.ts bridgeOptions 显式 `runAsUser: 'fleet'`（语义=bridge 席面运行用户=fleet·home 即 /home/fleet）——**零码变配置面可即刻**（SDE）。
3. 双保险（a 语义显式+c 码面兜底）。
4. **v1.4b 增（STE ⑥实锚）**：v1.4a 的 runuser 前缀在 daemon 以 fleet 跑时炸（`runuser: may not be used by non-root users`）——**buildArgs runuser 条件化**：仅当「当前进程非目标用户 **且** 当前=root」才加 runuser；daemon 已 fleet 且 runAsUser=fleet→**直接跑**。a（TRIRMC_RUNAS=fleet）保留（条件化后两形态皆稳）。码面=FSD 1 条件级修。

## §二 · 验

- daemon 进程面（PID HOME=/root 语境）下 `seatWorkspacePath('r-duty-ste')`=**/home/fleet/.dsh-workspaces/r-duty-ste**（非 undefined）；`POST .../message`→**200**（六度复验）。

## §三 · 边界

- 码面 c=TriRMC（拍后/即刻窗）；env 面 a=配置（即刻）。回滚=c revert+a 删键。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
