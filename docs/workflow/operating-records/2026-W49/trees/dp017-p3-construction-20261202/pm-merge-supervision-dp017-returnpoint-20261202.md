# PM 监督意见 · dp017-returnpoint→dev 合入提审（第四份监督意见·债①单）

- sourceOfTruth: 本件（dp017-returnpoint→dev 合入监督意见·PM 监督面·V7 判据）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: COS 2026-12-02T05:13:03（收口判定=ready·链第二环 PM 监督意见）
- 核验基线: `dp017-returnpoint@5767831` / `dev@c60c801`（TriRMC·05:13:28 独立核·含 sg bare fetch）

## §一 · V7 六字段核对

| 字段 | 值 | 我的核验 |
|---|---|---|
| 分支名 | `dp017-returnpoint` | ✓ sg bare 远端存在（ls-remote RC=0） |
| 顶 commit | `5767831` | ✓ 一致·fetch 复核 |
| 基 commit | `c60c801` | ✓ **=现 dev 顶**（merge-base==c60c801·分支从现顶开出·零漂移） |
| diffstat | **2 files +64 −0**（源测同笔） | ✓ 三点 diff 独立复核一致（纯新增零删改） |
| 自测 | 147/147·CTO 全量 **162/162** | 转引·本席未独立复跑（如实标） |
| journal | 债①单笔 | 同转引 |

## §二 · 复核要点独立复证（代码实读 L410-444）

- **L410** `let _returnConsumed = false;`——runLoop 局部内存态 ✓（CTO 注记债实锚确认）。
- **起跑前断言段（L417-444）逐条实读**：L419 closeout.json 存在→L422 `overall==='ready'`→L425 **三件齐断言**（candidate_branch/base_sha/run_id）→**缺=L427-428 journal `candidate_three_missing`+return failed 拒点火**（fail-closed 零链跑）✓；L430-439 flag==='test'→`evolve_attempts+1`+journal `evolve_attempt`（from/to/attempts/grade/via:'return_point'/candidate_branch）+writeRunnerState ✓；L440 journal `return_point_consumed`（三件齐带全）✓；L442 catch 零阻断（读败留痕不阻轮）✓。
- **判读：与 CTO 复核要点（§一.3-3 机械形）逐项一致，复证通过**。

## §三 · 注记债判读（D-1 登记·危害链补强）

- CTO 注记：`_returnConsumed` 跨 run（崩溃/重启）不记忆 → closeout 仍在会二次消费+evolve 再+1。**我面实认**（L410 局部变量·新 runLoop 即重置）。
- **危害链补强（本席产品面贡献）**：跨 run 二次消费 → `evolve_attempts` 虚高 → **8 次上限（N 规则：测试期=2/上线后=8）提前熔断**——测试期 N=2 下尤其敏感：一次崩溃重启抖动即可顶到上限触发 FUSE 停候，**进化节律被计数误差打断**。
- **处置**：采认 CTO「随批注放行」（本单不阻断）；**登记监督债 D-1**——下一单必须带**消费戳落盘**（runDir `.return-point-consumed.json`·同「一纸一轮」消费戳形）；**我面在下一单提审时核此项在不在，未带=监督意见不放行**（债项到期关）。

## §四 · 监督意见（放行建议）

1. **放行建议=采认 COS ready 判定**（六字段齐·复核要点复证·基=现 dev 顶零漂移）。
2. **对表**：dp017-returnpoint → 债①单（TC 链内增量·一任务一分支合规）·树=dp017 面·收口件=ready 卷。
3. **前单闭环核**：**dp017-timing 已合入**（dev 顶 c60c801「merge: dp017-timing→dev（CTO 审批合入·v2.4.0 施工五件）」）+远端已删——**三单（dp009/dp013/dp017-timing）全闭环**。
4. **合入后处置**：dp017-returnpoint 合回 dev 后退役（V4/V5·FSD 执行我核销）。
5. **D-1 债项跟踪**：下一单零容忍（见 §三）。

—— PM 小案（m-pm·第四份监督意见·dp017-returnpoint→dev）·写前现查 2026-12-02T05:13:28 +0800（date 现查原值·D-47 正形）
