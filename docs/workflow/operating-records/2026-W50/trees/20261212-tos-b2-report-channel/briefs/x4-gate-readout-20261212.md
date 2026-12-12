# X4 门禁读数卷（TOS B2 上报通道·STE 主刀·独立重测+第二方法交叉验证·2026-12-12）

## 元信息头

> 版本: `v1.0.0`（X4 门禁全量读数·B2 验收锚逐项判定）
> version_approved_by: `STE 小柯（本件签发·X4 门禁主责）`
> cao_reviewed_by: 待核（COS 收口核·CTO 复核面）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261212-tos-b2-report-channel/briefs/x4-gate-readout-20261212.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-12T20:53:24+0800`（现查原值·D-47）

- 派工=COS（X1/X2/X3 毕解锁·树 20261212-tos-b2-report-channel·W 锚=TC a2675ef+TMV ec7c5ea63+Y 形评估卷 cc2b1187a）。
- 判据正身=总判卷 L81 B2 行+L105/L106（T-13/T-14/T-07/T8/T9）+cto-coo-design1 卷 L103-104（P-1/P-2 正身）+J6 裁。
- 纪律照 B1 W2 形：独立重测+第二方法交叉验证·「既有」定性独立验禁转抄·全量读数回报。
- 对象断言：本地 TC HEAD=a2675ef（B2 顶）现勘 ✓·工作区施工净。

## §一 · 门禁逐项判定（B2 验收锚全量）

| 判据 | 方法 | 读数 | 判 |
|---|---|---|---|
| T-07（escalated 出口鉴权闭环） | 白盒案独立重跑 | 闭环案（escalated→resume 200+disposition.by=m-cos→submit→board join→close→closed 全链·案 3）+X3 兜底两案（首败恰一次兜底+正路径零兜底·案 1/2） | **PASS** |
| T-08（无鉴权出口=401·lifecycle 不变） | 白盒案独立复验 | 401 unauthorized_exit+lifecycle 不变（案 4）——**双败形**（authCaller→boardAction 双路拒） | **PASS** |
| T-13（执行席经域代理 heartbeat/submit 200） | **STE 补案**（第二方法·正路径全断言） | daemon 头（x-daemon-id/x-daemon-token 正形键）heartbeat=200+submit（evidence_ref 形）=200+**lifecycle=verifying**（TOS 侧状态面变化）——STE 驱动件案 1 | **PASS** |
| T-14（不调则 stalled 但可恢复关单） | **STE 补案**（第二方法） | stalled 转换器实锚=task-supervisor.ts L87（kind==='stall'→lifecycle='stalled'·转换器面非缺件）+park 守卫含 stalled（非终态可挂）+**鉴权出口 park=200 parked+disposition 恢复面**（STE 驱动件案 2） | **PASS** |
| T9（X 形隧道面·escalated 经鉴权 resume 闭环） | 白盒闭环案覆盖 | resume 200→in_progress→submit→close 闭环全链（案 3=T9 形同判据）——隧道部署面=J8 段 SDE 面（X1 裁定码面零新增） | **PASS（码面）** |
| J6 P-1/P-2（直达 COS 兜底判据·派工令绑定形） | 白盒 X3 两案独立复验 | 首败恰一次兜底（不直接 escalated·dedup 闸复用不循环降级 N-7）+正路径零兜底（案 1/2·6/6 重跑内） | **PASS** |
| 快照 test/os/\* 不退化 | 独立重跑 | board-store 2/2+native-first-router 6/6+task-supervisor 6/6=14/14 ✓+B1 回归 **12/12 零退化** ✓+seat-registry 1 fail（**环境形既有·同 W2 blob 级实锚沿用**——a2675ef diff 面 5 文件不含 seat-registry） | **PASS** |

**白盒全量**：b2-report-channel.test.mjs **6/6 全绿**（独立重跑）+B1 回归 12/12（独立重测不转抄）。

## §二 · P-1/P-2 双义对表注（如实）

- **design1 正身 P-1/P-2**（cto-coo-design1 L103-104）=Y 形进展回执判据（域 daemon outbox+TOS 拉取 ≤60s）——**X1 裁定=Y 形缓建**（x1-yform-eval 卷·触发条件=隧道受阻超 1 部署窗）→Y 形真跑面=候部署窗（J8 段·SDE 面）——本段门禁取派工令绑定形（X3 兜底两案）+Y 形候窗如实注。
- **T-13/T-14 X 形语义**：TOS 接收面=B1 daemon 门（0f7dbff 已备）——本件 STE 补案=TOS 接收面判据·**sg→TOS 隧道部署面候 J8**（码面零新增·X1 裁定承录）。

## §三 · STE 独立驱动件（第二方法承载）

- 落位=`TriCompany/test/os/ste-x4-t13-t14-independent.test.mjs`（TC 仓·测试真源面）——**2/2 全绿**。
- T-13 案：daemon 门正路径全断言（heartbeat 200+submit 200+verifying 状态面）。
- T-14 案：stalled 转换器面实锚（supervisor L87 同形）+park 鉴权出口恢复（200+parked+disposition）。
- 施工注三处勘（照 W2 fake-io 同族·接口面先查后用）：①断言抛后 srv 未 close→**try/finally 形**（残留 listen socket 挂根因）②caller 头键名正形=**x-tos-caller-token**（初版误用 x-tos-token→401）③submitTask body **evidence_ref 必填非空**（evidence_required 拒因——初版缺字段→400）。

## §四 · 门禁判定（X4）

**门禁判定=PASS**（B2 验收锚全量：T-07/T-08/T-13/T-14/T9+J6 P-1/P-2 绑定形逐项 PASS+快照不退化+B1 回归零退化+seat-registry 环境形既有沿用 W2 blob 实锚）。

- 候窗项（非阻塞）：Y 形 P-1/P-2 真跑面候部署窗·sg→TOS 隧道部署面候 J8（SDE 面）。
- violations=零。

## §五 · 使用依据

- B2 收口 brief=b2-closeout-brief.md（X1/X2/X3 三件+白盒案谱+调试实录 join 403 时序注——本件复测未遇同形）
- 判据正身=cos-tos-arch-joint-report-20261212.md L81/L105/L106+cto-coo-design1-native-transition-20261212.md L103-104+cos-ruling-j9 卷 L36
- 本地 TC 仓 a2675ef（HEAD）·W2 实锚沿用（seat-registry blob 对照 8171a71=0f7dbff·a2675ef diff 面复核不含）
- STE 驱动件=test/os/ste-x4-t13-t14-independent.test.mjs（TC 仓）

—— 小柯（STE·m-ste）·X4 门禁读数卷·D-47 落款原值 2026-12-12T20:53:24+0800（commit 时戳锚·现查 20:53:24）
