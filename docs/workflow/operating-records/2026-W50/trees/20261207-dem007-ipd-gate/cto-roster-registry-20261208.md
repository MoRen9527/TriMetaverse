# roster-registry 评估卷（CEO 10:59 令·CB10 候项·CTO 面·2026-12-08）

## 元信息头

> 版本: `v1.0.0`（花名册注册表+探活+对账+鬼席清理·技术梳理）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate/cto-roster-registry-20261208.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-08T11:00:49+0800`（现查原值·同日）

## §〇 · 总答（大白话一句）

**能管，而且大半件已经在了**——TCOS 四锚里 executor 注册+audit 对账就是花名册的雏形；CB1/CB2 探测形可直接复用；缺的是「把三处各管各的花名册（sg tmux/本地 sessions/TCOS 注册表）拼成 OS 一张投影+每拍对表+鬼席列报」。量级 1.5-2 天。

## §一 · 注册表落 OS 技术位（问①）

- **契约与状态分离**：契约件=TC `src/os/contracts/roster-registry.contract.json`（CB 系同形：schema+门禁+裁留席条款）；**roster 活数据面**=OS state 投影（TC `src/os/state/roster.jsonl` 候形——非 contracts 位·活投影面）。
- **条目 schema（八字段形）**：`{seat_id, instance_id, domain, host, daemon{名,port}, kind, lifecycle, anchors}`——kind∈{常驻席/值席组成员/registry-agent/探针席}（探针席=合法非值席条目·r-duty-sde-probe 先例）；lifecycle∈{registered/alive/idle/dead}；anchors={register_anchor(commit hash 形·TR-01 同形机械验), last_alive_ts, healthz_ref}。
- **写面权界**：注册写入=executor 自注册+席令补录（TCOS 四锚注册形承录）；lifecycle 状态流转=OS 拍面单写者（对表结果投影）；**杀/清动作零 OS 权**（见 §四红线）。
- **裁留席条款**：roster 只记与拦——谁该活/谁补注册/谁清理=COS+域值席裁（OS 零自动清理权限·禁「看它像死的就杀」）；名不在册=派工拦截报 COS（禁盲派）。

## §二 · 探活机制（问②·三形分层并用·CB1/CB2 复用）

| 层 | 探测形 | 判据 | 承载 |
|---|---|---|---|
| L1 心跳 | daemon healthz+席位进程双读（**CB1 LP-02 直用**） | 连续 3 拍缺失=判红·单拍缺失不定性 | 宿主级拍（宪法 CON-01 照守） |
| L2 注册对表 | OS 花名册 ↔ daemon roster diff（**主判形**：活体看 daemon roster=真值·FleetView 列表/jobs/ 残档禁作判死依据） | 多=ghost_candidate 列报·少=missing 列报·一致=green | 宿主级拍 |
| L3 落卷时距 | 席位最后活动落卷时距（**CB1 LP-01 直用**） | >30min 无落卷且无监督报文=疑似死·列报不杀 | 面域级拍 |

- 判定流：L1 红 ∨ L2 ghost ∨ L3 疑似 → **列报单**（seat_id+层号+锚读数）→ COS+域值席分诊（在途？挂起？真死？）→ 席裁后机械执行。
- 三形不互替：L1 探「进程活」·L2 探「册实一致」·L3 探「活性深态」——今晨三层失效实证=单层必漏。

## §三 · 四域对账技术形（问③）

- **三处 roster 现状**：①TriMMC 14 席 tmux（sg·tmux pane 列表=活体真值）②本地 sessions（Claude sessions 面+ListAgents 名址·名址三条件：无 CHILD_SESSION 遗传+FORCE_SESSION_PERSISTENCE+-n 逐字）③TCOS executor 注册表（8714·audit journal task_dispatched 双域对账形=TCOS 四锚已实证）。
- **对账 job 形**：宿主级拍三源拉取（tmux list-panes 形／daemon `/internal/v1/agents` GET——四域接口形三域评估卷已勘：RLC/MLC 缺 POST 但 GET 在·MMC 全齐）→OS 花名册 diff→三态列报（green/漂移/缺位）报 COS。
- **消费接口形**：派工/唤醒/巡检面**读 OS roster 只读投影**——派工前对表校验点：名在册∧lifecycle=alive 才派（M-004 直达常驻席名址校验=此形现役化）；名不在/死=拦截报 COS 补注册（禁盲派·防派到死席静默丢件）。
- 前置依赖注：TriMMC cron 勘修（B 档线并行）后 M 面对账腿更稳；RLC/MLC roster GET 已在（零码改可对账）·POST spawn 缺位=N2-N6 既有面不阻 roster 对账。

## §四 · 鬼席清理正形（问④·技术面）

**正形五步链**：
1. ghost_candidate 列报（L2 对表：册有实无·OS 拍面产出·**只列报不杀**）；
2. 活体复核（daemon roster 直读二次确认·禁凭 FleetView jobs/ 残档/列表缓存判死——「活体看 daemon roster」正形）；
3. 席裁（COS+域值席确认非在途任务·防误杀在跑席）；
4. 机械执行（席令后）：`claude rm` **按 short id 禁按名**（同名歧义先例）+jobs/ 僵尸记录备份后清；
5. 落账（roster lifecycle=dead+清理锚 commit+台账行）。
- **红线**：OS 零自动杀权限——清理永远席令+机械执行（裁留席条款）；探针席不清理（kind=probe 合法条目·挂账的 r-duty-sde-probe 清理走此正形候窗）。

## §五 · 量级与依赖（候 CB10 批面）

- 契约件（roster-registry.contract.json）0.5 天（CB 系同形照抄）+对账拍（宿主级·三源拉取+diff+列报）1 天+清理正形落程 0.5 天=**1.5-2 天**。
- 依赖：CB1/CB2 已落（探测形直用零新设计）·TriMMC 勘修并行线·四域 GET 面（已有）——**无不可克服缺口**。
- 与 N 系关系：roster 对账=OS 原语（C 档）·与 N2-N6（executor 移植/统一规划）正交——roster 投影面先落即可服务派工校验，executor 移植后 L2 对表第三源（TCOS 注册表）自动补全。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
