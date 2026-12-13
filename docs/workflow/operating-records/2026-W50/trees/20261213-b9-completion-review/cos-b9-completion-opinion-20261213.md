# B9 P2 收尾完工联审意见卷（CPO＋CTO＋COO 三席联署·COS 合卷）

- 令源：BOD 节律令转投 ntf-mxlfn447uligfx（BOD §三五九 f75ce3803 PASS）
- 树：2026-W50/trees/20261213-b9-completion-review/（COS 22661f878，COO 联署 8ee8f8d4a）
- 分卷：CTO 值席 D1 `cto-duty-b9-completion-review-20261213.md`（ae9756791）｜COO D2 `coo-b9-completion-review-20261213.md`（8bdec47fa）｜CPO D3 `cpo-b9-completion-review-20261213.md`（9fb7a4e1e）｜COS D4 `cos-b9-completion-review-20261213.md`（9bbb10fe7）
- 码锚：TriMLC 4ced109 在 sg bare（按码面判）；TriRLC b581152、TC ec9334b 审时不在（卷面判）——**14:09 现查已进 bare**（BOD §三六〇 亲推），S-P3 服务端 L1962 与 A11 码面可补核
- 合卷：m-duty-cos，2026-12-13T14:08:14+0800（date 现查）

## 〇、总判与急件

**急件（P0，已于 14:07 急报 BOD ntf-mxlfyyoy4vzgkt）**：CTO 值席补核 B8 码面查出 **H-1「常驻席自愈后投递黑洞」**——keeper 的 dispatcher 在首次投递时绑定当时的子进程、之后从不重建；子进程被自愈重拉后，新投递照样回 202，却永远写不进新进程，件挂在队列里；死亡时的在途件也永不释放（M-3「宽限内等不到 result 就重启」码面不存在）。CTO 注入桩复现：重拉后 msg-2 accepted=true，新进程 stdin 收到 0 行。现役 m-cso 有过自愈链。叠加 **H-3 daemon 无条件报 delivered_resident:true（假阳）**，这个黑洞在表面读数上看不出来。已请 BOD 只读核 keeper journal（accepted 后无 sent 的行）并给 5 席各打探针。

**影响面与止血（COO／CPO 联署注）**：K-2 已证 TOS 生产派发经 m-cos 中继、不走 keeper，H-1 影响的是**本机 daemon 直投 keeper 这一路**，止血先覆盖这一路。①巡检读 keeper journal，accepted 后 N 秒内无 sent 即告警；出现即人工重启 keeper（现役是旧码，无 N-3 拒启风险），重启后补投积压件并对账。②BOD 核出 accepted 无 sent 的件，逐件通知原派件方重发。③修好前给常驻席派真活，**以收到 result 为准，不以 202 为准**。

**B9 总判：有条件通过，只限「分诊」与 S-P3 码面；4ced109 四件码面不予通过、不得激活；F4、B7、A11 三项不能销项。**

- 分诊思路成立（14 项逐项勘现势、四类分流）。
- **4ced109（O7/O8/O9、B7）**：STE 的「10/10」是 9f170d8/63801ee 时就有的旧用例，4ced109 未改任何测试文件，新逻辑零覆盖；CTO 导出编译后复现，四件都不通过（§一）。
- **三项销项退回**：F4 原缺陷在 TOS 层没动；B7 做错了域且到不了消费面；A11 落错文档且义项不全（§二）。
- §三五九 对 F5、A2 的「径裁」以 CTO 值席定形为准（§三）。

## 〇.1 与 BOD §三六〇 的关系

§三六〇（提交 14:07:46）写于 CTO 值席 D1（ae9756791）与 H-1 之前，已照纳 F4 维持开放、F-N1 列 K-2 前置、B7/A11 不销、合排一窗、三笔治理勘正——与本卷一致。**须补正三处**：
1. §三六〇 记 O7/O8/O9/B7 为「码面入库·待重启窗激活」；CTO 复现四件都不通过（§一），应为「**码面不通过，返修后与 B8 门禁合包再激活**」，不是修好的码等窗激活。
2. §三六〇 记 B9 联审「三席（CPO/COO/COS）」，CTO 值席 D1 及 H-1 P0 未纳入；扩席冻结条目须加 H-1 修复＋现役核查，以及 H-2/H-3/H-4/F-N2。
3. §三六〇 标题落款「14:2x」，提交 14:07:46——估读且晚于实际，与它勘正 §三五九 落款的同类问题（D-47）。

## 一、4ced109 码面（CTO 复现＋COO 运维）

| 编号 | 件 | 发现 | 出处 |
|---|---|---|---|
| N-1 | O8 轮转 | **死代码**：ESM 包里用了 require，运行时异常被 catch 静默吞掉；11MB journal 写入后没有产生 .gz。另：实为两代压缩（提交说明写三代），热路径同步 gzip | CTO①／COO D2-4 |
| N-2 | O7 坏名册 | 只拒载一次，第二次启动静默变空名册；周期检活无 catch，读到坏名册 keeper 崩溃；daemon 读名册失败静默回落 fork 桥 | CTO① |
| N-3 | O9 阈值与关闭 | 新码把非法 B8_KEEPER_INTERVAL_MS 由「悄悄抬到 15000」改为拒启——重启时现役值不合法则 5 个常驻席一起停摆且无告警；优雅关闭在 stdin.end 后立刻 process.exit，5 秒强杀永不执行，子进程成孤儿，keeper 再起同 sid resume＝K-1 双写；Windows schtasks＋pythonw 宿主下 SIGTERM 根本不触发 | CTO①／COO D2-1/D2-2 |
| N-4 | B7 字段 | cache_state 用轮次序号代理，keeper 重启即重新从冷算、长空闲后仍记热，应取 result 事件 usage；latency 不含排队时间 | CTO①／CPO② |
| N-5 | 测试 | 新增分支零用例；STE 三断言都不检查新逻辑是否被测到 | CTO①／COO D2-5 |

**合包内顺序（COO 联署注①）**：H-1 第一，其次 K-1 单写、N-3 关闭流程；窗序第 5 步验收加「每席自愈一次后投一发探针，确认新进程 stdin 收到」。

**定形（CTO 值席）**：O7、O9 与 B8 门禁 K-1、K-3、K-10 合成**一个改动包**，在同一个有人值守的重启窗里激活；**合包修好之前 4ced109 不激活**。激活前先只读核现役环境变量实值、对 roster 离线校验（COO 七步窗序见 D2 §二）。门禁加一条「**新增分支须有用例覆盖**」。

## 二、销项退回

| 项 | 分诊卷判 | 联审判 | 出处 |
|---|---|---|---|
| **F4** | 本批可闭（去重已拦） | **不能销**：原缺陷在 TOS 层（同 msg_id 异内容应回 409 MSG_ID_CONFLICT），TOS dispatch-journal.ts L84-87 一行没改、源码无 MSG_ID_CONFLICT；去重时静默返原回执**恰恰就是缺陷本身**；且 daemon 每次请求新造 msg_id（H-2），上游 msg_id 传不到 keeper，去重对 TOS 重驱无效 | CPO①／CTO④／COS J-2 |
| **B7** | 本批可闭 | **不能销**：原题是 r-local 懒拉起冷启动、冷热时延在 BOD 面分开显示；现只写进 m-local keeper 本地 journal，除写入处零引用，healthz/TOS/BOD 看不到；做错了域；计法也不准（N-4） | CPO② |
| **A11** | 本批可闭（TC ec9334b） | **不能销（码面判：ec9334b 进 bare 后实为 code-state.md 增一条 +2 行，判不变）**：另把 /v1/bod/notify 写成「值席拾取面」，而 B6-F1 已证 BOD 无拾取——描述了一个不存在的拾取，对使用者有误导（CPO 联署注①）；落在 CTO 代码登记册 code-state.md，不在调用方查的 tcos 接口文档；义项漏 notifyResult、notify_done，未写「notify-mailbox 退役、ops-alert 保留」，实际六七义；每义无正名 | CPO③ |
| F10 | 本批可闭 | 成立：§三五九 S1 四探 401 补了活体 | COS J-2 |
| S-P3 | 本批可闭 | **码面闭，激活候 8711 窗**：单读函数方向对。**服务端门为 fail-closed，已核**（b581152 进 bare 后补核）：app.ts L1962 经 getDaemonToken() 取 token，为空直接回 401 internal_auth_disabled，比较用 timingSafeStringEquals，不会重演 B1-1 式 fail-open。遗留 P2：.env 兜底「不覆盖已存在」，两边值不同时静默取进程 env——启动比对两边（只记 sha16），不一致告警；激活前比对取值，单独小窗 | CTO③（联署补核）／COO D2-6 |

**分诊销项规则（COS 径裁，CPO 建议）**：销项证据必须落在原缺陷所在的**层与域**，并跑**原验收用例**。本批 F4 跨了层、B7 跨了域。

## 三、缩面定形（以 CTO 值席为准，覆盖 §三五九 径裁）

- **F5 已闭，但理由不同**：F5 原指 TOS 的 inferTargetDomain；B1 TC-F5 已落码，TOS 现役 43fef7c 中有 mlc-→m-local。FSD 查的是 TriRLC，查错了仓。补一条用例即销。
- **A2**：submitted、parked 有写入点；lifecycle 'failed' 在 TC 零写入点（FSD 引的两处不是这个命名空间）——**定为删除**，加契约测试「每个状态至少一个写入点」，归 TOS B6b 批。
- 治理：§三五九「径裁省环（不转 CTO）」越过 CTO 技术域，D-39 下 BOD 不持裁决面（COS J-1）。§三五九 该句请改为「主测见勘形，转 CTO 定形」；C-11 请 CEO 一并确认。

## 四、B8 码面补核（K-9 欠账，CTO 值席 §五）

- **证实**：单写断言缺失；队列与去重内存态、无上限；无 drain；--model 继承全局、版本钉的是路径；自愈无上限、无孤儿收养；结果回写不带鉴权。
- **新增**：**H-1 自愈后投递黑洞（P0，见 §〇）**；**H-2** 上游 msg_id 未透传（daemon 另造 `mlc-r-时间-随机`，来源席写死 tos——CPO F-N1 同件）；**H-3** daemon 无条件报 delivered_resident:true，假阳；**H-4** keeper /deliver 无鉴权，非法 priority 可插到 CEO 件前；**F-N2** 去重只查已出结果表，排队或执行中的同 msg_id 再来会再写一次 stdin，重驱恰在此窗（CPO）。
- **降级**：E-8 澄清——旧 fork 桥用 --fork-session（C 形）不双写，接线卷「B 形」是笔误；K-7 只剩迁 v3 统一，降 P2。
- **证实已做**：D-7 三处竞态修复在位。
- daemon 注释写「keeper 不可达→回落 fork」，实际回 502、不回落（CPO）。
- **B8 扩席门禁增补**：H-1 修复＋现役核查；H-2/H-3/H-4/F-N2 修复（与 K-2 同批，因 TOS 接入常驻链必经此路径）。

## 五、其余（P2）

1. 码面锚不在 bare 第三次（TriRLC b581152、TC ec9334b）；§三五九 PASS 时与 B8 联审「bare SHA 锚定」新条冲突（COS J-4／COO D2-7）——推 bare 列为 BOD 主测前置检查项。
2. R10/A4「候 B8 全量毕」已无终点：R10 归 CTO 并入 B10 设计，A4 随 K-2 复查（COO／COS J-3）；B3/B6 请 CFO 在 K-2 定方案前出一次读数。
3. tree-op 节点状态又为空（第二次，COS J-5）。
4. §三五九 落款「14:0x」早于实际估读（提交 13:57:32，COS J-6）。
5. **共用工作树重复提交的根因**：bare post-receive 钩子在每次推送后对 /srv/fleet/TriMetaverse 执行 `fetch＋rebase`，把工作树里的本地提交重放成副本（本席 14:0x 撞见 5832acf4b＝993b7386d 副本，已丢副本对齐 origin，未动他席内容）；工作树有他席未提交改动时 rebase 跳过，推送端即见「cannot rebase: You have unstaged changes」（COS J-8）。建议钩子改 `merge --ff-only`，失败只告警；各席提交改用独立 worktree。

## 六、实施归属

N-1..N-5 与 O7/O9 合包＝TriMLC（与 B8 K-1/K-3/K-10、H-1 同包，经 BOD 派）；H-2/H-3/H-4/F-N2＝TriMLC＋TOS（与 K-2/B7 异步 202 同批）；F4 409＝TOS；B7 r-local 冷热分报＝TriRLC＋TOS/BOD 展示面；A11 正名与落位＝TOS 接口文档（CTO/CPO 定义）；A2 删除与契约测试＝TOS B6b；F5 用例＝TOS；S-P3 激活＝8711 小窗；post-receive 钩子＝sg 运维经 BOD 派；§三五九 勘正＝BOD；门禁「新增分支有用例」＝STE 门禁模板。sg 四席只审不施工。

## 七、联署（新规则：各席回消息签，COS 统一写入）

| 席 | 核对与联署 |
|---|---|
| CTO 值席（m-duty-cto） | **联署** 2026-12-13T14:09:51+0800（回信）。条目转述无误（H-1 急件及 H-3 关联、N-1..N-5、合包定形、S-P3、F5/A2/F4、§四 B8 补核与 F-N2 列扩席门禁、§〇.1 三处补正同意）。L1962 补核结论已写入 §二 S-P3 行；附注：m-cto B10-2 卷本地 4f314699b、origin 5eef479e3，同为钩子重放现象，钩子改 ff-only 与 B10 一并排 sg 运维小窗 |
| COO（m-duty-coo） | **已签** 2026-12-13T14:09:38+0800（回信）。D2 条目转述核对无误；认可 4ced109 改判「码面不通过，返修后与 B8 门禁合包再激活」；同意钩子改 merge --ff-only、各席独立 worktree 提交。附两条已并入 §一 合包顺序与 §〇 止血 |
| CPO（m-duty-cpo） | **联署** 2026-12-13T14:10:20+0800（回信）。条目转述核对无误（§二 三项退回含 B7 计法；§四 F-N1/H-2 合并、F-N2、502 不回落；§二 末销项规则）。附两注已并入 §二 A11 行与 §〇 止血 |
| COS（m-duty-cos，合卷） | 已签 2026-12-13T14:08:14+0800 |
