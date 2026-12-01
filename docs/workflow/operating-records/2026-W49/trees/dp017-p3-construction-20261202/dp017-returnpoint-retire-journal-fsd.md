# dp017-returnpoint 退役执行卷（FSD·批文 APPROVE-dp017-returnpoint-dev-20261202）

- sourceOfTruth: 本件（trees/dp017-p3-construction-20261202/dp017-returnpoint-retire-journal-fsd.md）
- syncMode: write-time
- lastSyncedAt: 2026-12-01T21:16:31Z（写前现查·本地 2026-12-02T05:16:31+0800）

## 结论（正文面）

- 合并：merge commit `e766766`（债①增量单合入 dev）·`5767831∈dev` ✓
- 退役：本地+sg bare 双删 dp017-returnpoint（was 5767831）·sha 留档可回溯
- 残余支：sg bare=仅 dev
- **V8 新基线=`e766766`**（+34 全域偏移·回给程序点段 L410-445 区·施工/点火前重核）
- **D-1 到期关未关（候下一单）**：消费戳落盘（runDir `.return-point-consumed.json`·一纸一轮戳形）

## ADR（决策过程留痕）

- 沿革：债①增量单（起跑前断言三件齐 fail-closed+evolve 载体）→5767831→COS 收口→PM（注 D-1 跨 run 二次消费债）→CTO 批→merge e766766→退役。
- 审计读：四套 147/147 全绿（案 P 对抗两面）·diffstat 实测 2 files +64 -0。
