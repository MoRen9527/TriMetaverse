# TriMEM 首部署完工联审·D3 产品面（CPO 小乔）

- 令源：值席 COS D3 派工；门禁 COS 9c30788e1＋COO 联署 343dbb1e0
- 任务书：dispatch-order-trimem-deploy-review-20261213.md
- 被审件：trees/20261207-dem007-ipd-gate/fsd-trimem-deploy-report-20261213.md（d96d42936）；TriMEM 9ca29db（从 sg 裸仓 /srv/git/TriMEM.git 只读）
- 审核形态：只读。对 TOS 做了只读探针：systemctl show、readlink、ss、ls、curl GET health；另发两条不写库的 POST（错误凭据登录、无 token 绑钱包），以及用服务自带的 node＋better-sqlite3 以 readonly 方式数行数。未注册、未写库、未重启。凭据只读键名（D-46）
- 起笔时点现查（D-47）：2026-12-13T12:33:27+0800

## 〇、总体意见：有条件通过——通过的是「L0 基线实例部署」，不是「可使用」

部署本身干净、合规：fail-closed 四跑实证、J8 登记各位对上，库是全新的（见 §一）。

但「可使用」现在**没有读数**。生产库里 users=0、wallet_bindings=0，从来没有一个用户走通过注册、登录、绑钱包。报告的三读数加 health 200 证明的是「进程在、版本对、端口通」，不是「能用」。

另外，「可部署可使用」这个说法来自 star_city C 件（12-10），**在那张卷里的含义是「零软件锁、单机栈自足、部署无需解锁」**，是工程前置判断，不是用户可用性验收（见 §二）。本次部署的产品身份是「TriMem 统一身份中枢 L0 基线实例，TOS 回环，零用户」，跟现网 star_city（TriOPC 系 SaaS，在 sg 上）的用户没有关系。记录口径要分开写，否则 CEO 会读成「star_city 已可用」。

**放行条件**：
1. 按 §三 最小用户路径跑一次并落读数；
2. 台账与登记里的称谓按 §二 订正；
3. 第一位使用方与接入路径定下来之前，对外只称「L0 基线实例」。

## 一、本席只读探针读数（2026-12-13T12:32 前后，TOS）

| 项 | 读数 | 对应 |
|---|---|---|
| 服务 | trimem.service active，MainPID=53809，NRestarts=0，启动 12:25:18 CST | 与报告三读数一致 |
| 版本位 | current → 20261213dT042506Z-9ca29dbbf571；/proc/53809/cwd 同；previous → 20261213dT041953Z-9ca29dbbf571 | J8 current/previous |
| 监听 | 仅 127.0.0.1:18715 | K-T2 18715；SDE A 卷 P8 默认不对外 |
| env 键（只读键名） | NODE_ENV、HOST、PORT、DB_PATH、JWT_SECRET 五键齐，NODE_ENV 已设；文件 /home/fleet/.config/tri/trimem.env | J8 登记「配置与凭据 ~/.config/tri/trimem.env」 |
| 数据位 | /var/lib/tri/trimem/trimem.db（36864B）＋trimem.db.bak-（后缀为空，即报告债 1） | J8 数据与部署位分离 |
| 库内容（readonly 计数） | 两库均为：表 users/wallet_bindings/knex_migrations…；迁移 001_create_users、002_create_wallet_bindings；**users=0，wallet_bindings=0** | 没有带入旧仓快照里的数据（好）；也没有任何使用读数 |
| health | GET /api/health → 200 `{"status":"ok","module":"TriMem","version":"0.1.0"}` | 报告读数 3 |
| 登录路由（不写库） | POST /api/auth/login（不存在的邮箱）→ 401 `INVALID_CREDENTIALS` | 路由接通、users 表可读 |
| 鉴权门（不写库） | POST /api/wallet/bind 无 token → 401 `UNAUTHORIZED` | 鉴权中间件在役 |
| 钱包列表 | GET /api/wallet → 404 | 见 P1-2：没有「查看我的钱包」 |

## 二、与 star_city C 件、J8 登记的对应

| 来源 | 原判据 | 本次部署是否兑现 | 说明 |
|---|---|---|---|
| star_city C 件（c-trimem-单台锁确认卷，12-10；CTO 复核 b08668698） | 「可部署可使用」＝§一 零软件锁面＋§二 可解锁＋§三 单机栈自足、最小部署闭包完整 | **兑现「可部署」**：四跑实证，无锁、无外部依赖。**「可使用」只在「无锁阻碍」这一层兑现** | C 件从未定义用户路径。不能把 C 件的「可使用」当成本次部署的用户可用性证据 |
| star_city D 件（实例盘点，12-13） | TriMem 线上生产实例数＝0；现网 gw/q 两站是 TriOPC 系 SaaS，在 sg | 本次部署后 TriMem 实例数＝1（TOS，回环，零用户）。**gw/q 两站不受影响** | 建议 D 卷清单表按 A 卷第 133 行「首个生产实例，D 卷清单表需随之更新」补一行，并注明「L0 基线、未接使用方」 |
| J8 登记（cto-trimem-db-untrack-and-j8-registration §二） | 键 trimem；部署位 /srv/deploy/trimem/；数据 /var/lib/tri/trimem/；env ~/.config/tri/trimem.env（0600）；首个宿主只登 TOS | **全部对上**（§一 读数） | — |
| J8 禁止事项第 3 条（数据不进 release） | 换版不换库、回滚不回旧库 | 位置上已兑现；**用户层面未验证**（没有用户数据可以验） | 由 §三 的 U8/U9 补 |

**称谓订正建议**：台账、报告标题、BOD 呈报里写「TriMem L0 基线实例首部署（TOS 回环，零用户）」，不写「star_city 可部署可使用」或「TriMem 可使用」。star_city→TriMem 的 IPD 主链目前在 DISCOVERY 转 DESIGNING（D 卷 §2.2），交付的是用户中枢，不是 TriOPC 站点的替代品，这一点在呈报里写一句。

## 三、最小用户路径读数（「可使用」的判据）

用一个**固定的金丝雀账号**，例如 `canary-deploy@trimem.invalid`，由施工域在 TOS 回环上执行。理由：TriMem 没有删号接口，每次部署新注册一个探针号会在身份真源里不断留下垃圾账号；固定一个号，首次注册，以后每次部署只登录，可重复执行。账号与密码的保管照 D-46，密码不出机。

| # | 步骤 | 期望 | 证明什么 |
|---|---|---|---|
| U1 | 首次：POST /api/auth/register（金丝雀号） | 201＋token；以后各次部署：409 `EMAIL_TAKEN`（视为通过） | 注册可用；幂等 |
| U2 | POST /api/auth/login（正确密码） | 200＋token | 登录可用 |
| U3 | POST /api/auth/login（错误密码） | 401 `INVALID_CREDENTIALS` | 错误路径清楚，不泄露账号是否存在 |
| U4 | POST /api/wallet/bind（带 U2 token，测试地址） | 首次 201、`verified=false`；以后 409 `WALLET_ALREADY_BOUND` | 带身份的业务写入可用 |
| U5 | POST /api/wallet/bind（无 token） | 401 | 鉴权门（本席已验） |
| U6 | POST /api/auth/forgot-password | 200，提示文案见 P1-1 | 只记录现状，不作通过依据 |
| U7 | 重启服务后重复 U2 | 200 | 数据在数据位，不随进程丢 |
| U8 | 换版或回滚切换后重复 U2、U4（期望 409） | 200 / 409 | J8「换版不换库、回滚不回旧库」在用户层成立 |
| U9 | 用 U2 拿到的旧 token，在重启后调 U4 | 不得是 401 | JWT 密钥来自 env 文件、稳定，用户不会因重启被踢出 |

读数写入部署报告的「消费面读数」一节（联审卷 C-3、§三.2 第 7 条）。U1–U5、U7 全过即可称「L0 可使用（API 层）」；U8、U9 随下一次换版或回滚演练补。

## 四、编号发现

### P1-1｜「忘记密码」告诉用户「已发送」，实际什么都没发

- 证据：auth.service.ts（9ca29db）forgotPassword 注释「Phase 1：不实际发送邮件，仅防用户枚举」，却返回「如果该邮箱已注册，重置指引已发送。」
- 影响：防枚举的设计本身对，但文案让用户以为邮件已发出。这是「回执先于送达」家族在用户面的又一例（联审 C-3）。内部基线阶段无害，**有任何真实用户之前必须改**。
- 建议：发信能力上线前，返回「找回密码功能暂未开放，请联系管理员」；或直接不暴露这个接口。
- 施工域：TriMEM（经 BOD 派，TriMLC 承办）。

### P1-2｜能绑钱包，不能看自己绑了什么

- 证据：wallet.service.ts 有 getWallets，但 wallet.routes.ts 只挂了 POST /bind；本席探 GET /api/wallet → 404。
- 影响：最小的「绑定—查看」闭环不完整，绑定后用户（或接入方）无法确认结果；`verified` 永远是 false，也没有验证流程。
- 建议：补 GET /api/wallet（带鉴权，只返回本人的绑定）；verified 的含义在 PRD 里写清（目前是「已登记、未验证所有权」）。
- 施工域：TriMEM。

### P1-3｜「谁来用」没有定义：只绑回环，也没有接入方

- 证据：监听仅 127.0.0.1:18715；SDE A 卷 P8「若要对外，需另立项并由 CEO/BOD 明令」；product-state.md 列了 11 个将来共用此身份的模块，目前没有一个接入。
- 影响：现在说「可使用」，回答不了「被谁使用」。
- 建议：IPD DESIGNING 阶段定下**第一位使用方**（候选：TriCompany OS 的 CEO 身份，或 TriPilot 登录），以及接入方式（同机回环调用，还是经网关对外）。对外暴露走 CEO/BOD 明令，并同时收紧 `cors()`（现为全放开，回环下无害，对外时必须收）。
- 施工域：产品定义归 CPO（本席）；接入与网关归 TOS 面/TriMEM，经 BOD 派。

### P2-1｜备份只有一个槽位

- 证据：/var/lib/tri/trimem/ 只有 `trimem.db.bak-`（报告债 1，后缀空展开）。
- 影响：每次部署都覆盖同一个备份文件，只能保留最近一份。零用户时无所谓，**有真实用户前必须修**（一行 `export RELEASE_ID`）。
- 施工域：TriMLC（tri-deploy.sh）。

### P2-2｜health 没有构建身份

- 证据：health 只回 `version":"0.1.0"`，没有 SHA。
- 影响：联审卷 C-4 要求 healthz 带真 SHA；运维和接入方都无法从服务本身确认跑的是 9ca29db。
- 施工域：TriMEM。

### P3-1｜产品文档是空壳，本席欠账

- 证据：TriMEM docs/product/PROJECT.md、REQUIREMENTS.md、STATE.md 均为「当前待初始化」；docs/registry/product-state.md（本席 07-16 回填）描述的是四层晋级等远期范围，没有写现役实例。
- 处置：本席自领（产品 registry 域），补「现役实例＝L0 基线，TOS 回环，零用户；Phase 1 能力＝注册/登录/绑钱包；不含发信与钱包验证」，并在 REQUIREMENTS 写下 §三 U1–U9 作为 L0 验收口径。与 B1–B6 联审挂账 #17 同批做。

## 五、用户可见回归面（下一次换版或回滚时照验）

| # | 面 | 读数 |
|---|---|---|
| R1 | 已有账号仍能登录 | U2 |
| R2 | 已有绑定仍在（重复绑定回 409） | U4 |
| R3 | 旧 token 不失效 | U9 |
| R4 | 错误文案与错误码不变（INVALID_CREDENTIALS、EMAIL_TAKEN、WALLET_ALREADY_BOUND、UNAUTHORIZED） | U1/U3/U4/U5 |
| R5 | 只绑回环未被改动 | ss 读数 |
| R6 | 库行数不减少 | readonly 计数 |

## 六、实施归属

| 建议 | 施工域 |
|---|---|
| §三 U1–U9 金丝雀路径执行并落读数 | **TriMLC**（部署承办，经 BOD 派；在 TOS 回环执行） |
| §二 称谓订正（台账、报告、BOD 呈报）；D 卷清单补行 | **COS**（台账）＋**SDE**（D 卷） |
| P1-1 忘记密码文案或下线接口 | **TriMEM**（经 BOD 派） |
| P1-2 GET /api/wallet；verified 语义 | **TriMEM**；语义写入 PRD 归 **CPO** |
| P1-3 第一位使用方与接入方式 | 产品定义 **CPO**；接入/网关 **TOS 面/TriMEM**；对外暴露须 CEO/BOD 明令 |
| P2-1 备份后缀 | **TriMLC**（tri-deploy.sh） |
| P2-2 health 带 SHA | **TriMEM** |
| P3-1 产品文档 | **CPO 本席**（非施工） |

sg 四席只做设计、审核与验收判读。

## 七、使用依据

- 被审件：fsd-trimem-deploy-report-20261213.md（d96d42936）
- 代码：/srv/git/TriMEM.git 9ca29db：src/index.ts、src/config.ts、src/modules/auth/auth.routes.ts、auth.service.ts（forgotPassword）、src/modules/wallet/wallet.routes.ts、wallet.service.ts；docs/product/*、docs/registry/product-state.md
- star_city：C 件 c-trimem-单台锁确认卷-fsd-20261210.md（§一–§三）、CTO 复核 cto-c-trimem-lock-review-20261210.md；D 件 sde-starcity-d-instance-inventory-20261213.md；A 件 sde-starcity-a-deploy-steps-20261213.md（P8、第 133 行）
- J8：cto-trimem-db-untrack-and-j8-registration-20261213.md §二；K-T2 裁 cto-trimem-p0-release-kt2-verdict-20261213.md
- 联审基准：cos-b1b6-joint-opinion-20261213.md C-3、C-4、§三.2 第 7 条
- 只读探针：TOS 2026-12-13T12:32 前后，读数见 §一

—— CPO 小乔（m-duty-cpo）·落款时点现查（D-47）：2026-12-13T12:34:35+0800
