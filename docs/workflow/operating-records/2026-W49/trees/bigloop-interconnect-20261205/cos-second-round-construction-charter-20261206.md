# 第二轮 IPD · 施工任务书 v1.4（COS 汇总·sg 面·**CEO 批生效**）

- sourceOfTruth: 本件（COS 汇总）；输入真源=映射表 `cpo-second-round-mapping-table-20261206.md`（15fb934cd）／PRD 条目 `cpo-second-round-prd-entries-20261206.md`（62e140ae9）+`pm-second-round-prd-grouping-20261206.md`（105adadbb·主裁 51d3187a3）／归并施工清单 `cto-merge-ipd-cho-codelist-20261206.md`（87b280ecd）／**门槛两轴分离勘正卷 `cto-1b` 勘正 a5fe2a86b（替 ec8686e0f 档值表）**／CHO 三维立项 `cho-three-dim-org-project-20261206.md`（f32d521e0）
- syncMode: write-time
- lastSyncedAt: 2026-12-06T21:46:59+0800（写前现查·D-47 正形）
- 令源: CEO 批立项评估三件（3382n274）+**CEO 批生效（3382n282·BOD 21:46 转）——「任务书 v1.3 生效＝批·C1–C10 全走 sg·COS 即令 COO 拆 sg 施工树·sg 值席拾取·今晚起 7×24 施工」+门槛值变更确认（debug→test 双>70／test→prod 双>95·两轴分离定形）**
- 性质: **施工任务书（sg 面·D-27 任务书挂周平面→face 路由→自动拾取→拆树→节点收口）**——**已生效（CEO 批 3382n282）**
- 授权: COS 签发+COO 联署（树协议 authorization 段值于 COO 拆树时入 tree-op.json·缺任一即不得执行）

## 一 · 施工范围（落点）

- **TriCompany**（`runtime/cognition/`）：`close_skill_spawn.py`／`score_engine.py`+`score_rubric.py`／`loop_joint_review_spawn.py`+`joint_review_trigger.py`／`plan_enricher.py`+`dce_steps.py`／`weekly_plane.py`+`plan_scope.py`／`version_tier_gate`（+`rubric-thresholds.json` 单源表）／`cost_preauth_schema.py`
- **TriRMC**：`src/fade001/round_runner.ts`（loop 面）／`src/fade001/chain_runner.ts`（十段链信号）／`src/os/`（成本面）
- **配置件**（运维·非码）：`/home/fleet/.dsh/patches/headless-agentpresets-overlay.yml`（spawn 模型层）

## 二 · 条目表（C1–C10·按落点去重·CTO 归并清单为行·PRD 条目为验收源）

> **验收断言原文以 PRD 卷（P1–P10）与 CTO 归并清单为准——本表为索引·不重抄**（防转抄失真）。每件须附**负路径案**（故意留缺陷→断言必 fail·拒因具名）=CPO 主裁 C-b 升任务书验收硬项。

| # | 落点（文件:模块） | 内容要点 | PRD 条目（断言源） | 依赖 | 责任 |
|---|---|---|---|---|---|
| **C8** | `version_tier_gate`+`nextStateTransition`/JGT（两轴分离落码·**CTO 勘正卷 a5fe2a86b 为准·替 1b ec8686e0f 档值表**） | **两轴分离**：①**版本层晋级**（研发 R→预发布 P→生产）=`version_tier_gate`=**门一/门二四件断言·不含分**（R 层 mock 分不作晋级依据·P 层「合格 run」=有一次真跑出分〔score 类〕·非 A/B 门槛）；②**运行态晋级才卡分且仅认真跑**：门槛按 **flag 态**读（非 tier）——debug→test=真跑联审 A/B **双>70**／test→prod=**双>95**（CEO 原令维持）；③**撤** dev 50／rc 85／tier 档值表（死门消）；防放水=升态的分须在评分机制修好后的账上算。**门槛值变更候 CEO 确认**（原 debug→test=95 为 CEO 定·修正形属保留面） | CTO 勘正卷 a5fe2a86b（替 PRD 卷 §附档值表） | 首 | sg FSD |
| **C2** | `score_engine.py`+`score_rubric.py` | score/score-skill 同源对表·ab_columns 每席 a/b 必填（null=fail）·**seven_seats 实到**（本 run 真实 opinions 件计数派生·禁 prev-borrow 记 ok）·两轴分立·refresh_log 终值同源·spawn fail→partial 非 pass·**读 C8 运行态门槛（flag 态 70/95·非 tier 档）**·CHO B 覆盖矩阵=score-skill 源头禁手填 | P2·P3（seven_seats 面） | C8 | sg FSD |
| **C1** | `close_skill_spawn.py` | close 生成：自哈希终写后复算·recheck 全件含 close·three_pieces_ok/three_bindings 由字段派生禁硬写·closure_rate 真消费（禁 1.0 假闭合）·refill 真转·upgrade_ledger owner 必填·**notify 回执面**（to 非空才 sent·partial 禁发·handoff=receipt_ref）·**evidence_hashes 扩全卷+逐件 sha256_16/size**·三绑派生·**CHO C 留痕 minimum set 入 fail-closed** | P1·P4·P5·P6（ledger owner 面）·P7（三绑派生面） | C8（间接） | sg FSD |
| **C3** | `loop_joint_review_spawn.py`+`joint_review_trigger.py` | joint prev 排 mock 轮（与 preflight 0b3bd91 同形）·refill 基线取真意见书·refill.prev_run 禁指 devmock·改进率门阈值改形（min_rate=1.0 恒红→可表达改进） | P3 | C8 | sg FSD |
| **C4** | `plan_enricher.py`+`dce_steps.py` | agent_readings owner/batch_no/due_at 落·confidence/label 必填·超界件入 pending_review·窗口锚=点火前冻结值·snapshot hash+run_id+dest_sha·**CHO A 规则表版本化入正身（owner 指派机械面）** | P6（规则表面）·P8 | C8 | sg FSD |
| **C5** | TriRMC `round_runner.ts`（+preflight 段序） | charter_hook **首份成束分判**（首份照产·`--re-verify` 只 skip 第二份·判据=同 run_id 已有 charter 才 skip）·run_state 单源（manifest/close/notify 三账同源）·retry_seq/retry_of/failure_class 补·审批链事件落 chain-journal·D-91 marker 落证·**rc.2 前置⑧ runner-state 归零**（独立 queue-root 或重置·防 r12 遗留假熔断）·**【v1.5 增补】裁决件消费戳后移至全断言过后（或失败回滚戳）**——周拍 shift-W49-20261206T155001Z 实锚：消费戳写在 ceo_ruling 段（前）·model_supply 判在后→拍失败也耗件（一纸一轮设计缺口）·CTO 2026-12-07 裁修向=消费戳后移（preflight 段序） | P7（审批链面）·P9（retry 字段面）+修向⑥⑧+**v1.5 增补（CTO 周拍定性）** | C1 | sg FSD |
| **C10** | `fade001/chain_runner.ts` | chain_end 信号补 retry/failure_class（与 C5 run_state 同源）·ipd_bridge_signal 入 IPD 派发面（接驳 v0.2） | P9（信号面） | C5 | sg FSD |
| **C6** | `src/os/`+`cost_preauth_schema.py`（+TriRMC `round_runner.ts` checkCostPreauth） | 每 spawn 事件 cost-log 必有行（含 stage/seat/sha16）·`assert_cost_preauth` 接线入链·preauth 记账轨与 spawn 实跑轨一致（**前置⑦ spawn model 实证**）。**★现状如实（21:36 COS 读码）**：金额字段**三名并存且上限闸未实装**——TriRMC 点火闸 `checkCostPreauth`（d76de17 L405-430）**只校验 approved_by/expires_at/run_id·不读任何 cap 字段**（注释称「金额统一 cap_cny」但无 cap 校验分支）；TC `close_skill_spawn.py` L189 读 `cap_cny`·CFO rc.1 件实写 `max_cny`（键不匹配）·且该段未接线入链——即 **「≤10 CNY 单次上限」现无码面强制**（rc.1 未超=量级小·非闸保证）。**施工内容**=①字段名统一=**`cap_cny`（定名已落：CTO 16:26 裁·CFO 21:38 认·rc.2 预授权件照此签·CFO 件模板 f1c6e3ef4 同步改）** ②点火闸实装 cap 校验（`cap_exceeded` 分支·run 累计>cap→拒·≤10 硬上限不可放大）③TC 断言接线 ④记账轨=spawn 实跑轨 | P10（CFO 口径定稿·**字段名=cap_cny 已定**） | spawn 实证⑦ | sg FSD+CFO 口径 |
| **C9** | `weekly_plane.py`+`plan_scope.py`（+`dce_steps.py` 迁移段） | **【v1.6 扩面】周迁移「完美迁移」七读数 M1–M7 机械判（CTO c9580c83b）**：M1 五必迁件齐（含 trees 承接·现绿）／M2 幂等 skip（重入 already_exists→skipped·零重迁·**留痕=snapshot skip 段+journal**·现半=行为在留痕未落码）／M3 rollback 段（独立 pre-image 目录+单命令 `weekly_plane.py rollback`·未落码）／M4 execution_diff 纳 .shift-ade（未落码）／M5 快照 dest_sha256+run_id（未落码）／M6 OP 随迁移刷新（未落码）／M7 W49 索引原地退休（未落码）——**现缺 M1/M3/M4/M5/M6/M7 六面＝本件施工范围**（CEO 定谳「完美标准＝W49 完美迁到 W50」·验收=rc.2 真跑首次收敛+12-13 周拍同表复验·两次全绿=达标·COO 卷 coo-perfect-migration-criteria-20261207） | P9（迁移面）+CTO c9580c83b 七读数 | C5/C10 | sg FSD |
| **C7** | overlay 配置件 | **overlay 模型行随轨切换**（切 GLM/DS 时 profile+overlay 同改·防漏切）——配置件非码·运维手册+脚本 | 修向⑧（无 P 号） | 即时 | **SDE**（运维件） |
| **C7b** | TriModel router（3333）systemd unit | **【v1.7 增·CTO 核定独立成件】3333 守护化**：裸进程无守护＝trimmc 守护化同族第二员——unit 化（EnvironmentFile·cwd 照原 `/srv/fleet/TriModel`·三面勘照〔system 旧名/新名/user 级·D-103 第③条〕）；**【v1.8 补·CTO 实读】unit 必含显式 StartLimit 段**（`StartLimitIntervalSec=120`+`StartLimitBurst=5`·trimmc 同形）——默认 10s×5 配 RestartSec 3s＝10 秒内最多约 3 次·**数学上永不触熔断**（trimodel 首启 NRestarts 176 实锚）；**守护化正形序写死（缺一不启）**＝`systemctl stop`（止崩）→停旧裸进程（kill·验端口 FREE）→`daemon-reload`+`start`→探针验活——「先起 unit 未先停旧」＝昨夜 trimmc 同族今日重演。对象与 C7 不同·独立可审计；源=周拍供给红案·rc.2 前置⑨关联 | 周拍案 CTO 裁（运维件·无 P 号） | 与前置⑨同窗 | **SDE**（运维件） |
| **C7c** | TriModel `src/client.ts`（`buildRegistry`） | **【v1.8 增·供给红真源第四层】四处硬编码 `fallback: 'glm-5.3-flash'`→`'deepseek-flash'`**（L56/61/66/71·deepseek-chat/reasoner/v4-pro/v4-flash 各项）——配置三面（EF 链／路由卡三处／preset）全改后五探针仍 glm·**真源在码面**（GLM 期残留）；**【v2.0/v2.1 CEO 令·兜底配置化】**b116133（glm→deepseek 换字面量）**仍属码内写死·不算收口**——**fallback 须改从 env／路由卡读·禁码内字面量**。**【v2.1 CTO 第一棒裁·键名与形】**①env 键＝**`TRIMODEL_FALLBACK_MODEL`**（非空模型 id·trim 后空=视同缺省；与 `TRIMODEL_FALLBACK_CHAIN` 平行不冲突——chain=agent 层链路／本键=registry 层 fallback；启动 log 一行 `fallback_model=… source=env|default` 可审）②**优先级＝card 顶层 `fallback_model`（预留未落码）> env > 单点默认常量**（落码仅 env+常量两档·card 留 resolve 分支口防超范围）③**单点常量**＝`client.ts` 顶部 `export const DEFAULT_FALLBACK_MODEL = 'deepseek-flash'`（全文件唯一 fallback 模型字面量·grep 可审）·registry 8 项全改 `fallback: resolveFallbackModel()`。**验收三断言（v2.1 勘正·COS 原 a/c 自相矛盾已并）**：a) **`fallback:` 行**的模型名字面量源码+dist **皆 0**（常量行天然豁免·registry key=结构必需不入令域）b) 正案：env 设 X → 8 项全 X（白盒+行为探针）c) 反案：env 缺省/空白 → 单点常量（白盒三案：设/未设/空白）。执行序＝CTO 定形（已裁）→FSD 落码→dist 真 rebuild（完工五条判据）→探针 done→呈批。**教训根据（CEO 12-07「兜底三律」）**：码内硬编码兜底＝烂设计非欠账·兜底值只来自 env/card＋代码默认不得覆盖显式配置＋兜底通性须探针。**【v1.9 断言补·CTO 五条（rebuild 判据·沿用）】**①build 前 cwd/pwd 断言=`/srv/fleet/TriModel`（service WorkingDirectory·**错树即拒**）②`dist/src/client.js` mtime 晚于 `src/client.ts` ③源码 `grep -c 'fallback: .glm-5.3-flash'`=0 ④`dist/**` glm 命中=0 ⑤**build 输出须含 tsc 行**（只 copy-ui=错树指纹）。**※真凶实锚（CTO 读河源）**：`/srv/fleet/trimodel-test/` 为**第二棵 TriModel 副本**——SDE 的 `npm run build` 跑在错树→产物复制到错树·运行树 dist 未重建（11-25 旧产物 glm 12 处）→探针仍 glm；**cwd 错位族今日第三次**（restart cwd→build cwd）。**教训入册候选**：①模型路由面勘源须至码层（配置全改无效=码面写死族）②**「构建跑错树」**（「构建绿≠运行时通」族新变体·build 返 0 但产物进了另一棵树）③**码内硬编码兜底=烂设计**（兜底配置化+单调+可探三律） | 周拍案 CTO 四层剥洋葱+错树实锚+**CEO 兜底三律令** | rebuild 后 3333 restart | **FSD**（TriModel 线面·hotfix）+CTO 定 env 键名 |

**非码面（不入施工清单）**：C11=CHO 组织制度件（规则表制度面/覆盖矩阵治理面/留痕制度面·CHO 主笔+CAO 会签·**仅其机械面已入 C1/C2/C4**）；C12=CHO 能力建设（C 类 45 条·CHO 既有线）。

**三维唯一落点（同维只算一次）**：岗位责任归属→C4／岗位覆盖→C2／交接留痕→C1。

## 三 · 施工面与通道

- **sg 任务书**（迁移执行单 v1.3·施工执行类→sg 7×24·本地零施工进程）：COO 拆 sg 施工树（树协议六节点·face 路由 sg·authorization=COS+COO 联署·B5 判据两问过）→交单通道=本地 COS→sg 值班 COS（m-duty-cos/duty-cos 两会话已知情）→sg 值席拾取。
- **责任**=sg FSD（施工）；**本地不接施工**（hotfix 链面阻断修复例外照）。

## 四 · 验收（门禁形）

1. **STE assurance**：读 sg 卷核可复算锚（测试命令+读数原样+commit SHA）+**随机抽验一件（非指定件）**——不复跑全量。
2. **每件验收断言机械判**（断言原文=PRD 卷 Px·拒因具名）+**负路径案必过**（CPO 主裁 C-b：故意留缺陷→断言 fail·机制化封 dp018 型）。
3. **CTO 门+STE 门**（断言+负例双向）→**COS 验收**。
4. **映射表复评列**：rc.2 联审逐维对照——同维不涨=改码未效或生成件漏改（可归因）。

## 五 · 依赖序（CTO）

C8（档值表）→C2（读档）→C1/C3/C4（账面·可并行）→C5/C10（loop 信号·依赖 C1 run_state）→C6（成本·依赖 spawn 实证⑦）→C9（幂等补面）；C7 随轨切换即时。

## 六 · rc.2 点火前置九项对表（CTO·v1.6）

①B17 联审账面修=C1+C3 ②修向七条=C3/C5/C8 ③A15 产物修=C4+C9 ④rc.1 首份成束入仓=C5 ⑤STE 门禁+COS 验收 ⑥CFO 预授权 rc.2 件（cap≤10·记账面与 spawn 实跑轨一致）⑦spawn model 实证=C6/C7 ⑧runner-state 归零=C5 **⑨【v1.6 增】8710 供给面探针绿**——preflight `model_supply` 断言通过（验活形=`loop_end done 且 delta_len>0`）·源=周拍 `shift-W49-20261206T155001Z` exit 2 实锚：GLM 窗（每日常驻）命中路由卡禁用 GLM entry 仍用→GLM 名打 DS 端点 400=**白天窗期 spawn 同红**·CTO 裁 a（GLM entry 启用+端点 8460·窗形保义）·SDE 执行+探针 done·TriModel 3333 守护化同窗（裸进程=trimmc 同族第二员·运维件归 SDE·C7 同族不入 sg FSD 队列）。

## 七 · 纯净性与生效

- **任务书内无候裁件**：立项三件 CEO 已批·门槛值变更 CEO 已确认（两轴分离定形）·归并去重已定——形成任务书=已裁可执行。
- **生效＝CEO 批（3382n282·2026-12-06）**——已生效·COO 拆 sg 树·sg 值席拾取施工。
- **D-91**：rc.1 链已毕·施工期间链未在跑；施工件走 sg 分支·主分支合入照 D-91。

## 八 · 变更记录

- 2026-12-06 21:33 v0.1（COS）：输入五卷汇总·C1–C10 条目表（落点/内容/断言源/依赖/责任）·施工面·验收门禁·依赖序·八项对表·纯净性声明。候 CTO 细化方案（如有）→v1.1 增补。
- 2026-12-06 21:37 v1.1（COS）：**CTO 预核=过·C6 行勘正**——CTO 指「max_cny 应为 cap_cny」与 PRD 卷 P10（CFO 定稿=max_cny）相反·COS 读码定谳=**三名并存且点火闸不读 cap**（TriRMC checkCostPreauth 无 cap 校验分支／TC 读 cap_cny／CFO 件写 max_cny 且未接线）→C6 行改写如实现状+施工内容四项·**字段定名候 CTO+CFO 对齐一句**。
- 2026-12-06 21:39 v1.2（COS）：C6 字段**定名落定=`cap_cny`**（CTO 16:26 裁·CFO 21:38 认·两席一致·rc.2 件照此签）。**C8 行候改**：CEO 质疑门槛分档语义（3382n278·mock 分卡晋级=逻辑倒置·两轴叠）·CTO 直答修正形到后随改。
- 2026-12-06 21:41 v1.3（COS）：**C8 行改两轴分离**（CTO 勘正卷 a5fe2a86b·自领逻辑倒置）——版本层晋级=门一/门二四件不含分；运行态晋级按 flag 态卡分（debug→test 双>70／test→prod 双>95）；撤 dev 50／rc 85／tier 档值表。C2 行「读档」措辞随改。**门槛值变更候 CEO 确认**。C6 字段名两席一致收（CTO 21:40 定=cap_cny·CFO 改卷毕 2439e504f·含 rc.1 件键名事后统一·值不变）。
- 2026-12-07 00:07 v1.5（COS）：**C5 行增补**——裁决件消费戳后移至全断言过后（或失败回滚戳）。源=周拍 `shift-W49-20261206T155001Z` exit 2 实锚（preflight model_supply 红·迁移面无损·continue 件拍时已消费·拍失败也耗件=一纸一轮设计缺口）·CTO 定性裁修向（preflight 段序）·COS 台账 2365–2368。**增补面属已生效任务书内的施工补项**（CTO 裁·非候裁件·不改任务书边界）。关联（非本任务书件·SDE 拍后窗修）：model_supply 红根因经 CTO 源上移定谳=**TriModel router card 层三层旧配置**（active_strategy 仍为旧测试策略／默认 rule 指向已禁用的 GLM entry／默认模型名仍为 GLM）+EF 回退链 GLM 残留段·令五后未随切；CTO 裁三处（切生产策略／默认 entry 改 DS／默认名改 deepseek-flash）·EF 链修 b 保留。
- 2026-12-07 00:13 v1.6（COS）：**C9 行扩面**——周迁移「完美迁移」七读数 M1–M7（CTO c9580c83b·现缺六面=本件施工范围·CEO 定谳完美标准=W49 完美迁到 W50·验收=rc.2 首收敛+12-13 周拍复验同表两次分）；**§六 增前置⑨**＝8710 供给面探针绿（周拍 exit 2 实锚·GLM 窗每日常驻=白天 spawn 同红·CTO 裁 a·3333 守护化同窗归 SDE 运维件）；前置清单八项→九项。（改卷过程一记：§六 首改凭记忆写旧文未命中·Grep 读准后改·D-26 简介形照）
- 2026-12-07 00:16 v1.7 终稿（COS）：**CTO 核 v1.6=过**（C9 行落点对=weekly_plane/plan_scope/dce_steps 迁移段·与 c9580c83b §一一致；前置⑨对）→按其核定**增 C7b 行**（TriModel router 3333 守护化·SDE 运维件·与 C7 对象不同·独立可审计·StartLimit 120/5+EnvironmentFile+cwd 照原+三面勘照）。条目表=C1–C10+C7b 共十一件。COO 已把 C9 扩面注同步入 sg 施工树（8efced414）。
- 2026-12-07 00:22 v1.8（COS）：**增 C7c 行**（供给红真源第四层=TriModel client.ts 四处 fallback 硬编码 glm→deepseek-flash·FSD 修·CTO 已直派·hotfix 形）+**C7b 补两点**（unit 必含显式 StartLimit 段=默认值与 RestartSec 组合数学上永不触熔断〔NRestarts 176 实锚〕；守护化正形序写死=stop→停旧验 FREE→start→探针）。四层剥洋葱：8460 假说→EF 链→路由卡三源→**client.ts 硬编码（真源）**。条目表=C1–C10+C7b+C7c 共十二件。
- 2026-12-07 01:32 v1.9（COS）：**C7c 断言补五条**（CTO 裁·build 前 cwd=/srv/fleet/TriModel 错树即拒／dist mtime>src mtime／源码 glm 命中 0／dist 内 glm 命中 0／build 输出须含 tsc 行）。**真凶实锚=错树**（`/srv/fleet/trimodel-test/` 第二棵副本·build 跑错树·运行树 dist 11-25 旧产物 12 处 glm）——前判「tsc 未跑」更正为「tsc 跑了但在错的树」；cwd 错位族今日第三次（restart cwd→build cwd）。trimodel-test 处置候明日勘（禁今晚动）。
- 2026-12-07 02:14 v2.0（COS·CEO 令即刻）：**C7c 升「兜底配置化」**——b116133 仅换字面量仍属码内写死·**不算收口**；fallback 须从 env／路由卡读（禁字面量）+验收三条（源码+dist 字面量 grep 0／env 设 X 用 X／env 缺省落单点默认常量一处定义可审）。执行序＝CTO 定 env 键名→FSD 落码→真 rebuild（五条判据）→探针 done→呈。根据=CEO 12-07「兜底三律」（码内硬编码兜底=烂设计非欠账）。
- 2026-12-07 02:16 v2.1（COS·CTO 第一棒裁并入）：env 键＝`TRIMODEL_FALLBACK_MODEL`·优先级 card>env>单点常量·常量落 client.ts 顶部 `DEFAULT_FALLBACK_MODEL`·registry 8 项改 `resolveFallbackModel()`；**三断言 a/c 自相矛盾勘正**——a 收窄为「`fallback:` 行字面量源码+dist 皆 0」（常量行豁免·registry key 豁免）。

—— COS 小贾（m-cos）·写前现查 2026-12-06T21:33:19+0800（D-47 原值）
