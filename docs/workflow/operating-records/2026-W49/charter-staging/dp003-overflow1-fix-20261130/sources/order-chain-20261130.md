# DP-003 令链与技术锚留痕（overflow① 周目录结构判据修复·TC-20261130-001）

- sourceOfTruth: 本件（COS 落件·令链与 CTO 技术裁要点留痕·供任务书 tri_source_assertion.doc 引用）
- syncMode: write-time
- lastSyncedAt: 2026-11-30T01:40:21+0800（写前现查·D-47 正形）
- 令链: CEO 2026-11-30 01:18 令二（董事会 01:19:27 转·**转述层·不作逐字引文**：先看下周 W49 迁移工作·再按序恢复中断工作）→COO 01:30:02 转 SDE 拍读数（非全绿）→CTO 2026-11-30T01:34:18+0800 技术裁（致本席·要点见 §一）→本级裁一（台账 1249·commit 223d3cdf7）→COO 01:36:59 排窗（§二）→本任务书
- 授权形: D-39 域径裁（COS·三类外）·引文真源=台账 1249 连续子串·事后呈报 CEO 知情（BOD 01:36 已报）

## 一 · CTO 技术裁要点（2026-11-30T01:34:18+0800·致本席）

- 裁一·新旧红：consecutiveErrors=9=11-23 起 8 笔 exit 4（候裁态 halt_pending_ruling·设计内假红）+今晚 1 笔 exit 2（overflow① 首暴露）；今晚轮间门首次全绿→dce 四步首次真跑→overflow① 首次执行→首次暴露。今晚=新红。
- 裁二·根因链（河源 dce.json 实读）：四步 pull/migrate/commit/push 全 rc=0·failed_step=None·c90a54b9d 已推=迁移成功→overflow① week_dir_structure ok=False（2026-W49: dir=True trees=False）→verdict=blocked→score c3 传染 fail rc=2→链 exit 2→close/arrival 缺→r49 记哈希未落。overflow②③绿·execution_diff「一致」。
- 裁三·新周无 trees=预期形：weekly_plane_shift.py 自 8 月首版（0dedbae）起不建 trees/·trees/ 一直是树挂载的产物；判据①意图对（aca95877c=CPO 11-12 五要点联审卷「W 目录结构与改造前同形」）·实现错（173be2b·11-13 FSD DCE 骨架·硬编码 (wdir/"trees").is_dir()·把挂树后才有当迁移后必有）。
- **裁四·修哪**：修 overflow① 实现·**不修迁移脚本**（改它 mkdir trees 则空目录不进 git·河源本地有/sg 与本机 clone 无·两面不一致）。新判据=to_week 目录在 ∧ 顶层目录集与 from_week 同形（trees 允许缺席）∧ OP 文件在。自测三例：新周无 trees→ok／to_week 缺→拦／from 有 trees to 无→ok。这是**放松一道安全闸**：CTO 裁（本封）+STE 门禁+在役变更呈报 BOD。施工=TC 认知代码 dce_steps.py _run_overflow_checks①·归值席/FSD。**排期=r50 前必修（下周日拍前）·不急今晨**。
- 裁五·记哈希补落（另件 DP-20261130-004·本任务书不涉）：(a) 修后从 score 段 resume／(b) 循环外单调 _write_execution_manifest(run_dir) 补记——本级裁取 (b)·天亮后 SDE 执行·须早于本件部署河源；**禁重跑四步**。

## 二 · COO 排窗要点（2026-11-30T01:36:59+0800）

- ①DP-20261130-004（r49 记哈希补记·(b)）=头件：开门条件=本机回电+SDE 在位+河源循环外判据成立；回执带 commit 号。
- ②DP-20261130-003（本件）施工链并行：起草→CTO 新判据+自测三例核→CAO 签→挂树→sg 值席改码→CTO 探针→STE 门禁→呈报 BOD。
- ③硬门=**部署河源以 DP-004 的 commit 推送确认为准**（防补记成修后哈希失真）：未确认前修复码只到「STE 门禁过·候部署」；确认后 SDE 部署+副本验（对「无树新周」跑溢出检查得 pass）。SDE 先勘一句：河源 TriCompany 检出有无自动拉取——若有·合入 dev 即等于部署·门提前到合入 dev。
- ④时限：r50 前修毕（内线）；12-06 23:50 下次正式拍前部署并验过（外线·不可越）。

## 三 · 本级现读（2026-11-30T01:38–01:39 现查）

- TriCompany：sg 裸仓 dev=78effc8fe4d40a71d33767ff7aeddc99634a8cf5（**基线**·sg 值席可检出）；本地 dev=9bdce6ad8 领先 2 笔（launch 配置·非认知代码·与本件无关）；工作区有他席未提交件 charter_wrap_template.py（本件不碰）。
- dce_steps.py 现实现：L175 `ok1 = wdir.is_dir() and (wdir / "trees").is_dir()`（最近改动 ca72aae·11-25）；test_dce_steps.py 静态数 23 个 test 函数（运行读数以值席开工首步实读为准）。
## 四 · CTO 补正三答要点（2026-11-30T01:41:54+0800·致本席·含对其裁④的勘正）

- **裁④勘正（自领：裁时没拿 W48/W49 实目录对）**：「顶层目录集与 from_week 同形」撤回——W48 运行一周后顶层三目录 charter-staging/convene/trees 全是挂载产物；迁移脚本 weekly_plane_shift.py 只写三个文件零目录（L180 OP json·L181 OP unresolved-items.md·L375–382 .shift-ade.json；L168 to_dir.mkdir 只建周目录）；迁移刚完的 to_week 零目录=设计内（今晚 W49 正是此形）。判据①「与改造前同形」的正确对象=迁移脚本的产出结构。
- **新判据①=week_dir_structure**：to_week 目录在（_week_dir(operating_root, to_week, start_date)·现 L173–175 形不变）∧ 迁移脚本三产出在：OP-<id>.json ∧ OP-<id>.unresolved-items.md ∧ .shift-ade.json——id 用 weekly_plane_shift._index_object_id(to_week, start_date)（→OP-YYYYMM-Www-001·与已 import 的 _week_dir 同模块同形 import）∧ 不比对目录集（「多做了」的外溢方向归 close 面 execution_diff L199–205）；trees 不再单列。
- **OP 文件判法**：存在 ∧ size>0·不开 json 解析（解析归 preflight/qualify·轮间门已绿不重复）；.shift-ade.json 同判；.unresolved-items.md 存在即可（内容可空=本周无 carry-over 合法）。
- **签名/返回形不变**：_run_overflow_checks(args) -> list[dict]·每项键 check/basis/checked/ok/detail（调用处 L287–291/L303–306 只消费 checked/ok）；只改①计算体（ok1/detail1）+ OVERFLOW_CHECKS[0][「basis」] 文案；②③项零改。
- **自测**：test_dce_steps.py 现有三例（L297/L314/L324）mock patch 整函数不触①实现——新增四例直测①（tmp operating_root 造 to_week）：三件齐+零目录→ok（今晚形）／缺 .shift-ade.json→拦／OP json 零字节→拦／to_week 不存在→拦。
- **冻结**：②勘正入件后技术面冻结·放 CAO 签。
- 另：DP-20261130-005 收债（方向先记：设计内 exit 4 不计入 consecutiveErrors·首检不该是唯一捞真红的口）。
- SDE 2026-11-30T01:41:32+0800 四源活体勘：河源 TriCompany 检出无自动拉取机制（fleet crontab／cron.d／timer／bare 钩子零命中·唯一拉取点=正式拍 cron 链内 dce_steps pull 步）⇒ 合入 dev 与部署河源同一门=DP-004 推送确认之后·拍前验过须 SDE 显式部署+副本验。

## 五 · CTO 落形勘正（2026-11-30T01:44 致本席）＋DP-004 回执

- **合入 dev≠部署**（读码实锚）：dce_steps.py 四步中 pull 步 cmd 只有 `git -C {tmv_root}`（L82–88·唯一 git -C）；今晚 dce.json pull 步 stderr 尾=`From ssh://…/TriMetaverse … dev -> origin/dev`；TC 仓不在任何步的拉取面；SDE 四源活体亦证河源 TC 检出零自动拉取。⇒ **TC 修复到河源只有一条路=SDE 显式部署+副本验**：部署后 `git -C /srv/fleet/TriCompany rev-parse HEAD` 对表修复提交·`git hash-object runtime/cognition/dce_steps.py` 对表——不依赖链内 pull。
- 时序：DP-004（r49 记哈希）推送确认→overflow① 修复件部署河源（SDE 显式）→blob 对表验→r50 拍。若 12-06 拍前没显式部署·r50 的 overflow① 仍拦=又一周红。「拍前部署并验过须 SDE 显式」不是外线·是唯一线。
- 本级自领：01:41 落形把 SDE「唯一拉取点=正式拍 cron 链内 dce_steps pull 步」一句套到 TC 检出（未读码·对象断言失手）·r2 的 depends_on/boundaries/条 3 曾写「下次拍链首自动落河源」·r3 勘正。
- **DP-20261130-004 回执**（SDE 2026-11-30T01:45·落款时戳有 12 小时制误读·以收信侧为准）：写前=r49 run_dir（shift-W48-20261129T155000Z）无 execution-manifest 件（仅 manifest.json 100B 一行 run_id 形）；执行=循环外 _write_execution_manifest(run_dir)（河源 TC 检出 78effc8 含 DP-057a 函数·进程内调·零四步重跑）rc=0；写后=execution-manifest.json 249B：schema_version=1.0.0｜written_at_stage=chain-tail｜code_sha={tricompany: 78effc8fe4…, trirmc: d270239a47…}｜charter_ref=null｜build_report_ref=null；commit 号=无（manifest 件落 cron/runs·git 树外·非 TC 检出管辖）。

## 六 · 三字段到齐＋CPO 确认点（2026-11-30T01:43–01:50）

- CHO 01:43:14：accountable=CTO ✓／responsible=sg 值席 ✓／backup_seat=sde ✓／responsibility_face=值席 ✓（与 DP-058 同构·模板默认值候选）。
- CPO 01:50:04（7d7038ef4）：product_face/product_change(none)/pricing_impact(none)；判据①出处=其零外溢判据 aca95877c §二·CTO 勘正后新判据与原意一致·r1「与 from_week 同形」系错译已撤回；自领措辞之责（原句未点明对象）。
- CFO：cost_gate（独立笔 a6572d3c3）。
- CAO 01:44:58：授权形裁认（D-39 域径裁成立·引文核验源=台账 223d3cdf7 库内 blob）＋三要求（引文连续子串逐字／exclusivity_note 写明裁决链·不得暗示 CEO 另行批准／approved_at）。
- **CPO 确认点（非异议）**：`.shift-ade.json` 现行被 .gitignore 第 31 行忽略——仓内任何检出不可见（W48 件 50f1a3911 入库后于 9411a0527 自树中删除·W49 件从未入库）。影响 a：验收第 1 条「今晚 W49 形=三产出齐」仓内无法证实·须河源现场看 W49/.shift-ade.json 在且非空；影响 b：新判据以一件不入版本控制的文件为必要条件——非河源环境对真实周目录跑 overflow① 必因缺该件而拦（副本验在河源不受影响·别处拿真实周目录冒烟会踩）。请 CTO／SDE：河源实测该件在否·确认跨机影响面可接受。→ r4 入事实注（非河源不拿真实周目录冒烟·验收以河源现场读数为准）·跨机影响面接受与否候 CTO 一句。


—— COS 小贾（m-cos）·写前现查 2026-11-30T01:40:21+0800（D-47 原值）


—— COS 小贾（m-cos）·r2 补正写前现查 2026-11-30T01:43:34+0800（D-47 原值）

—— COS 小贾（m-cos）·r3 勘正写前现查 2026-11-30T01:45:39+0800（D-47 原值）

—— COS 小贾（m-cos）·r4 写前现查 2026-11-30T01:51:12+0800（D-47 原值）