# B8 常驻桥完工联审·CPO 产品面卷（D3）

- 树：2026-W50/trees/20261213-b8-completion-review（任务书 1da0e82bf·COO 联署 309d6be52）
- 被审件：trees/20261213-tos-b8-resident-bridge/ 全卷（ef683d18e／a3f9eb6b0／014836aa3／4b53b018a／386f611bb／0f28c4a42／648386f2a／ba48fe000／BOD §三五八 364b316c1／tree-op 收口与遗留 6 项）
- 对照：本席 B8-1 预审卷 cpo-b8-1-design-review-20261213.md（E3 四判据、P1-1..P1-4、P2-1..P2-4、U1–U10）；预审合卷 M-1..M-11
- 审核席：CPO 小乔（m-duty-cpo）；开审 2026-12-13T13:41:42+0800，落卷时点见尾行（时点现查（D-47））
- 边界：只读。TriMLC 四笔（9f170d8/63801ee/6adaa1b/a1941da）不在 sg bare，凡依赖其码面的判断标「卷面判」。本席另做了两类只读核对：TOS 代码 bare /srv/git/TriCompany.git dev（e482bca，部署版 43fef7c）；TOS 机 dispatch journal 只读读取（`/var/lib/tri/tricompany/dispatch-journal.jsonl`，node 只读解析，零写零重启）。

## 〇、总判

**有条件通过——判的是「m-local 五席常驻底座就位、本机直投链路打通」；不判「fork→常驻用户路径切换完成」。**

B8 的工程底座做得扎实：四实证、属主交接、自愈、去重、队列、interrupt 真值都有实锚。但本席四项产品判据**在 TOS 生产派工路径上一项都还没有被证明**，原因是一个卷面没有写出来的事实：

> **TOS 派往 m-local 席位的生产路径不经过常驻链。** TOS 对非 COS 目标一律走 native-first：把信封投给本域 COS 句柄 m-cos（`cos-handles.ts`：`'m-local': 'm-cos'`），由 m-cos 用原生 SendMessage 转给目标席（`native-first-router.ts` L83-137；executor 投 `POST /internal/v1/agents/m-cos/message`，`trilc-executor.ts` L100）。m-cos 不在常驻 roster，这一腿仍走 fork 桥。B8-3 的「202 delivered_resident ×4」是 FSD 本机直调 daemon 测出来的，不是 TOS 派工。

B8-4 终判探针 `bod-b8-4-final-1797140210` 的 TOS journal 读数印证了这一点：

| 时刻（UTC） | 事件 | 读数 |
|---|---|---|
| 05:36:50.665 | dispatch_created → native_first_requested | target=m-cfo，经 m-cos |
| 05:37:18.518 | delivered_native | reply 只有 `TCOS_RESULT {...,"status":"delivered_native"}`；task 字段无 delivery_form、无 session_id |

所以建议记录口径改为：**「B8：m-local 常驻底座 5/13 就位，本机直投链通；TOS 生产路径尚未接入常驻链；m-sg 未动」**，不写「fork 家族根治」「常驻改形完成」。

## 一、四项产品判据逐条

| 判据 | 预审结论 | 完工读数 | 判 |
|---|---|---|---|
| **E3**：常驻席答得出刚收到的 msg_id；journal 记 delivery_form=resident | 不过（P1-1/P1-2） | ①「问席位刚收到的 msg_id」这个测法（U1）全卷零执行。现有的是 LINK-OK×4（本机直投，席位处理了消息）和 BOD 终判（m-cfo 经 CFO 转呈回了自检）。②journal：keeper 本地 JSONL 记 `delivery_form=resident-stream`＋session_id＋turn_seq（接线卷 M-4，**卷面判**）；**TOS dispatch journal 仍只有 delivered_native/delivered_bridge**（dispatch-journal.ts L11-12，e482bca 现核），终判那笔也没有 delivery_form | **不过**（本机一半有，TOS 一半无） |
| **投递后不再产生 fork 会话** | 过（附 P2-1） | ①生产路径每笔 TOS→m-local 派工仍 fork 一次 m-cos（见〇）；②m-rdt 仍挂旧 pyw keeper，四席波卷原话「m-rdt=旧链旁路」、接线卷「过渡期现役 m-rdt 的 TOS 派工=旧 fork 旁路」；③全卷没有任何一处读过 `-fork-` 新档计数（U6） | **未证**（设计上成立，用户路径上未成立且无读数） |
| **催办与追问同会话** | 不过（P1-1/P2-2） | M-5 队列里有「催办」优先级（单测排序 PASS），但没有一笔真实催办落到常驻席并核对 session_id；TOS 监督器催办同样走 m-cos native-first，不经常驻链 | **未执行** |
| **CEO 时延（202 是否已对 CEO 生效）** | 不过（P1-3/P1-4） | ①202 只在 keeper/daemon 层存在，且只对 roster 内常驻席、只在直调时生效；②TOS 仍同步：终判探针 dispatch_created→delivered_native **27.9s**，含 m-cos fork 一轮；③B7 异步 202 未落地（遗留项 M-2）；④m-sg 一席未动，J3 读到的 m-sg 59s 体验原样 | **未生效**（对 CEO 不变） |

## 二、本席要求引用的 P2 与 U1–U10：执行与证据

全卷检索「U1–U10／P2-1／P2-2／P2-4」**零命中**——预审合卷 CPO 签名栏请 B8-3 冒烟、B8-4 主测引用，未被引用。逐项按实际读数对照：

| 项 | 要求 | 实际 | 证据 | 判 |
|---|---|---|---|---|
| P2-1／U6 同名 | 每席名在 live 册恰好 1 条 | 未设断言。**事后巡检发现 m-cmo/m-cho/m-cfo 各两个 ref、同 sid 双进程并写约 40 分钟**（热修卷 §④），这正是本断言要拦的事 | ba48fe000 §④ | **未执行，且已出事**（见 F2） |
| P2-2／U7 催办同会话 | 催办与原单同 session_id | 无 | — | 未执行 |
| P2-3／U8 档位 | 显式 --model/--permission-mode；回执 model_used 与名册一致 | 首席切换未传 --permission-mode（原文「勘缺→不推断不传」）；实现段称 roster 已字段化（**卷面判**）；model_used 零读数 | 4b53b018a §一；386f611bb 件三 | 部分 |
| P2-4 会话轮换 | 常驻会话照搬轮换节律＋交接快照 | 未涉及。常驻席续接的是超长档：m-cfo 41367 行、m-cho 21026 行、m-rdt 34.3MB | 648386f2a ②；4b53b018a ① | **未执行，遗留清单也没列** |
| U1 E3 问答 | 问出 msg_id | 无 | — | 未执行 |
| U2 journal 形态 | 四域各 ≥1 件带 delivery_form＋session_id | 只 keeper 本地有；TOS 无 | 见一 | 不过 |
| U3 席忙不报错 | 同席连发 3 单全 accepted＋位次 | 单测 position 断言（**卷面判**），无真实连发 | 0f28c4a42 M-5 | 单测级 |
| U4 CEO 优先 | CEO 插队先跑 | 单测插序（**卷面判**） | 同上 | 单测级 |
| U5 确认时延 | ≤5s（202 后）；过渡期 waiter 小于 TOS 超时 | keeper 直投 3.2s 回 result（**卷面判**）；waiter 240s＜TOS 300s ✓；TOS 面 27.9s | 0f28c4a42；TOS journal | 域内过，TOS 面不适用 |
| U9 回退可见 | 回 fork 后 healthz/名册显示 fork、journal delivery_form=fork | **回退后 fork 旁路投递 `agent_not_found`**——回退了但投不进去 | 648386f2a ③ | **不过**（见 F4） |
| U10 13 席零中断 | 灰度全程消息与汇录不断 | 卷称零中断；实际 8713 重启后反向腿死约 20 分钟，期间 TOS→m-local 全断（见 F3） | ba48fe000；TOS journal 05:28:03 escalated | **不过** |

## 三、编号发现

### F1｜P1｜TOS 生产路径不经常驻链，B8-4 PASS 证的不是常驻投递

- 证据：见〇。TOS 代码现核；终判探针 TOS journal 只读读数；m-cos 不在 v3 roster（四席波卷 roster 只含 cso/cmo/cho/cfo）。daemon 侧 m-cos 走 fork 桥为**卷面判**（6adaa1b 不在 bare，按 254d200 fork 桥现形推）。
- 后果：「常驻席收到派工」这件事在用户路径上依赖 m-cos fork＋原生 SendMessage 两跳；常驻链的去重、队列、CEO 优先、202、delivery_form 全部被绕过。
- 要求：B9/B10 前定一个口径——TOS 派往常驻席是（a）executor 直投目标席走 daemon 常驻路由，还是（b）保留 native-first 但 COS 句柄也常驻化。定之前，B8 的产品收益只在本机直投面兑现。
- 施工域：TOS 面（路由）＋TriMLC（daemon）；口径裁：CTO，产品判据：本席。

### F2｜P1｜灰度期间 M-1 红线被破约 40 分钟，终判探针落在清理时点附近

- 证据：热修卷 §④「同 sid 双进程双写者实锚（交互形〔daemon 16272 时段拉〕＋keeper headless 形同 sid 并写 40 分钟）——M-1 红线破面实锤」；清理记「随卷 13:37」。终判探针 05:36:50–05:37:18Z（13:36:50–13:37:18 +08）目标正是 m-cfo。
- 后果：①实证 1 已证明同档并发写会静默插行，这 40 分钟里三席会话档有交错风险，卷里没有档完整性核对；②终判那条消息由哪个进程接收无法分辨——如果是 daemon 拉起的交互形孤儿，那么终判证的连「原生 SendMessage 送达常驻进程」都不是。
- 要求：①单写断言恢复后（5/5 PASS 之后）重打一次终判探针，并在 m-cfo 会话档里按 msg_id 找到该轮、确认是 headless 进程写的；②三席会话档做一次完整性核对（JSONL 逐行可解析、无交错半行）；③「每席 live 册恰好 1 条＋单写进程断言」做成机械门：每切一席、每次 daemon 重启后各跑一次（即 P2-1，热修卷防线四已提，请升为门禁而非巡检项）。
- 施工域：TriMLC（daemon 拉起面跳过 roster 常驻席——遗留项③）＋STE（断言）；判读：本席。

### F3｜P1｜「13 席零中断」与实际不符：8713 重启后 TOS→m-local 断约 20 分钟

- 证据：热修卷「8713 重启窗后 wake-tunnel 死」，修复于 13:34；TOS journal 05:28:03Z 第一次终验探针 0.45s 内 escalated。窗口内 TOS journal 没有其他 m-local 派工，所以**这次没有真实用户件丢失——是运气**。healthz 200 没有反映隧道断。
- 要求：零中断断言须包含「TOS→各域真派工一笔」，不能只看本机进程和 healthz；第七断言（隧道独立活体探）入重启窗清单——热修卷已提，本席附议并要求它成为 B9 起每次重启窗的硬项。
- 施工域：COO 主责（D2），本席只列用户读数。

### F4｜P1｜回退路径实际投不进去

- 证据：四席波卷 ③「mode→fork 后 fork 旁路投递=agent_not_found（364ms）」。
- 后果：现在的回滚 SOP 执行后，席位对派工是「不在」的。对用户而言回退比不回退更糟。
- 要求：遗留项①（D-9 带档复活步）在开下一波之前补完，并做一次「回退后真派工送达」演练，读到 delivery_form=fork（或 delivered_bridge）才算回退可用（U9）。
- 施工域：TriMLC＋SOP（COO）。

### F5｜P1｜实证 4 标题与内容不符：「SendMessage 送 -p 常驻进程可达性」没有真测 SendMessage

- 证据：014836aa3 实证 4 两面分别是「live 册收录」和「正跑中并发 resume」，都不是原生 SendMessage 投递。
- 后果：F1 说明生产路径恰恰依赖「原生 SendMessage 进常驻 headless 进程」，而这件唯一的真实信号是 B8-4 终判，又被 F2 污染。
- 要求：补一条干净实证——测试 headless 常驻会话，单写确认后，由另一 claude 会话 SendMessage 到它的名，读该会话档有无对应轮次。结果直接决定 F1 的（a）（b）选择。
- 施工域：TriMLC／FSD 测试会话。

### F6｜P1（待核）｜四个 C-level 席切成 headless，CEO 的直接对话入口是否被拿掉，卷面未交代

- 证据：v1.1 §〇「B10 之前切『无人值守』类席位先」；首席 m-rdt 有「无人值守低频」论证，四席波（cso/cmo/cho/cfo）卷面没有无人值守论证，也没有 CEO 知会记录。切常驻＝停交互进程，B10 中继未建。
- 后果：若 CEO 平时在本机终端直接与这四席对话，现在已经没有这个入口。预审 M-10 写明：涉 CEO 入口变化的，按 D-39 须 CEO 确认，并加 CPO 用户路径预验。
- 要求：COS 核一下这四席是否确属无人值守、CEO 是否知情；若不是，补 CEO 确认，或在 B10 前回切交互。

### F7｜P2｜会话卫生未入遗留清单（P2-4）

- 证据：见二。常驻形把所有活累积在一条会话里，m-cfo 已 41367 行起步。
- 要求：遗留清单补一项「常驻会话轮换节律＋交接快照」，照 sg 值席 cacheR>40M 或龄>48h 节律；healthz 每席报会话龄与体量。施工域：TriMLC＋TOS 监督器读数。

### F8｜P2｜投递形态词汇三处不一

- keeper 记 `resident-stream`，预审判据与 M-2 写 `delivered_resident`，TOS journal 只认 `delivered_native/delivered_bridge`。三处须一套词，TOS journal 增加常驻态，否则 E3/U2 永远在 TOS 面记不上账。施工域：TOS 面＋TriMLC；与 B7 同批。

### F9｜P3·治理｜遗留项⑥措辞与 v1.1 ⑥、M-10 不一致

- tree-op 遗留⑥写「fork 退役候 B8-4 后 BOD 裁」；v1.1 ⑥已定形「CEO 确认、BOD 呈报」。另：按 F1、F7，fork 还在生产路径上，**退役条件远未满足**。本席预审提的退役条件照旧：U1–U9 全绿、四域 E3、观察期 7 天 `-fork-` 新档为 0；外加 CPO 用户路径预验。

## 四、M 表产品相关项对照（码面项均为卷面判）

| M | 产品面要求 | 落实 | 判 |
|---|---|---|---|
| M-1 属主 | 一会话一写者 | 定形甲并实施；**灰度中破线 40 分钟**（F2），已恢复 5/5 | 落实但门禁不足 |
| M-2 两段确认 | 202＋异步结果 | 域内有；TOS 未接（B7） | 部分 |
| M-4 身份链／可见性 | 回执、journal、healthz 记 delivery_form/session_id | keeper 有；TOS 无（F8） | 部分 |
| M-5 队列 | 按席排队、CEO 优先、满才拒 | 单测级；生产路径不经过（F1） | 单测级 |
| M-7 拉起参数 | 含 P2-3 | roster 字段化（卷面判）；首席未传权限模式 | 部分 |
| M-8 灰度回退 | 回退两演＋每切一席真实任务 | 两演做了，第二演暴露回退投不进（F4）；真实任务只有直投 LINK-OK | 部分 |
| M-10 fork 退役 | COS 裁；涉 CEO 入口须 CEO 确认＋CPO 预验 | 遗留⑥措辞未改（F9）；F6 待核 | 未落实 |
| M-11 J7 S3 门 | m-sg 第二波未完成前不开 | 全卷无引用；m-sg 未动，门自然未开 | 请合卷载明 |

## 五、遗留 6 项定级（产品视角）

| 遗留项 | 卷面定级 | 本席建议 |
|---|---|---|
| ① 回滚 SOP D-9 步 | 候补 | **升 P1，下一波硬前置**（F4） |
| ② M-2/M-5 候批 | 候批 | 并入 F1 的路由口径一起裁；B7 前移 |
| ③ daemon 拉起跳过 roster 常驻席 | 候批码面 | **升 P1**——F2 的直接成因，不修则每次 daemon 重启都可能再造双写 |
| ④ m-rdt 旧 keeper 迁 v3 | 候窗 | P2；迁之前 m-rdt 不计入「常驻」读数 |
| ⑤ 剩余 8 席 | 3–5 席一波 | 前置加：F1 口径定、F2/F4 门禁就位、F5 实证过；COS 席最后切 |
| ⑥ fork 退役 | BOD 裁 | 改 CEO 确认（F9）；条件远未满足 |
| （缺）会话卫生 | — | 补列（F7） |

## 六、对 B9/B10 的建议

1. **先把常驻链接进 TOS 生产路径，再扩席。** 扩到 13/13 而 TOS 仍走 m-cos fork，用户感受不到任何变化。
2. 下一波每切一席，按 U1/U2/U6/U7 走一笔**经 TOS 的真派工**：问出 msg_id、TOS journal 见常驻态、`-fork-` 新档 0、催办同 session_id。直调 daemon 的 LINK-OK 只作冒烟。
3. 每次 daemon/8713 重启后固定跑三件：live 册每席 1 条、单写进程断言、TOS→各域真派工一笔。
4. B10 中继与「CEO 直接对话入口」一起设计；在它上线前，有人值守的席不切 headless（F6）。
5. m-sg（TriMMC）第二波才是 CEO 59s 体验所在；J7 S3 门照 M-11 保持关闭直到它完成。

## 七、实施归属

| 项 | 施工／执行域 | 裁／判 |
|---|---|---|
| F1 TOS→常驻席路由口径与接入 | TOS 面＋TriMLC daemon | CTO 裁口径；本席判读 |
| F2 双写成因修补（遗留③）＋机械门 | TriMLC；STE 断言 | CTO；本席判读 U6 |
| F2 终判重打＋三席档完整性核对 | BOD 主测面＋TriMLC 本机 | BOD 执行；本席判读 |
| F3 重启窗第七断言＋TOS 真派工探 | TriMLC/TriRLC 运维脚本 | COO 排程 |
| F4 回滚 SOP 补步＋回退送达演练 | TriMLC＋SOP | COO／CTO |
| F5 原生 SendMessage→headless 实证 | TriMLC／FSD 测试会话 | CTO |
| F6 四席无人值守核对与 CEO 知会 | COS | COS；涉 CEO 入口按 D-39 呈 CEO |
| F7 会话轮换节律＋healthz 读数 | TriMLC＋TOS 监督器 | CTO；本席出判据 |
| F8 投递形态词汇统一＋TOS journal 常驻态 | TOS 面＋TriMLC（随 B7） | CTO |
| F9 遗留⑥措辞 | COS 合卷 | COS |
| U1–U10 判读 | 测试执行在施工域（STE/BOD 主测） | 本席 |

sg 四席本卷只做审核；以上一切实施经 BOD 派往 TriMLC／TriRLC／TriRMC／TOS 面。

## 八、证据锚

- B8 树：fsd-b8-3-first-four-proofs.md（实证 4 内容）、fsd-b8-3-first-seat-switch.md（--permission-mode 未传）、fsd-b8-3-implementation-roll.md、fsd-b8-3-dispatch-wiring.md（delivery_form=resident-stream；m-rdt 过渡期 fork 旁路）、fsd-b8-3-four-seat-wave.md（agent_not_found；roster 四席）、fsd-b8-3-reverse-tunnel-hotfix.md §④（40 分钟双写）、tree-op.json carryoverNotes、bod-duty-ledger §三五八（364b316c1）。
- TOS 代码（/srv/git/TriCompany.git dev e482bca）：src/os/native-first-router.ts L48-137；src/os/cos-handles.ts L8；src/os/trilc-executor.ts L100；src/os/dispatch-journal.ts L10-12。
- TOS journal 只读（/var/lib/tri/tricompany/dispatch-journal.jsonl，mtime 13:37）：bod-b8-4-verify-1797139683（05:28:03Z escalated）、bod-b8-4-final-1797140210（05:36:50→05:37:18Z delivered_native，无 delivery_form/session_id）；12:30 后 TOS 仅此两笔派工。
- 未能核的：TriMLC 四笔码面（不在 sg bare）——keeper journal 字段、roster permissionMode/model、daemon 对 m-cos 走 fork 桥，均标卷面判。

——小乔（CPO·m-duty-cpo）·落卷时点 2026-12-13T13:46:06+0800（时点现查原值）
