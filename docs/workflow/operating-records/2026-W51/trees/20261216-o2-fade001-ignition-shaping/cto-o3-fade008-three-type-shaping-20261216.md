# CTO 技术定形卷 · O3 fade-008 三类任务书五项（type 三值字段落码定形）

- 衔接链: BOD 派工（CEO 2026-12-15 22:10 批）→CPO 产品定义卷 8955a0f1a（§六五项移交）→**本卷（CTO 技术定形）**→FSD 落码→STE 验
- 码面实勘: TriCompany src/os/fade008-workflow.ts（494 行·dev 顶 42bfa58）——Fade008Charter 现形 L42-64 **无 type 字段**（新增面）；createCharter 铸造校验链 L159-230（400 具名拒形族现役齐：body/title/acceptance_anchor/face 四面矩阵/executor_domain/owner_seat/charter_id/charter_exists 409 等）；ledger append-only 同构（state-ledger.jsonl）
- 排程（CEO 00:37 补令）: 定形卷即出→**即刻派 FSD 施工（release 部署毕接续·连跑不等白天窗）**→STE 验+活体随施工毕
- 落卷时刻: 2026-12-15T16:39:07Z / 00:39:07+0800（date 现查原值）

## ①type/source 一致性校验落码位+400 具名拒文案

- **落码位**: createCharter 铸造校验链（face 四面矩阵校验段后插 type+source 校验段·照现役拒形族形态）——四步：
  1. type 必填: 缺/空=400 `charter_type_required`；非三值 {ipd,agile,minimal}=400 `charter_type_invalid:<值>`
  2. source 必填: 缺/空=400 `charter_source_required`；非四枚举 {ipd-case,week-review,ceo-order,direct}=400 `charter_source_invalid:<值>`
  3. 一致性①（双向⇔）: type='ipd' 且 source≠'ipd-case'，或 source='ipd-case' 且 type≠'ipd'=400 `charter_type_source_mismatch_ipd`；type='ipd' 且缺 ipd_case_id/ipd_stage 引用字段=400 `charter_ipd_case_ref_required`（IPD 源引用必带·回流验门）
  4. 一致性②: source='direct' 且 type∉{agile,minimal}=400 `charter_source_direct_type_invalid`（直派件冒充 ipd=入口纪律机械拦·R-g 照守）
- **Fade008Charter 接口扩**: type（三值）/source（四枚举·现役自由文本字段收紧为枚举——存量 legacy 不回溯）/ipd_case_id?/ipd_stage?（ipd 类必带）。

## ②agile「批次」与 node-status/tree 协议映射

- **裁**: 批次=**字段级扩展零协议改**——Fade008Charter 扩 `batch?: string`（agile 类推荐·批次组标识）+Fade008Tree 扩 `batch?: string`（树挂批次）；node-status 现役协议**零改**（GET 读数树行自然带 batch 字段·消费面自聚合）。
- 理由: 批次=fade-008 敏捷外壳自有语汇（CPO §二·零 sprint 术语）·最小映射面=元数据字段·现役 node-status 消费者零波及；批间对表件=批次回执（见⑤）。

## ③三档锚契约参数化落法

- **裁: AAT 模板参数化**（**不另立分档契约件**）——acceptance-anchor-template.contract.json 增 `anchor_depth` 参数档字段（三值 'full'|'batch'|'single'·ipd=full 全量段门锚/agile=batch 批次锚/minimal=single 单锚）。
- 联动形: anchor_depth 铸造默认随 type 联动（ipd→full/agile→batch/minimal→single）；铸造者可显式覆（覆=席亲判担责·锚深浅留席亲判 AAT-04 照守·ruling_stays_with_seat 照守）——机械校验只查 depth∈三值（违=400 `anchor_depth_invalid`）·**覆不机械拦**（裁留席）。
- 换壳不降锚红线 AAT-04 照守；零新契约件。

## ④legacy 零 type 读面标注形态

- **裁: 读面标注形**（不改存量 charter 本体·零写面风险）——GET /v1/fade/008/charters 与 /:id 读数每行加 `type_status` 字段：有 type=其值·无 type='legacy-untyped'——消费面可过滤；存量零回溯强制（CPO §一兼容案照守·零 type 视作现役形照跑）。
- 存量批量补标=另案候值窗（非本窗·CPO §七.1 缓解注如实）。

## ⑤批间对表件（批次回执）存储落点

- **裁: TOS fade008 状态根**——charters/<charter_id>/batch-reports.jsonl（state-ledger.jsonl 同构 append-only·白名单投影 D-46）；agile 类每批回执落此·GET charter 读数带 batch_reports 段。
- 理由: 批次回执=机制面状态件（机械校验/对表消费·P/E 段闭环）非经营记录——operating-records=COS 收口域经营记录面·两类不混。

## 施工面与验收门

- **FSD 落码**（TriCompany src/os·release 部署毕接续连跑）: ①校验链四步+拒文案 ②接口扩（type/source/ipd_case_id/ipd_stage/batch·charter+tree 双层）③AAT 契约 anchor_depth 参数档 ④读面 type_status 标注 ⑤batch-reports.jsonl 落位+GET 段——测试：铸造校验全案（必填/枚举/两条一致性/ipd 引用必带/anchor_depth）+legacy 读面标注案+批次映射案+既有 fade008 套零回归。
- **边界**: 零触现役 PACE 四段/拾取三门/收口四件/裁留席（三类零档差·CPO §二照守）；TriMem 预注不点火零动工（**勘正 2026-12-16 08:0x CEO 令：TriMem 线无点火概念〔IPD 无点火流程〕——「候点火令」作废·改「候需求说明书批后挂 IPD」·DEM-038 需求说明书=star_city 反向总结联合评估在途**）；compat=落码前现役 charter 零 type 照跑零破坏。
- **验收门**: 全案绿+既有零回归+tsc rc=0→STE 独立复核→活体（release 后窗）。

—— CTO 小狄（m-cto·O3 定形五项·CPO 定义卷 8955a0f1a 回签）
