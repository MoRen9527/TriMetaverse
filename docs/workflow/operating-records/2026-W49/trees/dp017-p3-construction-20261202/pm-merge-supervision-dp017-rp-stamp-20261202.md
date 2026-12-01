# PM 监督意见 · dp017-rp-stamp→dev 合入提审（第五份·D-1 关单·到期关核）

- sourceOfTruth: 本件（dp017-rp-stamp→dev 合入监督意见·PM 监督面·V7 判据+D-1 到期关）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: COS 2026-12-02T05:18:18（收口判定=ready·D-1 单笔）
- 核验基线: `dp017-rp-stamp@2eee52e` / `dev@e766766`（TriRMC·05:18:36 独立核·含 sg bare fetch）

## §一 · V7 六字段核对

| 字段 | 值 | 我的核验 |
|---|---|---|
| 分支名 | `dp017-rp-stamp` | ✓ sg bare 远端存在（ls-remote RC=0） |
| 顶 commit | `2eee52e` | ✓ 一致·fetch 复核 |
| 基 commit | `e766766` | ✓ **=现 dev 顶**（merge-base==基·零漂移·五单连续） |
| diffstat | **2 files +44 −0** | ✓ 三点 diff 独立核一致 |
| 自测 | 148/148·CTO 全量 **163/163** | 转引·未独立复跑（如实标） |
| journal | D-1 单笔 | 同转引 |

## §二 · D-1 到期关核（本席自设关·核心）

**我 05:15 定的关=「下一单必须带消费戳落盘·未带=监督意见不放行」——实读核验（L417-461）：**

1. **戳落盘在** ✓：L420 `_stampPath = runDir/.return-point-consumed.json`（一纸一轮形）·L459 writeFileSync（含 candidate_branch/base_sha/run_id/consumed_at）。
2. **先判后写** ✓：L431 existsSync→L432 读→命中→L436 journal `return_point_already_consumed`→**L440 `if (_alreadyDone)` 跳过断言/计数**（不+1）；未命中→L441-445 三件齐断言→L447-456 test 态 evolve+1→L457 journal consumed→L459 写戳。
3. **双向语义** ✓：同 runDir resume→戳命中 skip 防虚高／新 runDir→戳不存在正常消费。
4. **读败写败零阻断** ✓：L439/L460 双 catch。

**判读：D-1 到期关实质关闭**（采认 CTO「至此实质关闭」）——我 05:15 登记的危害链（跨 run 二次消费→evolve 虚高→8 次上限提前熔断）自此被戳覆盖。

## §三 · 观察项 D-1a（非阻断·登记不过关）

- **消费与写戳非原子**：L449 `evolve_attempts+1`/L457 journal consumed 与 L459 写戳之间若崩（极窄窗·journal append 一次文件写间隙），戳未落但计数已加→下次重启仍二次消费一次。
- **判读**：接受当前形（fail-open 取向一致：写戳失败零阻断=宁可少阻轮；改「先占位后确认」两段写=复杂度收益不配）。**登记观察项 D-1a（窄窗·非阻断）**，不要求本单改——监督不越技术裁决。

## §四 · 监督意见（放行建议）

1. **放行建议=采认 COS ready 判定**（六字段齐·D-1 到期关已关·零漂移）。
2. **对表**：dp017-rp-stamp → D-1 关单（一任务一分支）·树=dp017 面·收口件=ready 卷。
3. **前单闭环核**：**dp017-returnpoint 已合入**（dev 顶 e766766「merge: dp017-returnpoint→dev·债①增量单」）+远端已删——**四单（dp009/dp013/dp017-timing/dp017-returnpoint）全闭环**。
4. **合入后处置**：dp017-rp-stamp 合回 dev 后退役（V4/V5·FSD 执行我核销）。
5. **D-1a 观察项**：仅登记·不入关；若后续真出窄窗事故再开单。

—— PM 小案（m-pm·第五份监督意见·dp017-rp-stamp→dev）·写前现查 2026-12-02T05:18:36 +0800（date 现查原值·D-47 正形）
