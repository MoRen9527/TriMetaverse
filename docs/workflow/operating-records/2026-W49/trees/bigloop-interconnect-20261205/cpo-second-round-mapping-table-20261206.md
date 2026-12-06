# 第二轮 IPD · 1a 映射表（37 条可落码 × rc.1 54 低分维·三列：意见条→落点〔文件:模块〕→复评维）

- sourceOfTruth: 本件（映射表 v1·CEO 批三件 3382n274·第二轮 IPD 首件）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源：CEO 全批「第二轮 IPD：映射表先行→PRD 归组→方案→任务书→sg 施工→验证→CEO 批→rc.2 点火」；COS 排节律（07a22892c）；本件=1a（CPO 面）
- 方法：**三键映射**（意见条→生成件〔文件:模块〕→rc.1 低分维）；映射依据=fe2-2 §三 119 落点表（A 18/B 18/本体 5·共 41·其中可落码 37=去本体 5 已在 fe2-4+D 28 已铸）+rc.1 75 条新意见（R-HY `fade001-runs-fe2b/rc.1-ignite-20261206T095359Z` 本席亲读）+rc.1 32 维均分（程序复算·最低三维 CHO 22/22/23）
- 口径更正（承 20:15 答复）：A 类 18 条**非「修旧卷」**——标题全指生成机制缺陷·「历史卷不回改」系 fe2-2 落点理由；**A+B 36+本体邻接 1（cto-3 已入 P 段·此处 37=36+cos-1 需归组）=可落码真改进**

## §一 · 生成件归组总表（37 条→10 生成件→低分维）

| # | 生成件（落点·文件:模块） | 归组意见条（37） | rc.1 复现证据（75 条新意见同族） | 复评维（rc.1 低分维·均分） | 预期落点 |
|---|---|---|---|---|---|
| **G1** | **close_skill**（`TriCompany/runtime/cognition/close_skill_spawn.py`·close.json 生成） | cos-4（哈希仅 3 件·终写前算）／cpo-5（终写后重算自哈希·扩全卷）／cho-10（三绑与 false-pass 阻断）／cfo-4（两段式：joint 未生成即 partial 禁发）／cto-10（consumed 与 items_consumed 互斥）／cao-6（三绑入卷+时点倒挂）／cho-2（close 先于联审致 digest 0）／cfo-5（round_count+D-91 落证） | rc.1：cos-2/cos-5/cos-7（三绑全空·审批链误报）／coo-11/coo-16/coo-18/coo-20／cao-26/27/28／cho-54/56/58/62/66/67／cfo-72/73/75（**自哈希失真 404dda≠a8a637·三绑 null·closure 假闭合·prev-borrow**） | flow integrity 44／交接留痕 23／授权与批权合规 36／制度闭环度 36／恢复闭环率 36 | **改码（G1=最大生成件）** |
| **G2** | **score 链**（`score_engine.py`/`score_skill_spawn.py`·score.json/score-skill.json 生成） | cos-1（requirement_trace 充数·fulfilled 与 landed 分离）／cos-5（七席独立卷/分歧/回填机械门）／cto-12（joint 先于 close 回填 A/B）／cao-5（锚面板 A/B 双列）／cfo-6（累计门 null 语义+spawn fail-safe）／cto-1（双链归一·P 段已含） | rc.1：cos-3/cos-4（A/B 全 null·缺件放行）／coo-10/coo-14/coo-17／cao-22/25（refresh_log 双账 65 vs 89.5）／cpo-33/35/38／cho-64/65／cfo-74 | 评审机制完整性 33／review discipline 31／评审闭环与意见消化率 34／双形等值 40 | **改码** |
| **G3** | **seven_seats/prev-borrow**（close/score 共用判定·`close_skill_spawn.py`+`loop_joint_review_spawn.py`） | cho-9（七席独立落卷禁 prev-borrow）／cos-2（prev-borrow 置 ok=true）／cto-14（D-91 三态·P 段已含） | rc.1：cos-6／cao-23／cho-62/66／cfo-74（**借 devmock-092137 记 7 席·实际 2 席**） | review discipline 31／评审形有效性 40／评审机制完整性 33 | **改码（与版本分层红线同向：禁 prev-borrow）** |
| **G4** | **notify 回执面**（`close_skill_spawn.py` notify 段·notify_done.json） | cos-0（迁移落点与 handoff 收据同源回填） | rc.1：cos-1（to/cc 空却 sent）／coo-20／cpo-41／cho-60（**partial 仍发空收件**） | flow integrity 44／交接留痕链完整性 23 | 改码（G1 子项·可并 G1） |
| **G5** | **evidence_hashes/recheck**（`close_skill_spawn.py` 哈希段） | cho-8（tree-facts 全量 sha256+逐文件 manifest）／cos-4（哈希面扩全卷）／cfo-3（单源证据索引+终稿复算）／coo-6（64hex+run_id·邻接） | rc.1：cos-5/coo-15/16/cao-26/cho-56/63/cpo-36/37/cfo-73（**recheck 排除 close·仅查 2 件·size 13575≠14187**） | 留痕可审性 57／质量门与可追溯性 38 | 改码（G1 子项） |
| **G6** | **requirement_trace/upgrade_ledger**（`close_skill_spawn.py`+`cos_closeout.py`） | cos-1（14 条 U 充 66）／cpo-0（27/27 fulfilled 与 pending 分离·settle_matrix）／cho-1（U 逐条 owner_seat）／cao-0（U-25..27 入册 effective_at） | rc.1：cos-2/coo-11/cpo-31/39/cho-54/58（**consumed+fulfilled 与 pending 双账·11/11 unassigned**） | 岗位责任归属清晰度 22／恢复闭环率 36 | 改码（**注：dp018 已修旧卷·须改生成件防新卷复现**） |
| **G7** | **三绑/审批链/preflight**（`round_runner.ts` awaitCeoRuling/tryCharterMount+`close_skill_spawn.py` bundle 段） | cao-6（三绑入卷）／cfo-5（round_count+D-91）／cos-6（三绑只剩 signed_at） | rc.1：cos-7/coo-19/cpo-40/75/cho-59/60/67（**三绑全 null·任务书未入卷·D-91 not_configured**） | 授权与批权合规 36／门禁卫生 40 | 改码（**TriRMC 本体面·与 fe2-4 本体 5 条同域**） |
| **G8** | **plan/agent_readings**（`plan_skill_spawn.py`·plan.json 生成） | coo-0（窗口锚改点火前冻结值）／cho-13（form_review 同刻同席自证·D 类邻接） | rc.1：coo-9/13/cpo-30/32/34/cho-53/55/57/59/61（**71/91 confidence null·13 超界件无去向·无 exam.json**） | 需求承载完整性 35／产品语义可判性 36／岗位覆盖与负载合理性 22 | 改码 |
| **G9** | **dce/verify/迁移面**（`dce_steps.py`/`verify`/`weekly_plane_shift.py`） | coo-1（close 前重读 manifest 红面）／cto-3（chain-journal 审批事件·P 段已含） | rc.1：coo-12/13/cto-42/43/44/47/49（**execution_diff 漏 .shift-ade·快照 dest 不符·retry 无 failure_class**） | 迁移停机窗 60／交付路径与门禁完整性 52／技术风险与可回滚性 44 | 改码（邻接本体面） |
| **G10** | **cost 面**（`close_skill_spawn.py` cost 段+cfo 面） | cfo-1（单位经济双通道+按席分摊）／cfo-2（意见消费三计数同源+who/how/when） | rc.1：cfo-69/70/71（**cost-log 归属缺位·assert_cost_preauth 未接线·联审 spawn 无成本行**） | 成本产出利用率 31／单位经济可算性 34／成本读数可分解性 35 | 改码（CFO 域主·CPO 配合口径） |

**归组统计**：37 条→**10 生成件**（G1-G10）→覆盖 rc.1 54 低分维中约 **28 维**（上表逐行）；**CHO 三最低维中「岗位覆盖 22」由 G8 部分覆盖**（plan agent_readings）·**「岗位责任归属 22」由 G6 覆盖**（owner_seat 落点）——**修正前判「CHO 三维无覆盖须新立」**：三维中两维有生成件落点（G6/G8）·**仅「交接留痕链完整性 23」须与 G1/G4 联合+组织面补**（半改码半组织题）。

## §二 · 无意见覆盖/须新立的低分维（如实列）

| 低分维 | 均分 | 判 | 处置 |
|---|---|---|---|
| 交接留痕链完整性（CHO） | 23 | **半覆盖**（G1/G4 改码补机械留痕·「链完整性」组织面须 CHO 新立） | 改码+CHO 并行线 |
| 岗位覆盖与负载合理性（CHO） | 22 | **部分覆盖**（G8 plan 读数·「负载合理性」=组织题） | G8 改码+CHO 排期 |
| 评审闭环与意见消化率（16 席共评） | 34 | **机制覆盖**（G2+映射表本身=意见→落点→复评三列·即闭环件） | G2 改码+本表常态化 |
| 制度闭环度（CAO） | 36 | D 类 28 条已铸=消化中·无改码落点 | CAO 面·非本轮 |
| 效力边界诚实度（STE 9） | 52 | 非低分·不列 | — |

## §三 · 复评维预期（给 2 PRD 归组用·承 20:15 答复）

- 改码后预期上涨维（生成机制类·约 28 维）：30-44 区间→**55-65**；席均 **+8~12**；**如实**：95 门仍远·CHO 组织题维（负载合理性/链完整性组织面）不动·C 能力 50 维不在本表。
- **复评判据**：rc.2 联审须逐维对照本表「复评维」列——**同维不涨=改码未生效或另有生成件漏改**（可归因·非印象）。

## §四 · 下一节点

→ **2 PRD 条目归组**（COS 派·PM 协）：按 G1-G10 十生成件→**10 条 PRD 条目**（每条「缺陷→修法→验收断言」三列·归组意见条全列）→CTO 方案→COS 任务书→sg 施工。

—— CPO 小乔（m-cpo·1a 映射表）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
