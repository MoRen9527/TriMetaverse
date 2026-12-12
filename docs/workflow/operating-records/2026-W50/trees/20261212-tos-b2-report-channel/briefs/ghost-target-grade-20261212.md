# ghost target 观察项定级卷（BOD §三四四 随卷·STE 轻窗评估·只读面+探针复用·零施工·2026-12-12）

## 元信息头

> 版本: `v1.0.0`（盲区实锚复证+影响面评估+级次建议）
> version_approved_by: `STE 小柯（本件签发·定级评估主责）`
> cao_reviewed_by: 待核（COS 转呈 BOD·CTO 修复向裁决面）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261212-tos-b2-report-channel/briefs/ghost-target-grade-20261212.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-12T21:08:45+0800`（现查原值·D-47）

- 观察项正身=BOD 主测终判随卷（tree-op closeout_evidence·§三四四 7ef3bee65）：r-ghost-probe（不存在席）dispatch=**delivered_native**（daemon 收件不拒·escalated 只在 401/不可达触发）——探针件 b2-exit-probe-1797080640 停 parked 留 journal 作实证。
- 本卷=只读面+探针复用·零施工（复证驱动件=测试真源面 TC 仓）。

## §一 · 盲区实锚复证（独立验·第二方法）

- **复现驱动件**=`TriCompany/test/os/ste-ghost-target-probe.test.mjs`——**2/2 全绿**：
  - **案 1 复现**：r-ghost-probe（不存在席）dispatch（daemon 收件不拒真形 stub·BOD 实测形）→**delivered_native 复现**+journal 零 SEAT_NOT_FOUND 拒因+假 delivered 入库污染实证——**BOD 实测独立验成立**
  - **案 2 对照**：合法席 r-cos 同路径→delivered_bridge（direct COS 正形）——机理面=**席存在性校验缺位非路由缺位**（路由面正常工作）
- **源码面实锚**：`native-first-router.ts routeDispatch` 全形——席存在性校验零命中（只 target_seat 非空校验+DOMAIN_SEAT_MISMATCH 域一致校验+COS_HANDLE 域路由）——**任意名席照发照达**（域前缀合法即可过）。

## §二 · 影响面评估（假 delivered 污染路径·源码面读）

| 污染路径 | 机理 | 影响面 |
|---|---|---|
| 台账/journal 面 | ghost task 全链留痕（delivered_native→nudge_scheduled×N→escalated）——假投递计数入库 | **台账污染**（delivered 读数虚高·任务态失真） |
| 催办/监督链 | supervisor 对 accepted/in_progress/stalled 任务 heartbeatMs 超时→nudge stall→**nudge send 打 ghost 席（再假成功）**→escalateRounds 轮后 escalated | **监督轮空转+escalated 队列污染**（假 nudge 成功计数+人工介入面被无效件稀释） |
| 观测面 | seats/summary·healthz 读数被 ghost task 态污染 | **观测读数失真**（live/任务计数面） |
| 恢复面 | escalated=人工介入兜底（非死锁）——ghost task 终可 escalated/park 收口 | **有兜底**（污染可收口·非不可逆）——P1 非 P0 依据 |

## §三 · 级次建议

- **P0 判据对照**：安全面（鉴权绕过/越权写入）——**否**（B1 写入面统一鉴权已门·ghost 面为投递有效性面非权限面）。
- **P2 判据对照**：低概率/低影响——**否**（席名拼写错=常态误操作·每次触发即产生全链污染件；无自愈）。
- **P1 判据对照**：数据完整性/监督链污染+有兜底恢复面——**成立**——**定级建议=P1 确认**（BOD 预置 P1 候选照准）。

## §四 · 修复向建议（两向评估+第三向对照·裁决归 CTO）

| 向 | 形 | 优点 | 缺点/风险 | 建议 |
|---|---|---|---|---|
| **A·seat registry 校验拒** | dispatch 时查席存在性（四域席表）——不存在=SEAT_NOT_FOUND 拒（journal 零污染） | **最早拦截**（假 delivered 零产生·台账零污染） | **新席首投误拒风险**：daemon 收件即 spawn=新席合法流——registry 静态表会拒新席首投——**须配套白名单/首投注册面**；registry 数据源部署形（sg 在位·本机 dev 形 /srv/fleet 缺=W2 环境形已知） | **主向建议**（配首投注册面） |
| **B·escalated 路由** | ghost 席名 dispatch=直接 escalated 人工介入 | 实现轻（router 面改） | **escalated 队列污染前置化**（人工面被无效件稀释·与污染路径同形前移）+新席误判同风险 | 不建议单独采用 |
| **C·daemon 真值回执（对照项）** | TriRLC daemon 对不存在席显式回执（拒收形）→COS 回 native_failed→fallback——**真源面修复**（跨域施工·TriRLC 面） | 语义最正（源头真值） | 跨域施工（TriRMC/TriRLC daemon 形改动+灰度窗）——**BOD 两向之外的第三向** | 对照项录入·候 CTO 裁 |

- **综合建议**：**向 A 主修**（TOS 侧 registry 校验拒+首投注册面配套·防误拒）——**向 C 作跨域对照项**同呈（daemon 真值=语义最正但工程面重）——**向 B 不建议**（污染前移非消除）。
- 时点建议：候 B2 部署窗（J8）后下一施工批·与 T-14 TriRLC handler 接线挂账同窗评估（BOD 终判随卷挂账面）。

## §五 · 使用依据

- BOD 主测终判随卷=tree-op.json closeout_evidence（§三四四 7ef3bee65·探针件实证面）
- 复证驱动件=TC test/os/ste-ghost-target-probe.test.mjs（2/2·21:08:45+0800 现查）
- 源码面=native-first-router.ts routeDispatch 全形+task-supervisor.ts runOnce/nudge 链+task-lifecycle.ts 守卫面
- 本地 TC HEAD=a2675ef（B2 顶·W2/X4 实锚延续）

—— 小柯（STE·m-ste）·ghost target 定级卷·D-47 落款原值 2026-12-12T21:08:45+0800
