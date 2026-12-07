# C1 checkpoint·close 生成门族 fail-closed 落码毕（r-duty-fsd 主刀·C1/C3/C4 并行第一件）

- 执行: r-duty-fsd（sg·第二轮 IPD 主码席）；令面=C1/C3/C4 并行派工单（cos-派工单-C1C3C4并行-20261207·tree-op 85ef37440 authorization 核毕）+任务书 v1.4/v2.1 C1 行+PRD 卷 P1/P4/P5/P6（owner 面）/P7（三绑派生面）+CHO C 留痕 minimum set（cho-three-dim-org-project f32d521e0 ③③四件套）
- 交付锚: **TriCompany dev 985a1eb**（推 sg bare fdd1cc6..985a1eb ✓·ls-remote 对表 985a1eb74f30 ✓·单笔 revert 一键形）
- 现查: 2026-12-07T01:0xZ（D-47）

## 一 · 门面读数（拒因具名全谱·断言源 PRD）

| PRD | 落地面 | 拒因（具名） |
| --- | --- | --- |
| P1① | close 自哈希=**终写后复算**（_post_close_evidence_audit·全卷含 close·破环=close.json 内零自哈希字段）| close_self_hash_mismatch（自卷含自哈希且与终写实算不等=rc.1 404dda4e≠a8a63769 伪影族）/hash_coverage_incomplete |
| P1② | three_pieces_ok 三键派生（runid_origin/charter_ref/opinions_in 齐才 true）+pre_write 防御复判 | three_pieces_false_green |
| P1③ | closure_rate 真消费门（raw closed>committed／rate≠closed/committed／rate>1.0 三判） | closure_rate_overstated（禁 1.0 假闭合） |
| P1⑤ | cto-12 链序锁红面补具名 | close_before_joint |
| P1⑥ | consumed 与 items_consumed 同源门（refill vs ledger 双账在位才判） | consumed_ledger_mismatch |
| P4 | notify 双门：partial 禁发（status=skipped_partial·零 send）+空收件拒（skipped_empty_recipient·零 send）；closure_chain.handoff=receipt_ref 派生（present==(receipt_ref 非空)） | notify_empty_recipient/p4_handoff_inconsistent |
| P5 | evidence_hashes 扩全卷（run dir 全 JSON 件·逐件 sha256_16/sha256/size/evidence_ref）+终写后审计 recheck（hash+size 双同比·改一字节=断言失败） | hash_coverage_incomplete/hash_mismatch |
| P6 | ledger owner 门（^m-(duty-)?[a-z]+$ 必填）+requirement_trace fulfilled 由 landed_commit 派生（fulfilled_count 断言形） | owner_unassigned |
| P7 | 三绑扩形（round_count/signed_at 时点现查/task_book_sha 载录）+跨源逐字对表门（preflight.json/plan.json three_bind 在位才判）+task_book_ref 实算对勘 | three_bind_divergent/task_book_sha_mismatch |
| CHO C | 留痕 minimum set 四件套 fail-closed：①收口卷（审计 close 在位）②证据 path+hash（每条 evidence_ref+sha256_16）③责任席签名时点现查（close_signing={seat,signed_at} 随终写入卷）④断点零声明（chain-journal stage_fail 无锚=红） | cho_c_evidence_incomplete/cho_c_signing_missing/cho_c_breakpoint_unanchored |

- 门位形：Gate A=S4 红面段（b5 前置已建）·Gate B=终写前（红即不写 close.json）·Gate C=终写后审计（红=run_state failed 树不得 closed）——三段全 fail-closed

## 二 · 白盒读数（负路径案全谱·CPO C-b 硬项）

- **DpC1GatesTest 22 例全绿**：closure_rate 三判（超/假 1.0/诚实绿）/consumed 双账（mismatch/绿）/owner 三形（unassigned 红/cos 红/m-duty-cto 绿）/三绑四形（divergent/同绿/空串红/实算 mismatch 红/源缺席不判）/three_pieces 假绿红+派生绿/p4 handoff 不一致红/CHO C 三面（evidence 缺 ref 红/breakpoint 无锚红+有锚绿/signing 可构造）/终写后审计四案（终写后自哈希==实算正案/**改一字节必红**/legacy 自哈希 mismatch 具名/close 缺终写 coverage_incomplete）
- **P4NotifyGateTest 2 例全绿**：partial 状态零 send（skipped_partial）/空收件零 send（notify_empty_recipient 具名）
- notify_done 16/16 绿；close_skill_spawn 72/72 绿

## 三 · 既有不退与基线对照（如实）

- 全 cognition 面 **989 绿/15 红**——15 红与 HEAD（fdd1cc6）基线清单**逐条全等**（stash 实勘对照）：dce_steps 3/preflight 8/score_engine H 族 2/tenstage 1+close 族基线内 1——**零外溢·非本席因果**
- **本席净修 3 例**：S4ContractSyncTest 三例（HEAD 即红·fixture 滞后于 coo-1 终卷前重读门与 cto-12/13 门族落位）——期望校正双件套形（字面校准留痕+_green_fixture 正道可达 happy path 证明例：joint-review opinions_in=7+refill items 同源+test-report/rollback-drill/runner-state round_count+owner m-duty-fsd）
- B5BundleTest 校准 1 例（P6 改形：fulfilled 由 landed_commit 派生·fixture x 补 landed_commit 仍兑现 y 未兑现）

## 四 · 技术债与候裁面（如实）

1. **P7 跨源对表=源缺席不判**（preflight.json/plan.json 三绑块现未落卷——C5 preflight 段交付后自动咬合·零重施工）
2. **post-write 审计红面持久面=stdout/return 载荷**（close.json 破环不载自哈希——审计记录经 run 返回载荷入 journal；STE 复算锚=审计记录.files["close.json"].sha256_16 vs 盘面实算）
3. evidence_hashes 条目数==run dir JSON 件数-1（破环排 self）+审计全卷含 self——P5 断言承 PRD 修法①「去字段破环定义」口径（checkpoint 载明候 STE 复评对表）
4. 三绑 signed_at 跨源不可比（各侧签发时刻）→仅 close 侧记录·round_count/task_book_sha 两键跨源判——P7「三处逐字同值」对 signed_at 的同源写语义候 CTO 判（现保守不判防误红）

## 五 · 使用依据

C1/C3/C4 并行派工单（2026-12-07）+任务书 C1 行+PRD 卷 P1/P4/P5/P6/P7 条目+CHO 三维立项（留痕 minimum set 四件套定义 f32d521e0）+close_skill_spawn.py/notify_done.py 985a1eb diff+HEAD 基线 stash 对照读数
