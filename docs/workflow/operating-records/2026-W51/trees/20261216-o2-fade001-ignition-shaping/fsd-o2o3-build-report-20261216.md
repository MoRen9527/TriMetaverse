# O2 fade001 三件+O3 fade008 五项·FSD 施工毕报卷（五要素分线报）

- 令源锚: O2 定形卷 bf5f57d82+O3 定形卷 7c61eb663（CTO·CEO 2026-12-15 22:10 批）+起跑令（release 毕报 REL_ID 20261215T165040Z-93c1be0684c4·CEO 00:37 补令连跑）+追认承录 2e1704d17
- 备料勘定卷: fsd-o2o3-prep-survey-20261216.md（bb11bc80c·追认段 2e1704d17）
- 毕报时点: 2026-12-16 01:1x +0800（date 现查锚=git commit 时戳·D-47）

## 线一·O2 TriRMC（fade001 ignitionGate 生效闸+rc.3 feed+rc.1 成束）

- **branch**: TriRMC `o2-fade001-ignition`（独立分支·未合 dev）
- **tip**: d1f684d（件①③·src/fade001/round_runner.ts+test/fade001/ignition-wiring.test.ts·+311）
- **base**: 0fcfd9f（TriRMC dev 顶）
- **diffstat**: 2 files changed·311 insertions(+)
- **selftest**: 专项（采集白盒 6 案+runLoop 接线集成 9 案）**15/15 绿**；全回归 **979 tests·930 pass·44 fail·5 skip**——44 fail 全既有（基线 45 fail stash 独立验·零新增·净-1=基线 flaky 1 案两跑异果如实注）；tsc fade001 面**零错**（src/cron/routes.ts(128) TS2339=基线既有红·stash 独立验毕）
- 件② TMV 线: TMV dev **1eb092e42**（W50 charter-staging 壳 evolution-opinions-rc1.{json,md} 75 条双形+成束脚本 W51 树·3 files+620）——sha256=3092d015489f5aeabdaf138413adbb47195462a51befa534233ce8a0f9368fff（河源字节级全等实锚）·75 数机械断言绿·joint 缺省形 75 条/前缀照取形 0 条（活体全无标·两形注束尾）·inherited_pending 24 另族附注

### 件① 接线形（实现方案要点）

- **接线位**: runLoop 起跑区三闸同族位第四闸（checkPendingCharterInterlock→checkCostPreauth→probeActivationProbe→**ignitionGate**·CTO 追认准）——ipd_bridge.ts 头注「薄壳由调用方（round_runner）注入」自洽形
- **IgnitionEvidence 取数**（collectIgnitionEvidence 采集薄壳·零抛形）: base/head=manifest commit 字段优先（活体缺）→**rev-parse 回落形**（CTO 追认③·revParse 注入面白盒可测）；closeout_ready=close-acceptance.json 存在 **&&** manifest.run_state==='ok'（CTO 追认①合取形）；ceo_approved=ceo-ruling.json decision==='approved'（decision 主键名·L2247 勘正承录对齐）
- **拒形**: 点火链中止+`runDir/chain-journal.jsonl` 落 `{event:'ignition_refused', code, detail}`（appendStateJournal 同构·具名码照守·fail-closed·exit failed 形照既有闸族）
- **件③ feed 锚**: params.input_anchor {path, sha256} 显式带时 sha256 字节级对表——漂移/读败=拒 `ignition_refused_input_anchor_mismatch`（journal 同面）·锚匹配放行；rc.2 参考注=params.rc2_ref_note 只落 journal `rc2_ref_note` 事件不入 input 判定（BOD 令照守）
- **回退锚**: io.ignitionProbe 未注入=零闸照跑（与 activationProbe 同语义形·照 headnote 注入先例）
- **约束守形**: 十段链正身（chain_runner STAGES）零改 ✓·ignitionGate 本体（ipd_bridge.ts）零改 ✓——纯接线

## 线二·O3 TriCompany（fade008 三类任务书五项）

- **branch**: TriCompany `o3-fade008-three-type`（独立分支·未合 dev）
- **tip**: 13e8414
- **base**: 93c1be0（TD-024 release 后顶·fade008-workflow.ts 与 42bfa58 勘定基零差验毕）
- **diffstat**: 4 files changed·281 insertions(+)·9 deletions(-)（fade008-workflow.ts+129/-9·AAT 契约件+7·server.ts+5/-2·workflow-plane.test.mjs+149）
- **selftest**: workflow-plane **15/15 绿**（既有 11 案零回归+新 4 案）；test/os 全谱 **117 案·116 绿·1 fail**（seat-registry M1=机位依赖既有红 /srv/fleet 路径 ENOENT·stash 基线同红独立验·零新增）；**tsc rc=0**

### 五项落码形（实现方案要点）

1. **type/source 四步校验**: face 四面矩阵段后插——步1 type 必填+三值（charter_type_required/charter_type_invalid:值）→步2 source 必填+四枚举（charter_source_required/charter_source_invalid:值·旧缺省 'BOD' 形退役）→步3 双向⇔（charter_type_source_mismatch_ipd）+IPD 引用必带（charter_ipd_case_ref_required·ipd_case_id/ipd_stage 任一缺）→步4 direct 冒充拦（charter_source_direct_type_invalid·**防御纵深如实注**：三值域下步4 组合恒被步3 前置拦·独立性=值域扩展后可活·照定形两条款载码零裁剪）
2. **batch 双层**: Fade008Charter.batch?+Fade008Tree.batch?（字段级扩展零协议改·node-status 现役投影零改·commission body batch→tree 挂）
3. **anchor_depth 三档**: AAT 契约件顶层增 anchor_depth 段（values/mapping_by_charter_type/default_rule/override_rule·零新契约件）——createCharter 默认随 type 联动（ipd→full/agile→batch/minimal→single）·显式覆落盘不机械拦（席亲判担责 AAT-04）·机械只查∈三值（违=400 anchor_depth_invalid）
4. **legacy 标注**: listCharters rows+getCharterDetail 加 `type_status`（有 type=其值/无='legacy-untyped'）——存量零回溯零写面风险
5. **batch-reports**: `charters/<id>/batch-reports.jsonl` append-only 同构 state-ledger（白名单投影 D-46·brief/checkpoint/resume_point 截断）——POST `/v1/fade/008/charters/:id/batch-reports`（缺 batch=400 batch_required/未知=404）+GET detail `batch_reports` 段+ledger `batch_report` 事件

## 技术债标记单（识别即标记·照守）

1. TriRMC `src/cron/routes.ts(128)` TS2339 既有红（tsc noEmit rc>0·基线 0fcfd9f 既有）——**非本线引入**·偿还=候 cron 域勘修窗（CTO 域知会）
2. TriRMC 全回归 44 fail 既有族（基线 45 独立验·净-1=flaky 1 案）——非本线引入·族谱归因候 STE 验面复测
3. TriCompany seat-registry M1 机位依赖既有红（/srv/fleet companyRoot 默认形本机无位）——测试基建机位耦合·候测试域勘（非本线引入）
4. close-acceptance.json 无 ready 状态字段→closeout_ready=合取形（CTO 追认①承录在案）——rc.3 实点火前候 STE 活体复验
5. FADE008-01 charterBody 适配（source 'CEO令'→'ceo-order'+type:'agile'）——测试 body 升定形·语义同族·断言零改

## 边界守形（CEO 保留面·零越）

- rc.3 点火**未触发**（三件只到就绪态·候 CEO 通知·12-07 令在效）·TriMem 预注零动·禁手动跑 fade001 照守·零触在役 cron/配置 ✓

## journal 摘要（施工过程锚链）

备料勘定卷 bb11bc80c→CTO 三项追认+接线位准 2e1704d17→起跑令（release 毕报达）→O2 件①③ d1f684d（TriRMC 分支）→O2 件② 1eb092e42（TMV dev）→O3 五项 13e8414（TriCompany 分支）→本卷。全链 commit 时戳=落卷时点锚（D-47 零手打）。

## 使用依据

- CTO 定形卷 bf5f57d82/7c61eb663+追认令面（00:48）+起跑令（00:54）
- TriRMC src/fade001（ipd_bridge/round_runner/chain_runner）·TriCompany src/os（fade008-workflow/server/workflow-config/AAT 契约件）
- 河源 fe2b rc.1 卷活体读数（三链件字段面+joint-review sha256 全等·备料勘定卷载）
- DEM-024 版本提审五要素形（分支/tip/base/diffstat/selftest/journal 摘要）

—— 小全（FSD·m-fsd）·落卷时点锚=git commit 时戳
