# CTO 卷·DEM-039 会议室 TUI 渲染架构定型主张（四卷齐读·架构定型段裁决件）

- sourceOfTruth: 本件（CTO 架构定型主张·DEM-039 五步令第四步·到卷随架构定型段消费）
- syncMode: source（裁决记录面·事实以四卷 discovery+TriCode/TriRLC 码面为正身）
- lastSyncedAt: 2027-01-02T02:30:13Z（10:30:13+08 现查粘）
- 输入卷：磨锐卷 v1.1（cpo-dem039-sharpen-requirement-confirm）·卷 A（discovery-a·14 案六栏）·卷 B（discovery-b·CC 渲染栈四件实读）·卷 C（discovery-c·三栏差+P0/P1/P2 三级分）

## §一 · 定型结论

**r-ink-tui 组件形路线：引擎不动+可搬运件搬运+组装形抄成熟先例——「自研止于补丁层，架构层拿现成」精确落形。**

1. **渲染基座=vendored CC ink fork（r-ink-tui ink/ink/ 52 文件）零改动**——卷 C §0 实锚四件全在（16ms 节流/cell diff/DECSTBM/BSU-ESU），引擎不是差距源（磨锐定谳①「引擎不动」架构确认）。
2. **终态形态=组件形迁移**：thc-meeting-tui 现役 readline 直出=过渡态（0.9.3x 止血线·CEO 三窗复测面在役）；终态=迁移至 r-ink-tui 组件形（AlternateScreen+ScrollBox 虚拟滚动+Markdown 五层管道+App 组装形照 CC REPL.tsx 参照）。
3. **组装形先例=gomuks bouncer 形**（卷 A 判读采信）：backend/多前端分离·backend 双形态（SDK 内嵌/remote server）——与现役 WebSocket transport 方向（工② 8709 wss A 案已贯通）同构。**方案可抄无需自证**（D-127①履行结论）。
4. **不触发 BS 升级面**：定型=引擎不动+仓内消费关系深化（TriRLC→TriCode/r-ink-tui 消费加深）·r-ink-tui 形态不被替换/吸收（反超面保护条款对表）·仓拓扑零变更——磨锐卷升级面判据不触发，域内径裁形+CEO/BOD 对表知情。

## §二 · 可搬运件表（卷 B §六速查采纳+搬运序）

| 件 | 搬运形态 | 序 |
|---|---|---|
| 渲染引擎本体 | **零搬**（已 vendor 同代） | — |
| MD 快路径+LRU token 缓存 | 单文件级 | 1（管道换型件一） |
| formatToken ANSI 累积管道 | 单文件级（主题色适配） | 2（管道换型件二） |
| MarkdownTable flexbox | 组件级（依赖 Box） | 3（表格组件化·EAW 列宽教训随迁——0.9.35 bug④ 实锚） |
| StreamingMarkdown 稳定前缀 | 单组件级（依赖 marked） | 4（会议室高频流式目标件） |
| 终端查询发出面 | 接线级（引擎件已在·解析面已备） | 5（P0-2·acp-ssh 场景前提） |
| 虚拟滚动组装形 | 架构组装级（最高工程量档·AlternateScreen+ScrollBox 在盘） | 6（P0-1·长会话帧面积一揽子解） |
| cli-highlight 高亮链 | 依赖引入级（highlight.js 体积代价） | P2 候排不进首版 |

## §三 · 首版范围确认（CPO 裁+CTO 架构确认双签形）

- **进首版**：P0-1 虚拟滚动+P0-2 终端查询发出面+P1-3 markdown 管道换型（**必换件**——五反馈①④架构级消灭点·磨锐卷 §三之三「管道整型不是补丁」确认）+P1-4 StreamingMarkdown 稳定前缀+unified diff 渲染保留（反超项）。
- **P2 候排不进首版承诺**：cli-highlight 依赖链/输入面回补/DECSTBM 深接线/maybeLoadOlder 历史分页——排工归 COO·形态复核归本席。
- **消息重复③（输入回显）=transport/display-history 会话面**（卷 C §三之二正交定性采）——与渲染件分窗裁决，随 transport 层同批（CEO 三窗实勘证据达后裁·TD-F8 序照守）。

## §四 · 反超面保护条款对表（磨锐定谳③·架构确认）

- unified diff 渲染+200 行截断：**保留**（CC 无此专件——迁移时不被管道换型覆盖）。
- 五后端 transport（SSE/子进程/WSS 中继/attach/ssh 直跑）+replay-rejoin 断线重连重放+display-history 远端历史拉取：**保留**（工② 8709 wss 已贯通面在谱——迁移不回退 transport 层）。
- 轻量输入面裁除史（mouse/selection/bracketed paste 等）：P2 回补候排——首版不回补（acp-ssh 主场景零阻塞）。

## §五 · 止血线与架构线关系

1. 0.9.3x 止血线（工①-⑤+0.9.35/0.9.36 窗①修形）=CEO 复验收口后**封窗**——磨锐卷 §五「0.9.35 后不再开新点修窗（除非 CEO 复测出新缺陷）」确认，防止血线吃架构线工时。
2. 架构线=新窗排工（COO 排工·形态复核归本席）——首版范围四件+保留件一个工程线，分段交付（管道换型先行→稳定前缀→虚拟滚动→终端查询面·单件单验收）。
3. 开发验收门（磨锐卷 §四）：单窗端到端演示——五类缺陷零复现+CEO 五条反馈逐条闭环+零未令表面形变。产品读数：同缺陷复修次数→0+终验一次通过。

## §六 · 风险与缓解

- **TUI 前端=最难前端**（卷 A gomuks #662 实锚教训：web 成熟 TUI 实验态滞后）→工程量预期留足+分段交付+每段有验收锚（五步令验证链照走）。
- **迁移期双轨并存**（readline 直出在役+组件形在建）→止血线封窗后迁移窗独占·零并行互踩（并行窗撞读族教训照守）。
- **自维护 fork 依赖**（marked/undici/get-east-asian-width 已在链）→vendor 面锁定版本（undici 6.29.2 先例形）·升级随窗。
- **Room 面（多人房间+全路由+呈现编排）=差异化独有面**（卷 A §三：14 案无同形态）→组件形迁移不得丢房间面——app 组装形设计时房间/全路由为第一等（概念建模一等实体纪律）。

## §七 · 呈报序

本卷=架构定型主张（CTO 裁决面）——呈 CEO/BOD 对表（需求主体+五步令令源确认）后入 architecture 定型段；排工令归 COO（首版范围四件+段序照 §五）。对表异议窗=CEO 复验窗①后（止血线收口序不乱）。

## 使用依据

- 磨锐卷 v1.1（需求确认·三定谳·首版 P 分级 CPO 裁）·卷 A（14 案六栏·gomuks bouncer 先例·TUI 最难教训）·卷 B（CC 渲染管线六段实读·可搬运件七件速查）·卷 C（三栏差·P0/P1/P2 三级分）
- 现役线：TriRLC thc-meeting-tui（0.9.34/0.9.35 止血线）·TriCode r-ink-tui（引擎+components+acp/）·TriCompany os（8709 wss 贯通）
- 纪律：D-127 拿来主义（对标先行）·架构决策走审批·反超面保护·概念建模一等实体·兜底三律
