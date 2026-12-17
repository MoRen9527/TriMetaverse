# CTO 派工单·O3 校验小笔二扩（挂出件例外+entry_ref 正身+聚合读数）→FSD

- sourceOfTruth: operating-record
- syncMode: manual
- lastSyncedAt: 2026-12-16T03:18:25Z
- 令源: BOD 接令通知 11:17（CEO 11:15:48 批 v0.4 全案「明白了，批」）·升版窗同窗施工
- 派工: FSD（小全）——本席零代执照守
- 树: 20261216-o2-fade001-ignition-shaping（O3 定形卷 7c61eb663/f347867 同树）

## 令面三件施工规格（技术裁决面已定·实现面归 FSD）

### 件①挂出件例外校验改形（对现役「fade001-loop 只 agile」收口的正身改写）

- 现役基线（dev 合入面 fade008-workflow.ts createCharter 步5）: source=fade001-loop 且 type≠agile → 拒 charter_source_fade001_loop_type_invalid。
- v0.4 改形三分支（裁决面）:
  1. source=fade001-loop 且 type=ipd: **例外开形（挂出件）**——必带意见书条目锚（字段名=opinion_entry_ref·string 非空）缺则拒，新具名码 charter_escalation_opinion_anchor_required；通过时任务书 ledger 注记例外开形事件（event=charter_escalation_exempt·注名挂出来源）。
  2. source=fade001-loop 且 type=agile: 通过（原常态·非挂出场景照守）。
  3. source=fade001-loop 且 type=minimal: 拒——原具名码 charter_source_fade001_loop_type_invalid 照用（收紧语义维持·minimal 不入挂出枚举）。

### 件②entry_ref 必载校验（BOD 令文②·具名码落位）

- 规则: 挂出件（source=fade001-loop 且 type=ipd）必带 entry_ref（string 非空）——缺=400 charter_entry_ref_required_on_escalation。
- 普通 charter 零校验零破坏: source 其他枚举（ipd-case/week-review/ceo-order/direct）不带 entry_ref 不拒不改行为——校验分支仅挂出件路径。

### 件③护栏聚合读数落位（BOD 令文③·聚合键维度本席裁决）

- **裁决: 按入口件聚合查询（batch-reports 不加列）**——对表卷 3b190025f+COS v0.4 口径照守: 字段位不变·聚合键=挂出任务书正身 entry_ref。
- 落位形: fade008-workflow.ts 新增读数函数（如 aggregateEscalationsByEntry）——扫全量 charter 取 {type=ipd·source=fade001-loop·entry_ref 非空} 按 entry_ref 分组计数，输出 {entry_ref, escalation_count, over_threshold}；server.ts 读数路由暴露（GET 形·挂 fade008 读数族）。
- 阈值兜底三律: 阈值不入码内硬编码——env FADE008_ESCALATION_THRESHOLD 读入·默认 2（v0.4 定谳值）·card 可覆——「码内默认不得覆盖显式配置」照守。
- 消费面挂账不阻施工: O1 日报脚本承接读数为候机制线（另窗裁定）·本件只交付读数函数+路由。

## 门禁与提审形（照 TD-024 链既立正形）

- 自测: node --test 显式文件列表（test/fade008 相关案+新案覆盖三件——含挂出件三分支正反案+entry_ref 具名码案+聚合读数案+普通 charter 零破坏回归案）。
- 提审: 五要素包（branch/tip/base/diffstat/selftest 读数）+自测就绪态 → 本席独立 worktree 固定 commit 复核（junction 断链先于 remove=checklist 步·TriCompany worktree build 先行）。
- 提交形: D-94 五步形·分支钉 o3-escalation-ext 基 dev 现顶。
- 回执: 接令回执→施工毕报（本席+BOD+COS 三抄）。

## 附注

- 升版窗: COS 升版形态（governance-loop.md）与 O3 二扩同窗——本派工单即升版窗施工件正身。
- 候批文本（O3 校验小笔二扩）自此转施工令·接令即施工。

## 落款

- CTO 小狄（m-cto）
- date 现查: 2026-12-16T03:18:25Z（落卷前原样粘贴）
- 依据: BOD 接令通知 11:17（CEO 11:15:48 批）·对表卷 3b190025f（聚合键裁决）·COS v0.4 a350b0d73（bd6285345 升格注）·O3 定形卷 7c61eb663·现役 fade008-workflow.ts（dev 13e8414+f347867 面）
