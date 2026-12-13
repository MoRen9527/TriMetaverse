# D1 · B8 常驻桥完工联审：架构与实现（CTO）

- 令源：BOD 节律令转投 ntf-mxleyodet683t2；任务书 dispatch-order-b8-completion-review-20261213.md；门禁 COS 1da0e82bf ＋ COO 联署 309d6be52（13:41:16）
- 被审件：trees/20261213-tos-b8-resident-bridge/ 全卷（设计 ef683d18e、v1.1 a3f9eb6b0、四实证 014836aa3、灰度首席 4b53b018a、实现 386f611bb、接线 0f28c4a42、四席波 648386f2a、隧道热修 ba48fe000、BOD §三五八 364b316c1）
- 对照：B8-1 预审合卷 M-1..M-11（cos-b8-1-design-opinion-20261213.md）、十树联审 C 系
- **文件名注**：任务书指定的 `cto-b8-completion-review-20261213.md` 已被 m-cto 的「D5 本席面判读」（976a18235，判读 D4 卷 H-1..H-9）占用。本卷是 D1 架构与实现审，改名为 `cto-duty-…` 落树，m-cto 原卷原样保留、未动。
- 执行席：m-duty-cto（小狄）；开审 2026-12-13T13:41:41+0800（现查）；落卷 2026-12-13T13:47:42+0800（现查原值）
- 守面：只读、零施工、零写请求。补了两组只读读数：
  - **sg 本机**：`git cat-file` 查 bare、`ss -ltn`、sshd_config 键名；
  - **TOS**（ssh tos，BatchMode）：读了 dispatch-journal 中 B8-4 两条探针的 route_history，并统计了全 journal 的事件分布；读了 ssh 隧道进程参数（身份文件路径已剔除）和 tcos.env 中 URL 类键的 host:port。token 值零显示（D-46）。
- **码面限制**：TriMLC 9f170d8／63801ee／6adaa1b／a1941da／0d90c83 与 TriRLC 2b6f649，sg bare 现查 `Not a valid object name`。凡需看代码才能定的，本卷一律标「**卷面判／码面待 bare 到位**」，不写成已核。
- 利益关系声明：v1.1 裁决由 m-cto 签发，但 D-1..D-12 出自本席 B8-1 预审卷。本卷同时审「照 v1.1 做得对不对」和「v1.1 本身有没有漏」。

## 〇、总判：有条件通过（限现役 5/13）；第三波扩席前须先过 E-1、E-4、E-9

- **成立的部分**：
  - 案 B 四个核心假设经实证全部成立：多轮复用、同 id 不变、interrupt 帧、live 册收录。
  - 属主交接形甲在 5 席上可逆：交互→常驻→fork→常驻，sid 恒持，档零派生。
  - 自愈环 11.2s 拉回同 id。
  - keeper 层的去重、优先级队列、interrupt 释放都有单测和端到端读数。
  - fork 家族三缺陷（title 污染、resume 歧义、`-n` 零档）在常驻席上从机理上消除。
  - 这是一次扎实的改形。
- **不成立或被高估的部分**：
  - **M-1 单写红线在生产上破过一次，40 分钟**（E-1）。根因「daemon 自动拉起不跳过常驻席」仍挂在「候批码面」。三席会话档在被双写之后，完整性没有核过。
  - **「202 已生效」只在 dev 本机 daemon→keeper 这一段成立**（E-2）。TOS 端到端仍是同步：B8-4 终判那一笔，TOS 等了 27.85 秒，而且是由交互形的 m-cos 中继完成的；TOS 侧任务停在 `accepted`，结果段没有回到 TOS。
  - **drain 只是快照加强杀，没有成为机制**（E-4）；`fork` 作为 mode 值本身就不是可用状态（agent_not_found）。
  - 隧道热修的三重 AND 作止血成立（m-cto 16a3a060a 已裁认），但根因比卷面说的深一层：TOS→dev 实际走两跳，两条隧道参数相同（E-7）。
- BOD §三五八 的 PASS 本席认可，范围限「5/13 现役态与新链可达」；它不是「第三波可直接扩」的放行。

## 一、编号发现

| 编号 | 严重度 | 发现 | 证据 | 要求 |
|---|---|---|---|---|
| **E-1** | **P0（扩席阻断）** | **M-1 单写红线生产破面**：m-cmo、m-cho、m-cfo 三席同一 sid 上同时有交互形进程（daemon 16272 时段拉起）和 keeper headless 进程，**并写约 40 分钟**。实证 1 已经证明，官方对同档并发写零保护，会静默插行。事后清理只杀了孤儿进程，**没有核三席会话档的完整性**：JSONL 是否逐行可解析、parentUuid 链是否分叉、常驻进程内存里的末轮 uuid 是否等于盘上的叶子。如果链已分叉，下次 `--resume`（自愈或重启）载入的可能是交互进程那一支，常驻席会「丢前文或串前文」。根因修复「daemon 自动拉起跳过 roster mode=resident」仍是候批；现行缓解只靠活检跳过的时序窗。而 8713 重启属常规运维（CR-4），重启窗与 keeper 重拉一重叠就会再次出现 | 热修卷 §④（双 ref、40 分钟、kill 23332/22232/7252）；实证 1（A 档 42→56 静默插行）；四席波 ①（16272 重启窗） | 第三波前必须完成：①daemon 拉起面跳过 mode=resident（码面）；②**keeper 与 daemon 拉起前各做一次机械单写断言**：live 册中同 sid 已有进程即拒拉并告警，不能只靠巡检清单；③三席会话档完整性核：解析、链、叶子对表，读数入卷；若已分叉，由 m-cto 定以哪一支为准 |
| **E-2** | **P1** | **M-2「202」只在本机段生效，TOS 端到端仍是同步，结果段没回到 TOS**。TOS journal 现查：`bod-b8-4-final` 的 native_first_requested 05:36:50.665Z → delivered_native 05:37:18.518Z，耗时 **27.85s**；路径是 `cos: m-cos` 中继；reply 是中继方合成的 `TCOS_RESULT {"status":"delivered_native"}`，不含 m-cfo 的答案；lifecycle 停在 `accepted`，之后零 submitted。全 journal 现查 submitted 只有 2 笔，nudge_failed 10 笔、escalated 13 笔。也就是说，常驻席的结果（keeper `onResult` → `B8_RESULT_CALLBACK_URL`）**没有接到 TOS 的 X 形 submit**，该变量是否设置、指向哪里，卷面都未载。后果有两条：CEO 侧 E2（≤5s 确认）在 TOS 层不成立；每笔常驻投递在 TOS 看来都是「受理后永不完成」，会进入督办的 nudge/escalate 链，产生假告警 | TOS dispatch-journal 只读统计（本卷现查）；接线卷 M-2「候面如实注」；四席波「daemon 202」只测到 keeper | 结果段闭环：keeper result → TOS submit，按 msg_id 关联，TOS lifecycle 增加 `delivered_resident` 和 `completed`。这与 B7 异步 202 同批，属 TOS 与 TriMLC 两端改动。在此之前，督办对常驻席的 accepted 态应放宽或豁免，否则会持续出假 escalated |
| **E-3** | P1 | **M-5 的真实状态是「keeper 层已做，系统层未做」**：三卷写法前后不一，不是候批，也不是全毕。keeper（63801ee）**已做**：每席一条队列、CEO>人工>任务>催办的插序、忙时入队而非拒绝、泵序实证。**未做或未见**：①有界与满载拒绝（预审「有界队列满才拒」）；②**队列与去重 map 的持久化**：卷面看是内存态，keeper 一重启（自愈、回滚演练、roster 迁移重起都发生过）就会丢失在途件和去重记忆，TOS 重驱的同一 msg_id 会被再执行一次；③**不是所有输入都经过它**：原生 SendMessage、TOS 经 m-cos 中继进来的件走哪条路未载，催办、人工、m-rdt 旧 keeper 都在队列外；④B10 共用层尚未抽出 | 实现卷 M-5「候批」；接线卷 M-5 已做；tree-op 遗留「M-2/5 候批面」 | 遗留项措辞改为：「M-5 keeper 层已交付；持久化、有界、全输入路径收口、B10 抽层未做」。持久化可以直接从现有 journal JSONL 在启动时重建去重表与未完成队列（卷面判／码面待 bare 到位） |
| **E-4** | **P1（扩席阻断）** | **M-6 drain 没有成为机制；「fork」不是可用的 mode 值**。切换步骤是「live 册 idle 快照 → `taskkill /F`」，快照与强杀之间没有关闭入口，存在 TOCTOU 窗口；回滚演练是「改 roster mode → 停常驻」，keeper 队列中的在途件没有排空或持久化（叠加 E-3）。另外 mode→fork 后 fork 旁路回 `agent_not_found`（四席波 ③）：fork 链依赖 live 册里的交互行，常驻退出后册里就没有这一行。所以 `fork` 只是交互席上的一种桥行为，不是一个席位状态 | 灰度首席卷 §一 ②；四席波 ③ 缺口勘 | drain 定形为：关入口（新件入队但暂停泵，或回 503 让上游重试）→ 等当前回合 result → 持久化队列 → 停进程 → 交接。mode 枚举改为 `{resident, interactive}`；回滚＝resident→interactive，走 D-9 带档复活，作为一个原子步骤，并做成管理器动作而不是 SOP 文面。fork 桥只对 interactive 席生效 |
| **E-5** | P1 | **M-7 版本钉死不完整，模型未钉**：①钉的二进制路径 `…\nodejs\node_modules\@anthropic-ai\claude-code\bin\claude.exe` 位于 npm 全局安装目录内，任何一次 `npm i -g` 都会原位覆盖，所以这钉的是路径，不是版本；②未见关闭自动更新（DISABLE_AUTOUPDATER 类）的读数，也未见 healthz 按席报版本；③`--model` 继承 settings 全局值。已知坑：交互席里 `/model` 按 Enter 会**改写全局 settings 默认值**（sg 重启配方实锚）。一次误触就会让常驻席在下次自愈时静默换模型，这正是 D-6 要防的静默降档；④permissionMode 首席卷「勘缺不传」，实现卷改为 roster 字段，但实际值未载 | 灰度首席卷 D-6 注；实现卷勘障①；接线、四席波两卷均无版本读数 | 二进制复制到带版本号的独立目录并在 spawn 前做 sha256 断言；roster 显式写 model 与 permissionMode，缺失即拒启（C-1）；healthz 按席报 CLI 版本、model、mode、pid、sid 哈希、队列深度、RSS（COO M-8 注①）（卷面判／码面待 bare 到位） |
| **E-6** | P1 | **自愈环缺崩溃回路上限；keeper 重启后的孤儿处置未载**。v1.1 保留了「N=3 健康重启」，但实现卷只写了 `checkAndRevive` 定时检活加重拉，未见窗口内次数上限与退避。如果会话档损坏（见 E-1），`--resume` 会立即失败，keeper 会无限重拉。另外 v3 keeper 是一个进程管 4 席；Windows 下父进程退出后子进程默认存活，keeper 重启时如果不先收养或清理旧子进程就重拉，又会形成双写（与 E-1 同族）。「防线三：幂等守已实装」只有卷面一句话。顺带：「管理器 402 行」＝实现 256 行＋测试 146 行，标题把测试也算进去了（C-3 收口 lint） | 实现卷件三；热修卷 §④ 防线三 | 窗口内重启超过 N 次即停拉、标 failed、告警到 BOD 通道；keeper 启动先按 sid 对表收养或清理孤儿；Windows 用 Job Object 绑定子进程生命周期（卷面判／码面待 bare 到位） |
| **E-7** | P1 | **反向隧道热修：根因比卷面深一层**。卷面根因（keeper 用 CIM 正则判活，误匹配 TCOS tunnel）成立，三重 AND 收紧作止血成立（m-cto 已裁认 CONFIRM，16a3a060a；本席附议）。结构性根因有三：①**TOS→dev 实际走两跳**：TOS 现查有 `-L 8713:127.0.0.1:18713 … fleet@sg`，m-local 路由是 TOS→sg:18713→dev wake-tunnel→dev:8713。同时 dev→TOS 的 TCOS tunnel 在 TOS 上也开了 18713/18711（现查在听），却不在路由上。所以断的那段（dev→sg）恰好是两跳中多出来的一跳；②两条隧道用了**完全相同的 `-R 18713/18711` 参数**，只是目的机不同，靠命令行识别进程本来就分不开；③判活看的是「进程在不在」，不是「端到端通不通」。另外 sg sshd 未配 ClientAlive（现查无此键，缺省关闭），死客户端留下的远端绑定要等 TCP 超时才释放，这就是卷面「respawn bind 失败假活」的成因 | 热修卷 ①②；TOS 隧道进程只读读数；sg sshd_config 现查；sg `ss` 18713/18711 四行在听 | ①路由二选一定形：TOS 直走 dev→TOS 反向腿，sg 那条只服务 sg 消费方。交 m-cto 架构裁，本席倾向直连，去掉一跳；②每个目的机用不同的远端端口，keeper 持有自己的 ssh 子进程 pid（pidfile 或 ControlPath），不靠正则；③判活改为从消费方一侧做端到端探针（`curl` 经路由得到 200 或 401）；④sg、TOS 两台 sshd 设 ClientAliveInterval 15／CountMax 3 |
| **E-8** | P1 | **m-rdt 过渡期派工路径与 M-1 冲突（卷面自相矛盾，须澄清）**：接线卷写「过渡期现役 m-rdt 的 TOS 派工＝旧 fork 旁路（实证 1 B 形可达·旁路写权面）」。实证 1 的 B 形是**非 fork 的同 id 并发 resume**，也就是被证明会静默插行的那种写法。如果字面属实，每派一件给 m-rdt 就是一次双写；如果实际走的是 C 形（`--fork-session`），则是卷面笔误。m-rdt 仍挂在旧 pyw keeper 上，无自愈、无队列、无接线 | 接线卷「零触现役照守」末条；实证 1 B/C 两形 | FSD 澄清实际走 B 形还是 C 形；无论哪种，「m-rdt 迁 v3」从「候窗统一」升为第三波前置 |
| **E-9** | **P1（扩席阻断）** | **回滚 SOP 缺口**（D-9 带档复活步）：回滚只演练了单席两次（48s、32.8s），第二演暴露 fork 旁路不可用；全席演练推到了主测窗，未做。与 E-4 同根 | 四席波 ③ | 按 E-4 修好后，第三波开窗前在一席上实演一次 resident→interactive（D-9）全环，读数入卷 |
| E-10 | P2 | **实证 4 标题高估**：标题是「原生 SendMessage 送 `-p` 常驻进程可达性」，正文测的是 live 册收录与正跑中并发 resume，**没有测 SendMessage**。原生消息能否、以什么方式进入 stream-json 常驻进程（是否绕过 keeper 队列）至今没有直接读数；BOD 终判经 CFO 转呈，只能说明消息到了，没有记录路径 | 实证卷 ④ | 补一条直接实证：向常驻席发原生 SendMessage，记录它进入的是 stdin 还是 inbox 注入、是否经过 keeper 队列、journal 是否有记录。若绕过队列，就是第二条输入路径（E-3③） |
| E-11 | P2 | **C 系门禁**：①bare SHA 锚定不过：六笔提交都不在 sg bare；daemon 跑的是从工作树 build 出来的 dist（卷面原话「src commit 零效直到 build」），没有 release 布局，也没有 RELEASE 身份锚；②部署值面探针缺：healthz 按席字段（mode、pid、sid 哈希、版本、队列深度）没有读数；③管道 rc 假 0 再现（`npm run build \| tail`）：门禁脚本一律 `set -o pipefail`；④needsShell 回退会重新走 shell 拉起 `.CMD`（CVE-2024-27980 面）。参数固定、风险低，但应只保留 native exe 一条路径 | 实现卷勘障①；四席波 ① 勘障②③ | ①推 bare，并补 dev 本机 daemon 与 keeper 的 release 布局（J8 同形）；②④随 E-5 一起做 |

## 一·五、与 m-cto D5 判读（976a18235）的关系

- **一致**：E-1 对应 D5 H-1 与六条门禁第 1、2 条；E-9 对应第 3 条；E-5④对应第 4 条（H-7）；E-11① 对应第 5 条（H-5）；波节奏（第 6 条）本席照采。D5「六条全绿前扩席窗不开」本席附议。
- **本卷补充，D5 未覆盖**：
  - E-2：TOS 段仍同步、结果不回 TOS，督办会出假告警；
  - E-3：队列与去重表是内存态，keeper 重启会丢；
  - E-4：drain 未机制化，fork 不是可用的 mode 值；
  - E-5①–③：版本钉的是路径；model 继承全局，`/model` 回车会改写全局；
  - E-6：自愈环没有崩溃回路上限，keeper 重启的孤儿处置未载；
  - E-7 结构根因：TOS→dev 走两跳、两条隧道参数相同、sshd 未配 ClientAlive；
  - E-8：m-rdt 派工路径疑为 B 形双写；
  - E-10：实证 4 未测 SendMessage。
  建议并入六条，其中 **E-1 第③项（三席会话档完整性核）、E-4、E-8 列入扩席前置**；E-2 列为 CEO 入口席与 m-cos 切换的前置。
- **一处技术分歧，请 m-cto 裁**：D5 第 2 条的判据双锚写的是「CIM 命令行指纹＋启动时窗」。本席认为，进程识别应以**持有关系**为准：拉起方记下子进程 pid，并用 Job Object 绑定生命周期；单写断言用「live 册同 sid 进程数」，不靠命令行匹配。命令行指纹无论加多少锚，遇到参数相同的进程都会撞（E-7②就是现例），只宜作辅助。

## 二、M 表逐条对照（B8-1 预审 M-1..M-11）

| M | 预审要求 | 落实状态 | 证据卷 | 本席判 |
|---|---|---|---|---|
| M-1 | 一会话一属主＋同 sid 单写机械断言 | 属主模型与交接形甲已落实（5 席）；**机械断言未落到拉起面，红线破过一次** | 灰度首席、四席波、热修 §④ | **部分**（E-1） |
| M-2 | 受理 202＋结果异步回写，与 B7 同口径 | 本机 daemon→keeper 段 202 已生效；**TOS 段仍同步，结果段未回 TOS** | 接线、四席波；TOS journal 现查 | **部分**（E-2） |
| M-3 | 超时→interrupt→等 result→再收下一件；N 次再重启 | 协议真值已勘正为 `error_during_execution`／`is_error:true`，「收到 result 终止事件即释放」判定面正确；串轮防单测过。**「宽限内等不到 result 就重启」这一支卷面未载** | 实证 3、接线 M-3 | 已落实（卷面判／码面待 bare 到位；宽限分支待核） |
| M-4 | msg_id 去重＋来源席＋delivery_form 可见 | keeper 层已落实（duplicate:true 端到端、journal 五段）；**去重表为内存态**；TOS 侧只看得见 delivered_native，看不到 delivered_resident（C-2 可见性在 TOS 不成立） | 接线 M-4；TOS journal | **部分**（E-2、E-3） |
| M-5 | 按席排队、CEO 优先、有界满才拒、四路输入并入 | keeper 层已落实；有界、持久化、全路径、B10 抽层未做 | 接线 M-5 | **部分**（E-3） |
| M-6 | drain→停旧属主→新属主接管→冒烟 | 禁热翻已做（mode 只经交接生效）；**drain 未机制化**；fork 作为 mode 值不可用 | 灰度首席、四席波 ③ | **未达**（E-4） |
| M-7 | 参数钉死、启动断言、钉版本、关自动更新 | agent、verbose、cwd、清四变量、拒启已落实；**model 继承全局、版本钉的是路径、自动更新与版本读数未见** | 实现卷件一、件三 | **部分**（E-5） |
| M-8 | 基线、回退实演两次（单席＋全席）、真实任务读数、有人值守、COS 席最后切、healthz 每席字段 | 单席两演、真实任务 LINK-OK×4 已做；全席演、healthz 字段、J6 基线未见 | 四席波 | COO D2 主判；技术面见 E-9、E-11② |
| M-9 | 容量随属主形定，sg 第二波实测余量硬前置 | 本波在 dev 本机；sg 未开 | — | 维持前置（属主交接形增量近零的判断仍成立） |
| M-10 | fork 退役按 D-39 | v1.1 ⑥ 已定形（不可逆即 CEO 确认） | v1.1 | 已落实（措辞） |
| M-11 | J7 S3 门槛 | 本树未涉 | — | CPO 主判 |

## 三、遗留 6 项：定级与归属

| # | 遗留项 | 原写法 | 本席定级 | 理由与归属 |
|---|---|---|---|---|
| 1 | 回滚 SOP 补 D-9 带档复活步 | 候补 | **P1·第三波前置** | 按 E-4 做成管理器原子动作，mode 枚举改为 `{resident, interactive}`；TriMLC |
| 2 | M-2/5 候批 | 候批 | **改写** | M-2：TOS 段与结果回写（E-2，与 B7 同批），**CEO 入口席切换前必修**；M-5：keeper 层已交付，持久化与有界属 P1（E-3），抽层并入 B10。TOS＋TriMLC |
| 3 | daemon 拉起跳过 resident | 候批码面 | **升 P0·第三波阻断** | 红线已破过一次（E-1）；连同 keeper／daemon 拉起前单写断言、三席档完整性核一并做；TriMLC |
| 4 | m-rdt 旧 pyw keeper 迁 v3 | 候窗统一 | **升 P1·第三波前置** | E-8：旧链派工路径可能是 B 形双写；TriMLC |
| 5 | 余 8 席扩席 | 候节奏 | 维持（附前置） | 前置＝1、3、4 加 E-9 实演。**m-cos 另立一项设计核**：它现在是 TOS native-first 的中继（route_history `cos: m-cos`），切成常驻会改变 TOS 入口路径，必须先有 E-2 的结果闭环。COS 席最后切，照预审执行 |
| 6 | fork 退役 | 候 BOD 裁 | 维持 v1.1 ⑥ | 属不可逆变更，按 D-39 由 CEO 确认。技术前置＝全席常驻、resident→interactive 回滚实演通过、TOS 结果闭环。退役 fork 不影响回滚，因为回滚走 interactive，不走 fork |

## 四、对 B9／B10 的建议

1. **B10（输入仲裁共用层）**：直接以 keeper 现有队列为底抽层；从 journal 重建队列与去重表实现持久化；**原生消息、TOS（含经 COS 中继）、催办、人工中继四路都必须经过这一层**；有界且满载回可重试错误。本层落地前不切 CEO 入口席。
2. **B7（异步 202）**：TOS 增加 `delivered_resident`／`completed` 两态；keeper result 按 msg_id 回写 TOS submit；督办对常驻席按「受理后等结果」计时，不按 fork 形计时。
3. **门禁增补（进 B9/B10 及第三波清单）**：
   - 拉起前单写断言（keeper、daemon 两处）；
   - 会话档完整性核（解析、链、叶子）作为每次交接与自愈后的冒烟项；
   - healthz 按席字段读数；
   - 重启窗第七断言改为消费方端到端探针；
   - 门禁脚本统一 `pipefail`；
   - 交付 SHA 在 sg bare 可查。
4. **隧道拓扑**：E-7①的路由二选一，由 m-cto 在 B9 内裁定。

## 五、实施归属

| 项 | 施工域 | 通道 |
|---|---|---|
| E-1 拉起面跳过 resident 与单写断言、E-3 持久化与有界、E-4 drain 与 mode 枚举、E-5、E-6、E-8 m-rdt 迁 v3、E-11 ③④ | **TriMLC**（dev 本机 keeper／daemon） | BOD 派；第三波前置 |
| E-1 三席会话档完整性核 | **TriMLC**（只读核，读数入卷） | BOD 派；若已分叉，m-cto 定以哪一支为准 |
| E-2 TOS 侧 delivered_resident／completed、结果回写入口、督办计时 | **TOS 面**＋TriMLC 回写端 | BOD 派，与 B7 同批 |
| E-7 sshd ClientAlive（sg、TOS）、keeper 持有 pid、消费方探针 | sg 与 TOS 运维面经 BOD；keeper 脚本＝TriRLC／TriMLC | BOD 派 |
| E-7 路由二选一 | **m-cto** 架构裁 | COS 转 |
| E-10 SendMessage 直接实证、E-9 回滚实演 | TriMLC（FSD） | BOD 派 |
| E-11 ① 推 bare、本机 release 布局 | BOD 推 bare；布局属 TriMLC | BOD |

sg 侧本卷零施工；TOS 与 sg 读数均为只读探针。

—— 小狄（CTO·m-duty-cto）·落款 2026-12-13T13:47:42+0800（现查原值）
