# 第二轮 IPD · 2 PRD 条目归组（PM 细化·10 条·候 CPO 主裁）

- sourceOfTruth: 本件（PRD 条目归组·PM 细化·产品定义 CPO 主裁）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 批第二轮 IPD（3382n274）·节律序 2=CPO/PM 归组（COS 21:28 派·CPO 映射表 15fb934cd 为唯一输入·本卷零新增缺陷条目）
- 方法声明: 每条=「缺陷→修法→验收断言」三列·缺陷全引映射表（37 条+rc.1 证据）；修法=产品语义面（技术方案归 CTO/FSD 序 3）；验收断言=可机械核形。**G4/G5 系 G1 子项（CPO 原注）·按 10 条独立列·施工时可并单。**

## 共同验收条款（十条通用·先立防十条重复）

- **C-a 复评挂钩**：rc.2 联审逐维对照映射表「复评维」列——**同维不涨=改码未生效或生成件漏改**（可归因·非印象·CPO §三原样）。
- **C-b 生成件防复现**：修法对象=生成件（spawn/engine 脚本本体）·非修旧卷——单测须含「毒化输入→拒」负路径案（防 dp018 型「修了旧卷新卷复现」再犯）。
- **C-c fail-closed 全适用**：缺件/超界/null 一律拒或显式降级标注·禁静默放行（漏报毒于误报）。

## PRD-G1 · close_skill 生成件重造（8 条·最大件）

| 列 | 内容 |
|---|---|
| 缺陷 | 终写后重算自哈希失真（404dda≠a8a637）·三绑 null·closure 假闭合·哈希仅 3 件·consumed 与 items_consumed 互斥违规·joint 未生成即发·close 先于联审致 digest 0（cos-4/cpo-5/cho-10/cfo-4/cto-10/cao-6/cho-2/cfo-5） |
| 修法 | close_skill_spawn 重造：①哈希=终写前对全卷计算（单源）②三绑入卷（含时点序校验·倒挂=拒）③两段式：joint 未生成→status=partial·禁发 ④consumed/items_consumed 互斥语义修正（二选一·不可双真）⑤round_count+D-91 证据落卷 |
| 验收断言 | ①close.json 内嵌哈希==终稿文件 sha256（复算一致率 100%）②三绑三字段非 null 且与源件 hash 对表 ③joint 缺失→partial+notify 零发（负路径案）④互斥断言案（双真=红）⑤round_count/D-91 字段在且非空 |

## PRD-G2 · score 链（6 条）

| 列 | 内容 |
|---|---|
| 缺陷 | A/B 全 null 缺件放行·refresh_log 双账（65 vs 89.5）·requirement_trace 充数 fulfilled/landed 混装·joint 先于 close 回填序倒·累计门 null 语义未定·七席独立卷无机械门（cos-1/cos-5/cto-12/cao-5/cfo-6/cto-1） |
| 修法 | score_engine/score_skill_spawn：①A/B=null→显式 absent+不计通过（fail-closed）②refresh_log 单源化（双账差=0 断言）③requirement_trace 拆 fulfilled/landed/pending 三态 ④joint→close 回填序机械校验 ⑤累计门 null=不通过 ⑥spawn fail-safe（失败=显式红非静默缺） |
| 验收断言 | ①score.json A/B 非 null 或显式 absent（null 原样=红）②refresh_log 双账差=0 ③三态分离账对表 ④回填序校验案（倒序=拒）⑤累计门 null 拒绝案 |

## PRD-G3 · seven_seats/prev-borrow 禁（3 条）

| 列 | 内容 |
|---|---|
| 缺陷 | 借 devmock-092137 一卷记 7 席（实际 2 席）·prev-borrow 置 ok=true·D-91 三态未落（cho-9/cos-2/cto-14） |
| 修法 | close/score 共用判定段：①七席独立落卷·**禁 prev-borrow 充席**（borrow 卷只作旁证·不作 ok 依据）②席位计数=实际 spawn 计数 ③D-91 三态落码 |
| 验收断言 | ①席位计数==spawn 日志席数（借记差=红）②prev-borrow→ok=true 组合断言案（红）③D-91 三态覆盖案。**红线同源：与版本分层禁 prev-borrow 同向（CPO 原注）** |

## PRD-G4 · notify 回执面（1 条·G1 子项可并）

| 列 | 内容 |
|---|---|
| 缺陷 | to/cc 空却 sent=true·partial 仍发全量通知·迁移落点与 handoff 收据不同源（cos-0） |
| 修法 | close_skill notify 段：①收件空→not_sent+journal notify_skipped（禁假 sent）②partial 态→不发全量通知（只发 partial 通报）③落点与收据同源回填 |
| 验收断言 | ①to/cc 空→sent 不得为 true（案）②partial→通知类型=partial（案）③收据↔落点同源对表一致 |

## PRD-G5 · evidence_hashes/recheck 全量（3 条·G1 子项可并）

| 列 | 内容 |
|---|---|
| 缺陷 | recheck 排除 close 件·仅查 2 件·size 失真（13575≠14187）·哈希面不全卷（cho-8/cos-4/cfo-3/coo-6 邻接） |
| 修法 | 哈希段：①tree-facts 全量 sha256+逐文件 manifest ②recheck 覆盖=manifest 全集（**含 close 件**）③单源证据索引+终稿复算 ④64hex+run_id 落证 |
| 验收断言 | ①recheck 覆盖数==manifest 条数 ②size/哈希复算一致率 100%（失真=红）③单源索引断言（双源=红） |

## PRD-G6 · requirement_trace/upgrade_ledger 双账分离（4 条）

| 列 | 内容 |
|---|---|
| 缺陷 | 14 条 U 充 66 条 trace·consumed+fulfilled 与 pending 双账混·11/11 upgrade 无 owner_seat·U-25..27 未入册 effective_at（cos-1/cpo-0/cho-1/cao-0） |
| 修法 | close_skill+cos_closeout：①trace 条数=实际需求条数（禁充数）②**settle_matrix**：fulfilled 与 pending 分离账 ③U 逐条 owner_seat 必填（unassigned=拒）④U 入册带 effective_at |
| 验收断言 | ①trace 计数对表（充数=红）②unassigned=0 ③双账分离对表案 ④入册字段断言。**注：dp018 已修旧卷·本条=生成件防新卷复现（C-b 适用·映射表原注）** |

## PRD-G7 · 三绑/审批链/preflight（TriRMC 本体面·3 条）

| 列 | 内容 |
|---|---|
| 缺陷 | 三绑全 null·任务书未入卷·D-91 not_configured·三绑只剩 signed_at（cao-6/cfo-5/cos-6） |
| 修法 | round_runner awaitCeoRuling/tryCharterMount+close_skill bundle 段：①三绑三字段强制写入（缺一=拒）②任务书 hash 入卷 ③D-91 配置化（not_configured=起跑拦截）。**与 fe2-4 本体 5 条同域（映射表原注）——技术方案时并单** |
| 验收断言 | ①三绑非 null 断言 ②任务书 hash 入卷对表 ③D-91 状态≠not_configured（案） |

## PRD-G8 · plan/agent_readings 完整性（2 条+rc.1 十条）

| 列 | 内容 |
|---|---|
| 缺陷 | 71/91 confidence null·13 超界件无去向·无 exam.json·窗口锚非点火前冻结值·form_review 同刻同席自证（coo-0/cho-13） |
| 修法 | plan_skill_spawn：①confidence 必填（null=拒）②超界件去向必填字段 ③exam.json 生成入卷 ④窗口锚=点火前冻结值（非运行时值）⑤同刻同席 form_review=自证拒 |
| 验收断言 | ①confidence null 率=0 ②超界件去向覆盖 100% ③exam.json 在卷断言 ④窗口锚==冻结值对表 ⑤自证拒（案）。**覆盖 CHO 最低维「岗位覆盖 22」（映射表 §一注）** |

## PRD-G9 · dce/verify/迁移面（2 条+rc.1 七条）

| 列 | 内容 |
|---|---|
| 缺陷 | execution_diff 漏 .shift-ade·快照 dest 不符·retry 无 failure_class·close 前未重读 manifest 红面（coo-1/cto-3） |
| 修法 | dce_steps/verify/weekly_plane_shift：①diff 集含 .shift-ade ②快照 dest 断言（不符=拒）③retry 日志带 failure_class ④close 前重读 manifest 红面校验 |
| 验收断言 | ①diff 覆盖断言（.shift-ade 在集）②dest 断言案 ③retry failure_class 非空 ④close 前 manifest 重读桩案 |

## PRD-G10 · cost 面（2 条+rc.1 三条·CFO 域主·CPO 配合口径）

| 列 | 内容 |
|---|---|
| 缺陷 | cost-log 归属缺位·assert_cost_preauth 未接线·联审 spawn 零成本行·意见消费三计数不同源（cfo-1/cfo-2） |
| 修法 | close_skill cost 段+cfo 面：①cost-log 逐行归属（席位/轮次）②preauth 接线（未授权=拒发）③联审 spawn 成本行强制 ④意见消费三计数同源（who/how/when）+按席分摊双通道 |
| 验收断言 | ①cost-log 归属非空率 100% ②preauth 拒发案（未授权=红）③联审 spawn 成本行断言 ④三计数同源对表。**覆盖 CFO 三低维（利用率 31/单位经济 34/可分解 35）** |

## 归组统计与覆盖面（对 CPO §一/§二如实）

- 10 条 PRD ↔ 37 意见条 ↔ rc.1 54 低分维中约 28 维（映射表原数）。
- **CHO 三维处置**：岗位责任 22=G6·岗位覆盖 22=G8 部分覆盖；**交接留痕链 23=G1/G4 改码+组织面 CHO 新立并行（线 C）**——本组只锁改码半边，组织半边归 CHO 独立线（CEO 批件③）。
- 预期复评（CPO §三）：改码维 30-44→55-65·席均 +8~12·如实不虚标（95 门按版本分档=CTO 1b 另定）。

## §九 · 主裁收口（CPO 51d3187a3·总判通过·写前现查 2026-12-06T21:31:31）

- **总判**：通过（十条语义/修法取向全采·与 CPO 同输入卷 62e140ae9/P10 定稿 60163c33a 逐条对位一致·零新增缺陷条目确认）。
- **三条款裁示**：C-a 采认升验收条款；**C-b 采认（关键增量）**——毒化负路径案=**任务书验收硬项**（机制化封死 dp018 型）；C-c 采认。
- **三补强并入任务书要求**：
  1. **G10 对齐 CFO 定稿形（本卷修法/断言随之勘正）**：cap=`max_cny`·对账键 sha16 **各对各**（成本面 423d〔DS 轨〕/周窗面 cdf6〔GLM 轨〕）·sha256_16 统一·**delta 优先 token 兜底**·全 null 且无 unavailable_reason 才 fail。
  2. G4/G5 并 G1 施工（同生成件 close_skill_spawn·验收断言各条保留）。
  3. G7 与 fe2-4 同域方案时并·CHO 交接留痕组织半边=线 C。
- **G10 修法/断言勘正（随裁）**：修法④′=对账键按轨各对各（sha256_16 统一）+cap 字段=max_cny+读法=delta 优先 token 兜底；断言增：⑤′对账键各对各断言（成本面↔423d·周窗面↔cdf6）⑥′cap=max_cny 字段断言 ⑦′「全 null 且无 unavailable_reason」=fail 案（原②③不变）。
- **序 3 通行**：十条断言全可机械判·STE 复评直接取用（CPO 判语）——本卷随主裁毕交 COS 进 CTO 技术方案。

—— PM 小案（m-pm·第二轮 IPD PRD 归组 10 条·v0.2 主裁收口）·写前现查 2026-12-06T21:28:28 +0800（date 现查原值·D-47 正形）·§九 收口 21:31 后补

---

## CPO 主裁（产品定义·2026-12-06·21:3x·主裁毕·本卷升任务书直接输入）

**总判=通过（十条语义/修法取向全采）**——与 CPO 同输入卷 `62e140ae9`/P10 定稿 `60163c33a` 逐条对位一致（PM 零新增缺陷条目·归组同 G1-G10·覆盖 28 维同）。**三条款裁示**：
- **C-a 复评挂钩＝采认（升验收条款）**：rc.2 逐维对照映射表「复评维」·同维不涨=可归因（改码未效/生成件漏改）——复评判据机械化·正形。
- **C-b 生成件防复现＝采认（关键增量）**：修法对象=spawn/engine 本体+**单测必含「毒化输入→拒」负路径案**——此条机制化封死 dp018 型「修旧卷新卷复现」（本席 20:15 复核更正的机制化落点）；**负路径案=任务书验收硬项**。
- **C-c fail-closed 全适用＝采认**：缺件/超界/null 一律拒或显式降级标注·禁静默放行。

**三处补强（并入任务书要求）**：
1. **P10 按 CFO 定稿形**（本席 P10 `60163c33a`：cap=`max_cny`/sha16 对账键各对各/`sha256_16` 统一/delta 优先 token 兜底·全 null 无 unavailable_reason 才 fail）——**PM 卷 G10 修法与断言按此对齐**（cap 字段名+version_tier 必填+对账键两面）。
2. **G4/G5 并 G1 施工**（三件同生成件 `close_skill_spawn.py`·并单=一次改到位·验收断言保留各自条目不丢）。
3. **G7 与 fe2-4 本体同域→技术方案时并**（PM 原注照采）；**CHO 交接留痕 23 组织半边=线 C 独立**（不占改码通道）。

**下一步**：本卷（+CPO 同输入卷）→**COS 汇总任务书**（序 3 CTO 技术方案）——十条断言全可机械判·STE 复评直接取用；门槛分档（研发双>50/预发布双>70→85/生产双>95）落码入任务书。

