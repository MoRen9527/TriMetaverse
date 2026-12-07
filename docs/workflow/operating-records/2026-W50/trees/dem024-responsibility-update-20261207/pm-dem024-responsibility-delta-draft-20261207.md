# DEM-024 员工职责分工更新 · 增量条文草案（v0.1·PM 起草·候 CHO 五件套验收→CAO 入册）

- sourceOfTruth: 本件（职责增量草案；源件实改以验收后落盘为准）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 2026-12-01 22:10 令（版本治理四角色链·逐字见 `TriCompany/docs/workflow/version-governance.md`）；12-06 周评审裁 in-progress（`2026-W50/cos-demand-review-agenda-20261206.md` §二 #6）；池行 DEM-024（PM 版本管理+需求池治理/COS 收口/FSD 版本提审/CTO 审批合入）

## §一 · 范围与边界

- 范围：**五席**源件（PM/COS/FSD/CTO/CAO·`TriCompany/source-agents/<席>/agent-body.agent.md`）的**职责段+流程段**增量；发布拷贝 `.claude/agents/<席>.md` 由统一发布管线重渲，不手改。第五席=CAO（CPO 定·version-governance.md 三处依据：入册席载明／§六 CAO 检查／版本号批准权）。
- 边界：**岗位合同/身份契约本体不改**（照 CEO 令·仅职责描述补注）；制度条款本体不变（version-governance.md 为真源·本卷只做席面承接）；验收归 CHO 五件套、入册归 CAO、合入链技术形归 CTO。

## §二 · 逐席增量条文（草案）

### PM（product-manager）

- **核心职责新增第 6 条**：**版本管理（CEO 2026-12-01 22:10 令·本席主办）**——按任务书维度维护版本线索（一份任务书一条版本线索·可追溯）并监督生命周期（一任务一分支→验收收口→合回主线→分支退役；**合回来才算销账**）；版本监督读数与打回建议（分支存续／孤儿／收口／合回锚／退役／主线一致／五要素审包／基线时效）；fetch/push 源治理与对齐口径（sg bare=版本真源·GitHub=镜像；双方互斥新提交=分叉·停报不自动合并）；配置/工具改动走 SDE/CTO。制度真源=`TriCompany/docs/workflow/version-governance.md`。
- **核心职责新增第 7 条**：**需求池管理（CEO 2026-12-01 22:12 令·执行层日常管理）**——一周一池承续·收集/整理/去重/排序·入池索引维护；周评审发起（周六 agenda 含四态候选建议列→周日会前确认→漏开升级）；池健康不变量=每行「状态列非空」或「待审有排位」；结构/状态收口与四态终裁归 CPO/评审会。
- **权限边界·持有 增**：版本管理监督权（判据/读数/打回建议·**审批不在本席**）／需求池日常管理权。
- **权限边界·不持 增**：合入审批权（CTO）／分支施工执行（FSD 席）／版本真源配置修改（SDE/CTO 面）／池结构变更与状态收口（CPO）。

### COS（ceo-chief-of-staff）

- **核心职责新增第 9 条**：**任务与树收口（版本线同适用·CEO 2026-12-01 22:10 令）**——任何任务和树须经 COS 收口（启动与关闭均经 COS）；收口含合入证据核（五要素审包／门禁读数／合入 commit 锚）与树销账（销账附树指针）；版本合规核照 version-governance §六（CAO 检查口径）；链序=COS 收口（启）→PM 监督→FSD 提审→CTO 审批合入→COS 收口（关·销账）。

### FSD（full-stack-developer）

- **核心职责新增第 9 条**：**版本提审（CEO 2026-12-01 22:10 令）**——版本完成即按**五要素包**提审={分支／tip／base／diffstat／selftest／journal 摘要}；**禁直推 dev**（dp022 型特例须事后追认）；提审入口=COS 收口链+CTO 审批合入；被批复改=回炉照 D-94 提交形。
- **典型交付物 增**：分支合并请求包（五要素）。

### CTO（chief-technology-officer）

- **核心职责新增第 16 条**：**审批合入（CEO 2026-12-01 22:10 令·版本层 owner 注）**——审五要素包+门禁读数后执行合入（ff/merge/hotfix 例外留痕）；dev 转正批准；版本真源配置变更（fetch/push 源／remote 名）裁示并交 SDE 执行；**岗位合同本体不改、本条仅为职责描述补注**。

### CAO（chief-administrative-officer·第五席）

- **核心职责新增第 7 条**：**版本合规与版本号批准（version-governance.md §六）**——**COS 收口后须过 CAO 合规检查·不合规拒收**（检查=**门**非过场：三段式合规／段位语义正确／批准字段在位·三项缺任一即退）；docs 版本号批准：patch 级 CAO 批（`version_approved_by=cao`+批注+时间）、major/minor 查 CEO 章；机械检查**分设核**（`version_approved_by`／`cao_reviewed_by` 各盖各的·互不为充分条件）。

## §三 · 流程段统一增量（五席「受托与协作面」末条）

- **版本线协作**：制度真源=`TriCompany/docs/workflow/version-governance.md`；本席节点=【COS 收口／PM 监督／FSD 提审／CTO 审批合入／CAO 版本合规+版本号批准 按席填】；分支/提交操作照 D-94 提交形；**无 COS 收口=不在治理面**。

## §四 · 验收锚（A1-A6）

- **A1 五席源件新增条到位**：grep 断言关键词（版本管理+需求池管理／任务与树收口／版本提审／审批合入／版本合规检查+版本号批准）各在对应源件职责段。
- 条号对齐（CHO 实核）：PM 5→6/7·COS 8→9·FSD 8→9·CTO 15→16·CAO 6→7。
- **A2 流程段指针齐**：五席「受托与协作面」含 version-governance.md 引用+本席节点。
- **A3 发布拷贝一致**：统一发布管线重渲后 `.claude/agents/<席>.md` 对应段与源侧**零漂移**（diff 断言）。
- **A4 岗位合同本体零改**：diff 仅职责段/流程段（**负路径：合同/身份契约段变更=红**）。
- **A5 CAO 入册**：员工职责变更记录+必要 Registry 注（入册件留痕）。
- **A6 CHO 五件套验收**：验收件落卷（staffing governance 流程）。

## §五 · 待确认（W-a…W-d）

- **W-a 第五席归属·已闭**（CPO 定）：第五席=**CAO**（version-governance.md 三处依据：入册席载明／§六 CAO 检查／版本号批准权）；CHO/COO 不入五席（CHO=五件套验收流程操作者·COO 不涉）；本卷已补 CAO 增量条。
- **W-b 源件实改执行面·已闭**（CHO 定）：**CHO 统一落源件**（五席同批保段位一致·源侧真源维护归 CHO 域·先例 SDE 汇报线 TC@63b95c5）——时序=CHO 逐席誊写→席自段确认（PM/CAO 自确认·COS/FSD/CTO 转写无失真确认）→SDE 重渲→CHO 出 A3 零漂移+六环验收单（A6）→CAO 入册（A5）→生效。
- **W-c 发布管线执行人·已闭**（CHO 定）：重渲=SDE 面跑统一发布管线两段（support 面 `python -m runtime.cognition.employee_host_publish --employee <席|all>`；发布拷贝面 `python -m runtime.cognition.source_publish_check --check` 检出 out_of_sync 后 `--sync`·禁手改发布拷贝）；CHO 出 A3 diff 零漂移断言、CAO 只入册——三权分列；五席同批一次重渲（合攒批节奏）。
- **W-d 已闭**（CHO 裁）：池治理条同批入体（两职能同源 CEO 12-01 两令·不拆批）。

## §六 · 席面自确认（PM 段·落卷防暗签）

- 2026-12-07T16:16:33+0800（闸代填）：PM 段「**转写无失真自确认**」——源件 TriCompany dev `f1c5ed0` 核毕：3 处 hunk（职责 +6/+7／权限边界 持有/不持／独立段「版本线协作」）与草案 d9b9c5eee **语义零漂移**（格式微差=粗体挂条目名+括注 DEM-024）；A4 负路径核过（frontmatter/身份契约/决策三分法/行为护栏/页脚管线注记零改）；A2 适配（PM 源件无「受托与协作面」段→独立段承载）接受。回执已发 CHO（消费面=CHO 验收单）。

## §七 · 闭环记录（A1-A6 全绿·任务侧销项证据链）

- **链锚**：草案 `d9b9c5eee`（TMV）→源件落笔 `f1c5ed0`（TC·sg 顶 `d8fe853`）→A6 验收 APPROVE `1cdf67c3a`（TMV·sg 顶 `229d734ed` 已并入现顶 `e78954a2f`）→A5 入册 `cao-dem024-registration-20261207.md`（CAO）+ registry 注（TC `company-governance-state.md`「员工职责增量登记（DEM-024）」节）。
- **PM 侧抽样复核**（非全量复跑）：PM 席发布拷贝双面（`.claude/agents/product-manager.md`／`.github/agents/product-manager.agent.md`）特征关键词各命中 5，与 A3 断言方向一致；TC registry 注初核时为工作区 M 态，随后由 `9201441` 收口、入册件 `f6e3e3240` 在链——**A5 两笔已提交，DEM-024 生效**（registry 工作区已 clean）。
- **残余观察**（非本批）：①docs published-copy 同步窗 23 项 out_of_sync+5 门拦（CHO 单 §五1·fail-closed 零丢失）②「五要素包」标签实列六项（CHO 单 §五2·归一入 version-governance 修订窗）③三仓 remote 形（CHO 单 §五3·已送 SDE 对表）。
- **销项面**：任务侧本卷=证据链已备；**台账销账归 COS**、**池状态刷新归 CPO**；发布拷贝双面入库归发布窗（攒批节奏·工作区 M 态即宿主读取面）。

—— PM 小案（m-pm·DEM-024 职责增量草案 v0.1·周评审 #6 下一动作）·写前现查 2026-12-07T16:12:51+0800（闸代填·D-47 正形）·§六/§七 后补
