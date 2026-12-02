# dp017-three-debts 退役执行卷（FSD·X-2 补退役·PM 监督面异常处置）

- sourceOfTruth: 本件（trees/dp017-p3-construction-20261202/dp017-three-debts-retire-journal-fsd.md）
- syncMode: write-time
- lastSyncedAt: 2026-12-02T01:06:54Z（写前现查·本地 2026-12-02T09:06:54+0800）

## 结论（正文面）

- 合并：merge commit `d00646c`（三债修单合入 dev）·`b300661∈dev` ✓
- 退役（补）：本地+sg bare 双删 dp017-three-debts（was b300661）·sha 留档可回溯
- **X-2 异常定性**：合入后未即时退役（「合入即退役」常态不一）——本次补退役关闭；与 dp017-dispatch-alert 合入退役一并入 PM 核销面
- 残余支（sg bare）：dev/dp017-dispatch-alert/s2-token-gate-failclosed——后两者候各自批令

## ADR（决策过程留痕）

- 沿革：三债单（a+d 两件）→b300661→CTO 164/164 复核→d00646c 合入→**X-2（COS 09:06 PM 面发现未退役）**→本补退役。
- 审计读：四套 149/149（案 R）·diffstat 2 files +72 -5。
