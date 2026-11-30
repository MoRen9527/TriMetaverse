# DP-012 cleanup 保留策略实施（FSD 小全·读数卷）

- sourceOfTruth: 本件（trees/dp012-r51-ignition-20261130/dp012-cleanup-retention-fsd.md）
- syncMode: write-time
- lastSyncedAt: 2026-11-30T15:42:19Z（写前现查·本地 2026-11-30T23:42:19+0800）
- 令源: CTO 23:34:37 裁（BOD 2026-11-30T23:34:59+0800 转·M1-3 判过不重跑·cleanup 保留策略实施件）
- 席: FSD 小全（m-fsd）

## 规则（CTO 裁·照录）

- `action=built` 时**保留**·其余（skipped/guard-rejected/failed）照旧即时清
- **保留面分级**：①保留**分支** `fade001/evolve/<run>/<r>`（轻量引用·防 git gc·事后 git show 可取 diff）★真正的复核前提 ②worktree 可清（重）——但清前 build-report.json+git-log.txt+diff-stat 复制进 runDir/evidence/（已在守卫判定前落 evidence-<round>/）③清理触发=journal 记 `evidence_captured` 事件后

## 实现（一处·抽函数 captureEvidenceThenCleanup）

```ts
export function captureEvidenceThenCleanup(runDir, wtPath, tcBase, round, meta): void {
  // ①journal evidence_captured（action/branch/base_commit/head_commit/evidence_dir/report_kept）
  appendStateJournal(runDir, { event: 'evidence_captured', ..., report_kept: meta.action === 'built' });
  // ②worktree remove --force（分支不删=保留面）
  spawnSync('git', ['-C', tcBase, 'worktree', 'remove', '--force', wtPath]);
}
```

runCharterBuild 尾段改调该函数（原无条件清块替换）。

## 读数

| 项 | 读数 |
|---|---|
| 白盒案 H（真 git 仓+worktree 桩） | journal 事件落/evidence_dir=evidence-7/report_kept=true/worktree 清/分支保留——五断言全过 |
| 全套 | 接线套 8/8+三套 132/132 全绿 |
| commit | TriRMC **2ac89c0**（dp009 本地·候 CTO 复核） |

## 说明

- 分支保留=现状本就如此（旧 cleanup 只 remove worktree·不删分支）——本笔把「保留面」语义显式化+evidence_captured 事件锚（清理触发前置条件）
- evidence 快照三件（report/git-log/diff-stat）在守卫判定前已落 evidence-<round>/（五修②）——本笔不重复复制
- 「或 COS 验收后」触发形=当前实现取 journal 后即时清 worktree（不延后到验收）——分支保留已满足复核前提（git show 可取 diff）；若 CTO 要 worktree 保留到验收后再清需另裁（本条如实注供判）
