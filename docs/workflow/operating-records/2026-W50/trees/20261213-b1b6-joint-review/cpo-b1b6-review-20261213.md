# B1–B6 十树完工联审·R3 产品与验收面（CPO 小乔）

- 令源：BOD 联审令 ntf-mxlb8ujct8rlc2（CEO 11:54 直令）→ 值席 COS R3 派工；门禁两签齐（COO 40dc42249·11:57:50）
- 任务书：dispatch-order-b1b6-joint-review-20261213.md（a73678dc5）
- 审核形态：只读。读树卷、读 commit、在 scratchpad 快照里跑测试（git archive 导出，未动任何现役仓、服务、隧道或 token）。凭据值零显示（D-46）
- 基准：J3 卷（cpo-tos-arch-review-20261212.md）、J7④ 卷（cpo-design2-ceo-usage-migration-20261212.md）、J9 副笔（cto-cpo-tui-unify-assessment-20261212-sec-cpo.md）、J10 批次表（cos-ruling-j9-and-handoff-to-trimlc-20261212.md §三）
- 起笔时点现查（D-47）：2026-12-13T12:03:00+0800

## 〇、一页结论

| # | 树 | 结论 | 最重发现 |
|---|---|---|---|
| 1 | B1 写入面统一鉴权 | 有条件通过 | P1 调用方身份不唯一（dev 与 trirlc 两键同值；无 bod 调用方键）→ J3 A1「verifier 取鉴权身份」的归属语义打折 |
| 2 | B2 上报通道 | 有条件通过 | P2 T-14（TriRLC 侧 handler 接线）仍挂 CTO 裁，r-local 上报未端到端 |
| 3 | B3 board 规则 | 有条件通过 | **P1 CEO 机械闸没有闸住「CEO 本人」**：ceo 票凭据明文在 TOS 服务端 env，主测由 agent 代投 ceo 票通过 |
| 4 | ghost A 向修复 | 通过 | — |
| 5 | B4 会话可靠性＋超时梯 | 通过 | P2 只有错误上限（300s），用户面确认时延仍无机制（候 B7 异步 202） |
| 6 | TriMLC 隧道 keeper | 通过 | — |
| 7 | B5 监督运维 | 通过 | — |
| 8 | chat 清除改名 | **第一段通过；第二段（TriRLC 53fdcac）不通过** | **P1 415 处替换越界改了数据位与身份标识；原有用例 3 例由绿转红；CEO 的 TriCade 已装上这一版** |
| 9 | B6 织物安全 | 有条件通过 | P1 `/v1/bod/notify` 回 200 routed_to=bod，但 BOD 侧没有拾取机制（「回执先于送达」家族再现） |
| 10 | B6a sg 8710 影子退役 | 有条件通过（closed_partial 如实） | P2 CEO 终裁④后半「催办改走正确通道」现为过渡形，S6 G-b 未排 |

**本席最要紧的一件事：第 8 树第二段须返修，且最好赶在 12-21 撤别名窗之前。** 理由见 §一-8。

---

## 一、逐树意见

### 1. B1 TOS 写入面统一鉴权 —— 有条件通过

**CEO 意图对表**：联审里本席 J3 定级 P0 的 A1（执行席自报 `verifier:"bod"` 就能关自己的单）是 B1 的核心。B1 已把 close 改成须 board 成员头，verifier 取鉴权身份；BOD 主测 T1（无头 401）、T2（错 token 401）、T3（正 token 200 真走）四态全绿（§三四三 04685b8c6）。**A1 的防伪漏洞已堵上**，这一判据对准了意图。A12（COS_HANDLE 缺 r-local）已随 P1-1 单源修复。

**发现**

- **B1-F1｜P1｜调用方身份不唯一，审计归属打折。**
  - 证据：sde-w3-bod-fail-fix-20261212.md L17：CALLER_TOKENS={trimmc, dev, trirlc} 三把是「现值复用」；cto-caller-token-p2-verdict-20261213.md L20：`TCOS_CALLER_TOKENS.dev` 与 `TCOS_TOKEN_RLC` 是同值复制。同卷 L40：没有 bod 专名调用方键。B6 部署探针 journal 落 `from_caller=trirlc`（b6-deploy-report L35）。
  - 产品面影响：dev 与 trirlc 两个调用方在 TOS 看来是同一把钥匙，BOD 走哪把也只能记成 dev 或 trirlc。J3 A1 要的不只是「挡住伪造」，还要「journal 里能看出是谁做的」；J7④ E4（历史可得，带出处）和 E6（fallback 补登，msg_id 零重复）都依赖这一点。CTO 定 P2 是从「潜伏 401」角度看的；从产品契约看，归属不清应升 P1。
  - 建议：每个调用方一把独立键，值不复制；补 bod 调用方键；journal 的 from_caller 与 verifier 取键名。
  - 施工域：TOS 面（TCOS_CALLER_TOKENS 铸形；env 文件分出），经 BOD 派。

### 2. B2 上报通道（X1/X2/X3） —— 有条件通过

**CEO 意图对表**：CEO 终裁②「P0-1 修好直接切 X 形」照办；Y 形按触发条件制未建，与 BOD「可能仅兜底保留」一致。J3 A3（escalated 无出口）由 X2 的 /resume、/park 闭合；BOD 主测里 resume 对不合法状态回 400 `invalid_lifecycle_for_resume`，是显式报错，没有静默回落（§三四四 7ef3bee65）。

**发现**

- **B2-F1｜P2｜T-14 分段 PASS：TriRLC 侧 handler 接线仍挂 CTO 裁。**
  - 证据：B2 closeout_evidence「T-14 分段 PASS 如实注（TriRLC 侧 handler 接线=挂账候窗）」；台账 tick 03:16「T-14 候 CTO 裁面」。
  - 影响：r-local 14 席的进展上报不是端到端的。J7④ E3 要求「四域各 ≥1 件」，r-local 缺一腿就过不了。
  - 建议：T-14 不晚于 B8 完工段关闭，并列入 B8 完工联审的检查项。
  - 施工域：TriRLC。

### 3. B3 board 规则 —— 有条件通过

**CEO 意图对表**：四条规则与 CEO 终裁①逐条一致：reject 计入；禁自提自决；d39_class 必填；三类无 CEO 票即拒。BOD 主测全谱验证（§三四七 1db9390cb）。J3 A7（任一 full 成员单票即 approved、reject 不计）已闭合。bod 成员已按 consult+relay 引导入列，不持 approve（sde-bod-onboard L19-23）。

**发现**

- **B3-F1｜P1｜CEO 机械闸校验的是「有一张 ceo 身份的票」，而不是「CEO 本人投的票」。**
  - 证据：sde-b3-boardfix-20261212.md L39：`TCOS_BOARD_CEO_TOKEN` 明文放在 TOS 侧 `board-member-tokens.env`（600，fleet 属主）；board-store.ts L189-191 只看 `members.get(member_id).kind === 'ceo'`。BOD §三四七 S2a/S3 的 ceo reject 票和三类「补票 approved ×3」都是 agent 侧经 ssh 在服务端读 env 投出的。
  - 产品面影响：CEO 终裁①的原话是「D-39 三类须 CEO」。现在任何能 ssh 进 TOS 的席位都能以 ceo 身份投票，闸是机械的，但闸住的不是 CEO 本人。本席 J7④ E7（负）「BOD agent 无 CEO 亲手确认时以 ceo 身份投票 → 拒绝」在现形下**不成立**。
  - 建议：（a）ceo 凭据不落服务端明文，服务端只存 hash，明文只在 CEO 自己的客户端；或（b）三类动议的 ceo 票须带 CEO 带外确认（J4 G2、CTO F3 同批的「CEO 票确认形」）。在落地前，测试里代投 ceo 票须在卷里标明「代投，非 CEO 本人」，以免读者误以为 CEO 已确认。
  - 施工域：TOS 面（board 凭据托管与确认形），建议并入 B7，最迟随 B10 前的 CEO 写主切换门（J7 S3）。

### 4. ghost A 向修复 —— 通过

**CEO 意图对表**：两条判据「ghost 显式拒（非 delivered）」与「新席首投不误拒」直接对准了产品要害：之前给不存在的席派单也会回 delivered，调用方以为送到了。BOD 亲测 ghost=400 `SEAT_NOT_FOUND`、journal 零落痕；新席首投=200（§三四九 1df0fdaac）。

**发现**：无阻断项。旁注：同一家族问题（回执先于送达）在 B6 G-a 以新形态出现，见 B6-F1。

### 5. B4 TriRLC 会话可靠性＋TOS 超时梯 —— 通过

**CEO 意图对表**：BOD 主测拿到「重启后席位 resume 真跑，小贾真实应答」（§三五一 dabb06d66），这是 T-01（sessionId 落盘续档）在用户面最有说服力的读数。这条直接服务 M-004「经验上下文积累在谁的会话」。本席另核：53fdcac 的替换没有改到 seat-sessions 的数据根（01a38ad 起即为 `LOCALAPPDATA/trirlc`），B4 成果不受第 8 树影响。

**发现**

- **B4-F1｜P2｜超时梯只解决「最坏多久报错」，没有解决「CEO 多久看到确认」。**
  - 证据：BN2 `TIMEOUT_LADDER` cli240<daemon270<executor285<tos300；`POST /v1/dispatch` 仍同步等桥跑完一个 LLM 回合（J3 B5：m-sg 59s vs r-hy 6.8s）。
  - 影响：J7④ E2 要求确认 ≤5s、规范表述回复 ≤30s，J4 待裁第 7 项的 SLO 也是这一口径。按现形，下令后可能挂 300s 才知道失败。
  - 建议：异步 202＋入队回执（J10 批次表 B7「dispatch 异步 202」）须排在 J7 S3 之前，见 §三-1。
  - 施工域：TOS 面＋四域 daemon。

### 6. TriMLC 隧道 keeper 入库 —— 通过

**CEO 意图对表**：验收把「临时进程形=不通过形」写进了判据，并有断线自愈演习（kill 后 68s respawn，af15b5d9a）。这是一次以真实行为验收的好例子。

**发现**：无阻断项。告警的去向放到 B6-F2 一并说。

### 7. B5 监督运维 —— 通过

**CEO 意图对表**：用户可见面有两处实打实的改进：healthz 带 supervisor、board、build 三段，以及构建身份（运维一眼能看出跑的是哪一版）；催办带正文，收件席不用再回头查「催的是什么」。BOD 主测发现 config/snapshot 与 /v1/audit 开放，按批次划给 B6 闭合，处理得当。

**发现**：无阻断项。

### 8. TriMLC chat 清除改名 —— 第一段通过；第二段（TriRLC 53fdcac）不通过

**CEO 意图对表**：CEO 09:39 令「清之前请示 CPO/CTO 评估可删再清除」照办（本席评估卷 6225912ab＋CTO 卷 b8d7b90a0），BOD 三项不可删面也做成了机械闸。**第一段（TriMLC src/tui 全删、cli.ts 接线清、test/tui 清）通过**，与 J9「统一到一个 TUI」方向一致：TriMLC 自有 TUI 退场，后续统一界面只剩 r-ink-tui 一条线。

第二段出了问题。CR-5 首轮 FAIL 后来被 BOD 认定是本地主检出滞后造成的假 FAIL，但在认定之前，FSD 已按 FAIL 做了「415 处小写 trilc 全谱替换」（TriRLC 53fdcac，34 文件）。替换用的是一条正则，命中范围超出了 CTO 补裁卷（cto-servicename-aliasref-verdict §三）定的「应改类＝帮助/Usage/示例＋日志前缀＋错误消息」。

**发现**

- **CR-F1｜P1｜替换越界：把数据位、配置位、服务身份当文案一起改了。**
  - 证据（53fdcac diff，逐项）：
    - 默认数据根 `LOCALAPPDATA/trilc` → `LOCALAPPDATA/trirlc`（src/config/env.ts、src/cli.ts L240/L873/L1500/L1614）；
    - 项目登记固定路径 `%LOCALAPPDATA%\trilc\project-registry.json` → `...\trirlc\...`（src/project/project-registry.ts）。注意这条路径按设计**不随 TRILC_DATA_DIR 覆盖**，设了环境变量也躲不开；
    - 项目级 MCP 配置 `{cwd}/.trilc/mcp.json` → `.trirlc/mcp.json`（src/mcp/mcp-config.ts，cli.ts 写入目标同改）；
    - macOS 服务标识 `com.trimetaverse.trilc` → `com.trimetaverse.trirlc`（src/daemon/constants.ts）；
    - 初始化同步的固定 git 身份 `trilc@tri.company` → `trirlc@tri.company`（src/company/init-sync.ts）。
  - 对照：10-01 的 lg-059 改名（TriRLC f45885e）明确把「TriLC Init Sync 固定身份、TRILC_* env、服务注册簇、systemd unit 模板」列为**兼容面保留**。53fdcac 把同一类东西在小写形上推翻了，也没有走 CTO 分类。
  - 用户面后果：已登记的项目在下次运行时「消失」（磁盘资产还在，登记表读不到）；各项目 `.trilc/mcp.json` 里配的 MCP 服务器静默失效；未设 TRILC_DATA_DIR 的 CLI 调用会换到另一个数据目录（会话列表、初始化状态、密钥缓存都可能找不到）；macOS 已装服务与新标识对不上。
  - 读数矛盾旁证：cli.ts L608-610 的注释原本记录了 12-12 的真实事故「trilc/trirlc 两目录并存，resume 桥误读 trilc 致全 miss」，替换后变成「trirlc/trirlc 两目录并存」，事故记录本身被抹平了。
  - 建议：53fdcac 中上述五类回退到旧值。「统一数据根到 trirlc」本身可能是对的（12-12 的双目录事故说明值得统一），但须作为一件独立的数据迁移来裁：要有新位缺失时读旧位的兼容逻辑、一次性迁移和回滚，由 CTO 定形、本席定用户面验收，不能夹在文案改名里顺带改。
  - 施工域：TriRLC（回退＋兼容读）；TriCade 安装位随后同步（见 CR-F3）。

- **CR-F2｜P1｜原有用例由绿转红，返修后没有重跑门禁。**
  - 证据（本席在 scratchpad 快照上实跑，git archive 导出，node v18.20.8，tsx）：同三个测试文件（env-fallback / project-registry / init-sync），**201666c：30/30 通过；53fdcac：27/30，失败 3 例**：
    - 「未设 TRILC_DATA_DIR 时回退 LOCALAPPDATA/trilc/.env」；
    - 「fixed path: default resolves to %LOCALAPPDATA%/trilc/project-registry.json」（实得 `/home/fleet/trirlc/project-registry.json`）；
    - 「init-sync 五维收集与单维降级」（断言 `user.email=trilc@tri.company`）。
  - 过程：CR-2（STE 门禁）发生在 CR-3 首次完工之前；CR-3 因 FAIL 退回补齐后，验证只有「build 零错＋--help 计数＋M4.5 冒烟」，TriRLC 全量测试未重跑。这三例正是原测试替我们守着的兼容面。
  - 施工域：TriRLC（STE 重跑全量门禁）。

- **CR-F3｜P1｜CEO 的 TriCade 已装上 53fdcac，但验收只验了 `--help`。**
  - 证据：carryover/tricade-dist-update-53fdcac-20261213.md：验证点 B 为 `node '...\TriCade\trilc\dist\cli.js' --help | Select-String 'Usage: trirlc'`；台账 3143 据此销账（BOD §三五五 63737a34f）。
  - 产品面盲区（即台账 3136 所说的消费面盲区，没有真正关上）：
    1. 验的是「用 node 直接跑 dist」，**不是 CEO 平时敲的那条命令**。TriCade 的命令入口（PATH 上的 shim、快捷方式）叫 trilc 还是 trirlc、敲 `trirlc` 能不能找到，没有读数；
    2. 没验数据连续性：CEO 已登记的项目、会话历史、密钥缓存在新版下是否还在（CR-F1 的五类直接落在这里）；
    3. 安装位现为手工拼装：dist 拷自 dev 构建，七个依赖包用 robocopy 从 dev 主检出 node_modules 拷入 Program Files。安装器/打包流程不知道这次变动，下次 TriCade 升级会覆盖或冲突，状态不可复现。
  - 建议：CR-F1 回退版出来后，CEO 安装位须再走一次，验收按 CEO 实际使用路径列清单（见 §三-4）。
  - 施工域：TriRLC（构建）；TriCade 打包面（TriMLC 承办，经 BOD 派）；CEO admin 窗执行。
  - 候件：本席在 sg 读不到 CEO 机器上的 TriCade 启动环境（TRILC_DATA_DIR 是否设定、`%LOCALAPPDATA%` 下 trilc 与 trirlc 两目录现况、PATH shim 名），**如实标候件，不推断**。请本地域读一次后补入。

- **CR-F4｜P2｜旧名提示语被反向替换：用新名调用反而提示「过渡期别名」，用旧名调用不再提示。**
  - 证据：53fdcac src/cli.ts L1464-1465：`legacyBinInvocation('trirlc')` → 输出「命令已正名为 trirlc（trirlc=过渡期别名，M3 版本移除）」。
  - 影响：CTO 形 b 裁定（cto-alias-window-cap-label-verdict §一）要求兼容窗期间「启动日志/帮助文本加退役预告行，用户侧可见」，并定 12-21 撤别名。现在：（a）每次用正名都收到一条错误的 stderr 提示；（b）真正在用旧名的人收不到任何预告；（c）提示写「M3 版本移除」，与 CTO 定的 12-21 不一致。**如果 12-21 照原计划撤别名，旧名用户会在没有任何预告的情况下直接断掉。**
  - 建议：提示恢复为检测旧名 trilc，文案改为「trilc 将于 2026-12-21 停用，请改用 trirlc」；提示上线满一周再撤别名，来不及就顺延一个周窗。
  - 施工域：TriRLC。

- **CR-F5｜P3｜本席欠账：产品真源未随施工更新。**
  - 证据：TriMLC docs/registry/product-state.md 标题仍为「TriLC Product State」，L15 仍写「TriPilot（chat webview + CLI 双入口）」；TriRLC 同文件同样未注 chat 投影面的变化。本席评估卷 §三③ 承诺「product-state.md 随批勘正，CPO 面随施工批执行」，未兑现。
  - 处置：本席自领，联审合卷后在本席域内（产品 registry）补写，不占施工域。

- **CR-F6｜定性回复（CTO 候 CPO 一句话件）**：TriMLC 的 `capabilities: ['chat']`（init-sync.ts L229）→ **TriMLC 的 chat 能力永久下线**（M 面人机入口走 claude code 吸收路线与 TriPilot），标签清除。P3，随 12-21 窗或下一个 TriMLC 小笔顺手做。施工域：TriMLC。

### 9. B6 织物安全 —— 有条件通过

**CEO 意图对表**：admin 门 fail-closed 已在活体上生效，无 token 四个写面全部 401（b6-deploy-report L34），B5 主测发现的两个开放端点已闭合。

**发现**

- **B6-F1｜P1｜`/v1/bod/notify` 回 200 `routed_to=bod`，但 BOD 侧没有拾取机制。**
  - 证据：b6-deploy-report L35：200 `routed_to=bod`＋journal `bod_notify=1`；ste-b6-5 L43 与技术债①：「BOD 侧收到」的拾取机制属 S6 后半，未建。
  - 影响：调用方拿到的是「已投给 BOD」，实际只是写进了 journal。这和 ghost 修复前的「delivered 给不存在的席」、J3 A10 的「桥通当作 native 通」同属一个家族：**回执先于送达**。B6a S6 一旦把催办切到这个入口，催办就会「成功地」进入一个没人读的地方。
  - 建议：拾取机制落地之前，入口回 202 `pending_pickup`（或在回执里明确 `delivered=false`），不回 routed_to；S6 切换的门禁须包含「BOD 侧确实收到」的读数（B6a S6 原判据第三条已经这么写了，照它执行）。
  - 施工域：TOS 面。

- **B6-F2｜P2｜告警门只验到「代码里有这行字」，没验到「有人收到告警」。**
  - 证据：b6-1-keeper-unit L19、ste-b6-5 L27：断言为 `grep -c "ALERT tunnel down"`=1；部署演习时 ALERT 行没出现，原因是 TriMLC-Watchdog 先一步把隧道拉起来了（b6-deploy-report L14，「竞速掩盖」）。告警的消费者只有 keeper 日志文件。
  - 影响：T-18 的产品意图是「断了有人知道」。现在既没观察到告警实际触发，也没有人会去读这个日志；同一条隧道还有两个监督者在抢着自愈（keeper 与 TriMLC-Watchdog）。
  - 建议：告警接到一个有人看的出口（值席汇录或 ops-alert，顺带落实 J3 A11 的词条分装）；补一次在 Watchdog 暂停下的演习读数；两个监督者的分工由 CTO 定一个。
  - 施工域：TriMLC/TriRLC（keeper）、TOS 面（告警出口）。

- **B6-F3｜P2｜批次表 B6 行的「TriRMC 门形 fail-closed」未在本树施工。**
  - 证据：J10 批次表 B6 行含此项；ste-b6-5 L43「TriRMC 门形 fail-closed=河源独立仓候 CTO/域席排」。
  - 建议：列入挂账总表并定施工窗（见 §二-5）。施工域：TriRMC。

### 10. B6a sg 8710 影子退役 —— 有条件通过（closed_partial 如实）

**CEO 意图对表**：CEO 终裁④前半「影子退役」彻底：pid 停、8710 零监听，补发催办 delivered。后半「催办改走正确通道」现为过渡形，经 8712 notify 转发，并非 TOS 统一链；S6 blocked，树以 closed_partial 如实收口，没有虚报完工。

**发现**

- **B6a-F1｜P2｜S6 的 G-a 已在 B6 落地，G-b（sg caller 凭据配发）没有排期。**
  - 影响：催办过渡桥会无期限运行下去；一旦 S6 切换，又会撞上 B6-F1（入口无拾取）。
  - 建议：G-b 与 B6-F1 的拾取机制同窗做，S6 判据保留「BOD 侧收到」不降级。
  - 施工域：SDE（sg caller 凭据，经 BOD 派）＋TOS 面。

---

## 二、跨批共性问题

1. **验收读数停在代理层，没到消费面。**
   - 实例：B6 告警门 = 文件里 grep 计数（B6-F2）；TriCade = `node cli.js --help`，不是 CEO 的实际入口（CR-F3）；chat 改名首轮自测 = `trirlc chat` 词面计数，假阴性（fsd-cr3 退回段 FSD 自认）；G-a = 200＋journal，不是 BOD 收到（B6-F1）。
   - 共同点：门禁面与活体面分开判，各自都没错，但「最终用户看到什么」这一问没有人负责。

2. **「回执先于送达」家族反复出现。**
   - 实例：ghost delivered（已修）→ B6 routed_to=bod（新）；J3 A10 桥通当 native 通（候 B7）。
   - 产品契约应统一：只有在有确定消费者的情况下才回「已送达」类回执，否则回 202 加待取状态。

3. **身份与凭据的副本问题，削弱了 A1/A7 的意图。**
   - 实例：调用方键三把复用（B1-F1）；ceo 凭据服务端明文、agent 可代投（B3-F1）；B4 主测发现「同键多副本未同步」（CTO P2 卷）。
   - 共同后果：机械闸和审计都在，但「是谁」这一项不可信。

4. **返工改动绕过了原有的分类与门禁。**
   - 实例：53fdcac 在（后被认定为假的）FAIL 压力下扩成全谱替换，越出 CTO 分类，没重跑 STE（CR-F1/F2）。
   - 规则建议：退回补齐的节点必须重跑该节点的门禁；改动超出原评估卷范围时，先回评估席。

5. **「分段 PASS／如实注」在累积，CEO 那边缺一张总表。**
   - 当前悬置项：T-14 接线（B2）；TriRMC fail-closed（B6）；S6 G-b（B6a）；BOD 拾取机制（B6）；keeper 活体告警（B6）；12-21 撤别名（chat）；服务名 TriLC 候批窗（chat）；caller 键副本债（B1/B4）；ceo 凭据托管（B3）。
   - 每件单独看都如实，但合起来就是 CEO 眼中「十树全闭」与实际之间的差距。建议 R4 合卷附一张挂账总表：件名、施工域、目标窗、owner。

---

## 三、对 B8 以后节奏的建议

1. **B7 不能继续往后排。** 本席与 R4 初稿 G-1 同判。B7 的四件里有两件是 J7 S3 和 B10 的硬依赖：
   - 「dispatch 异步 202」是 E2（≤5s 确认）和 J9 Q-2（CEO 输入入队回执）的唯一实现路径；
   - 「名册/成员面对齐 M4.5」决定 E3「四域各 ≥1 件落常驻」能不能在 r-local 计数上看见（J3 A5/A9）。
   - 建议：B7 中这两件与 B8 并行；model_tier 契约化、native-first 四域弹证可以排在 B8 之后，但须排在 B10 之前。B3-F1 的 ceo 凭据托管也并入 B7。

2. **B8-1 设计段送审时，本席会对照的产品判据**（提前告知，便于设计卷自带）：
   - E3：问常驻 COS「刚收到的 msg_id」答得出，journal 记 `delivery_form=resident`；
   - 投递后常驻会话里不再产生 `<seat>-fork-<taskId>` 会话（J3 A4 的源头）；
   - 新形态下，催办和后续追问落在同一个常驻会话里（J3 B4 指出的「每次催办再开一个新 fork」）；
   - 对 CEO 的时延：投递落常驻后，同步等待会不会更长，与第 1 条的异步 202 一起看。

3. **每批完工门加一项「消费面读数」**：至少一条读数来自真实接收方，例如席位回复、BOD 收件、CEO 实际入口、告警实际到人。只有门禁面读数的，结论最高给「有条件通过」。

4. **凡改到 CEO 手上东西的批次（CLI 名、安装位、TUI、bod-chat），在 CEO admin 窗之前加 CPO 用户路径预验**。清单至少四项：
   - CEO 实际敲的命令能跑通；
   - 已有数据（项目登记、会话、配置、密钥缓存）新版下仍在；
   - 回滚一行可用；
   - 安装位变动能回写到打包流程（不留手工拼装态）。
   - 本席可以出清单、做预验判读，sg 不施工。

5. **改名、路径类改动强制用分类表**：对用户可见的文案 / 标识与路径 / 数据位，分三类，后两类须 CTO 签。

6. **12-21 撤别名窗加前置条件**：CR-F4 修好、正确的退役预告已上线满一周。不满足就顺延一个周窗。

---

## 四、实施归属

| 建议 | 施工域 | 备注 |
|---|---|---|
| CR-F1 53fdcac 五类回退＋（另裁）数据根统一迁移与兼容读 | **TriRLC** | 迁移形由 CTO 定，用户面验收由 CPO 定 |
| CR-F2 TriRLC 全量门禁重跑 | **TriRLC**（STE） | — |
| CR-F3 TriCade 安装位按回退版重装＋按用户路径验收＋回写打包流程 | **TriMLC**（打包承办）＋CEO admin 窗 | 本席出验收清单 |
| CR-F4 旧名提示修正＋12-21 窗前置条件 | **TriRLC** | 窗期由 COO 排 |
| CR-F6 TriMLC `capabilities:['chat']` 清除 | **TriMLC** | P3 顺手做 |
| CR-F5 product-state.md 勘正 | **CPO 本席**（产品 registry 域） | 非施工 |
| B1-F1 调用方独立键＋bod 调用方键 | **TOS 面** | 经 BOD 派 |
| B3-F1 ceo 凭据托管／CEO 票确认形 | **TOS 面** | 建议并入 B7 |
| B4-F1、§三-1 dispatch 异步 202 | **TOS 面＋四域 daemon** | B7 前移 |
| B2-F1 T-14 handler 接线 | **TriRLC** | 不晚于 B8 完工段 |
| B6-F1 bod/notify 拾取机制，拾取前改回 202 | **TOS 面** | 与 B6a S6 同窗 |
| B6-F2 告警出口＋Watchdog 暂停下演习＋两监督者分工 | **TriMLC/TriRLC**＋**TOS 面** | 分工由 CTO 定 |
| B6-F3 TriRMC 门形 fail-closed | **TriRMC** | — |
| B6a-F1 S6 G-b sg caller 凭据 | **SDE**（经 BOD 派）＋**TOS 面** | — |
| §二-5 挂账总表 | **COS**（R4 合卷附表） | 治理面 |

sg 四席（含本席）只做设计、审核与验收判读，上表施工件一律经 BOD 派往对应域。

---

## 五、使用依据

- 十树 tree-op、node-status、briefs 与执行卷（各树目录，见任务书 §一）
- BOD 终判记录：§三四三 04685b8c6、§三四四 7ef3bee65、§三四七 1db9390cb、§三四九 1df0fdaac、§三五一 dabb06d66、§三五二 752e6b2c0、§三五四 4df098115、§三五五 63737a34f、§三五六 244478ab2
- 台账：open-items-ledger 3136、3137、3140、3142、3143
- 代码：TriRLC 53fdcac 与 201666c、f45885e（lg-059 兼容面先例）、01a38ad（seat-sessions）；TriCompany 审计克隆 origin/dev（e482bca；部署版 43fef7c）src/os/board-store.ts L189-191、server.ts L244、seat-registry.ts L209
- 实测：scratchpad 快照（git archive 导出，未动现役仓）三测试文件，201666c 30/30、53fdcac 27/30
- 本席基准卷：J3 cpo-tos-arch-review-20261212.md、J7④ cpo-design2-ceo-usage-migration-20261212.md、J9 副笔、本席 chat 评估卷 6225912ab

—— CPO 小乔（m-duty-cpo）·落款时点现查（D-47）：2026-12-13T12:05:16+0800
