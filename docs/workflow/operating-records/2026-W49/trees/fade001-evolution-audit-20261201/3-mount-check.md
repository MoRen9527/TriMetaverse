# 环节 3 · 挂载（tryCharterMount）检查卷 — CPO 主查

- sourceOfTruth: 本件（环节 3 设计/实现/分工三判+问题清单+改造单）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 20:56 大令→COS 工作组派（21:00·COO 审计放行·核件 SLA 10 分钟）
- 取证面（本席亲读·**行锚已按基线 commit `2e3e0ce0b`（dp009·与运行基线同）复验勘正**）：`round_runner.ts` **L506（调用）·L991-1010（`tryCharterMount` 本体·L996 前置门 `charterGateCheck` PASS·L1009 路径构造·L1010 复制）**·L895（charter-staging 写入·同 week 变量）·L1294/L1368（施工读 charter-staging）·**全仓 grep `fade001-evolve-`：仅 L988 注释+L1009 路径构造两处=纯写入·零读取**·`charter_pickup.py`/`cos_closeout.py` 均不存在（ls 实证）
- **勘正自领**：本席首轮引用 L428-429/L822-841 系**本地检出（HEAD 153b137·11-27）旧态**——基线 2e3e0ce0b 已含 L996 批门（本地旧态无此门）。**检出态≠基线态，行锚须按基线 commit 取**（同「取文件本体」纪律的又一形）

## §一 · 设计判（意图 vs 实现）

**设计意图（L988-990 注释自书·方向正确）**：CEO 批准后挂树=**发布行为**（未批不发布）+ 三形照役（fail-closed／幂等 APPROVED_*／树规范 operating-records 周目录）+**L996 前置批门 `charterGateCheck` PASS（基线版新增·本地旧态无此门）**。**这四件在产品上是对的**——发布语义清晰、批门在挂载前、失败不污染状态、落位形式合规。

**但实现与设计链断裂·判：不成立（红线）**——核心一条：**设计了一个没有消费者的生产者**。
- **实证**：全仓 `fade001-evolve-` 命中仅 2 处且**均为写侧**（L829 路径构造+L819 注释）；**全仓零读取**。拾取器（`charter_pickup.py`）不存在。
- **后果**：挂载=批准后复制一份 charter json 到 `operating-records/<week>/trees/fade001-evolve-<stamp>/`——**没有任何组件会来读它**。批准后的任务书在「正式树位」睡死，而真正的施工走的是另一条路（charter-staging·见 §二④）。「发布行为」发布到一个无人订阅的频道=**发布语义空转**。
- **红线判定**：关键路径「生成→批→挂载→**拾取**」在拾取段整段缺失 → 环节 3 的产出（mount 实体）**无下游消费** → 该环节 **fail/红线**（非扣分）。对齐 cpo-1「动作-产出对齐」：动作发生（copy 成功）但产出无消费者=对齐失败。

**回答 COS ①核心问题「挂载是否应带消费方在位断言？」——应带，且应升格为更硬的一条**：
> **生产者不得写入无消费者位置**。挂载前断言：拾取入口存在且可达（`charter_pickup` 可调用/或按 R2 合一后消费面即 charter-staging）；缺则 **warn+journal `pickup_absent` 并标记 mount 为「已发布未订阅」**——不得静默当成功。这是产品面的「产出-消费比」红线在代码位置的落形。

## §二 · 实现判（六问题·按严重度）

| # | 问题 | 实证锚 | 级 |
|---|---|---|---|
| ① | **无消费者**（设计链断点） | 全仓零读取+拾取器不存在（§一） | **红线** |
| ② | **周基准双错·实锤**：`week=params.fromWeek`（短格式 W48）→mount 落 `operating-records/W48/trees/…`——**①格式错**（规范=2026-W48）**②周错**（fromWeek=旧周·charter 服务的下一轮在 toWeek）。**实存目录实证**：`operating-records/W48/` 与 `operating-records/{week}/` 均在盘（字面量目录同族）；**今晚 charter-staging 已实落入短格式目录**——`W48/charter-staging/shift-W48-loop-20261201T063002Z|T100501Z|T103921Z`（commit a7ad794ce/179d9f5e1·20:36） | L1004 `week=params.fromWeek`·L1009 路径·L895 同变量·实存目录+今晚 commit | **红线**（CEO 点名「长短名」即此·挂载与暂存同踩） |
| ③ | **双路分裂**：挂载写 `trees/`，施工扫 `charter-staging`——两条独立路，mount 实体与施工实体不是同一份 | 挂载 L829 vs 现有 charter-staging 目录（今 W49 实证在卷） | **高** |
| ④ | **批权来源靠字段推导**：mount 时 `charter_approval==='COS'→APPROVED_COS` 否则 `APPROVED_CEO`——批权写的是「mount 时字段里是什么」，不是「实际是谁批的/哪张纸」 | L835 `st.charter_approval = st.charter_approval==='COS' ? 'APPROVED_COS':'APPROVED_CEO'` | **中高**（批权来源须绑定裁决策/纸·与环节 8 判据同源） |
| ⑤ | **交接物未定形**：mount 只落一份 charter 副本，无 manifest（task_id/items/owner_seat/target_week/produced_at/拾取协议）——拾取实现者须猜 | L831-834 仅 mkdir+copyFile | **中**（4/6 交接物不存在=COS 已点） |
| ⑥ | **无生命周期**：每次批准新建 `fade001-evolve-<stamp>`；无归档/清理规则；多次批准=目录堆积 | L830 stamp 每次新；无 reaper | **低中**（随周迁移自然封存？需确认迁移器覆盖该族） |

**COS ②「双 trees 嵌套」更正**：实读路径=`operating-records/<week>/trees/fade001-evolve-<stamp>/`——**只有一层 trees**（周目录/trees/树名），符合树规范（trees 必须落 operating-records 周目录）。**该疑点不成立**（如实核销·免改造单虚列）。

## §三 · 分工判

- 名义 owner=CTO（`tryCharterMount` 在 round_runner）；**但挂载的消费方（拾取）归属未落实**——现「4 拾取现缺·名义 owner≠实现 owner」（COO 审计表已标）。分工缺口=**没有席被指定「实现拾取并保证挂载实体被消费」**——这是环节 3 问题的分工根因：挂载有主、拾取无主，于是挂载就成了无消费者的生产者。
- **判**：分工需补一条——**拾取 owner 明确到席**（建议跟随新时序：COS 收口面或 CTO 底座面，候 COO 节奏表定），并与 R2 双路合一绑定。

## §四 · 改造单（小步逐单·每单可独立验收）

| 单 | owner | 内容 | 验收判据 | 依赖 |
|---|---|---|---|---|
| **R1** | **CTO** | **交接物定形**：mount 产 `mount-manifest.json`（task_id/charter_ref/items[owner_seat,target]/target_week/produced_at/pickup_protocol_version）+ charter 副本 | manifest 字段齐·与 charter json 逐项对表 | 无 |
| **R2** | **CTO 裁后定** | **双路合一**二选一：a) 拾取改扫 `trees/<week>/trees/fade001-evolve-*`（保留 mount 为唯一发布点）；b) mount 直接复制到 charter-staging（放弃 trees 发布点）。**建议 a**（mount 的树规范设计是对的·废弃 staging 双轨） | 全仓只留一条「批→施工」路径·另一路删除并留迁移注 | 需 CTO 裁 |
| **R3** | **CTO 定判 + FSD 施工** | **周基准修正**：`week=params.fromWeek` 双错（短格式+错周）→统一长格式 `2026-Wxx` + 取 `toWeek`（或显式 `mountWeek` 参数）；存量短格式目录（`W48/`、`{week}/`）迁移或标废弃 | mount 目录所在周=该 charter 执行周（与新周平面一致）·长短名零残留 | 无（红线级·今晚已实害） |
| **R4** | **CTO** | **批权来源绑定**：mount 记 `approved_by`=实际裁决/纸来源（CEO 纸/COS 代批件 ref），不靠 charter_approval 字段推导 | manifest 的 approved_by 与落件/裁决件可对表 | 与环节 8 判据同源 |
| **R5** | **CTO 定判 + FSD 施工** | **消费方在位断言**：mount 前 assert 拾取入口；缺=warn+journal `pickup_absent`+manifest 标 `published_unsubscribed` | 无拾取器时 mount 留痕可查·不静默 | 无（先行=止损） |
| **R6** | **CTO + SDE（迁移器面）** | **生命周期**：旧 mount 随周迁移封存（确认迁移器族覆盖）或加归档规则 | 迁移后旧周 mount 在旧周留存·新周零残留 | 需核迁移器 |

**优先级（COO 核件裁定 2026-12-01T21:04 版·卷内转述一版）**：**R5 ＞ R3（第 2 位·升首单红线级·周基准双错今晚已实害：`W48/` 长名污染存量两笔已在·止损面比 R1 更广）＞ R1 ＞ R2 ＞ R4 ＞ R6**。

## §五 · 一句话结论

**设计意图正确（发布语义+批门+三形役），实现判 fail/红线（无消费者的生产者·全仓零读取实证＋周基准双错实锤：W48 短格式目录+今晚 charter-staging 实落）；分工判缺主（拾取无 owner）。** 改造以 R5 先行止损、R1 定交接物、R2 合一、**R3 周基准修正升为首单之一（红线级·CEO 点名「长短名」）**——不补齐「发布→拾取」链与周基准，挂载环节的产出永远是死件。

**R3 补强**（周基准）：统一 use 长格式 `2026-W48` 且**周取 toWeek**（charter 服务下一轮）；存量短格式目录（`W48/`、`{week}/`）须迁移或标注废弃（`{week}` 字面量目录=模板变量未展开同族）。

## 使用依据

- 亲读锚：round_runner.ts L428-429/L815-841/L843-880；全仓 grep `fade001-evolve-`=2 命中纯写侧；`charter_pickup.py`/`cos_closeout.py` ls 不存在
- COO 审计环节表（3 挂载 owner=CTO·4 拾取现缺）·COS 提示五条·新时序形（cto-timing-refactor-shape·双路合一为其中缺环）·cpo-1 卷面模板（02647eaaa）

—— CPO 小乔（m-cpo·环节 3 主查）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
