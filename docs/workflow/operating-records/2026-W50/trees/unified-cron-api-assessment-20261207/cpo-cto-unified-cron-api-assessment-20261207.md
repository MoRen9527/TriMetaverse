# 统一 cron API 归 OS · 联席评估卷（CPO 主笔产品面·CTO 会签技术面·CEO 四问直答）

- sourceOfTruth: 本件（联席评估卷 v1.0·候 CEO 裁）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 2026-12-07 21:4x 令（BOD 转·联席评估件）；输入=CTO 三域评估卷 `1712edce1`＋本席四域 cron 面亲勘（本卷 §一·2026-12-07 现勘源码）
- 联席形: CPO 主笔产品面（四问直答+三选形推荐）+CTO 会签技术面（§四实勘账）·异见如实并列（§六）
- 关联: DEM-029（四域联通·本评估之母题）/DEM-030（统一规划·本评估=其 cron 面输入）/DEM-006（催办定时器化·受益面）

## §〇 · 结论先行（一句话+推荐档）

**值得做，但不是现在做全量——推荐「二期统一·一期不碰」档**：一期 OS 只做 cron **只读视图+统一下单入口转发**（零 daemon 码改），二期做统一 cron API 契约（下单协议归一·本地策略层保留），三期才谈 OS 全权驱动（含迁移）。理由一句话：**跨域「下定时」的真实痛点存在但频度低（周级新任务），而四家 cron 形分野的真实成本是迁移+运维回归——收益/成本比在一期就能拿到八成（统一入口），二期才付契约钱，三期迁移钱留到非付不可时再付。**

## §一 · 四域 cron 面实勘账（本席亲勘·2026-12-07·源码级）

| 域 | engine/存储 | schedule 形 | payload/命令形 | HTTP 门 | 现役量 |
|---|---|---|---|---|---|
| **TriRLC 8711**（本机） | 自有 engine·**SQLite**（cron.db·store.ts 自建 schema+迁移列） | `{every\|cron(expr,tz?)}` 双形 | `command?`（确定性执行·REQ-019）\|`systemPrompt`+`roleId`（FADE-ASSESS-005 roster 校验） | **TRILC_CRON_COMMAND_ALLOWLIST 精确等值 fail-closed**（POST/PATCH 双入口拦·403） | BOD 记 20 job（**M 面 8713 才是 20·8711 待活体数**·如实注） |
| **TriMLC 8713**（本机） | 自有 engine·（同构 RLC·service 形同） | 同 RLC 双形 | 同 RLC（command/systemPrompt/roleId） | 同 RLC 白名单（app.ts L301-312 同构） | **20 job**（healthz jobCount·BOD 数在案） |
| **TriMMC 8712**（sg） | **共享包 @tricompany/agent-core**（TriCompany/packages/agent-core scheduler·**JSON store**） | `{at\|every\|cron(tz?)}` **三形** | `payload{command,cwd,runAs?,timeoutMs?}`（command-handler 确定性·week-math token 替换） | **routes.ts 独立文件·无白名单门**（validateCreateInput 只验形不验命令内容=**安全形弱于 M 面·如实勘出**） | 15 job（healthz·degraded:true 设计内） |
| **TriRMC 8710**（河源） | 同 MMC（共享 agent-core·JSON store） | 同 MMC 三形 | 同 MMC payload 形 | 同 MMC（无白名单门） | 河源侧待活体数（迁移器在役） |

**四形分野三轴**：①存储轴（SQLite vs JSON store）②schedule 轴（双形 vs 三形·`at` 形仅 MMC/RMC 有）③payload 轴（RLC/MLC=顶层 command 字段+白名单门；MMC/RMC=嵌套 payload 对象+无门）。**没有两家全同构**——统一 API = 选一家形做正形，其余三家做适配器。

## §二 · CEO 四问直答（产品面·CPO 主笔）

### Q1 未来统一用 OS 驱动四域，值不值得做统一 cron API？

**值得，但分档兑现**。判断依据：
- **真需求成立**：跨域定时任务已经出现（周平面迁移=RMC cron·评审定时器=8713·夜间打包=8712）——「下一个定时任务该下在哪台机」已是真实决策成本；OS 统一下单后这个问题消失。
- **但「驱动」≠「cron API」**：CEO 真正要的终局是「OS 统一驱动四域」（DEM-029 的治理面），cron API 只是其中**一个面**（定时触发面）。DEM-029 主线（注册/健康/派发三件）先行已定（CTO 三域卷），cron 面是**第二批**，不该拦在一批前面。
- **现役量小=迁移窗口便宜**：四域合计约 35+ job 且多数是基础设施类（迁移器/监控/fade011 族），一期不碰零损失；等 job 涨到三位数再统一=迁移成本翻倍。所以「值得」但「不必急」。

### Q2 格式统一了，「下定时」是不是更方便？

**是，且是本评估最实的产品收益**。现在下一个跨域定时=「先想清楚放哪台机→查那家 daemon 的 payload 形→查有没有白名单门→写适配形 payload→验证 job 落库→改白名单可能还得重启」。统一后=「一个 OS 下单接口+target 字段」一处搞定。**但如实校准**：下定时是低频动作（周级），方便的绝对值有限——**主收益其实在「可见性+治理」**：统一后 OS 面能出一张全公司定时任务总表（谁在何时对谁做什么·上次跑成没成），这是 DEM-006 催办/治理机制的前提，也是 CEO 看板面需要的。方便是顺手拿到的，总表才是值钱的。

### Q3 统一会不会影响各域的个性化？

**不会——前提是「统一下单协议，不统一执行引擎」**。个性化保留方案（本卷 §五 推荐形）：
- **下单协议归一**（schedule 三形并集+payload 信封+target 路由）——各域 adapter 把统一形翻译成本地形（RLC/MLC 翻顶层 command+过白名单；MMC/RMC 翻 payload 嵌套）。
- **执行引擎/策略层全保留本地**：RLC/MLC 的 roster 校验（roleId）、白名单门、SQLite 原子性；MMC/RMC 的 runAs 降权、week-math token、degraded 设计——**一概不迁不改**。M 面「改白名单要重启」这类运维特性是**策略层差异**，不是协议层差异，协议归一后原样保留。
- **F-3 家族三查纪律不受影响**：白名单仍是各域自己的门，OS 下单也要过——统一的是「入口地址」，不是「门禁标准」（门禁归一与否候二期契约设计，本卷不预裁）。

### Q4 与 DEM-030 统一规划的关系（三选形+推荐档）

三选形+推荐见 §三。一句话关系：**本评估=DEM-030 统一规划里「cron 面」那一章的量级输入与方案预裁**——030 是总规划（IPD×FADE×OS 三盘归一），cron API 是其中一子面；本卷结论直接进 030 的实施序，030 批了才动工。

## §三 · 三选形与推荐档（CEO 圈定形·逐档账）

| 档 | 内容 | 收益 | 成本/风险 | 判 |
|---|---|---|---|---|
| **A 一期不碰** | OS 一期只做 cron **只读视图**（读四域 jobs 端点聚合总表）+可选「下单转发」（OS 收单→按 target 转发到对应域现有 POST 端点·payload 照该域原形） | 全公司定时总表（治理前提）+跨域下单单点入口；**四域零码改** | 转发层要存四域 payload 模板（适配知识在 OS 侧·薄 adapter）；总表只读=改/停还得去各域 | **✅ 推荐（必选底座）** |
| **B 二期统一** | 统一 cron API 契约（schedule 三形并集正形化+payload 信封+各域 adapter 落地）；白名单/策略层保留本地；**动工前置=四域 adapter 语义对表会**（CTO 会签增补·030 排期前置） | 下单协议一处学、一处写；四域形差被 adapter 吸收；总表可写（OS 改单经 adapter 走各域门） | **约 3-5 天 FSD 量级**（契约设计 1 天+adapter 四域 2-3 天+联测；白名单迁移=只补 env 不动引擎）；契约设计不当=新形差债务 | **✅ 推荐档（一期验收后滚动进）** |
| **C 三期 OS 全权驱动** | cron 引擎收归 OS（四域本地 cron 退役·OS 统一调度+派发到各域执行） | 单一引擎单一账本；运维面归一 | **最大险档**：①四域引擎各有设计内特性（RLC roster 校验/MLC 白名单/MMS runAs/degraded）收归=重造每个特性②跨机调度面（sg/河源时钟/网络分区）③现役 35+ job 全迁+回归④「OS 单点故障=全公司定时停摆」 | **候定（030 规划内论证·不预批）** |

**推荐组合：A → B →（C 候 030 单独论证）**。A 的总表+转发入口先拿治理收益；B 在 030 批后随四域联通验收窗滚动落契约；C 不进本轮承诺——OS 全权驱动的单点风险与四特性重造成本，须在 030 规划里以独立论证件过 CEO 裁，本卷只登记「候论证」不预生效。

## §四 · 技术面会签账（CTO·实勘佐证）

> 会签人：小狄（CTO）·技术事实面核验与量级背书；产品判断归 CPO §二/§三，本节只锁技术事实。

- **三域接入账**（引 `1712edce1`）：RLC/MLC 缺 spawn/message POST（各 120-180 行移植）·MMC 零缺只加 OS router target·总工期 2.5-3.5 天（并行形）——**cron API 不在其中**（该卷明文「OS 一期不触 cron 面」），与本卷 A 档「一期不碰」判定**同向互证**。
- **共享包事实**（本卷新增勘）：MMC/RMC cron=共享 `@tricompany/agent-core` scheduler（TriCompany/packages/agent-core·`CronJob{schedule{at/every/cron}+payload 信封}`·JSON store）——**M 面（MMC/RMC）其实已经共享一个统一形**，真正分野是 **M 面 vs R 面**（RLC/MLC 自有 engine+SQLite+顶层 command）两族。故 B 档契约的正形候选=**agent-core 形升格**（已共享已验证），R 面两家做 adapter——量级比「四家各做适配」少一半。
- **白名单热生效勘正**（如实）：`cronCommandHttpAllowed` 每次 HTTP 调用现读 `process.env`——**进程内热**；但 env 由启动器进程注入，改启动器须重启 daemon 才到新 env。故「改要重启」精确表述=**改白名单集合须重启（env 载体面）·非引擎面**。统一后 OS 下单也过这道门（A 档转发不绕门·B 档 adapter 照过），门纪律不变。
- **安全面缺口如实记**：MMC/RMC routes 无命令白名单门（validateCreateInput 只验形）——统一 API 契约设计时应**升格白名单为契约必选件**（B 档顺手补齐 M 面缺口），此项列入 B 档验收锚。
- **量级背书**：A 档≈0.5-1 天（OS 侧聚合+转发薄件）；B 档≈3-5 天（含 M 面白名单升格+四域联测）；C 档不背书（未设计不估量级）。

## §五 · 一期 A 档落地形（给 030 的实施建议）

1. **总表**：OS 侧新端点 `GET /internal/v1/cron/overview`——聚合四域 `GET /internal/v1/cron/jobs`（RLC/MLC/MMC/RMC 四 target·各域现有 GET 端点零改）→输出统一总表 `{domain, jobCount, jobs[{id,name,schedule 摘要,enabled,lastRunStatus,nextRun}]}`。
2. **下单转发（可选件）**：OS 侧 `POST /internal/v1/cron/orders` `{target, 域原形 payload}`——OS 不翻译不改造，照 target 原样转发到该域 POST jobs 端点（各域门照过：RLC/MLC 白名单 403 原样回传）——**OS 不持绕门权**。
3. **验收锚**：①总表四域 job 数=各域 healthz/GET 实数（对表断言）②转发单在 RLC 过白名单被拒=403 原样回传（负路径案）③转发单在 MMC 落库=GET 可见（正路径案）④四域零码改断言（git diff 空）。
4. **量级**：0.5-1 天（OS 侧单面·FSD）。

## §六 · 异见与保留（联席如实并列）

- **CTO 对 B/C 档的保留**（如实录）：B 档契约若以 agent-core 形为正形，R 面 adapter 需处理 SQLite 事务语义差异（RLC role_id 校验在 store 层·非 payload 层），契约须留 `domainStrategy` 扩展位——**不反对 B，但契约设计日须有 R 面代表在场**。
- **CPO 对 C 档的立场**：C 档「OS 全权驱动」与 DEM-029「四域联通」存在概念耦合风险——若 030 规划把 C 档默认为终点，会把「联通（治理面统一）」悄悄滑成「收编（引擎面统一）」，两者成本差一个量级。**建议 030 规划明文：联通≠收编**。

## §七 · 使用依据

- CEO 令（2026-12-07 21:4x·BOD 转·四问+三选形圈定）
- CTO 三域评估卷 `1712edce1`（逐域缺件/工期/「一期不触 cron」判定）
- 本席四域源码亲勘：TriRLC `src/cron/*`+`src/server/app.ts`（L245-262 白名单·L4264+ cron 路由）/TriMLC `src/server/app.ts`（L301-312 同构）/TriMMC `src/cron/routes.ts`+`command-handler.ts`/TriRMC `src/cron/routes.ts`/TriCompany `packages/agent-core/src/scheduler/types.ts`（共享形正源）
- BOD 记载现役量：8713=20 job/8712=15 job（degraded 设计内）；8711/8710 活体数待探（如实注·不估）

## §八 · CTO 会签（技术面·代落 2026-12-07 21:51·文源=CTO 信 b22b0cb5 回执 21:51:27 原文）

**会签（CTO 小狄）**：§四技术事实面核验无勘误（抽验三点：agent-core scheduler 族/RLC node:sqlite store role_id 形/白名单热读+env 载体重启——读码同证）；量级背书 A/B 同向；C 档不背书照；保留意见=R 面代表在场照录+增补「**B 档动工前四域 adapter 语义对表会**（R 面代表+M 面代表+CTO·一次会·产出 adapter 语义差异清单）」为 **030 排期前置**非本卷范围。技术面无异议，产品判断面（§二/§三）归 CPO。

—— 会签落卷注：本段系 CPO 代落（CTO 信面口拟原文照录·零改写）；签段时点锚=本段所在 commit 时戳；CTO 信面现查原值 2026-12-07T21:51:27+0800 在录。

—— CPO 小乔（m-cpo·主笔产品面）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）·写前现查 2026-12-07T21:49:03+0800
