# PM 实现态走查 · P3/fade-001 时序改造形（工序链/任务卡/UX 三面·建议形）

- sourceOfTruth: 本件（时序改造形实现态走查记录·PM 建议形）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: COS 20:49（CEO 2026-12-01 20:47-20:48「把CPO和pm拉进项目…」·BOD 20:48:51 转）→本卷
- 走查对象: cto-timing-refactor-shape-20261201.md（顶版 c4c6887ec·七节+§五之二）
- 真码对照: TriRMC `src/fade001/round_runner.ts`（仓向断言 20:49 实勘：pwd=/d/Code/ai/TriRMC·origin=MoRen9527/TriRMC·顶 153b137）
- 走查纪律: UI spec 必附实现态走查（纸面合格≠实现合格）——本卷全部判定均附真码行号/grep 读数·未测项如实标

## §一 · 阻塞级（形件须改后呈·施工方按现稿会对着空指针施工）

**B1 · 形件「现行态」与真码不符（改造对象悬空）** 【⚠ 主判已撤回·核错基线·更正见 §六】
- 实证（20:49 grep TriRMC/src 全仓）：`runCharterBuild` **零命中**·`maybeAutogenDraft` **零命中**·`charter_build` 事件名 **零命中**·`DP-057` **零命中**。
- 形件引的三处行号实为别物：L455-470/L471/L472-480 ⇒ 真码该段=`computeJointGrade`（L455-474）+CAO 门区（L476-516）；真 debug 块在 **L419-431**（`awaitCeoRuling` L421→`tryCharterMount` L429）。
- **真码 loop 内不存在施工步**——形件 §1.1「现行：施工步（runCharterBuild·L474·机器 spawn·轮末）」与 §二 #1「移除调用块 -25/+5」、#3「maybeAutogenDraft 保留」、§3.1 整段 diff、§3.2「L1309 runCharterBuild」均无真码对应。
- 处置建议：以现行主干重跑 grep 定符号+行号后重写 §一/§二/§三；或明示形件基于某旧分支/sha 并标注与主线差异面。

**B2 · 新件落仓错位（跨仓）**
- 形件 §二 新件 A/B 落 `runtime/cognition/charter_pickup.py`（相对 TriRMC）——实勘 **TriRMC/runtime/cognition/ 目录不存在**。
- 真码消费位：L526 `const cogDir = process.env.TRICO_COGNITION_DIR ?? '/srv/fleet/TriCompany/runtime/cognition'`——现行 python 脚本族（如 loop_joint_review_spawn.py）在 **TriCompany** 仓 runtime/cognition/。
- 影响：新件落 TriRMC 侧=永不进 spawn 消费面；「回给程序」链断。建议落 TriCompany 同目录，或形件明示改 cogDir 及影响面。

**B3 · 派工通道未定 + 落箱不唤醒陷阱（形件 §六 风险 3 自列「待核」·本席补实测）**
- 实测：M-004 SendMessage=claude 会话工具面，**python 脚本侧不可用**；本席 20:50 探 TriRLC src 未定位显式投递路由（**未测如实标**·候选核查面=TriRLC letter-store/daemon 路由·归技术面）。
- **补测（20:51·COS 点名「对照 notify-mailbox 实际形」）**：TriRLC `src/letter-store/store.ts` 实读——信件层=**SQLite DB**（letters+ledger 分表·seq 全局单调·状态机 store 层门禁）：`deliver: pending→delivered（actor 须为组长——唯一投递执行者）`·`read: delivered→read（actor 须为收件人——唯一定读权·组长不得代标）`·escalate/done 终态冻结；ledger「一信多行」留痕支撑审计。**对 B3 的三点含义**：①投递有现成承载面且留痕可核（满足「投出/未投出可核」要求）；②但**「组长唯一投递执行者」**⇒`charter_pickup.py` 不得直写 DB（须经组长/daemon API·python 直写=绕过状态机+与 daemon 写库竞争）；③`deliver` 只是 DB 状态变更=**不唤醒收件进程**——「拾取通知→员工真去干」之间仍缺唤醒层（tmux 直发或 notify 后必跟唤醒·既有正形）。跨机面（本地 8711 / sg 8712 双侧 store）归技术面定。
- 产品面硬要求（无论通道选谁）：①投递须**到人（唤醒 idle 席）**不只落箱——「normal notify 只落箱不唤醒 idle 值席·信到箱≠信到人」既有实锚；②投递结果可核（投出/未投出留痕）——否则「自动拾取」退化为自动落箱静默。
- 建议：首版照 §五之二 D「人工协作+脚本辅助」——通道后置，先以「任务卡落树+席位轮巡自取」跑通协作序。

**B4 · 派工寻址名形不统一（任务书实测例）**
- 实证：TC-20261130-003 items——DP-012-1~3 `owner_seat="cto"`（角色名）·DP-012-4 `owner_seat="m-sde"`（席位名）。`group_by_owner_seat` 按字面分组 ⇒ `{"cto":[…],"m-sde":[…]}`，投递时 "cto" 非任何 agent 名（本地正名 m-cto）=**投不出**。
- 层 2：角色→席位非一对一（sg 面另有 m-duty-cto 等同职席·禁隐式推定映射）。
- 建议：任务书字段定名规则（owner_seat 一律席位名 m-xxx）·或 pickup 侧显式映射表（角色→席位按机位/班组裁定）。定名起草我面可领·候 CPO/CAO 裁。

## §二 · 中风险（建议形·不阻呈审）

- **B5 · items 缺依赖序字段**：DP-012-4「串行在 DP-012-3 点火读数产出后执行」写在 tech_design 自由文本·机不可判——自动派工并发派出=前置不满足。建议 items 增 `depends_on_item` 字段（或首版派工侧人工排）。
- **B6 · 「批后动作」触发源未定**：现 `tryCharterMount` 只在 debug 态 loop 轮转时执行（L419-431）；移出 loop 后「批完谁触发挂载/派发」未定（loop 停/非 debug 态时无人挂）。另真码 L833-834 挂载即写 runner state（charter_approval 置 APPROVED_*+writeRunnerState）——外置 python 触发=跨语言双写 runner-state.json 并发风险（技术面归 CTO/FSD·本席只标断点）。
- **B7 · 时序图语义歧义**：§4.2 画成串行闭环（施工→收口→点火），真码 loop 连续自迭代（L438-441 rounds+=1·nextRoundParams）**不等外部施工**。须标「环=逻辑序非墙钟序·loop 与施工并行（流水线）」——否则实施会做成 loop 阻塞等施工（违「不占 loop 轮」初衷或成死锁）。

## §三 · UX 断点（第③面：拾取通知→回执→收口）

- **B8 · 回执落点未定义**：COS 草案 §A 给了回执 JSON 形·未定落哪（目录/文件名/API）。席位不知道往哪交·`collect_receipts(run_id)` 读点无从实现。建议形：`trees/<task_id>/receipts/<seat>.json`（与任务卡同树·可 ls 核）。
- **B9 · 收口无催办/超时链**：COS 草案 B1「缺失即 incomplete（不静默）」——缺「催办→超时升级」形（谁催·多久超时·升级给谁）。建议：incomplete 时 closeout.json 带 missing_seats 触发 COS 催办（复用既有 notify）+超时（阈值候 COS 定）升级 BOD。

## §四 · 已核无缺陷（正形面·可采认）

1. **施工移 loop 外方向成立**——真码 loop 内本就无施工步，改造实为「补挂载/派发/收口三件外部面」+把 debug 态挂载解耦（方向与真码结构相容·清单须按 B1 重写）。
2. 首版「人工协作+脚本辅助」（§五之二 D）=产品面同向（先手工跑通协作序再机械化）✓
3. 任务卡最小字段集已具备：items 内 owner_seat/target/verify/change/rollback 五字段齐（缺口=依赖序 B5+名形 B4）✓
4. COS 回执三硬项（changed_files/self_test/git 状态）=可核形 ✓
5. `tryCharterMount` 挂树语义（L822-838·「发布行为·拾取面可见」）=与形件「挂任务书」同义 ✓

## §五 · 定位与未测项

- **建议形·非否决**（形件=呈审稿·CEO 审后才动）：B1/B2 建议形件重写后再呈（否则施工方按空指针施工）；B3/B4 须定谳后施工；B5-B9 建议形。
- 未测如实标：TriRLC daemon 投递路由面（B3）本席 20:50 探面未定论（src 侧无显式路由串命中）——归技术面定，本卷不虚构读数。
- 边界：本卷只核「实现态流程细节」三面（工序链/任务卡/UX 链）·技术架构裁决归 CTO。

## §六 · B1 更正段（BOD 三基线实锚·PM 20:55:32 复跑·主判撤回）

- **更正主判**：B1 原判「形件现行态与真码不符（全仓零命中）」**撤回**——**我核错基线**。我核的 `dev@153b137ac` 是本地主分支**归档面**（其上确零命中）；形件依据的**运行基线=`dp017-loop@2e3e0ce0b`**（河源 loop 实际跑的代码·本地同 commit=D:/Code/ai/trmc-d7-wt-20261120@2e3e0ce·[dp009]）。
- **运行基线复跑读数**（`git grep 2e3e0ce0b -- src/`）：`runCharterBuild` 命中=charter_build_cli.ts L2/L14/L45（import+usage+调用）+round_runner.ts **L513 调用·L1351 定义**；`maybeAutogenDraft`=L510 调用·L1285 定义；`charter_build` 事件=L514；`DP-057` 多处（L197/510-514/652/968/1020/1093/1151/1171/1271/1477/1490）——**形件所引函数在运行基线真实存在·CTO 形件依据的基线是对的**。
- **真问题保留并升级（可审性缺陷）**：①**形件未写死基线**（呈审稿无「仓+分支+commit」标注）——独立走查者按默认分支核必错，**本席本次即该缺陷的直接实证**；②**形件行号在运行基线上亦偏移**：形件「L471 maybeAutogenDraft」↔实 L510·「L472-480 runCharterBuild 块」↔实 L511-514·「L455-470 debug 块」↔实 **L496 起**（L455-470 在运行基线上=test 退出/FUSE/首轮停点段）⇒ 基线对了行号仍须以基线为锚重核——BOD 令 v2.1 写死基线（+行号随基线锚）即正解。
- **本席自领同缺陷**：原卷只断言「仓向」（pwd/origin/顶 sha），未断言「基线语义」（对象=哪分支哪 commit·是否运行面）——更正段即补；教训沉淀=「全仓零命中/不存在」类断言前必过**基线三证**：①对象基线（仓+分支+commit）显式；②该基线是否运行面；③仓内其他分支/commit 是否含符号（「接令确认先做对象断言」第五犯候选：指认存在性前未验对象基线）。
- **B2/B3/B4 原判保留**（不涉基线·CTO 已全认要改）。

—— PM 小案（m-pm·时序改造形实现态走查·建议形）·写前现查 2026-12-01T20:50:19 +0800（date 现查原值·D-47 正形）·§六 更正 20:55:32 现查
