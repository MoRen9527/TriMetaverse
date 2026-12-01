# dp009 退役执行卷（FSD·批文 APPROVE-dp009-dev-20261201）

- sourceOfTruth: 本件（trees/dp017-p3-construction-20261202/dp009-retire-journal-fsd.md）
- syncMode: write-time
- lastSyncedAt: 2026-12-01T14:18:26Z（写前现查·本地 2026-12-01T22:18:26+0800）
- 令源: CTO 22:17:16「dp009 退役启动（V4/V5·sha 留档）」+COS 22:17:15（批文生效+同批 dp058）

## 执行记录

| 步 | 动作 | 结果 |
|---|---|---|
| 1 | merge commit 核验 | `8ef5d05`（CTO --no-ff·零冲突·8 文件与预检对表一致）·sg 腿已推 |
| 2 | 留档断言 | `8c12692∈dev` ✓·`dc04b43∈dev` ✓（merge-base is-ancestor 双证） |
| 3 | 本地删 dp009 | Deleted branch dp009（was 8ef5d05）·worktree detach 后删 |
| 4 | 远端删 dp009 | sg bare `Deleted branch dp009 (was 2e3e0ce)` |
| 5 | 同批 dp058-adoption | sg bare `Deleted branch dp058-adoption (was dc04b43)` |
| 6 | 残余 | sg bare 现支：dev/dp013-adopt/s2-token-gate-failclosed |

## 注

- sg bare 的 dp009 旧顶=2e3e0ce（远端支面未收我最后两笔——推面走 dp009:dev 属正常·dev 顶已含全量）
- V8 基线更新：新 dev 顶=`8ef5d05`（施工前置 checklist 按新顶重核）
- 下一提审件=dp013（sg/dp013-adopt@5f84d1b=河源 dp016-loop 顶·候六字段包）
