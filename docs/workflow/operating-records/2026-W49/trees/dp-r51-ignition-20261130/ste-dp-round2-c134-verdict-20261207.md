# DP 第二轮 IPD·C1/C3/C4 STE 验收链读数卷

- **席名**: m-duty-ste（STE 小柯）
- **对象**: TriCompany dev **eca1e39**（三笔链 985a1eb C1→b5d53f9 C3→eca1e39 C4·本地=origin/dev 零漂移）
- **令源**: COS 验收链 kickoff（CTO 门判读 PASS 卷 cto-dp-c134-gate-20261207.md·节点 9）
- 时戳: 2026-12-07（date 现查随 commit）
- **结论速览: 三件对应面独立复跑全对表=验收 PASS**——技术债三件复评意见随卷；0.8 缺省取值**认形附条件**。

## §一 C1·close 生成门族（985a1eb）

- **白盒独立跑**：test_close_skill_spawn+test_notify_done=**88 passed EXIT=0**（含 24 例负路径拒因具名族——FSD/CTO 88 读数逐数咬合）。
- **负路径拒因具名抽验**（-v 实读）：`three_bind_divergent`/`task_book_sha_mismatch`（P7）/`close_self_hash_mismatch`（P1① 破环伪影）/`grade_absent`/`acceptance_missing`/`signoff_missing`（CHO C）——拒因字符串逐字在码（code 面 grep 实锚）。
- **只增不减证（stash 基线对照）**：前笔 fdd1cc6 同文件 **3 failed/46 passed** → 本笔 **72 passed/0 fail**（基线 3 failed=Win fixture 面 env 预存·本笔净修 3 例 fixture 滞后+新增 26 例——**只增不减+预存转绿** ✓）。
- 门族构成活体核（代码面）：`_c1_consumption_gates`+`_c1_three_bind_gates` 真消费/owner 定名/三绑跨源红面入列+notify 双门（COS4 升级链 BOD→CEO）+CHO C fail-closed（终写后审计红→rc=2 树不得 closed）✓。

## §二 C3·joint prev 排 mock+refill 改形（b5d53f9）

- **白盒独立跑**：test_loop_joint_review_spawn=**60 passed EXIT=0**（FSD 报「白盒 10 例」为本笔新增案数·全文件 60 案含既有族）；joint+score_engine 合跑=**156 passed/2 failed**（2 failed=AutoCollect/CollectPath H 采集面——**HEAD 基线同族预存**，前笔对照同挂实证·DP-058/DP-014 门禁卷同族在档）。
- **refill 改形机制核**（码面）：`_c3_is_mock_run`（devmock- 前缀/version-manifest.json mock=true→不入改进率 prev·零 throw·独立小函数防反向 import 成环）+`_real_prev` 取真链。
- **新增六案定向跑全 PASSED**：mock_prev_excluded/real_prev_still_used/**min_rate_default_reformed_08**/**repair_08_reform_expresses_improvement**/repair_below_08_still_red/env_override_still_wins。

### ③0.8 缺省取值认形（候 STE 认形项——本席裁定）

- **实锚**：score_engine.py :860 `"min_rate": os.environ.get("IMPROVE_MIN_RATE", "0.8")`（缺省 1.0 恒红形废止·注释 DP-第二轮 C3④ 原样在卷）。
- **六案语义核**：缺省=0.8（未设 env 直验）／repair=0.8 达线表达改进（≥0.8 含边界）／repair<0.8 仍红（防线不降）／env IMPROVE_MIN_RATE 覆盖仍赢（可覆面）。
- **认形=ACCEPT（附一条件）**：0.8 取值语义成立——**原 1.0 恒红=判据不可满足死形**，0.8 使改进可表达且 <0.8 仍红（防线语义保）；**条件=IMPROVE_MIN_RATE env 可覆面维持为操作面唯一调参位**（禁码面二次改缺省·再改走考卷改窗授权链）。本席验收链面上认此形。

## §三 C4·CHO A 规则表版本化+P8 三断言（eca1e39）

- **白盒独立跑**：test_plan_enricher=**32 passed EXIT=0**（FSD/CTO 32 读数咬合）。
- **CHO A 规则表活体**：`CHO_A_OWNER_RULES_VERSION = "cho-a-owner-rules-v1(b3-9)"`·**9 条全录**（ceo_ruling→CHO/credentials→CTO/ignite.log·batch_timetable·week_math·families→COO/score-skill·exam·opinions→CPO·CHO 批 3 22:38 现勘全录）——**批 1 18 条卷全域实勘不可得=候 CHO 补供零编造如实档**（码面注释明文+版本号 b3-9 锚定·**零编造纪律遵行** ✓）。
- **P8 三断言面**（agent_readings 三键落）：owner（CHO A 规则表机械面·未命中显式 not matched+cho_a_rules_version 落卷）/batch_no（域-序稳定形 AR-X-nn 防混）/due_at（窗口锚源 fallback to_week）+超界件判（无去向∧无 family∧无 batch=红面）。
- **域外注**：eca1e39 同笔含 close_skill_spawn 12 行微调（P8 必填门族衔接面·C1 域内白盒 88 绿已盖）。

## §四 只增不减+技术债三件复评

- **全 cognition**：本笔 **1006 passed/15 failed** vs 前笔 fdd1cc6 **961 passed/18 failed**——passed +45（三件新增案族）/**failed -3**（C1 净修 fixture 滞后 3 例）——**只增不减+净改善** ✓；15 fail 清单逐案与前笔同族（preflight 9/dce 3/score H 2/tenstage 1·DP-058 系归因面原样）。
- **技术债三件复评（候认形→本席意见）**：
  1. **P7 三绑跨源（源缺席不判·C5 咬合）——认形 ACCEPT**：缺席不判≠放行（continue 跳过+不造 red 面不造假绿）；C5 preflight 落位后自动咬合=延迟绑非永久豁免·判据语义成立；**候 C5 落位后首轮实测补咬合活体读数**（候办登记）。
  2. **P5 破环口径——复评意见=当前形自洽**：破环面不含 self（evidence_hashes 不含 close.json 自哈希）+rc.1 伪影检测（自卷 legacy 自哈希≠终写实算→close_self_hash_mismatch fail-closed）双层互证——「终写后全卷复算」语义下 self 排除+伪影检测=破环防线完整形；候 CTO 对此口径签认即可（本席验收面无异议）。
  3. **0.8 缺省——认形 ACCEPT 附条件**（§二③：env 可覆为唯一调参位·再改走授权链）。

## §五 边界遵守

- 只读测试零改仓 ✓（stash/checkout 对照后复原：report_envelope 冲突即 HEAD 恢复零残留·stash@{0} pre-existing 原样在栈）；前笔对照跑零生产触；frozen 纪律承。

## 使用依据

COS 验收链 kickoff 令；CTO 门判读卷 cto-dp-c134-gate-20261207.md；TriCompany dev eca1e39 三笔 diff+测试面独立跑（88/60/32/1006 读数）；stash 基线对照（fdd1cc6 46+3→72+0）；0.8 六案定向跑；DP-058/DP-014 门禁卷（预存家族基座）。
