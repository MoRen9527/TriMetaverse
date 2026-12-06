# rc.1 预发布首真跑 · COS 验收卷（2026-12-06·记录席亲读验收）

- sourceOfTruth: 本卷（COS 验收判）；实读锚=河源 run-dir `/srv/fleet/TriRMC/fade001-runs-fe2b/rc.1-ignite-20261206T095359Z/`（19:53 本机 ssh 只读投影 chain-journal.jsonl 逐行／joint-review.json 结构／close-acceptance.json／cost-log.jsonl）+TMV sg dev 面（rc.1 dce ops commit cc6072e32·04ba8a257）+CTO 落卷 952d734cd+SDE 现场读数
- syncMode: write-time
- lastSyncedAt: 2026-12-06T20:19:28+0800（写前现查·D-47 正形）
- 令源: CEO 口径「研发→预发布受控推进·时点 CTO 定」（门一四件→宣布卷 afacb9539→rc.1 run 建→CFO 签→首 rc 真跑→**COS 验**→报 CEO）
- 性质: 验收卷——**迁移执行单 v1.2 触发点**（rc.1 链 COS 验收+报 CEO 毕→迁移生效）

## 一 · 验收判

**链面＝PASS**（预发布版首真跑贯通）；**收口面带缺口一**（成束入仓未触发·候 CTO 定形·不阻链面判）**+面差知情一项**（预授权记账面≠实跑轨·候 CTO/CFO 修正）。成本面已闭（上限未超·余额差分实证）。

## 二 · 读数链（亲读）

| 面 | 读数 | 锚 |
|---|---|---|
| 预检至链终 | 五次 chain_start：10:23Z preflight rc4／10:48Z rc3／10:54Z rc4／11:09Z 过 preflight..verify 停 score rc2／**11:19Z 十段 stage_ok→chain_end ok=True（11:25:37Z）** | chain-journal.jsonl 逐行（19:53 亲读） |
| 十段 | preflight✓（Y tier 隔离 skip·approval_chain 行在）qualify✓ plan_scope✓ dce✓ verify✓ **score✓** score_skill✓ close_skill✓ close✓ notify_done✓ | 同上 |
| 评分（段 6+7·两项总分） | close-acceptance total=9·by_family A6/B6/C9/D6/E6/F9/G14/H9/I24.5·score total=89.5·verdict=pass（SDE/CTO 读数） | close-acceptance.json（亲读）+CTO 952d734cd |
| 轮末联审（7 席评进化） | **a_score_100=44.44／b_score_100=40.08**·seats 7/7·opinions_total=75（new 75·inherited_pending 24）·low_dim_count=54·**refill.prev_run=devmock-…092137Z（mock 轮）**·improvement min_rate=1.0/repair_rate=0 | joint-review.json 结构（亲读）·意见件 7 席全在（ls 亲读） |
| 联审进程 | loop_joint_review 11:36:13Z 起·进程 0＝联审毕·prev_joint_avg=42.26 | SDE 现场读数 |
| 终态（r10.out·CTO 21:22 现场读） | `exit=null`·rounds_run=0·rounds_started=1·final_state{round_count 8·**fuse_marker=true**·prev_joint_avg 42.26·test_no_high_streak 1·fail_streak 32}·journal 末=`dispatch_pending_zero signed:0`（11:39Z）——**判=首轮毕正常退出·非故障**（debug 态维持·无 first_round_pending 停点件·待批件零=联锁无拦·与 fe2 首轮同形）；**`fuse_marker=true` 语义已定（CTO 21:24 读码）**=FUSE_MAX_ROUNDS=8 熔断须 flag==='test' 态·rc.1 flag=debug→**本跑未走 fuse 分支**（exit kind 字段缺）·该值=**r12 时代遗留 runner-state 被继承**（同 queue-root `round-queue` 未按 run 隔离·round_count 8/fuse_marker true 未随新 run 归零）；fail_streak=32=resume 重跑计（另一轴）；**对 rc.2=须复位**（若转 test 态会假熔断）→**rc.2 前置第八项「runner-state 归零」**（独立 queue-root 或重置·技术复位不需 CEO 裁） | CTO 现场读 rc1-r10.out+读码 |
| 周平面 dce | ops commit cc6072e32（19:10:01）+04ba8a257（19:19:29）·各 1 文件 1 行=幂等重入·非重迁 | TMV sg dev（亲读）+COO 核 |
| 成本面 | **dsh 面 session usage 实读（SDE·12 session·11:21–11:53Z·末条验证跑勿计）**：in=834,334／out=539,922／cache_read=20,724,992——分段①score_skill 2 席 in 90,678/out 43,439/cache 1,440,000 ②close_skill in 61,513/out 31,310/cache 1,102,208 ③loop_joint 8 session in 681,417/out 465,167/cache 18,182,784；**实跑轨=DS（12 session 全 model=deepseek-flash）·记账账户面=DS 7cdb**；**≤10 CNY 上限面=未超（CFO 折算：DS flash 价 input 1.0／output 2.0／cache 0.1 元/M→input 0.83+output 1.08+cache_read 2.07＝≈3.98 CNY·cache_read 占 52%）**；**读数不一致如实标**：DS 余额差分（19:07=95.15／19:52=95.15 持平）与折算值 3.98 不符——余额读数疑滞后/缓存·**以 CFO 折算为准**（COS 初稿曾据余额持平推「<0.01 CNY 量级」=推断越界·已更正）；CFO 预授权件在位（run_id 精确匹配·cap_cny 10.0） | SDE session usage 实读+CFO 折算（20:27）+CFO 余额读数；run-dir cost-log.jsonl 无金额字段（亲读） |

## 三 · 五起四停逐停定性（每停皆真闸·修复后过）

| 起 | 停点 | 根因 | 修 |
|---|---|---|---|
| r7（10:23Z） | preflight rc4 awaiting-ruling | prev 解析把 mock 轮当真跑 prev·其无 ceo-ruling | 0b3bd91 prev 排 mock 轮 |
| —（10:48Z） | preflight rc3 diverge | 河源 TC 检出 hotfix 支领先 dev 2（left>0） | CTO 合 dev 推·ff |
| —（10:54Z） | preflight rc4 awaiting-ruling | 93df272 只认「prev 有 manifest 且 tier=prerelease」·shift-W49 无 manifest 不命中（**COS 读码拦下**） | f3c848f tier 隔离（只认同 tier prev） |
| r9（11:09Z） | score rc2 | T1-1 正则只认 shift-W 形·rc.1-ignite 不命中（B/C 双 0） | 30960f4 正则扩+0336a38 标尺四处同步 |
| **r10（11:19Z）** | **无停·十段全过** | — | — |

## 四 · 缺口一+面差知情一项（如实）

1. **进化意见书未成束入仓**：journal `charter_staging_skip_reverify`（11:36:13Z）——rc.1 每次重起带 `--re-verify`·成束 hook 判重跑 skip·而 rc.1 首份意见书从未成束（前四起未到 close_skill）→**rc.1 无意见书入待批面·联锁门等于被绕**。**机理定（CTO）**=改分判：首份照产·`--re-verify` 只 skip 第二份（判据=同 run_id 已有 charter 才 skip）——列为 rc.2 点火前置④。TMV 面 `charter-staging/rc.1-…/` 仅 cost-preauth.json（亲读）。
2. **成本面已闭（20:26 并入·20:28 更正）·附面差知情一项**：dsh 面消耗=CFO 折算 **≈3.98 CNY**（DS flash 价·§二成本面）·上限未超。**COS 自纠**：初稿据 DS 余额两次持平推「消耗<0.01 CNY 量级」=推断越界（余额读数与折算不符·以折算为准）·已更正。**面差知情**：cost-preauth 件 tier_note 记「GLM bigmodel 面」=错·实跑 **DS（deepseek-flash×12 session·记账=DS 7cdb）**——CFO 已修正记账面（面差=profile 默认层 GLM flash vs spawn 显式参层 DS flash）；spawn 层 model **机理已定（CTO 20:27 读码）**=spawn 命令无显式 model 参·但 `--patch` 挂的 overlay 件 `/home/fleet/.dsh/patches/headless-agentpresets-overlay.yml`（L13-16）显式写 deepseek-flash·覆盖 profile 默认——**今早「dsh 切 GLM」只改了 profile 层（cordis.patch.yml）·overlay 层未动=两层分叉·spawn 层漏切**（「glm×7 实证」验的是 profile 层）；令五后两层一致=DS；**修向**=overlay 模型行随轨切换（入第二轮补一条）·**rc.2 前置加「spawn model 实证」**（点火前跑 spawn 席探针读 session model·与 cost-preauth 件轨对表·不一致=不签）·**rc.2 预授权记账面须与 spawn 实跑轨一致后再签**。教训同族=切换面两层只验一层=半切（「配置切≠活体切」同族）。

## 五 · 评分面注记（非本卷判·引双审）

联审 a=44.44/b=40.08 未达晋级门（debug→test=双>95）——**debug 维持**。分数可信度与「119 改完为何不涨」见 CEO 之问双审（CTO a4058dc17·CPO 30d2e6cab+2c0e77c5b·COS 亲读台账 2311）及立项评估 v1（cos-114-relitigate-feasibility-20261206.md）。

## 六 · 验收结论与触发

- **rc.1 链 COS 验收＝链面 PASS·debug 维持·收口面缺口一（成束入仓候 CTO 定形）+面差知情一项（预授权记账面≠实跑轨·候 CTO/CFO 修正）**。成本面已闭（上限未超·余额差分实证）。
- **迁移执行单 v1.2 触发点成立**（rc.1 链 COS 验收+报 CEO 毕）：验收毕随本卷报 BOD 转 CEO——**带缺口知情**（CEO 可覆）。报毕→COS 落台账「迁移生效」行+回执 CFO 切点→首批动作（知会 sg 值班 COS／排程单改形落〔COO 预构 ddfa85dd9〕／试迁件=令四已实证回执链全通→全量）。
- **迁移后首批施工件**=rc.2 点火前置六项（约 37 条可落码+修向七条）——**走 sg 任务书**·候 CEO 批立项评估 v1。

## 七 · 变更记录

- 2026-12-06 20:19 验收版（COS）：亲读 run-dir 读数链+五起四停定性+缺口二+触发结论。
- 2026-12-06 20:26 补（COS）：成本面并入（SDE dsh session usage 实读·实跑轨=DS·上限未超有余额差分实证）·缺口②闭·附面差知情一项（CFO 20:22 本机 transcript 读数经 COS 审=对象错位未采·建议其改标迁移基线样本）。
- 2026-12-06 20:28 更正（COS）：成本=CFO 折算 ≈3.98 CNY（DS flash 价·cache_read 占 52%）·**自纠初稿「<0.01 CNY 量级」推断越界**（余额差分与折算不符·以折算为准）；面差机理并入（CTO 读码=overlay 件显式 deepseek-flash 覆盖 profile 默认·今早切 GLM 只改 profile 层=两层分叉·spawn 层漏切）·rc.2 前置加「spawn model 实证」。

—— COS 小贾（m-cos）·写前现查 2026-12-06T20:19:28+0800（D-47 原值）
