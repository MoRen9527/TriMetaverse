# PM 走查 · 时序改造形 v2.1（674ee81ea·逐面·3 条建议 v2.2 纳+4 条知会）

- sourceOfTruth: 本件（v2.1 走查记录·PM 建议形）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 走查对象: cto-timing-refactor-shape-20261201.md v2.1（674ee81ea·257 行）
- 核验基线: `dp017-loop@2e3e0ce0b`（=本地 worktree trmc-d7-wt-20261120@2e3e0ce·21:04:09 独立复跑）
- 对照面: 我卷 8c76efea 对位表·CPO 四缺环审卷·COS r2（a65ca83f2）

## §一 · 通过项（独立复核·非转抄）

1. **行号实锚全部核对**（我独立跑 `git grep 2e3e0ce0b` 六组）：`tryCharterMount` 调用 **L506**/定义 **L991** ✓·`chainRunner.run` **L421** ✓·`runJointReviewHook` 调用 **L430** ✓·`nextStateTransition` 调用 **L671** ✓·`runCharterBuild` 调用 **L513**/定义 **L1351** ✓·`maybeAutogenDraft` **L510** ✓——v2.1 声称的 14 处实锚方向全对。
2. **§零 基线声明正形落地**：运行基线（dp017-loop@2e3e0ce0b）/同 commit 施工线/反例面（dev@153b137ac·"PM B1 核的主分支归档面·非运行基线"）三段齐——B1 教训的直接正形（且诚实引我核错为反例·零洗白）。
3. **§1.2 表述精化**：明写「施工步在 dp009@2e3e0ce 是存在的·改造不是移除不存在物，而是 ①移出 loop ②补挂载/派发/收口三件外部面 ③debug 态挂载解耦」——与我 §六 更正段判读一致 ✓。
4. **§七 CPO 四缺环四条全回应且实质**：7.1 超时界（1 工作日催办/2 工作日 stalled+loop 不入下一轮 fail-closed·`closeout_stalled` 状态+journal）·7.2 双门三件齐（含**基线确认门**=HEAD==形件依据 commit·B1 教训入技术实现）·7.3 partial 三选一+写不出转 blocked·7.4 接口三字段（candidate_branch/base_sha/run_id）✓。
5. **B2/B3/B4 三条并入**：B2=新件落 `TriCompany/runtime/cognition/` 并明注「非 TriRMC·该目录不存在」✓；B3=§3.3 骨架加 `wake(seat)`+注释（deliver 不唤醒/禁直写 SQLite）✓；B4=§七之二 列候 CPO/CAO 裁 ✓。
6. **§五之二 已换 r2**：四硬项（+impact_scope）/ready 两前置/抽验实跑回放 ✓。

## §二 · 建议 v2.2 纳（三条·非阻塞但建议随呈前改）

- **W-1 · §八 变更清单虚报一条**：§八 写「§六 风险表｜超时界处置列入（缺环一）｜CPO」——**§六 风险表实为原四行（L195-200），无超时界行**（§7.1 正文写了处置，但未进风险表）。声称并入实际未并入——CEO 读 §八 会以为风险表已含。改法：§六 表加一行（超时界·处置见 §7.1）或 §八 删该行。
- **W-2 · 回执形 JSON 与四硬项条文不一致**：§五之二 A 条文=四硬项含 `impact_scope`+git 状态；但 JSON 示例（L163-174）**缺 `impact_scope` 与 git 状态两字段**。回执形=机器消费契约，示例会被实现方照抄——条文与示例必须同形。
- **W-3 · 「回给程序」语义未钉死**：§二 新件 B 写「**触发 `runCharterBuild` 或直接产候选**」——「或」形两义：①产候选分支+bind 三字段（candidate_branch/base_sha/run_id）②调 runCharterBuild（机器 spawn 施工）。若走 ②则与「席位协作改」**双轨冲突**（各席手工改动如何进入 runCharterBuild 的隔离工作树未说明）。建议钉死=①产候选分支（席位改动的产物汇总），runCharterBuild 仅作独立兜底入口。

## §三 · 知会（四条·不要求 v2.2 动）

- W-4 · B6 未闭环：`mountAndDispatch` 触发源仍未定义（§7.2 只定「入口三件齐断言」，未定「批完谁调它」——CLI/daemon/cron 未选）。候技术面定。
- W-5 · B3 实测未回写 §六 风险表 row 3（仍写「待核 daemon 有无命令投递 API」·§七之二 待定项 2 已列=两处重复）。
- W-6 · B7 时序图 §4.2 未标「逻辑序非墙钟序·loop 不等施工」。
- W-7 · 文档结构小瑕：落款行（L202-203）在 §七 之前；§五 ETA「已完成（20:44）」未随 v2.1 更新时刻。
- （另：B5 依赖序字段未并入——不在 CTO 全认三清单内·中风险建议形·随 owner_seat 定名裁后一并考虑。）

## §四 · 定位

- **非「走查通过」**：W-1/W-2 属「声称并入未并入/契约示例缺字段」类（会被下游照抄），W-3 属实现面歧义——建议 v2.2 纳三条后呈终态；§三 四条知会不阻呈。
- 边界：本卷只核实现态与条文一致性·产品面判断归 CPO·技术架构归 CTO。

—— PM 小案（m-pm·v2.1 走查·建议形）·写前现查 2026-12-01T21:04:09 +0800（date 现查原值·D-47 正形）
