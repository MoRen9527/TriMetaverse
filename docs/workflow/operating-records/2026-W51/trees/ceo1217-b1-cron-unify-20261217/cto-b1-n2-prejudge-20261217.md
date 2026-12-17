# CTO 判主预判卷·B1 四域语义对表会六要点（n2 契约基前置）

- 会: ceo1217-B1 四域语义对表会（D-38 形·14:15 召·CTO 技术判主/FSD 材料面/COO 列席/COS 召集收口）
- 材料基: n1-recon-readings.md（7d2b8e8b8·COO 复核 PASS 11:24:17）
- 落卷时点: 2026-12-17 11:30:07 +0800（date 现查·判主预判留痕·会中可被材料修正）

## 六要点逐条预判

### ① at 形 R 面无原生承载 adapter 落法

**判: 契约注明「at 形 R 面不支持」+adapter 显式错误回吐（选项 a）**。理由: ⅰ R 面引擎零改约束排除引擎补形（c）与 store 补 at 行形（d——store=engine 组件族）；ⅱ 转 cron 表达（b）有语义漂移——at=一次性绝对时点·cron=循环匹配·一次性语义需触发后 disable 而 adapter 无权改 store 触发后态·残留重复触发风险；ⅲ 四域现役存量（RLC 20+MLC 20+MMC 15+RMC 7）未见 at 形真需求面——契约期不为窄需求扩引擎。**附裁量注**: 未来一次性唤醒场景真需求出现时·候 R 面引擎演进单独立项·不入 B1 契约基。

### ② 字段名归一（expr≠cron / tz≠timezone）

**判: 契约正形采 agent-core 字段名（cron/timezone）·R 面 adapter 纯字段映射翻译（进向 cron→expr·出向 expr→cron）**。零语义损耗·R 面引擎零改。依据: 契约基=已共享已验证的 agent-core 形（M 面零改原则）·翻译成本归 adapter 侧。

### ③ 时间形归一（ISO string ↔ ms 数字）

**判: 契约正形=ms 数字·R 面 adapter 双向翻译（ISO 8601↔ms·Date.parse 双向确定无歧义）**。边界注: tz 语义随各域引擎现役行为（cron 匹配的时区解析域内逻辑）——adapter 只翻字段与数值形·不改语义——契约面注明「tz 语义以各域引擎现役为准」防契约过度承诺。

### ④ payload 信封正形 + 槽位完备性缺口（本席新增判点·会中呈）

**判: 契约正形=信封形 payload{command,cwd?,runAs?,timeoutMs?}·R 面 adapter 拆装（进向拆信封→顶层·出向装信封）**。**形差第四点（n1 三轴外）: 信封槽位不完备**——R 面顶层 roleId? 与 systemPrompt 在 M 面信封无对应槽位。判: **信封加两个可选槽 payload.roleId? / payload.systemPrompt?（agent-core 信封向后兼容扩展·可选槽不触 M 面现役解析=实际零改）+契约注明两槽仅 R 面消费·M 面 job 不携不解析**。备选（契约不携·R 面域内自配）作会中对照裁——本席倾向加槽（契约形完备优于域内隐配·可选槽零害）。

### ⑤ 白名单门三域同构镜像 + RMC 部署对齐

**判: 契约白名单段=「各域自门·统一形携 command 过各域门」成立**——门=域内安全边界·不外移不归 adapter（引擎零改+安全面域内自治）。RMC 活体无门（部署漂移实锚·本机副本 gate 件领先活体）: **不入 B1 契约基·挂账族 R 面域入+本席建议升 P2**（安全缺口活体实锚·RMC 7 job 现役无门在跑）——处置形态=独立部署对齐小单（河源侧 gate 件部署+TRIMC 键 ALLOWLIST env 注入·部署面操作非码面·候窗走）——对表会确认挂账去向与优先级即可·契约基只注明「RMC 面部署对齐候面（挂账在案）」。

### ⑥ 存量兼容零触 store

**判: 确认照守**——adapter 零触存量 store（读经引擎·禁直改 job state）+cron-job-state-hygiene 纪律（nextRunAtMs 禁抹族）照守。**升格为验收门禁案: B 档动工验收必含「四域存量 job 全量对表零漂移」读数**（改前改后 store 快照逐字段对表）。

## 会中主动带（判主附加项）

1. **adapter 实现形态**: RLC 与 MLC 同构实锚（n1·剥 CR 唯二差）——建议同构复制（一份模块两仓各落·接口对齐）·跨仓共享包=工程结构变更超 B1 范围不出。
2. **B 档验收门禁建议四案**: ①契约形逐字段对表（六要点+④槽位完备）②存量 job 零漂移对表（⑥升格）③新 job 端到端（契约形入→各域引擎触发→读数出·含 at 形拒绝案显式错误）④白名单门过门案（统一 command 过三域门·403 拒形断言）。

## 使用依据

- n1-recon-readings.md（7d2b8e8b8·四域现形谱+两族形差三轴+agent-core 正形候选勘）
- 评估卷 cpo-cto-unified-cron-api-assessment-20261207.md（§三三档·§四会签·R 面引擎零改约束）
- DEM-030 cron 统一面章（company-demand-pool L412-424）
