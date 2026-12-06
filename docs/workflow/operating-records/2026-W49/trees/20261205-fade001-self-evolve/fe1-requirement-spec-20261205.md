# fe-1 · fade-001 本体改造需求说明书（外部供·IPD 十段形·≢施工指令）

## 元信息头

> 版本: `v1.0.0`（需求说明书·fe-1 开卷）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（需求说明书）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/20261205-fade001-self-evolve/fe1-requirement-spec-20261205.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-05T19:29:53+0800`（现查原值）

- 树令源：COO 拆树 `20261205-fade001-self-evolve`（fe-1→fe-2→fe-3·CEO 改裁即刻）。
- 本文=**需求说明书形**（≡白皮书·非施工指令）——fe-2（fade-001 loop 内自改）的输入；**外部席只观察**（fe-2 执行面归 fade 本体·CEO 21:39 原则）。
- 依据：v0.2 正环（bigloop-joint-design-v02）·改造对象=**fade-001 本体**。

## §一 · 改造对象与目标

- **对象**：fade-001 本体（`TriRMC/src/fade001/`——round_runner/chain_runner 十段链 + loop 编排面）。
- **目标**（正环落地）：
  1. **loop 尾联审→任务书**（需求说明书形）产出链在（现有 7 席联审→COS 合并·debug 待 CEO 批——**保持不变**）。
  2. **任务书入 IPD**（白皮书位）→PRD→技术方案→**标准十段**（改造对象=本体的改动走 IPD 十段）。
  3. **IPD 收口→CEO 批→点火**（点火的是已进化 fade-001）。

## §二 · 要求（V1 范围·IPD 十段内实现）

1. **stage machine ↔ fade 接驳**（v0.2 五链）：stage advance→OS 派发→fade 十段→收口回执→advance（tj 联调形/OS executor 面为外部件·本体侧接驳点见 §三）。
0. **★119 项合并任务书（TC-20261201-002 形）=本体的「标准与优化意见」输入（fe-2 自改输入/验收标准）——CEO 点名③·强化**：119 项作为 fe-2 按标准自改 fade-001 本体的**输入/判据**；**「点火之后 119 首跑」提法废止**（不存在该环节）——正链=fe-1（119 为标准）→fe-2（按 119 自改）→fe-3 收口→CEO 批→点火（已进化 fade-001 起跑）。
2. **loop 内自挂任务书**（fe-2 核心·CEO 21:39）：fade-001 loop 自读任务书（需求说明书形）→自改其码（**禁他域代劳**·外部只观察）→自验→收口。
3. **证据回流不产意见**（进化环输出口唯一=验证证据·经回执三件）。

## §三 · 验收判据（机械可判）

1. stage machine 1-10 断言全过（现有 43/43 回归保持）。
2. 接驳真链路：dispatch→fade 起跑→close→回执→stage advance 闭环一次（tj/OS 面复用）。
3. loop 内自挂任务书证据：journal 面（任务书读取→改造→收口 链留痕）。
4. 收口卷齐（fe-3 面）。

## §四 · 边界（不改什么）

- **十段链结构不动**（chain_runner 实例调用·「不改链」）。
- 评分/联审语义不变；OS/派发件=外部（不在本体范围）；119=外部任务书（fe-2 输入）。
- **外部席只观察**（fe-2 执行时——不代笔/不代改）。

## §五 · 树链（CEO 2026-12-06 勘正·amendments 留痕·历史不回改）

- fe-1（本卷·需求说明书）→**fe-2（重定义：IPD 流程按需求说明书〔119=标准/优化意见〕施工改造 fade-001 本体——施工面=IPD 流程·fade-001=统一指挥控制+点火验证端·owner=COO 拆树）**→fe-3（收口·我验+COS 终验）。
- **旧形作废注**：旧「fe-2=fade loop 内自挂任务书自改代码」形（11-21 原则承录）**已废止**；任务书链条=7 席联审→合并任务书（119）→降级需求说明书（IPD 输入）→IPD 内 PRD/技术方案→**COS 汇总成任务书**（挂拆树→自动拾取→执行）。
- **叙事正形注（CEO 12-06·BOD n69/n70·此段统一口径）**：**不存在第二份需求说明书**（唯一=119 项改进意见形·IPD 入口）；**唯一任务书在 IPD 内**（INTELLIGENCE〔CPO 主导·PM 产 PRD〕→DESIGNING〔CTO 主导·FSD 产实施方案〕→资料齐 COS 汇总成任务书）。原「无第二来源」任务书表述（概念倒置）**作废**。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
