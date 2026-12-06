# 第二轮 IPD · 2 PRD 条目归组（10 生成件→10 条·缺陷→修法→验收断言·CPO·PM 协）

- sourceOfTruth: 本件（PRD 条目 v1·任务书直接输入·验收断言=可机械判定·供 STE 复评取用）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源：CEO 批三件（3382n274）→COS 派 2（21:27）·PM 协位（INTELLIGENCE 段）；输入=1a 映射表 `15fb934cd`＋CTO 门槛分档（研发双>50／预发布双>70→85／生产双>95·落码入任务书）＋复评判据（rc.2 逐维对照映射表）
- 条目格式：**缺陷（rc.1 复现证据）→修法（生成件改法）→验收断言（机械可判·journal 拒因具名）**；每条附归组意见号+复评维

## P1 · close_skill 主生成件（G1·归组 8 条·最大组）

- **缺陷**：close.json 生成六病并发——①自哈希终写前计算且 recheck 排除 close 仅查 2 件（rc.1：404dda4e≠实测 a8a63769·size 13575≠14187）②三绑全 null 与 three_pieces_ok=true 并存（假绿）③approval_chain null 仍 linked=true④closure_rate 以 committed 冒充 closed·upgrade_ledger consumed 与 items_consumed 互斥⑤joint 缺席仍记 seven_seats.ok 并发 notify⑥close 先于联审致 digest 结构性 0（意见：cos-4/cpo-5/cho-10/cfo-4/cto-10/cao-6/cho-2/cfo-5）。
- **修法**：①自哈希=终写后复算·recheck 全件不排除 close（去字段破环定义·承 dp018 finalize 脚本形）②three_pieces_ok/three_bindings 由字段派生禁硬写（cto-3/cto-14 同向）③closure_rate=真 closed/committed·consumed 与 items_consumed 同源派生④两段式：joint 未生成→run_state=partial+禁发 notify（cfo-4）⑤close 必在 joint 后（链序锁）⑥consumed/landed_commit/settle 三账同源。
- **验收断言**：`sha256_16(close 终写)==evidence_hashes.close`；`three_pieces_ok==(三绑全非空)`（派生式·手写=true 即 fail）；`closure_rate.rate<=closed/committed`；joint_review.ok=false→`notify_done.json` 不生成；`consumed_count==items_consumed`；拒因具名：`close_self_hash_mismatch`/`three_pieces_false_green`/`closure_rate_overstated`/`close_before_joint`。

## P2 · score 链（G2·归组 6 条）

- **缺陷**：score/score-skill 双账（89.5 vs 65 vs migration_verdict retry）·A/B 双列全 null·七席仅 2 席借 prev 记 ok·refresh_log 与终值双账·缺件放行（意见：cos-1/cos-5/cto-12/cao-5/cfo-6/cto-1）。
- **修法**：①score 与 score-skill 同源对表（一账派生）②ab_columns 每席 a/b 必填（null=fail）③评分门=两轴分立（验收/进化·禁混用）④refresh_log 终值同源⑤fail-safe：spawn fail→partial 非 pass。
- **验收断言**：`score.total==Σdomain`；`ab_columns[seat].a/b` 全非 null；`seven_seats.source==run_id ∧ degraded==false`（否则 verdict≠pass）；`refresh_log.final==score.total`；拒因：`ab_column_null`/`dual_ledger_score`/`prev_borrow_seats`。

## P3 · seven_seats/prev-borrow 判定（G3·3 条·版本红线同向）

- **缺陷**：借 devmock mock 轮记 7 席 ok（实际 cos/coo 2 席）·refill.prev_run 指 mock 轮（意见：cho-9/cos-2/cto-14）。
- **修法**：①seven_seats.ok=本 run 真实 opinions 件计数派生（7 件=ok）②禁 prev-borrow（版本分层红线落码）③refill.prev_run 禁指 mock 轮（devmock- 前缀拒）。
- **验收断言**：`seven_seats.ok==(count(opinions-*.json 本 run)==7)`；`source`∈{joint}且==run_id；`refill.prev_run` 非 `devmock-*`；拒因：`prev_borrow_forbidden`/`mock_refill_source`。

## P4 · notify 回执面（G4·G1 子项）

- **缺陷**：to/cc 空却 status=sent·partial 仍发空收件（意见：cos-0；rc.1 cos-1/coo-20/cpo-41/cho-60）。
- **修法**：发送前校验 to 非空+至少一收件席地址；partial 态禁发（cfo-4 联动）；handoff 以 receipt_ref 指向 notify。
- **验收断言**：`status==sent → to 非空`；`run_state==partial → notify 不生成`；`closure_chain.handoff.present==(receipt_ref 非空)`；拒因：`notify_empty_recipient`。

## P5 · evidence_hashes/recheck（G5·G1 子项）

- **缺陷**：哈希仅覆盖 3 件·recheck 排除 close·size 自述≠实存（意见：cho-8/cos-4/cfo-3；rc.1 cos-5/coo-15/16/cao-26/cho-56/63/cpo-36/37/cfo-73）。
- **修法**：哈希扩全卷（run dir JSON 件）+逐件 sha256_16/size；recheck 全件含 close（去字段复算）；tree-facts 64hex+run_id。
- **验收断言**：`evidence_hashes 条目数==run dir JSON 件数`；全件复算匹配（改一字节=断言失败）；`size==实存`；拒因：`hash_coverage_incomplete`/`hash_mismatch`。

## P6 · requirement_trace/upgrade_ledger（G6·4 条）

- **缺陷**：U 项充数 requirement_trace·fulfilled 与 landed_commit 双账·ledger owner 全 unassigned（意见：cos-1/cpo-0/cho-1/cao-0；rc.1 cos-2/coo-11/cpo-31/39/cho-54/58）。
- **修法**：trace 条目=真实任务书条（evidence_ref 指 commit/件）·fulfilled 由 landed_commit 派生·settle_matrix 三态（done/deferred/dropped）·ledger owner_seat 必填（m-xxx 定名规则）。
- **验收断言**：`trace.fulfilled_count==count(landed_commit!=null)`；`ledger.owner` 全匹配 `^m-(duty-)?[a-z]+$`；`settle.state∈三态`；拒因：`trace_fulfilled_unlanded`/`owner_unassigned`。

## P7 · 三绑/审批链/preflight（G7·TriRMC 本体面·与 fe2-4 同域）

- **缺陷**：三绑只剩 signed_at·任务书未入卷·D-91 not_configured（意见：cao-6/cfo-5/cos-6；rc.1 cos-7/coo-19/cpo-40/75/cho-59/60/67）。
- **修法**：三绑（round_count/signed_at/task_book_sha）由 preflight/plan/close 三处同源写·审批链事件落 chain-journal·D-91 marker 落证。
- **验收断言**：三处 three_bind 逐字同值；`task_book_sha` 非空且==任务书件 sha16；chain-journal 含 approval 事件；拒因：`three_bind_divergent`。

## P8 · plan/agent_readings（G8·2 条+邻接）

- **缺陷**：plan 71/91 confidence/family null·13 超界件无去向·无 exam.json·窗口锚 _gen_at 回填（意见：coo-0/cho-13 邻接；rc.1 coo-9/13/cpo-30/32/34/cho-53/55/57/59/61）。
- **修法**：confidence/label 必填·超界件入 pending_review·窗口锚=点火前冻结值·agent_readings 证据锚非符号化。
- **验收断言**：`count(confidence!=null)==items`；`pending_review 数==超界件数`；`planned_at<=started_at<=actual_at`；拒因：`confidence_null`/`orphan_overflow_items`。

## P9 · dce/verify/迁移面（G9·2 条+邻接）

- **缺陷**：execution_diff 漏 .shift-ade 实变更·快照 dest 不符无 hash·retry 无 failure_class·5 次 chain_start/4 次 stage_fail 无 retry_of（意见：coo-1/cto-3 邻接；rc.1 coo-12/13/cto-42/43/44/47/49）。
- **修法**：execution_diff 纳 .shift-ade·快照带 run_id/dest hash·chain-journal 补 retry_seq/retry_of/failure_class·W49 索引原地退休补 pre-image。
- **验收断言**：`.shift-ade` 变更入 execution_diff；快照件全带 `dest_sha256`；stage_fail 事件含 `retry_of/failure_class`；拒因：`execution_diff_leak`/`snapshot_hashless`。

## P10 · cost 面（G10·2 条·**CFO 口径定稿 21:29**）

- **缺陷**：cost 行不随 spawn 落·assert_cost_preauth 未接线·cap 字段错名·unit_econ 两通道 null·预授权账户 sha16≠计费账户（意见：cfo-1/cfo-2；rc.1 cfo-69/70/71）。
> **⚠ 回指（BOD 微勘 2026-12-06·C6 开工前落）**：本条 P10「cap 字段名照码面判=`max_cny`」**已被任务书 v1.4 取代**——定名=**`cap_cny`**（CTO 裁·CFO 认·CFO 卷 2439e504f 已改）；**sg FSD 施工 C6 与 STE 复评以任务书正文 C6 行为准**（本行原文留痕不删·断言以 C6 为准）。
- **修法（CFO 精化定稿）**：①spawn 处挂 cost 行（含 **stage/seat/sha16**·字段名统一即可）②`assert_cost_preauth` 接线入链·cap 字段名照码面判=**`max_cny`**（非 cap_cny·≤10 硬上限）·preauth 件 **`version_tier=prerelease` 必填**③unit_econ 双通道（delta∨token）——**delta 优先（有余额差分用差分）·token 兜底（无差分用 token 折算）**④按席分摊⑤**sha16 对账键各对各**：成本面（计费走哪个 DS 账户）=**`sha16_of_key_in_use`=423d918ce078fae6**（DS 面）／周窗余量（GLM 周窗余额·三面共用账户）=**tier_note 内 GLM 面 sha16=cdf631a8416e7a72**——非二选一·按对什么取什么。
- **验收断言（CFO 精化·机械可判）**：①每 spawn 事件 cost-log 必有对应行（缺=`cost_row_missing`·行含 stage/seat/sha16）②`assert_cost_preauth` 被调用·cap 对齐 `max_cny`（≤10）·preauth 件 `version_tier=prerelease` 在（缺=`preauth_unwired`/`cap_field_mismatch`）③unit_econ **delta 优先/token 兜底**——全 null **且无 unavailable_reason 才 fail**（null+有原因=如实标注不 fail·`unit_econ_unavailable` 具名）④**sha16 取位统一=sha256_16**（sha256 十六进制前 16 字符·全仓统一·不用 sha1/不全长）；对账键按面取（成本面 423d…／周窗面 cdf6…）。
- **复评维**：成本产出利用率 31／单位经济可算性 34／成本读数可分解性 35。

## §附 · 门槛分档（CTO 定·落码入任务书·本卷引用）

> **⚠ 回指（BOD 微勘 2026-12-06·C6 开工前落）**：本节「研发双>50／预发布双>70→85／生产双>95」**已被任务书 v1.3 取代**——两轴分离（研发 50 与预发布 85 已撤·版本层四件不含分·运行态 debug→test 双>70／test→prod 双>95·CTO 勘正卷 a5fe2a86b）；**STE 复评与施工以任务书正文 C8（两轴分离）行为准**（本节原文留痕不删·断言以 C8 为准）。

研发双>50／预发布双>70→85／生产双>95——**复评判据**：rc.2 联审逐维对照 1a 映射表「复评维」列；**同维不涨=改码未效或生成件漏改（可归因）**。

—— CPO 小乔（m-cpo·2 PRD 归组·PM 协）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
