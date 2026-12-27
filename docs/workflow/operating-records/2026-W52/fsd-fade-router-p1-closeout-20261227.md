# FSD 施工毕报卷 · §1279 fade 路由一期（打标器码面化+auto-dispatch·候 CTO 门）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: FSD 施工毕报卷（五要素包形·DEM-024 版本提审照走·候 CTO 验收门）
- lastSyncedAt: 2026-12-27T12:44:40Z（写前现查·+08=20:44）
- author: FSD 小全（m-fsd）
- 令源: COO 派工 2026-12-27T12:38:55Z（§1279·任务书=coo-fade-router-3phase-schedule-20261227.md 5154a0818·双联署齐 authorized=true·CEO 批 fdcdf9d71+COS f6562cf28）·工程正身=CTO 定形卷 3e0bacdbf（type=ipd·§①② 一期范围）
- 状态: `CODE_CLOSED_AWAITING_CTO_GATE`（一期码面段毕·零在役动作·候 CTO 门+STE 窗）

## 一·五要素包（DEM-024）

- **分支/tip**：TriCompany dev·tip=`cdf4b51`
- **base**：`2c3bcf2`（§1271② T4·上工程顶）
- **diffstat**：1 commit·588 insertions·5 文件（新件 router 148+router-core 95+白盒 285·接线 workflow 28/server 35）
- **selftest**：全量 205/207（一期 9 案全绿+前工程 29 案全绿=38 新案零回归；2 既有环境性照录·w2-ws-protocol=三批二抽包待改线/seat-registry=roster 数据面·与本笔 grep 交集=0）
- **journal 摘要**：cdf4b51 单 commit；验收锚两读数见 §二

## 二·验收锚读数（排工单 §三·「打标器码面化活体（打标实例+auto-dispatch 触发实证）」）

- **打标实例活体**：白盒案 R1 八面实证——道③ production 命中→ipd/道④ 跨模块→ipd/道① 三类闸（语义新增·依赖变更两案）→agile/道① 多条目→agile/道② 单条目+纯配置族→minimal/全零命中→none 留 COS 兜底/道② 反例零命中——逐道 hits 读数齐；R2 打标序四层（CEO 明示覆盖机械强判实证+初标层+机械层+COS 兜底层+域外忽略照序）；R3 createCharter 机械打标活体（无 type+signals→minimal+ledger `routing_classified` 事件留痕+ceo_type 覆盖+零标 400 `charter_type_required_unrouted`+现役 type 显式形零动）；R4 `POST /v1/fade/008/classify` 活体端点（type/source/machine.hits 四道读数·零状态副作用）。
- **auto-dispatch 触发实证**：白盒案 R5——minimal charter（机械打标创建）→preflight 全量跑→attach（env on）→响应 `auto_dispatch` 段 action=**dispatched**（dry_run.ok=true·blocked=[]·commission.ok=true）→stage-walk 状态账对表 **commissioned**（段 5 commission=在）。R7 预检拦面：零 preflight 直 attach→dry_run_blocked（blocked=['3']·零 commission 副作用）；R6 非 minimal skip（agile→归组半自动 skip·§8.9 人格面留席）；R8 auto-score 触发实证：echo 毕→响应 `auto_score` 段（exit 0/pass/total=100）+score.json 自动落卷；R9 env off 零行为回归（attach/echo 响应零 auto 段+零 score.json 落卷+打标器不受 env 开关）。

## 三·实现方案与关键代码路径（摘要）

- **新件 `fade008-router-core.ts`**（95 行·零依赖纯函数族）：机械闸四道 `machineGateClassify`（判定序=③④ 强判先→① 三类闸/多条目→② 快速道→none；逐道 hit 读数）+打标序四层 `applyTypePrecedence`——**拆零依赖 core 件防循环 import**（fade008-workflow 打标面 import core·router 面 import score-cli·score-cli import workflow·core 断环）。
- **新件 `fade008-router.ts`**（148 行）：`autoDispatchCharter`（minimal 型→stage-walk **dry-run 前四段预检**→绿→commissionCharter 自动·§1271② preflight 闸复用零新闸·非 minimal skip）+`autoScoreOnEcho`（echo 毕→runScore+persistScore 复用）+`FADE008_AUTODISPATCH` 开关（'1'/'true'/'yes'=on·缺省 **off** 现役零行为——兜底三律照守·部署面显式配置恒覆盖）。
- **接线**：`fade008-workflow.ts` createCharter 增量（type 缺+routing_signals 在→机械打标·ledger `routing_classified` 事件·现役 type 必填形向后兼容零动）；`server.ts` 三点（classify 活体端点+attach 挂 auto-dispatch+echo 挂 auto-score·env on 响应附段·off 零段）。
- **dry-run 判据勘定**（施工中发现并修正）：预检=**前四段绿**（触发/登记/Qualify preflight/铸造面）非全链——段 5+ 为 commission 本身要产出的段·判全链=死锁（attach 时点链未走必 partial）——定形卷 §②「dry-run 预检（绿）」语义=前置段绿·一期如实注。
- **打标序四层与 §11.4 对表**：CEO 明示=body.ceo_type＞初标=body.recommended_type＞机械闸=body.routing_signals 打标＞COS 兜底=400（现役拒形照守）——零新字段（type 三枚举沿用·同值同源律照守·防双字段漂移）。

## 四·自测结果与技术债标记

- **全量守门**：205/207（2 既有环境性独立验在案·同 §1271② 批注·零交集）
- **技术债标记**（识别即标记·如实）：
  1. **auto-dispatch 挂点=server.ts 端点层**——workflow 直调面（非 REST 消费）不触发 auto-dispatch/auto-score；二期 TCOS 中央接线深挂（定形卷 §③·挂点下沉至 workflow 层或 dispatch-proxy 面）候窗。
  2. **dry-run 预检=前四段判据**（非全链）——预检语义一期形；三期若需全链预检（echo 后复核面）另行定形。
  3. **signals 输入信任面**——routing_signals 由铸造面自报（非机械采集）：打标读数=信号面直判·信号造假面=铸造 owner 签担责（§11.4「锚深浅席亲判」同域·机械面不验信号真值——真值采集面候二期/三期）。
  4. **commissionCharter deps 形参面**——autoDispatchCharter 以 deps 注入 commissionCharter（防 router→workflow 循环 import·动态 import 双保险）——依赖注入形可测性优·二期中央接线时对表 dispatch-proxy 复用形收拢。
- **STE 测试窗交接**：`node --test test/os/fade008-router.test.mjs`（9 案·dist 面集成形）。

## 五·与既有线关系

- 与 §1271② 已毕工程衔接（定形卷 §② 三点）：preflight 闸复用（零新闸）✓/Score 五端点复用（echo 挂点增量）✓/stage-walk 读数面=预检消费面（现役零新件）✓。
- 与 CPO 章程修订对表（定形卷 §① 注）：字段=`type` 三枚举零新字段·读数=stage-walk（已毕）——两卷同源零冲突 ✓。
- 二期（TCOS 中央接线）候一期毕+THC 衔接窗·三期挂账候需求——本卷只涉一期。

## 六·使用依据

- 排工单 coo-fade-router-3phase-schedule-20261227.md（5154a0818·三期拆列+验收锚+授权段）
- CTO 定形卷 cto-fade008-routing-tcos-20261227.md（3e0bacdbf·§① 路由标字段+§② 自动触发+§③ 中央定形）
- fade-008 §11.1-§11.4（三类走线+机械闸四道+打标分层）· §8.9 边界 · §1271② 已毕工程（2c3bcf2 顶·ea2ea4f97 验收）

（卷成：FSD 小全 2026-12-27T12:44:40Z +08=20:44·候 CTO 门+STE 窗·零在役动作照守·挂账=GitHub origin 腿候窗照录）
