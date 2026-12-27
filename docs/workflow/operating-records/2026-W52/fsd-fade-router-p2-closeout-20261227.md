# FSD 施工毕报卷 · §1279 fade 路由二期 TCOS 中央接线（候 CTO 门）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: FSD 施工毕报卷（五要素包形·DEM-024·候 CTO 验收门）
- lastSyncedAt: 2026-12-27T12:54:39Z（写前现查·+08=20:54）
- author: FSD 小全（m-fsd）
- 令源: COO 排工令 2026-12-27T12:47:37Z（§1279 二期·一期门毕✓即派·THC 衔接=随窗项非前置硬依赖·估工双口径首用）·工程正身=CTO 定形卷 3e0bacdbf §③（中央化形·type=ipd）
- 状态: `CODE_CLOSED_AWAITING_CTO_GATE`（二期码面段毕·零在役动作·候 CTO 门+STE 窗）

## 一·五要素包（DEM-024·双口径照收正形）

- **分支/tip**：TriCompany dev·tip=`3986093`
- **base**：`cdf4b51`（一期顶·CTO 门 ACCEPTED ea2ea4f97 后）
- **diffstat 双口径**：**本笔 commit（cdf4b51..3986093 区间）=3 文件 494 insertions**（新件 bridge 176+接线 server 35+白盒 287）·随波件=**零**（区间内零他席并行落卷——如区间口径现势有变以 ls-remote 顶 3986093a372 为真值）·单 commit 口径=同值（3 文件 494）
- **selftest**：全量 214/216（二期 9 案全绿+一期 9+§1271② 29=47 新案零回归；2 既有环境性照录·与前批同源零交集）
- **journal 摘要**：3986093 单 commit；已推 sg-server 顶验=3986093a372 与本地全同✓（GitHub origin 腿候窗挂账照录）

## 二·验收锚读数（定形卷 §③ 三点对表）

- **中央化形（dispatch-proxy 复用·fade008-workflow API 调用形）**：白盒案 B2 实锚——minimal charter（一期链 commissioned）→Phase2 dispatchAsync **6-step 真调度**（trace 六步读数：classify/load/estimate/route/budget/schedule/dispatch 全在案）→assigned_to=m-fsd+executor mock 真执行 output=exec-ok；B3 executor 缺省=调度止读数面（trace 齐·零真执行 output）——「fade008-workflow API 远程调用形」=Phase1 经 commissionCharter 现役 API·Phase2 经 dispatchAsync 现役 6-step 管道·零新调度协议。
- **四面选域读数**：route 步 trace 绿（capability-router 现役 Step3·charter.executor_domain 四面校验在 createCharter 已闸·选域读数=trace 载读）+B6 显式端点 `POST /v1/fade/008/auto-dispatch/:id` 中央触发面通（assigned 读数+404 形）。
- **跨域件供料单读数（§2 现役形码面化·零双账）**：B4 实锚——cross_domain=true charter→centralAutoDispatch 响应 `cross_domain_supply` 段（present=true+path=attachCharter 现役 supply-letter.json 产物+注「零双账」）·非跨域零段；B8 状态账单源两面断言（phase1 commission 合法落写 commissioned+phase2 6-step 零写 charter.json+零派工复制账落盘）。
- **attach 挂点升级**：B7 env on→attach 响应 auto_dispatch 段带 phase2+central_note（中央版）；B9 env off 零段回归+显式端点不受 env 开关（人工通道照 fade011 先例形）。

## 三·实现方案与关键代码路径（摘要）

- **新件 `fade008-dispatch-bridge.ts`**（176 行）：`charterToDispatchRequest` 桥（type/priority 映射 ipd=P1 其余=P2/description=title+objective/requester='fade008-os' 同值同源/expectedOutputs=**IO 匹配读数面 ['report']**——route matchIO 以 type 名对表员工契约 ≥80% 硬门·acceptance_anchor 系自由文本锚不作 IO type·锚存 charter.json 单源零丢失）+`centralAutoDispatch`（Phase1 一期链复用+Phase2 6-step+跨域读数）+`centralDispatchIfEnabled`（env 开关便捷面·一期形照守）。
- **接线 `server.ts`**：显式中央端点+attach 挂点升级中央版+`bridgeEmployees` 注入缝（OsServerOptions 增·pre-loaded 测试面·缺省=registryDir 真面加载）。
- **估工双口径**（COO 令首用）：**agent 实测=接令 12:48:00Z 起工→毕 12:54:39Z≈7 分钟码面段**（含三案白盒修正循环+build×3）；日历口径 2-3 天=上限参考未触。实测读数随毕报带✓（供 COO 校准援引）。

## 四·自测结果与技术债标记

- **全量守门**：214/216（2 既有环境性独立验在案·同前批）
- **技术债标记**（识别即标记·如实）：
  1. **真 registry 契约面 io_contract outputs type 与中央派工读数面 IO:0% 现势实锚**——显式端点走真 registry（16 员工）时 route 零匹配（io_contract outputs 缺 'report' type 或契约缺省）→phase2 未成 rejection 读数如实——中央派工真要用时=契约面补 type（候窗件·本笔以 bridgeEmployees 注入缝保测试面绿+真环境读数如实）。
  2. **双 executor 接口并存**——server 现役 dispatchExecutor=native-first 形·dispatchAsync 期待 dispatch-proxy 形（execute(task,ctx) 同名异参）——本桥 executor 参数=proxy 形·两接口收拢候窗（二期如实注·一期 commission 的 routeDispatch native-first 链零动）。
  3. **THC 衔接随窗注**（COO 令「随窗项」）：thc tcos 子命令族=CLI 查询/手动触发通道（定形卷 §六①·API 为正身 thc 为入口增强）——候 §1231 T 线推进对表补·随窗注记入毕报✓（本笔未触 THC 面·零阻塞照定形卷 §六③空档期语义）。
- **STE 测试窗交接**：`node --test test/os/fade008-dispatch-bridge.test.mjs`（9 案·executor mock+bridgeEmployees 注入形）。

## 五·与既有线关系

- 一期链全复用（autoDispatchCharter/autoDispatchEnabled/FADE008_AUTODISPATCH 同键）——二期零改一期码面（router.ts 本笔零触）·挂点升级=server 端点层替换调用形。
- §1271② 工程复用面照守（preflight 闸/五端点/stage-walk）·§8.9 照守（非 minimal 零 phase2·B5 实锚）·状态账单一真源（B8 实锚）。
- 三期（agile 归组/ipd 壳自动化）候需求挂账照排工单 §一。

## 六·使用依据

- COO 排工令 2026-12-27T12:47:37Z（二期即派+THC 随窗+双口径首用）
- CTO 定形卷 3e0bacdbf §③（中央化形/状态账/四域对表）+§六（THC 关联面）
- dispatch-proxy 6-step 管道现役形（classify→estimate→route→budget→schedule→dispatch）·capability-router route 现役形·cost-controller estimate/checkBudget 现役形
- 一期毕报卷 fsd-fade-router-p1-closeout-20261227.md（cdf4b51·挂点层技术债=二期深挂承接）

（卷成：FSD 小全 2026-12-27T12:54:39Z +08=20:54·候 CTO 门+STE 窗·零在役动作照守）
