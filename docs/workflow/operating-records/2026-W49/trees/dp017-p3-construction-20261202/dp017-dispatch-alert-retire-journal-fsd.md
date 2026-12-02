# dp017-dispatch-alert 退役执行卷（FSD·B 方案 a 单）

- sourceOfTruth: 本件（trees/dp017-p3-construction-20261202/dp017-dispatch-alert-retire-journal-fsd.md）
- syncMode: write-time
- lastSyncedAt: 2026-12-02T01:09:53Z（写前现查·本地 2026-12-02T09:09:53+0800）

## 结论（正文面）

- 合并：merge commit `ce76dd3`（B 方案波 a 单合入 dev）·`bb98e22∈dev` ✓
- 退役：本地+sg bare 双删 dp017-dispatch-alert（was bb98e22·含三债+a 两笔）·sha 留档可回溯
- **sg bare 残余=仅 dev**（收口）
- **V8 新基线=`ce76dd3`** 承录

## ADR（决策过程留痕）

- 沿革：B 方案 a 单（mountAndDispatch 降形→dispatch_pending_alert）→bb98e22（三债+a 耦合·序裁「三债先合→a 随」照办）→CTO 批→merge ce76dd3→退役。
- 审计读：四套 149/149·diffstat 51f5778..bb98e22=2 files 109+/22-（三债+a 合计）。
