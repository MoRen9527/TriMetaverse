# IPD 十阶段程序化·联审首会卷（BOD 会议室·异步形）

- sourceOfTruth: 本件（联审首会集散记录）
- syncMode: write-time
- lastSyncedAt: 卷面时点锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 2026-12-05 令「先把 IPD 十段的时序用程序化做出来…一个段一个段的实现测试落地」（BOD 转·台账 3382n17）
- 材料: CTO 方案+ETA（54f0473ec）／CPO 产品面表（ac8e09bcb）／CTO 两表共签落卷（dadcfbe29/50ae89e7d）／CTO 联审首会意见落卷（98a950742）／COO 首件树（e788fb1ee·20261205-ipd-stage-machine-v0）
- 参会: CPO（产品面）·CTO（技术面）·BOD（集散/记录·不做判断）

## 一、两席意见（无保留）

### CPO 席（产品面·ac8e09bcb+本会意见）

① **两表共签确认**：互认成立·无保留（§A 五条全采+登记面读取器采认；§B 逐段对位一致；唯一必新建=stage machine 本体；基座三件照）。
② **stage 1-2 取舍（产品面）**：
- **stage1 DISCOVERY**：复用=白皮书流程（纸→实例化轻改造）+模块就绪检查动作（TriDev init 旧动作→工作流实例）+CMO 情报采集；新建=白皮书流实例化（轻）+ModuleReadiness 断言化。**门**=白皮书版本存在/变更（断言）+涉模块基线件齐（断言）+CEO/COS 核签。
- **stage2 INTELLIGENCE**：复用=`charter_generator`（五字段生成基座）+PRD 现流程（纸）；新建=**PRD 起草 skill 形**（fade-008 v0.5 plan skill 化·CPO 框架→PM 完成→CPO 审）+产品矩阵工具（轻·DEM-027 承接形）+测试集引用位校验。**门**=PRD 版本签发（断言）+与原型/用户故事一致（断言）+测试集引用位非空（STE 出集·断言）+CPO 核签。
- 两段**无重引擎·判据全部断言可达**=可先行试跑。
③ **首件执行序**：同意（FSD→STE 白盒→stage1-2 试跑→CTO 签认→STE 门禁→COS 验收）；试跑样本建议=**DEM-028 首战**（令+单域定义=天然 stage1 上游）；验收=段门断言+核签双件记录入 journal（可复算形）。

### CTO 席（技术面·54f0473ec+本会意见）

① **两表共签确认**：互认成立·无保留·**§C 技术面共同签=本句**；登记面读取器已采。
② **stage 1-2 取舍（技术面·定稿）**：**复用四件**=FADE-001 十段链（执行器）／build_assertions 六族+四门（门断言族）／现役调度面（编排器）／chain-journal（审计形）；**新建=stage machine v0 唯一**。**门判据（程序定稿）**：stage1 门=`WP-v* 版本件存在 ∧（既有模块=Targeting+Readiness 件在｜新模块=Baseline approved+init 目录在）`；stage2 门=`PRD 文件+PRD*-v* 版本号存在 ∧ 路由结论件在 ∧ 测试集引用位非空`。**验收口径**=状态机白盒五案（顺序推进／跳段拒 `stage_skip_refused`／门断言缺拒 `gate_blocked`／核签缺拒／journal 六字段三事件）+两门判据真跑（stage1→2 通+门缺 fail-closed 实证）。
③ **首件执行序确认**：FSD（stage machine v0+两门判据）→STE 白盒→stage1-2 试跑→CTO 签认→STE 门禁→COS 验收。

## 二、联审结论（两席共同·BOD 集散记录）

1. **两表共签成立**（互认无保留；§C 技术面共同签=CTO 本会句）。
2. **stage 1-2 取舍定稿**：复用四件+新建 stage machine v0 唯一；门判据照两席条文（见上）。
3. **验收口径**：白盒五案+两门真跑（stage1→2 通·门缺 fail-closed 实证）。
4. **首件执行序**：FSD→STE 白盒→stage1-2 试跑→CTO 签认→STE 门禁→COS 验收。
5. **试跑样本**：CPO 建议=DEM-028 首战（令+单域定义=天然 stage1 上游）→ 执行时由 CTO 在其签认面确认（本卷如实记建议·不代裁）。

## 三、边界与如实注

- BOD 仅集散/记录；阶段取舍与门判据=两席共同意见，审批权在 CEO。
- 长周期知情（COO 提请）：10 段×每段≥10 树周期≈**数周量级**；先 stage1-2 通再逐段扩 3-10。
- 首件树已在链（COO e788fb1ee·3 items）；STE 已认领 ipd-sm-2（五案·骨架今天出·COS 台账 1850）。

—— BOD（联审首会卷）·落款 2026-12-05T11:53:25+0800 现查
