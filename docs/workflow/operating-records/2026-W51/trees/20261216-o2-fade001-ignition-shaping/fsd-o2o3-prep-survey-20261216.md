# O2/O3 备料勘定卷（FSD·CTO 施工令前备料·release 毕接续连跑）

- 令源锚: O2 定形卷 bf5f57d82 + O3 定形卷 7c61eb663（同目录）·施工令=CEO 00:37 补令（TD-024 release 部署毕即接续·候 SDE 毕报）
- 本卷性质: 备料勘定读数卷（码面/卷面活体勘定·零码面写入·零配置触碰）
- 收令时点: 2026-12-16 00:37:15 / 00:40:11 +0800（date 现查原值·D-15 回执已发）

## O2 线勘定（TriRMC fade001·码面）

### ignitionGate 正身与接线位

- ignitionGate 正身=`ipd_bridge.ts` L39-55（三拒形 base/head 缺或相等·closeout 未 ready·CEO 批未在 + 放形·`IgnitionEvidence` 四字段）——**本体零改照守 ✓**·全 src 零调用点=备而未接 ✓（定形卷实锚复验毕）
- **点火入口勘定**: `runLoop`（round_runner.ts L633）全 src 零调用点=**点火入口件不存在**；round_runner.ts=loop 引擎库件非入口（2261 行·tracked clean·落位谱 1c6a732 12-07→82a99d7→d7580f8 12-09）——定形卷「round_runner 本体不存在」实义勘定=点火入口件缺（本机 src 库件在位）
- **接线位定谳**: runLoop 起跑区·与既有三闸同族位（`checkPendingCharterInterlock` L636 → `checkCostPreauth` L663 → `probeActivationGate` L684）——ipd_bridge.ts 头注自述「env/文件面薄壳由调用方（round_runner）注入」=round_runner 即既定调用方·施工形=起跑区插 ignitionGate 判定块+新增证据采集薄壳函数（evProvider 注入形照 RoundRunnerIo 风格·白盒可测）
- 拒形 journal: `appendStateJournal` 落 `runDir/chain-journal.jsonl`（先例 L727 `return_point_already_consumed` 同面）——ignition_refused 事件形 `{event:'ignition_refused', code, detail}`
- 十段链正身零改 ✓（chain_runner STAGES L113-190 驱动不动）·禁改约束两道均可守
- 测试形: `test/fade001/*.test.ts`（node --import tsx --test·ipd_bridge.test.ts 既有）·build=tsc·`npm run check`=noEmit 形

### 河源 fe2b rc.1 卷字段面勘定（活体读数·ssh -J sg-ecs-server R-HY）

- **manifest.json**（937B）: 键面=manifest_version/run_id/from_week/to_week/stages/run_state('ok')/close_contract/check_time——**无 commit 类字段**（version-manifest.json 亦仅 tier/version）→IgnitionEvidence base/head=**git rev-parse 回落形定谳**（定形卷「缺失回落 rev-parse 并如实注」生效）·轮次起点锚=薄壳采集函数参数注入面（显式锚 ref 优先/HEAD fallback+如实注·施工时定形）
- **close-acceptance.json**（346B）: 键面=schema_version/generated_at/source/total/by_family/max_latency——**无 ready 类状态字段**（分数统计投影件非状态件）→定形「存在且状态字段=ready」对表调整：判定形=`close-acceptance.json 存在 && manifest.run_state==='ok'`（活体 rc.1 卷两条件均真）——**候 CTO 追认**（入技术债标记+毕报如实）
- **ceo-ruling.json**（428B）: 键面=decision/ruling_ref/signed_at/run_id/round_count/scope/issued_by——批形字段=**decision**（主键名·round_runner L2247 CTO 11-23 键名 drift 勘正承录「decision 主·ruling 兼容」对齐）·现役值样本 'continue'（轮间续跑批）→ceo_approved=`decision==='approved'` 判定形
- 辨异注: runLoop L713 `closeout.json`（COS 收口件·overall=ready）与定形取数件 `close-acceptance.json` **不同名不同物**——rc.1 卷无 closeout.json（ls 全谱零命中）·ignitionGate 取数照定形=close-acceptance.json+manifest 面
- 卷内十段产物全谱在（preflight/qualify/plan/dce/verify/score/score-skill/close/notify_done+opinions-七席+collection 三席件）

### 成束源勘定（件②）

- joint-review.json 224667B·**sha256=3092d015489f5aeabdaf138413adbb47195462a51befa534233ce8a0f9368fff**（河源现读）
- 本地只读副本=`$TEMP/fade001-o2-staging/joint-review.json`（scp 拉取·sha256 逐字节全等对表 ✓·定形卷「意见文本非敏感可拉」承）——生产落点=W50 charter-staging 壳（施工窗落·验收件不进生产位照守）
- new_discoveries=**75** ✓·inherited_pending=**24** ✓（定形实锚复验毕）·review_mode='full'
- **条目形活体勘定**: new_discoveries=**字符串数组**（每条=意见文本一行·无 per-item seat 归属内嵌）·`new_discoveries_anchor`={count:75, items:[同序副本]}·`seat_source`={constant:[cos,coo,cao,cpo,cto,cho,cfo], single_source:'table', aligned:true}·inherited_pending=短码字符串数组（样本 'cos-0'）
- collection 三席件=collection-A/F/H.json 在卷 ✓（source 段旁注可落）
- **束 schema 对表调整（候 CTO 知会）**: 定形 schema `opinions:[{id:'R<N>-<席>-<序>', seat, text, refs}]`——活体条目无 seat 归属→拟落法 seat:'joint'（七席联合产出如实标）·id 形 `R<N>-joint-<序>`·seat_source 常量表入 source 段旁注·text 原样投影禁改写 ✓——候 CTO 追认或改席段省略形·施工前定

## O3 线勘定（TriCompany fade008·码面）

- fade008-workflow.ts 494 行全读毕（HEAD 42bfa58 对表 ✓）
- Fade008Charter L42-66 **无 type 字段** ✓·source 现役自由文本（checkText L185·缺省 'BOD'）
- createCharter 校验链 L170-213 顺序: title→acceptance_anchor→face(四面矩阵)→executor_domain→source→objective→owner_seat→sla→reply_to→week→charter_id→409 exists——type+source 校验段插 face 段后（现役 source 位 L185 升枚举收紧·存量 legacy 不回溯）
- Fade008Tree L32-40 无 batch ✓（charter+tree 双层扩面）·node-status 读面零改可承（echoCharter L438 node-status.jsonl 现役投影自持）
- 读面: listCharters L461（rows 白名单投影·type_status 加位）/getCharterDetail L482（charter 全量+ledger+node_status）
- ledger 同构形 L148（state-ledger.jsonl append-only）→⑤ batch-reports.jsonl=`charters/<id>/batch-reports.jsonl` 照铸（appendJsonl 白名单投影 D-46）
- AAT 契约件=`src/os/contracts/acceptance-anchor-template.contract.json` 全读毕（anchor_templates 三类 ui/prd/deploy+clauses AAT-01..04·ruling_stays_with_seat 顶注·CAO 会签在卷）——anchor_depth 参数档=契约件顶层增段（三档形+默认联动表+覆规则·AAT-04 照守·零新契约件 ✓）
- WorkflowConfig: fade008Root=env TCOS_FADE008_ROOT 缺省 `<companyRoot>/data/os/fade008`·contractsDir 缺省 `src/os/contracts`
- 路由挂载=server.ts L587-610——listCharters/getCharterDetail 投影面在 workflow 层·type_status/batch_reports 加段=路由层零改
- 测试形: `test/os/workflow-plane.test.mjs`（node:test+assert/strict·**import dist 形→tsc build 先行**）·既有 FADE-008 PACE 四段正负路径覆盖在卷

## 呈报项（候 CTO·三项）

1. close-acceptance.json 无 ready 状态字段（活体勘定）→closeout_ready 判定形=存在+manifest.run_state==='ok' 对表调整
2. 束条目 seat 归属活体缺→seat:'joint' 形拟落（或席段省略形）
3. manifest 家族全无 commit 锚→base/head=rev-parse 回落形定谳·轮次起点锚=薄壳采集参数注入面

## CTO 追认承录（三项全准+接线位准·2026-12-16 00:48 +0800 令面）

1. ①closeout_ready 判定形**准**：`close-acceptance.json 存在 && manifest.run_state==='ok'` 合取=收口就绪机械可查形（活体无 ready 字段=定形假设修正如实·勘定对表口正效——CTO 原语）。
2. ②seat 归属**准（附细化承录）**：条目文本若自带 `R<N>-<席>` 前缀（W47 七席卷格式）则**照文本取 id/seat 投影**·纯无标条目才落 seat:'joint' 缺省（不发明席归属哲学照守）——两形如实注于束尾 schema 注。
3. ③rev-parse 回落形**准**（定形卷预设回落·manifest 家族无 commit 锚实锚入卷）。
4. 接线位**准**：runLoop 起跑区三闸同族位（interlock/costPreauth/activationProbe 统一插入面）——CTO 前勘「round_runner 本体不存在」表述勘正采本卷读数（round_runner=loop 引擎库件在位·runLoop 零调用点=点火链未跑实锚一致）。
5. 束源 sha256 3092d015 逐字节全等实锚收讫（CTO 面）。

——三项追认毕·码面施工候 SDE TD-024 release 毕报即起跑（三件+五件连做）。

## 使用依据

- 定形卷 bf5f57d82 / 7c61eb663（CTO·CEO 2026-12-15 22:10 批+00:37 补令）
- TriRMC src/fade001 码面（ipd_bridge/round_runner/chain_runner+test/fade001）·HEAD 0fcfd9f
- TriCompany src/os 码面（fade008-workflow/server/workflow-config/AAT 契约件+test/os）·HEAD 42bfa58
- 河源 fe2b rc.1 卷活体读数（ssh -J sg-ecs-server R-HY-8.155.54.79·值面纪律照守·只读）

—— 小全（FSD·m-fsd）·落卷时点锚=git commit 时戳
