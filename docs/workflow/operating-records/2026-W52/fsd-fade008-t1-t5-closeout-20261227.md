# FSD 施工毕报卷 · §1271② fade-008 规范化 T1-T5（十段矩阵复测读数·候 CTO 门）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: FSD 施工毕报卷（五要素包形·DEM-024 版本提审照走·候 CTO 验收门）
- lastSyncedAt: 2026-12-27T09:49:33Z（写前现查·+08=17:49）
- author: FSD 小全（m-fsd）
- 令源: §1271② COO 派工单 2026-12-27T09:31:24Z（双联署齐 authorized=true·任务书=cto-minimal-fade-shaping-20261227.md ee653ff92·D1 今晚起算·执行席形=FSD 施工+STE 测试窗+CTO 验收门）
- 状态: `CODE_CLOSED_AWAITING_CTO_GATE`（T1-T5 码面段全毕·零在役动作·候 CTO 门+STE 测试窗）

## 一·五要素包（DEM-024 版本提审形）

- **分支/tip**：TriCompany dev·tip=`2c3bcf2`（T4）
- **base**：`4ae2d79`（LP-01 判据 v2·开工前 dev 顶）
- **diffstat**：4 commit·2186 insertions·13 文件（六新件 src 3+test 4·fade008-workflow/server 接线 2·白盒 test 4 文件）
- **selftest**：全量 196/198（29 新案全绿=T1 11+T2 7+T3 8+T4 3；2 既有环境性照录·独立验非本线·见 §四）
- **journal 摘要**：本卷 §三 commit 链；交付回执键见 §二验收锚三读数

| commit | 件 | 内容 |
| --- | --- | --- |
| 5022087 | T1 段 1 preflight CLI 闸 | 六断言族+rc 语义表 0/2/3/4/5+双址告警+commission 强挂+REST+node-status 机器记（456 行新件） |
| 0854c28 | T2 段 7 Score CLI minimal | S1-S7 确定性检查 M 面简版（零 LLM）+路径分立三态+score.json 落卷（305 行新件） |
| d4c6d9e | T3 段 8 Score Skill minimal | 结构门+红灯不洗白+复核链三面+CLI（270 行新件） |
| 2c3bcf2 | T4 段序接线读数面 | stage-walk 十段逐段对接读数+REST（161 行新件） |

## 二·验收锚三读数（定形卷 §二 逐条对表）

- **T1 拦截实测一例（该不该跑断言触发→rc=3→双址告警达）**：白盒案 PF-1 实锚——ruling-required.json 在案+ceo-ruling.json 缺→exit_code=3+blocking-alert.jsonl **双址两行**（cos@/coo@·render_only 落痕形·webhook 配置则推腿）+preflight.json 落卷。commission 强挂面同证（PF-7：blocked charter→409 charter_preflight_blocked·拦截零副作用 tree-op 未写断言在）——CEO 12-21 问点「fade-008 没有 preflight 没挡住」缺口自此有闸。
- **T2 试点任务书一例跑分输出 score JSON**：白盒案 T2-1 实锚——create→attach→commission→echo 全链试点任务书→runScore exit 0·verdict pass·total_score=100（S1-S6 六检查全绿）→charterDir/score.json 落卷（score_version=1.0.0）+cost-log.jsonl 行（unavailable_reason=local-judgement 零 LLM 照 CFO2 形）。
- **T3 rubric 评分一例+复核链通**：白盒案 T3-1/T3-6 实锚——5 族 rubric（权重合计=100 结构门过）×readings→加权 total=91 正确；复核链三面通=评分（POST rubric-score）→复核记录（POST review·reviewer=m-cos·verdict=pass）→读回（GET review+listReviewRecords 双面断言）。红灯不洗白证=T3-3（C 族 red raw=90→cap79 裁剪·G 族 red raw=70→59）。
- **T4 minimal 任务书十段逐段对接读数**：白盒案 T4-1 实锚——全链 charter→stage-walk 11 行读数（十段+终态门）walk_verdict=full-chain·段名对表协议轨 spec §一·段 3/7/8 走 T1/T2/T3 机械产物对表（preflight 机器记行/score.json 在/review-record 1 行+ledger_closeout=pending-COS）。

## 三·实现方案与关键代码路径（摘要）

- **落点**：TriCompany/src/os/（M 面 fade-008 治理闭环机械域·与 fade008-workflow.ts 同域）——六新件+两接线。栈选型=TS（M 面现役域一致性·charter.json 状态账 loadCharter 直接复用）；参照形照搬=断言族 reading dict/rc 语义表/单份 JSON stdout/双址告警 never-raises/结构门/红灯上限映射逐件对 fade-001 参照正身（runtime/cognition/ 三件 728+292+195 行）。
- **关键路径**：
  - `fade008-preflight.ts`：checkWeekPlacement/FaceDomain/WorkspaceHygiene/CarrierAlive/RulingGate/Essentials 六断言族→runPreflight（优先级 rc3＞rc5＞rc4＞rc2＞rc0 照 R 面序）→notifyBlocking（blocking-alert.jsonl 每址一行=「达」的机械读数面+webhook 推腿+render_only 降级）→preflightGate（gateOnly 强挂纯判定）。
  - `fade008-workflow.ts` commissionCharter：校验后·tree-op 写前插 preflightGate 强挂（拦截零副作用）——闸位本义（CEO「没挡住」问点正答）。
  - `fade008-score-cli.ts`：s1LedgerChain/s2NodeCoverage/s3CloseoutQuartet/s4NoEmptyEvidence/s5LedgerUniqueness/s6LedgerCloseoutState 六检查（等权 100 制）+persistScore（score.json+cost-log 行）。
  - `fade008-score-rubric.ts`：validateRubric 结构门（八列/A-I/合计=100/唯一）→scoreRubric（加权 total+redlineCaps env 可覆 C=79/G=59 默认·红灯不洗白裁剪）→appendReviewRecord/listReviewRecords 复核链。
  - `fade008-stage-walk.ts`：stageWalk 十段+终态门 11 行读数（T5 合验消费面）。
  - server.ts 五端点：POST preflight/:id·POST score/:id·POST rubric-score/:id·POST+GET review/:id·GET stage-walk/:id（audit 落痕照现役形）。
- **同值同源守**：SEAT_RE 自 fade008-workflow 导出（零复制正则）；redlineCaps 跨栈（Python/TS）对表注改值两处联动（env 可覆·码内默认兜底三律照守）。

## 四·自测结果与技术债标记

- **全量守门**：196/198——**2 既有环境性独立验**（非转抄）：①w2-ws-protocol 协议镜像案 ENOENT `TriCode/src/r-ink-tui/acp/acp-client.ts`——P2.5 三批二 ACPR2 批准抽包迁 packages/acp-frame 后待改线案（候窗件族「acp-frame 包测试面补」在案·与本笔 grep 交集=0）；②seat-registry M1 案 ENOENT `D:\srv\fleet\...employee-roster.json`——roster 数据面本机未落位（机位数据面·与本笔零交集）。
- **技术债标记**（识别即标记·如实）：
  1. **T2 节点覆盖度 S2 对 T1 前存量 charter 无 preflight 行**——读数注记形（不硬拦·评分主体在 S1/S3/S4）·存量 charter 走一遍 preflight 即自愈·候窗批量补跑面。
  2. **红灯上限跨栈双源注**——fade-001 score_rubric.py REDLINE_CAPS 与 fade008-score-rubric.ts redlineCaps 两处常数（跨栈单点真源不可 import）·env 可覆位已留·改值须两处联动（码内同值同源对表注在两件头注）。
  3. **render_only 告警降级形**——webhook 未配置时「双址告警达」=落痕面（blocking-alert.jsonl 每址一行）非 SMTP/推腿达·部署面配 FADE008_PREFLIGHT_NOTIFY_TO+WEBHOOK 即升级为真推腿（零码面变更·env 注入即可）。
  4. **S1 段链判据对回退序（echo 先于 commission 注入）已拦**·对「attach 重复成功事件」由 S5 拦·对 deeper 异常谱（plan 缺失但 attach 在）S1 序比对自然红——已在跳态注入案覆盖·更深谱候 STE 测试窗扩展。
- **STE 测试窗交接**（COO 派工单「STE 测试窗随 T1 毕接」）：四白盒文件=TriCompany/test/os/fade008-{preflight,score-cli,score-rubric,stage-walk}.test.mjs（29 案·node --test 直跑·dist 面集成形）；跑法 `node --test test/os/fade008-*.test.mjs`。

## 五·十段矩阵复测读数（T5 合验面·候 CTO 门）

- **M 面 8/10→10/10 复测**：段 1 preflight 独立 CLI 闸=在案（5022087·六断言+rc 表+双址告警）；段 7 Score CLI=在案（0854c28·S1-S7 确定性检查）；段 8 Score Skill=在案（d4c6d9e·结构门+评分+复核链）；段序接线读数=在案（2c3bcf2·stage-walk full-chain 读数）。其余七段照现役（§1263 矩阵列「现役」面零动）。**复测结论：M 面十段齐·评分面+preflight 缺口补齐毕。**
- **IPD-minimal 6/10→10/10 对位**：minimal 走线=直接走 fade-008（§11.1）——stage-walk 读数面已承载 minimal 任务书十段逐段对接（T4-1 full-chain 实证）；IPD-minimal 规范化对位读数候 CTO 门裁（§11.4 机械闸四道对接读数已由 O3 type 校验+stage-walk 承载）。
- **约束照守自证**：不重构 fade-001 评分轨（零触 runtime/cognition/ 评分轨·参照照搬 M 面落形）✓；敏感面永不自动化 §8.9（复核裁决权留席 D-39·销账唯 COS·机械不代裁注记在 S6/段 9 读数）✓；DEM-027 并线件（CPO 裁 d64556b31）——node-status.jsonl 机器记=preflight+echo 双节点行已落形（weekDir 面·照现役 echo 形）✓·缺节点拒收口=closeoutCheck 现役形照守 ✓；BOD 机零污染（写面=本机 TriCompany 仓测试面 tmp 目录·零生产位污染）✓。

## 六·使用依据

- 任务书：cto-minimal-fade-shaping-20261227.md（ee653ff92·T1-T5 分解+验收锚+约束）
- 十段基线：cto-s1263-digital-currency-reeval-20261227.md（c431b264a·§B① 三列矩阵 M 面 8/10）
- 协议正身：TriMetaverse/docs/execution/fade-008-governance-loop.md（§12.1 段序表+如实注三条+§11.1/§11.4）
- 参照轨：TriCompany/runtime/cognition/{preflight,score_cli,score_rubric}.py（fade-001 实现正身·728/292/195 行）
- M 面现役域：TriCompany/src/os/{fade008-workflow,pickup-governance,server,workflow-config}.ts
- 毕报链：TriCompany dev 5022087→0854c28→d4c6d9e→2c3bcf2（四 commit 全 D-94 五步形·post-check 清）

（卷成：FSD 小全 2026-12-27T09:49:33Z +08=17:49·候 CTO 门+STE 测试窗·零在役动作照守）
