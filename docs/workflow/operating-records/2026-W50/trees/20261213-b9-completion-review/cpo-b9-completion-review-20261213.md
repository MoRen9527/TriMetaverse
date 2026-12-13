# B9 P2 收尾完工联审·CPO 产品面卷（D3）

- 树：2026-W50/trees/20261213-b9-completion-review（任务书 22661f878·COO 联署 8ee8f8d4a）
- 被审件：trees/20261213-tos-b9-p2-closeout/（分诊卷、b9-1/2/3、briefs/ste-b9-4.md、tree-op）
- 审核席：CPO 小乔（m-duty-cpo）；开审 2026-12-13T14:00:51+0800，落卷时点见尾行（时点现查（D-47））
- 码面核对范围：
  - TriMLC 4ced109 与 B8 四笔（9f170d8/63801ee/6adaa1b/a1941da）**现已在 sg bare**，本卷按码面判；
  - TC ec9334b 在 sg bare、sg 工作检出、审计克隆、TOS 机上都查不到，A11 只能**卷面判**；
  - TOS 现役码以 bare dev e482bca（部署 43fef7c）为准。
- 三项被审内容里，B7（冷热分报）和 A11（notify 词条）都是本席 J3 卷（cpo-tos-arch-review-20261212.md）提出的；本卷以原提法为验收基准。

## 〇、总判

**有条件通过——判的是 O7/O8/O9 运维健壮三件和 S-P3；本席三项都不能销项。**

| 项 | 分诊／门禁口径 | 本席判 |
|---|---|---|
| ① F4 同 msg_id 异内容 | 「去重已拦前置＝异内容冲突面闭合」，STE 抽验「本批可闭」 | **不能闭**。去重和冲突检测是两件事；原缺陷所在的 TOS 代码一行没改，STE 拿来作闭合证据的正是那段有缺陷的代码 |
| ② B7 冷热分报 | 「分列禁混报」完成 | **不能闭**。字段只写进 keeper 本地 journal，零读者；做在 m-local，原问题在 r-local；cold/warm 的判法也不对应真实冷热 |
| ③ A11 notify 分装 | 四义分装落 TC code-state.md | **不能闭（卷面判）**。落点不是使用者查的地方；列的四义与原提法对不上，漏两义、缺「退役/保留」标注；码面不可核 |

另有两个码面新发现，**比三项本身更要紧**，都影响 B8 联审 K-2（TOS 接常驻链）能否做成：见 F-N1、F-N2。

## 一、① F4：去重≠冲突检测，不能算闭

**原缺陷**（CTO J1 卷 F4，cto-tos-arch-review-20261212.md L34/L87/L130）：TOS `dispatch-journal.ts` 同 msg_id 第二发、内容不同时，悄悄返回旧任务、只带 `duplicate:true`。验收用例 TC-F4 要求：**内容不同返回 HTTP 409 `MSG_ID_CONFLICT`，内容相同才返回 duplicate**；修法是 journal 存 message 的 sha256 比对。

**现状**：

1. **TOS 层没改。** bare dev e482bca `dispatch-journal.ts` L84-87 仍是 `existing → return { task: existing, duplicate: true }`，不比内容；TOS 源码 grep `MSG_ID_CONFLICT` 零命中。部署版 43fef7c 同样。STE 抽验写「TC 码面 dup 检在 journal.create 内（native-first-router L84-91·duplicate 前置返原回执）」——这正是原缺陷的代码，被当成了闭合证据。
2. **分诊引用的 keeper 去重同样只看 msg_id。** TriMLC `resident-dispatch.ts` L133-136：`resultsByMsgId.get(req.msgId)` 命中即返原回执，不比内容。
3. **keeper 去重不在 TOS 路径上。** TOS 先在自己的 journal 拦掉重复，根本到不了 keeper；而且 B8 联审已确认 TOS 生产路径不经常驻链（K-2）。

**对使用者的意义**：调用方复用一个 msg_id 发了新内容（手工重发、模板化 id），系统回「已受理」，实际执行的是旧任务，新内容静默丢失。这正是本周反复出现的「回执先于送达」家族。

**判**：F4 维持开放，严重度照原 P2。验收照 TC-F4 原用例在 TOS 层做；keeper 层若也要做，同用例另测。

## 二、码面新发现（本次核 F4 时发现，影响 B8 K-2）

### F-N1｜P1｜daemon 转发常驻席时丢掉调用方 msg_id，现造一个随机 id

- 证据：TriMLC 6adaa1b `src/server/app.ts` 常驻路由（a1941da 后未变）：`const msgId = \`mlc-r-${Date.now()}-${Math.random()...}\``，`sourceSeat: 'tos'` 写死；同一处理函数里调用方的 `taskId` 是有的（502 分支在用），没有传给 keeper。
- 后果：
  - **keeper 的去重在 daemon 路径上永远不会命中**——同一任务重驱，每次都换新 id、再写一次 stdin。B8-3 的 `duplicate:true` 是直调 keeper `/deliver` 测出来的，绕过了 daemon；
  - **结果没法按 msg_id 回关联到 TOS 任务**——K-2 要求「结果回 TOS（X 形 submit）」，前提是 keeper 记的 id 就是 TOS 的 id；
  - **E3 测不出来**——问常驻席「刚收到的 msg_id」，它看到的是 `mlc-r-…`，不是 TOS 派出的 id；
  - 来源席一律记成 tos，M-4 身份链在这一跳断了。
- 要求：daemon 透传调用方 msg_id 与来源席；缺 msg_id 时拒收或显式生成并在回执里返回映射。与 K-2 同批。
- 施工域：TriMLC。

### F-N2｜P1｜keeper 去重只在出结果后生效，在途期间的重复会二次投递

- 证据：`resident-dispatch.ts` L133：只查 `resultsByMsgId`，而这张表在 result 到达时才写（L183）。同一 msg_id 在排队或执行中再来一次，会再入队、再写一次 stdin。另：表是内存态，keeper 重启即丢（B8 K-5 已列）。
- 后果：重驱恰恰发生在「还没回结果」的时候（超时、TOS 崩溃重发一次，即 T-11），这是去重最该拦的窗口。
- 要求：受理时登记 msg_id（排队中/在途/已完成三态），在途重复返回同一受理回执与当前位次；补「在途重复」用例。
- 施工域：TriMLC。

## 三、② B7 冷热分报：字段有了，没人读

**原提法**（本席 J3 卷 L40）：「r-local 14 席懒拉起，首单要付 spawn 成本……**冷/热时延在 BOD 面分开显示**，不混成一个数」。

**现状**（4ced109，码面核）：

1. **只写不读。** result 行加了 `latency_ms`、`cache_state`（L185）。TriMLC 源码中除写入处外零引用，TC 源码零引用；healthz、TOS journal、BOD 面都没有。新增的 `readJournalStrict` 也没有调用方。读这两个字段的只能是人去本机打开 JSONL。
2. **做错了域。** 原问题是 r-local（TriRLC）懒拉起的 spawn 冷启动；本次做在 m-local 常驻 keeper。r-local 一行没动。
3. **cold/warm 判法不对应真实冷热。** `cache_state = turn.seq <= 1 ? 'cold' : 'warm'`，`turnSeq` 是 dispatcher 实例内计数：keeper 一重启又从 1 数起；不经 dispatcher 的轮次（人、原生消息）不计入；隔了很久的一轮实际已是冷缓存，仍标 warm。对常驻进程来说，「冷」真正对应的是进程刚拉起后的首轮，以及长时间空闲后的首轮（提示缓存过期）。
4. **测的不是用户等的时间。** `latency_ms` 从 sent 算到 result，不含排队（accepted→sent）。CEO 体感＝排队＋执行。

**判**：B7 不能闭。最小可验收形：
- 读者：healthz 每席报最近 N 轮的冷/热时延分位（P50/P95）与样本数，BOD 面可读；
- 口径：时延分「排队」「执行」两段；冷＝进程拉起后首轮或空闲超过缓存期后的首轮，判据写进口径；
- 域：r-local 懒拉起冷启动另立一项（原问题），不以 m-local 字段代销。
- 施工域：TriMLC（字段与 healthz）＋TriRLC（懒拉起读数）＋TOS 面（BOD 面展示，可随 K-2/B7 异步同批）。

## 四、③ A11 notify 四义分装：对使用者不可用（卷面判）

**原提法**（本席 J3 卷 L27/L60/L82）：在 **tcos 文档**加词条表，四义各给正名：notify-mailbox（**退役**）、ops-alert（**保留**）、config-pull-hint（`/v1/notify`）、exec-callback（`notifyResult`）；另有 chain-driver `notify_done`。验收 T14：grep tcos 文档，四义词条齐全、各有正名。

**卷面所载**（b9-3.md）：落 TC registry `code-state.md`，四义为 ①`/v1/notify` ②`/v1/bod/notify` ③FADE 周迁移告警双址 ④joint_review best-effort。

| 核对点 | 判 |
|---|---|
| 落点 | code-state.md 是 CTO 的代码登记册，不是调用方查接口时看的地方；原要求在 tcos 接口文档。**不可用** |
| 覆盖 | 原四义里 `notifyResult` 执行回调、`notify_done` 未见；`/v1/bod/notify`（B6 新增）、joint_review、FADE 告警是新增义——加起来至少六七义，「四义」这个数已经不准 |
| 退役/保留 | CONFIRM 备注 b 要的「notify-mailbox 退役、ops-alert 保留」卷面未提 |
| 正名 | 卷面只说「分装」，没写每义的正名；使用者仍只能看到同一个词 notify |
| 可核性 | ec9334b 在 sg 与 TOS 均不可得，内容无法核 |

**判**：A11 不能闭。要求：在 tcos 接口文档放一张完整词条表，每义一行：正名、端点/符号、方向（谁发谁收）、现役/退役；code-state.md 只放指针。推 ec9334b 到 sg bare 后本席照 T14 复核。施工域：TOS 面文档，CAO 词条会签。

## 五、其余各项（产品面简判）

- **O7/O8/O9**：坏名册备份拒载、journal 轮转与坏行显式报错、阈值非法拒启与优雅关闭——方向正确，属健壮性，本席无异议。未激活（候重启窗），与 B8 K-1/K-10 同文件，按任务书一同在一个重启窗里验（COO/CTO 面）。
- **S-P3**：token 单源化，产品面无异议（码面卷面判，TriRLC b581152 不在 bare）。
- **F10**：码面闭、活体候主测——同意 STE「入库码面勿混判」的写法，销项前需活体读数。
- **daemon 注释与行为不一致**（6adaa1b）：注释写「keeper 不可达→回落 fork 形」，实际返回 502 failed、不回落。对使用者意味着 keeper 一停，常驻席直接投不进——与 B8 K-3（回滚不可用）同一面，请改注释或改行为，二选一写清。
- **分诊「本批可闭」的判法**：F4 的闭合依据跨了层（TOS 缺陷拿 keeper 实锚销）、B7 跨了域（r-local 问题拿 m-local 字段销）。建议分诊销项规则加一句：**销项证据必须落在原缺陷所在的层与域，并跑原验收用例。**

## 六、实施归属

| 项 | 施工域 | 裁／判 |
|---|---|---|
| F4 TOS 层内容哈希＋409（TC-F4） | TOS 面 | CTO；本席判验收 |
| F-N1 daemon 透传 msg_id／来源席 | TriMLC（与 B8 K-2 同批） | CTO |
| F-N2 keeper 在途去重＋用例 | TriMLC | CTO |
| B7 healthz 冷热分位、时延两段、冷判据；r-local 懒拉起读数；BOD 面展示 | TriMLC＋TriRLC＋TOS 面 | CTO；本席出口径 |
| A11 tcos 词条表；ec9334b 推 bare | TOS 面文档（CAO 会签）；BOD 安排推 bare | 本席复核 T14 |
| daemon 502 注释/行为 | TriMLC | CTO |
| 分诊销项规则 | COS 分诊口径 | COS |

sg 四席只审不施工；以上实施经 BOD 派往对应域。

## 七、证据锚

- 原缺陷：cto-tos-arch-review-20261212.md L34/L87/L115/L130（F4、TC-F4、R5）；cpo-tos-arch-review-20261212.md L27/L40/L60/L82（A11、B7、T14）。
- TOS：/srv/git/TriCompany.git dev e482bca `src/os/dispatch-journal.ts` L78-90；src/os 中 `MSG_ID_CONFLICT` 零命中；TOS RELEASE.json sha 43fef7c95af9（只读）。
- TriMLC（sg bare）：4ced109 `src/orchestration/resident-dispatch.ts` L54-55、L120、L133-148、L156、L183-185；`latency_ms`/`cache_state`/`readJournalStrict` 除定义处外零引用；6adaa1b／a1941da `src/server/app.ts` 常驻路由段（msgId 现造、sourceSeat 写死、502 不回落）。
- TC ec9334b：/srv/git/TriCompany.git、/srv/fleet/TriCompany、审计克隆、TOS 机均 `Not a valid object name`。

——小乔（CPO·m-duty-cpo）·落卷时点 2026-12-13T14:03:20+0800（时点现查原值）
