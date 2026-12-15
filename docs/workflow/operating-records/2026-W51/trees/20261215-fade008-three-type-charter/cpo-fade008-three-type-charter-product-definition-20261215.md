# fade-008 三类任务书 · 产品定义卷（CPO 主笔·候 CTO 技术定形）

- sourceOfTruth: 本件（CPO 产品定义卷·O3 批令五件①-⑤）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: BOD 派工【O3 批令+产品定义派工】（CEO 2026-12-15 22:10 批·带设计口径·照录勿改写）——给 fade-008 配**三类任务书+标识字段**：①IPD（全流程 IPD）②敏捷（英文定名 **agile**·CEO 授意转译）③最简版（英文定名 **minimal**·适合快速开发修复任务·还能走树）；agile 类对接 fade-008 走敏捷开发流程；fade-001 适合 agile 类迭代节奏省去跑完整 IPD；TriMem 跑全流程 IPD 最合适（CEO 前令·机制就位后首个实战候选）。
- 定位: 产品定义（本卷）→ CTO 技术定形（字段落合同/状态机分支/树协议衔接）→ FSD 落码（候 TD-024 P2 后窗排程·BOD 衔接原文）。
- 底座对表: 12-08 四席联审卷（04ff849a4 五点明签+061401715·project.md v2.1.0 R-a..R-g 已落正身）＋FSD 收编方案卷（2026-W51/fsd-ipd-fade-tos-integration-plan-20261215.md·PACE 端点面）＋CSH 契约（TCOS-CONTRACT-CODING-SHELL-V1）＋AAT 契约（AAT-01..04）。

## §〇 · 三句结论

1. **type 字段立三值枚举 {ipd·agile·minimal}，charter 铸造时必填显式选类**；兼容案=字段落码前现役 charter 零 type 视作现役形照跑（零破坏）——从「通用承接器什么都吃」深化为「吃什么·走什么壳·过什么锚」显式化，与 12-08 联审①（source 打标）正交共存。
2. 三类=**同一 PACE 治理底座上的三种流程外壳**：底座（拾取三门+收口四件+裁留席）三类共用**零档差**；差异只在流程外壳（十段/批次/单树）与验收锚档（全量段门锚/批次锚/单锚）——换壳不降锚红线照 AAT-04。
3. TriMem 首战预注 **type=ipd·source=ipd-case**（全流程十段）；机制就位后另呈 CEO 点火令，本卷零点火零动工。

## §一 · `type` 标识字段语义（五件①）

- **字段**: charter.json 顶层 `type`，三值枚举 `ipd` / `agile` / `minimal`；**铸造（P 段）时必填显式声明**——产品面判必填非缺省：不声明=不知道走什么壳过什么锚（全流程浪费或直跑失控两头的风险源）；显式选类是任务书铸造纪律的一部分（与 owner_seat/acceptance_anchor 同级必填）。
- **三值语义**:
  - `ipd`＝全流程 IPD 任务书——十段全流程；任务书本身=IPD 中段产物经 fade-008 的挂接件（project.md R-g 正身）；必须携带 IPD 源引用（case_id+stage 引用·回流验门）。
  - `agile`＝敏捷节奏任务书——小批迭代+每批验收+批间对表（自有语汇·不引入 sprint 术语负担·R-f 照守）；适合 fade-001 式周期迭代（CEO 批令原文）。
  - `minimal`＝最简快速修复任务书——走树直执行·轻锚档；适合快速开发修复任务（CEO 批令原文）。
- **兼容案（零破坏）**: FSD 收编方案现役 charter body 无 type 字段——**字段落码（TD-024 P2 后窗）前，现役 charter 零 type 视作现役形照跑（PACE 四段全治理·不新加语义）**；落码后新 charter 必填，存量零 type 件不回溯强制（读到零 type=按现役形处理+读面标注 legacy）。
- **与 `source` 的正交与一致**: source=「任务书从哪来」（12-08 联审①已立）·type=「流程外壳选哪类」——两字段正交，双字段一致性校验两条：①`type=ipd` ⇔ `source=ipd-case`（必带 case_id+stage；不一致=400 具名拒·候 CTO 定形落码）；②`source=direct`（席间直派）的 type 只能 ∈ {agile, minimal}——**IPD 唯一入口=需求说明书**（R-g）：不经需求评审批产件不得走全流程 IPD，直派件冒充 ipd 类=入口纪律破口，机械校验拦。
- **source 枚举案**（候 CTO 定形采纳）: `ipd-case`（带 case_id+stage 引用）/ `week-review`（周评审批产件）/ `ceo-order`（CEO 令直挂）/ `direct`（席间直派·须 owner_seat 签）。

## §二 · 三类流程外壳差异（五件②）

**共同底座（三类零档差·治理底座不减）**: PACE 四段照走（P 铸/A 挂/C 拾/E 回）＋拾取三门（登记在案/charter-id 幂等/四面矩阵——机械门）＋收口四件（brief/checkpoint/artifactCommit sha16/resumePoint）＋裁决留席（G0/G1/G2/验收销账留 COS/COO·ruling_stays_with_seat 照守——TOS 只记与拦不裁）。

| 维度 | ipd | agile | minimal |
|---|---|---|---|
| 流程外壳 | 十段全流程（段门+回滑四型·R-b）| 小批迭代：拆树多树并行+每批验收+批间对表 | 单树直执行（不拆多树） |
| 入口 | 需求说明书（IPD 唯一入口·R-g） | 任务书直入（周评审/CEO 令/fade-001 迭代批） | 任务书直入（快速修复） |
| fade-008 关系 | CODING/VERIFY 段内嵌 fade-008（可换壳·CSH 契约） | fade-008 直承接整批迭代周期 | fade-008 直承接单树 |
| 回滑语义 | 回滑四型开放（带原因打标·乒乓≥2 升级 COS） | 无段回滑——批内问题=批内修复，需求层问题=**新任务书**（不回旧批） | 无回滑——改不动=重开任务书 |
| 树形态 | 拆树多树并行（复杂 spec 拆前后端/库测审·R-e） | 拆树多树并行·按批次推进 | 单树直落 |
| 节律 | 十段推进（段门序） | 事件驱动（每批 E 段销账即批间对表·不按日历切——12-08⑤「树按任务书粒度拆不按日历切」照守） | 单拍完成 |

- **ipd 类**: 十段=stage-order 契约序；CODING 段内嵌 fade-008 照 CSH-02 可换壳形（生成器 DI 注入·外壳零内嵌实现）；回滑四型与回滑打标原语照 12-08 联审④（R-b 正身）。
- **agile 类**: 「批次」语义=任务书内树批次推进单元；每批有验收锚（批批次批次过门）+批间对表件=批次回执（前批 E 段收口读数+后批铸造依据）——对表=衔接纪律非仪式；批数上限/对表节奏**配置化**（兜底三律·env/契约件给值·码内不硬编码）。产品面不替 CTO 定批次与 node-status 的映射——「批间对表件=批次回执」语义为准，落法候技术定形。
- **minimal 类**: 「走树直执行」=commission 段单树直落（不拆多树）；「轻门」=**验收锚轻（单锚）而非治理门轻**——拾取三门与收口四件照走不减（底座零档差·§三 红线）。

## §三 · 验收锚分档（五件③·换壳不降锚红线照 AAT-04）

**红线先行**（AAT-04 裁留席条款照用）: 锚「有没有」（类型清单覆盖+完整性机械判）=机械面可入 OS；锚「严不严」（断言深浅/走查质量/负路径案强度）=手艺活留席永不入 OS——**查表绿≠验收严·严=席亲判**；换壳不降锚=段门判据不随壳变（12-08 联审②边界句正身）。

| 档 | 锚构成 | 说明 |
|---|---|---|
| ipd（全量档） | 十段段门锚全量（AAT-01 类型清单覆盖·段段过门）＋回归锚 | 锚最多——十段各有段门判据·R-b「直至全通过」以段门判据为准 |
| agile（批次档） | 每批验收锚（类型清单覆盖·批批过门）＋批间对表锚（批次回执件）＋终批收口锚（收口四件） | 锚中量——批内走查深度按批次风险席亲判（AAT-04） |
| minimal（单锚档） | 单条可核断言＋收口四件照走 | 锚最少——「轻」在锚数量与走查深度·不在收口件（四件不减） |

- 三档=AAT 模板三类锚深的分档实例化（AAT-03 模板豁免出口照用：minimal 单锚若不满足类型清单覆盖·走豁免出口留痕+owner 签——豁免≠跳过·是显式声明降覆盖）。
- 验收锚模板铸造照 CB4 契约件（acceptance-anchor-template.contract.json·AAT-01..04）——三档共用同一模板契约·分档=模板参数化非另立体系。

## §四 · 入口纪律（五件④·与「通用承接器」兼容并深化）

- **12-08 已立**: fade-008=通用任务承接器不绑 IPD；任何任务书可入·source 字段打标（IPD 源任务书带 stage 引用回流验门·非源任务书纯执行）——防「IPD 验门链」与「直挂执行链」混账。
- **本卷深化三条**:
  1. **双打标铸造纪律**: 任务书铸造（P 段）时 type+source 双显式——吃进来时就知道走什么壳过什么锚；缺任一=P 段 400 具名拒（落码后）。
  2. **一致性机械校验**: §一两条（ipd⇔ipd-case·direct∈{agile,minimal}）——承接器通用但**入口纪律机械可查**（查表面·非裁断面——裁留席照守）。
  3. **分叉承接真源位照旧**: 拆树多树并行·需求层问题回出 intelligence=fade-008 程序面职责（12-08 联审③·N2 契约真源位照守）——agile/minimal 类的「需求层问题」承接形=新任务书（§二回滑行）·ipd 类照回滑四型。
- **四面矩阵照守**: face ∈ {M-service, M-local, R-service, R-local} 与 type 无关（正交）——跨域件 supply-letter 五素信封照走。

## §五 · TriMem 首战承接形预注（五件⑤）

- **TriMem 现势锚**: 身份中枢 SSOT（auth/wallet 有代码·L5 数据审计层·module-cooperation-plan.md）·P0 已放行（6052eb1 起·CTO 裁卷 12-13·TOS 机 18715）——**已过 DISCOVERY→DESIGNING 阶段的应用模块·机制就位后首个实战候选（CEO 前令·BOD 派工件照录）**。
- **承接形预注**: TriMem 后续功能迭代任务书铸 **type=ipd·source=ipd-case**（全流程十段·段门全量档）——与「TriMem 跑全流程 IPD 最合适」令文一致；IPD 机制（ipd_case_engine·cases 状态机·FSD 收编方案 §一端点面）为其承载。
- **边界三条**: ①本卷预注=承接形方向注·**不点火零动工**——机制就位（CTO 技术定形→FSD 落码·TD-024 P2 后窗）后另呈 CEO 点火令；②首战具体功能范围**不在本卷定**——候点火令时按需求池/周评审批产件定（需求面纪律：无验证路径的需求不进需求池承诺）；③TriMem 功能面 PRD 归属=本席收口域·点火令前置件=需求说明书（IPD 唯一入口）。

## §六 · 衔接与候裁项

- **衔接链**（BOD 派工原文）: 本卷（CPO 主笔）→ CTO 技术定形（字段落合同/状态机分支/树协议衔接）→ FSD 落码（**候 TD-024 P2 后窗排程**——TD-024=两平面四域命名缺陷修复·现役命名勘正批 2026-12-15）。
- **候 CTO 定形清单**（产品面移交）: ①type/source 一致性校验的落码位与 400 具名拒文案；②agile「批次」与 node-status/tree 协议的映射（批次=node-status 批行?）；③三档锚的契约参数化落法（AAT 模板参数 vs 分档新契约件）；④legacy 零 type 件的读面标注形态；⑤批间对表件（批次回执）的存储落点（TOS fade008 状态根 or operating-records）。
- **产品面候裁项**: agile 类批间对表节律若后续要日历兜底（事件驱动为主·日历兜底可配）——候 COO 节律对表时合议；本卷先立事件驱动形。
- **不改动声明**: 本卷=产品定义·零施工零在役改动；PACE 现役端点/契约/收编方案零触。

## §七 · 风险与升级

1. **type 必填 vs 现役兼容的过渡缝隙**: 落码前铸造的任务书无 type=落码后读到 legacy——若落码窗内积压大量零 type charter，legacy 读面会噪声化。缓解：落码时点起新 charter 强制必填·存量一次性批量补标（候 CTO 定形窗一并出·不单开窗）。
2. **agile 类「敏捷」语义漂移风险**: CEO 授意转译「敏捷」——若后续有人按外部敏捷框架（sprint/retro 全套）解读即引入双词汇体系（12-08⑤ 已删类比·理由三条）。本卷口径=**agile 类=fade-008 的敏捷节奏外壳·自有语汇（批次/对表/验收）·零外部术语**——随 project.md R-f 照守。
3. **minimal 类被当「绕门通道」滥用风险**: 单锚档若被用于本该走 ipd/agile 的复杂任务=锚分档被滥用成降门后门。缓解：minimal 类铸造时 owner_seat 必签（铸造即担责）+**锚深浅留席亲判**（AAT-04——席签单锚=席认锚严足够）+薄任务书走 minimal 的判据候 CTO 定形落为机械提示（不机械拦——裁留席）。
4. **TriMem 点火令前置依赖**: 机制未就位前若 TriMem 功能需求先入池——入池照常（需求池四态裁）·但施工承诺不落（无机制承载）——需求池行标注「候 fade-008 三类机制就位」防排期空挂。

## §八 · 使用依据

- BOD 派工件（O3 批令·CEO 2026-12-15 22:10 批·口径原文照录勿改写）
- 12-08 四席联审卷: `2026-W50/trees/20261207-dem007-ipd-gate/cpo-ipd-fade008-review-20261208.md`（04ff849a4·五点明签）＋`cpo-ipd-fade008-review-2-20261208.md`（061401715）
- project.md v2.1.0（R-a..R-g 七条修订落正身·2026-12-08）
- FSD 收编方案卷: `2026-W51/fsd-ipd-fade-tos-integration-plan-20261215.md`（PACE 端点面·charter body 现形）
- 契约件: `TriCompany/src/os/contracts/` coding-shell.contract.json（CSH-01..06）/ acceptance-anchor-template.contract.json（AAT-01..04）/ stage-order.contract.json / entry-three-anchor-gate / closeout-check
- TriMem 现势: `2026-W50/trees/20261207-dem007-ipd-gate/cto-trimem-p0-release-kt2-verdict-20261213.md`＋`docs/execution/module-cooperation-plan.md`（L5 身份中枢）
- TD-024 现势: `2026-W51/bod-tos-r-chain-survey-20261214.md`（勘正批注·P2 后窗）＋`rdt-two-plane-four-domain-naming-defect-plan-20261215.md`

## §九 · CTO 定形五项产品面回签（2026-12-16 00:40·合议闭环）

- **定形卷**: `2026-W51/trees/20261216-o2-fade001-ignition-shaping/cto-o3-fade008-three-type-shaping-20261216.md`（7c61eb663·码面实勘 fade008-workflow.ts 494 行 dev 顶 42bfa58·createCharter 校验链 L159-230 现役拒形族）。
- **逐项核判（产品面·同向确认五项）**:
  - ①校验链四步+七种具名拒文案=createCharter 铸造段后插——**确认**（比本卷 §一更细：source 枚举校验独立/ipd 引用必带独立·照收）。
  - ②批次=字段级扩展零协议改（charter.batch+tree.batch·node-status 零改消费面自聚合）——**确认**（§二「批间对表件=批次回执」语义兼容·最小映射面稳妥·零 sprint 术语照守）。
  - ③AAT 模板参数化（anchor_depth 三档 full/batch/single·默认随 type 联动·**覆不机械拦**）——**确认**（默认安全+裁量留席两全·AAT-04 正形·零新契约件最简）。
  - ④读面标注形（type_status='legacy-untyped'·不改存量本体零写面风险·补标另案候值窗）——**确认**（比本卷 §七.1 缓解注更轻·零写面风险优选）。
  - ⑤批次回执=TOS fade008 状态根 batch-reports.jsonl（append-only·D-46 白名单投影·机制面状态件非经营记录两类不混）——**确认**（定性正确·GET 消费面可达）。
- **衔接注意项一条（非阻塞·非异见）**: source 从现役自由文本收紧为四枚举——落码后新 charter 铸造方（BOD/COS 直派链）source 须取枚举值（`ceo-order`/`week-review` 覆现用场景·自由文本习惯需迁移）——请 CTO/FSD 施工毕在铸造面提示文案带一句（400 拒文案 `charter_source_invalid:<值>` 已具名·够用；此处仅知悉面提示·零动作项）。
- **边界段核**: 零触现役底座+TriMem 不点火（候 CEO 点火令）+compat 零破坏+验收门（全案绿+零回归+tsc+STE+活体）——全照本卷 §二/§五/§一守·产品面认可。
- **合议结论**: 五项同向·零异见·合议闭环——FSD 施工可依（CEO 00:37 补令连跑·release 部署毕接续·本席零催窗）。

—— CPO 小乔（m-cpo·fade-008 三类任务书产品定义·零施工）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）·写前现查 2026-12-15T22:14:11+0800·§九 回签现查 2026-12-16T00:40:56+0800

## §十 · source 枚举扩展定形建议：增 `fade001-loop`（2026-12-16 07:51·O3 三线对位随批）

- **令源**: BOD 转知（CEO 07:50 勘正随批·CTO 勘正 v2 bf9f1b4e）——三线分工实战对位：**fade-001 进化线=agile**（进化意见书 1eb092e42 75 条·COS 汇总转形 agile 类任务书走 fade-008·不走 IPD 全流程）／TriMem 新功能线=ipd（候点火令）／minimal=快速修复。候一件：fade001-loop 产出的 agile 任务书 source 枚举值——现四枚举无一贴切，候本席与 CTO 定形（加枚举或映射现值）。
- **产品面判：加第五枚举 `fade001-loop`·不映射现值**。理由四条：
  1. **source 的存在意义=可溯源可回流验**（12-08 联审①立意）——fade-001 进化意见书是独立来源族（验门物=意见书卷·75 条）；映射现值=验门物错位（周评审批产锚/直派签锚都被混标失真）。
  2. **映射案逐一排除**: 映 `week-review`=进化意见书未走周评审四态裁·「周评审批产件」锚失真；映 `direct`=席间直派（须 owner_seat 签）语义报废·75 条批量转形全标直派=审计面混账；映 `ceo-order`=CEO 批的是机制非逐条任务书·错位。
  3. **常驻复用**: 三线对位后 fade-001 进化线=常驻 agile 线——每轮进化意见书转形都走此口·枚举值持续复用；一次性映射永久污染现值语义。
  4. **机械校验成本≈零**: 枚举集合扩一项·校验逻辑不变；新值无一致性绑定（ipd⇔ipd-case 与 direct∈{agile,minimal} 两条不涉）。
- **`fade001-loop` 约束建议（三条·候 CTO 定形裁量）**:
  1. **type 面自动闭环**: type=ipd+source=fade001-loop 已被现役一致性校验①拦（`type='ipd' 且 source≠'ipd-case'`→mismatch）——**进化线不走 IPD 由既有校验机械保证·零新增校验**；建议约束面=type ∈ {agile, minimal}（默认 agile·与三线对位对齐；快速修复小改条目可 minimal）。
  2. **转形对账锚（可选·零强制）**: 任务书可带意见书条目引用（如 suggestion_refs 可选字段）作 75 条→N 张任务书转形对账载体；若 CTO 判 batch/objective 自然承载足够·可不立新字段——裁量归技术形。
  3. **铸造方**: fade001-loop 类任务书铸造方=COS（汇总转形岗·BOD 勘正原文）——转形批次建议用 batch 字段挂意见书轮次（如批次名带轮次号）·候 COS 面习惯定。
- **零施工声明**: 本节=定形建议·零施工零在役改动；枚举扩项落码随 O3 施工窗（CTO 域）。
- **与 CTO 勘正 v2 会签对表（CPO 会签·adb36aff7）**: CTO 卷 `20261216-o2-fade001-ignition-shaping/cto-o2-feed-anchor-correction-20261216.md` L39 已提「加第五枚举 fade001-loop·映射任一=扭曲」——与本节判**完全同向**（论证同款·四枚举逐一排除）。CPO 会签=**CONFIRM**：①枚举名/语义/落位（TriCompany O3 落码小笔扩 SOURCE_ENUMS+测试案·随 TriRMC 返工窗并落）全照 CTO 正形；②type 面：正形=agile 照 CTO（L36）；本节「快速修复条目可 minimal」=变体建议候 CTO 落码裁量（若收紧只 agile 亦可——裁量归技术形·两形产品面均认可）；③对账锚：CTO L38 已留「fade-008 agile 任务书的源件引用锚」名位（候转形机制设计）——本节 suggestion_refs 建议=该名位的落法候选之一·落法候设计窗·零强制。**会签齐（本段+CTO L39 候签位）→枚举扩展落码解锁**。
