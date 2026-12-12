# BN3 门禁读数卷（TOS B4 会话可靠性·STE 主刀·独立重测+第二方法交叉验证·2026-12-13）

## 元信息头

> 版本: `v1.0.0`（BN3 门禁全量读数·B4 验收锚逐项判定）
> version_approved_by: `STE 小柯（本件签发·BN3 门禁主责）`
> cao_reviewed_by: 待核（COS 收口核·CTO 复核面）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261213-tos-b4-rlc-session-reliability/briefs/bn3-gate-readout-20261213.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-13T01:42:36+0800`（现查原值·D-47）

- 派工=COS（BN1/BN2 毕解锁·树 20261213-tos-b4-rlc-session-reliability·W 锚双仓=TriRLC 01a38ad+TC d3b18d2+TMV b93a2742a）。
- 判据正身=总判卷 L110/L111 B4 门禁+bn1-bn2-closeout-brief 四件表。
- 纪律照 W2/X4/B3-3/G2 形：独立重测+第二方法交叉验证·「既有」定性独立验禁转抄·全量读数回报。
- **对象断言（复测位异形如实注）**：TriRLC 主检出现势 HEAD=9de5169（≠锚 01a38ad·他席并行在途笔 M cli.ts/M seat-sessions.ts 工作区脏）——**照 BN1 形走 worktree@01a38ad 独立位复测**（junction 链主检出 node_modules·只读测试面·断链先于 remove 照 PS 教训）——主检出零触碰 ✓。

## §一 · 门禁逐项判定（B4 验收锚全量）

| 判据 | 方法 | 读数 | 判 |
|---|---|---|---|
| **T-01 正（sessionId 落盘续档）** | BN1 白盒案①②独立重跑 | 落盘值面+坏档 try/catch 退化空表+deliver 拉起回读优先序（内存态优先·落盘兜底 daemon 重启 Map 空形）——worktree@01a38ad 复跑 | **PASS** |
| **T-02 正（seat_busy 双层拒）** | BN1 白盒案③独立重跑 | 管理器层单飞闸在途轮未结清=显式拒 seat_busy（不排队不写 stdin·stdin 零第二笔断言）+CLI 内层 busy 拒双层形 | **PASS** |
| **T-03 系（waiter 绑本轮）** | BN1 白盒案④⑤独立重跑 | busyTurn 单 waiter 形+settleTurn 幂等结清+无主迟到残响忽略（串轮结构性消除） | **PASS** |
| **T-04 系（超时 interrupt→kill 梯）** | BN1 白盒案⑥⑦独立重跑 | timer 到→stdin interrupt 帧（control_request 形）→宽限 5s 仍 in-flight=kill 硬清+显式结清+**优雅 abort 不 kill**（abort 后 result 回=不 kill 分支） | **PASS** |
| **T-10 正（内层先完成外层不中止）** | BN2 白盒 4/4 独立重跑 | 梯形数值关系（cli240<daemon270<executor285<tos300·层间隔 15s≥10s 竞态边防线）+行为正（内层到点外层完整收执 X3 现役形）+接线断言（daemon 提示值 270s）+env 覆盖口四键在位（TCOS_TIMEOUT_CLI/DAEMON/EXECUTOR/TOS·非法值忽略保缺省）——**超时梯单源 TIME_OUT_LADDER export**（TC d3b18d2） | **PASS** |
| **TriRLC 全量快照** | worktree@01a38ad 全量 | **740 tests·738 pass·2 fail**（88742ms）——2 fail=QA-B/QA-D（qa-json-runtime-stub·dedup 族）——**既有独立验见 §二** | **PASS（零新增 fail）** |
| **TC os 快照** | 独立重跑全族 | BN2 白盒 **4/4**+b1 12/12+b2 6/6+b3 11/11+g1 6/6+board-store 2/2+nfr 6/6+task-supervisor 6/6+STE 五件 11 案全绿+seat-registry 1 fail——**os 全族 65/66 余 1=M1**（fsd 自报同值复现·blob 法照形：B4 diff 面=trilc-executor.ts 单文件 27+/3-·**seat-registry 不在 diff 面**——M1 实锚续立） | **PASS（不退化）** |

## §二 · TriRLC 2 fail 既有独立验（禁转抄·真因面实锚）

- **读数**：QA-B（/v1/messages JSON）+QA-D（/chat/completions JSON）——qa-json-runtime-stub.test.ts dedup 族。
- **真因体**：`422 empty_response·Message rejected: empty_assistant_message`——**stub 桩+真链 fallback 混形**：桩面接管后 fallback 链真发（log=deepseek-chat→**401 authentication_error·DS key 无效**→fallback flash）→dedup 后空回执→422——**环境依赖面**（本机 DS key 面·ds-key-position 记忆链形：DS 真身在河源·本机已被 GLM 覆盖）。
- **基底对照（第二方法）**：worktree@9de5169（BN1 基底干净形）同件同跑=**同 2 案同真因 fail**——**非 01a38ad 引入实锚成立**（真因面复验非转抄）。
- **数差如实注**：fsd 自报 4 fail（QA 全四案族）vs 我面 2 fail（仅 B/D）——A/C 两案现窗已绿（fsd 窗=基底早窗·key 面时变或桩形路径差）——**数差定性=环境链时变面·既有族归因不变**（B/D 两案在基底同值=非本笔引入实锚不受数差影响）。

## §三 · 补案评估（白盒案谱对表）

- **BN1 白盒 7 案=T-01..T-04 判据谱全覆盖**（落盘值面/坏档退化/回读序/单飞闸/settleTurn 幂等/无主忽略/interrupt 帧/kill 梯/优雅 abort 分支/daemon 目录共存）——协议层直测 fake proc 形=独立形本质（零真 spawn·零现役触面）。
- **BN2 白盒 4 案=T-10 判据谱全覆盖**（梯形数值/行为正/接线/env 口）。
- **补案判=零缺口**：白盒已全谱+第二方法面已由**基底对照**（9de5169 同件同值）+**双位跑**（worktree@01a38ad+基底位）满足交叉验证形——STE 独立驱动件本批免铸（照 G2 形应铸面已为白盒全谱覆盖·如实注非偷懒判）。

## §四 · 门禁判定（BN3）

**门禁判定=PASS**（B4 验收锚全量：T-01/T-02/T-03 系/T-04 系/T-10 逐项 PASS+TriRLC 全量 740 案零新增 fail（2 fail=dedup 族既有真因面实锚）+TC os 快照 65/66 不退化（M1 实锚续立））。

- violations=零·技术债沿 brief 四条照录（梯值示例形候 CTO 定形/跨仓梯对齐候办/无主 result 形/GitHub 腿补推）。

## §五 · 使用依据

- BN1/BN2 收口 brief=bn1-bn2-closeout-brief.md（四件表+自测谱+技术债）
- 判据正身=总判卷 L110/L111 B4 门禁
- TriRLC 01a38ad（worktree@01a38ad·junction 形）+基底对照 9de5169（worktree 已清）·TC d3b18d2（HEAD）
- 主检出并行在途笔零触碰（对象断言红灯→worktree 形照 BN1 先例）

—— 小柯（STE·m-ste）·BN3 门禁读数卷·D-47 落款原值 2026-12-13T01:42:36+0800
