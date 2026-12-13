# B10 设计补节·holder 终形（headless adopt 串行形裁枝展开·C-2 勘正形落卷·UX 勘正行）

- sourceOfTruth: 本卷（B10-1 设计补节·M-1 终形承接·FSD 施工随 W0-2 窗）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 承接: CTO M-1 终形卷（cto-m1-final-permission-verdict-20261213.md·39aa0c7d6）§一「FSD 设计补节裁枝：主形骨架展开·备形骨架撤」+§二 4「UX 面连带勘正（FSD 设计补节执行）」+W0 门令卷附钉 3「FSD 设计补节纳 tcos-bod 现役对照节」
- M-1 终形（照载）: headless adopt 串行形转正定谳（W0-1 真谱 cancel/permission acp 面 -32601 零支持=两形权限交互面皆空·acp 备形硬优势清零失立）——**快照退形不启用**（续接有·P3 adopt 实证）

## §一 · holder 终形=turn 调度器（主形骨架五件）

1. **spawn 参数族**：holder 按 turn spawn `dsh headless --session-id <sid>`（headless JSON 输出面·P3 探针卷实证形）——每 turn 短命进程·stdio=turn 进程持有·holder 持调度权（stdio 唯一性每 turn 内成立+串行锁保证跨 turn 唯一）。M-7 fixture（required `--session-id` 族/forbidden `--resume`·W0-1 契约套⑥）为 spawn 断言基准。
2. **串行锁**：holder 内 turn 队列一次一 turn——C9 两级队列（L0 CEO 人工/L1 自动件·L0 恒前）的消费端即 holder 串行锁——同一时刻唯一 dsh 进程写会话（J9 单写入不变量·串行化保证）。
3. **adopt 流程**：holder 启动/重启→同 `--session-id` spawn→dsh adopt 续接（跨进程上下文保持·P3 LLM 效果实证·零损）→无既有会话态=新会话首 turn 即建。**续接=唯一属主自续接**（J9 禁第二写者不禁唯一属主续接正形对表）。
4. **turn 失败重试**：spawn 失败/非零退出/超时→重试（次数+退避 env 可配·兜底三律 fail-closed 非法值拒启）→重试耗尽=turn 标 failed 入 journal+告警照 M-11（值席 COS+CEO 推送·不走 BOD 通道）。**同 msg_id 重入队语义照 M-7**（打断/失败件不静默丢）。
5. **权限面结论=白名单 env 形**（M-8 升格唯一权限形）：dsh spawn 参数/白名单 env 分级配置（env 可配·清单外 fail-closed 挂 CEO 挂起队列知会面·CEO 件白名单级最高）——**中继零交互式权限协议面**（W0-1 实锚：headless 本然非交互+acp request_permission 方法面无）。

## §二 · 备形骨架撤（记录形·非删除历史）

- acp 长驻+快照退形**撤**——续接快照格式节不立（快照退形不启用）。
- 升版重勘窗随钉（M-1 终形 §三承）：dsh 升版若补 acp session/load 语义或 headless 权限交互面变化=重勘窗触发（版本升级姿态=契约套重跑绿+本两读数复勘）——**sessionCapabilities 声明 resume 而方法面无=rc 版声明与实现不同步·锁版防线正当其拦**（W0-1 契约套③④⑤即此类实锚）。

## §三 · C-2 勘正形落卷（W0-2 本体件·撤交互路由件改白名单形）

- **session/request_permission 应答处理器件撤**（原 B10-1 §一 C2 行勘正）：dsh 0.2.2-rc.2 方法面 -32601 零支持实锚（W0-1 真谱④）——交互路由件（路由到租约持有者 UI·InteractionPrompt）永无协议触发源——撤。
- 接管形=§一第 5 件白名单 env 形（M-8 唯一权限形·原「补充策略」升格）——「无租约=fail-closed 拒绝」语义并入白名单清单外 fail-closed 形（租约面约束由队列/租约层承担·权限面由白名单层承担·两层不混用照 M-5 补节铁律）。
- 同名撞车勘定注：十树联审卷 B1 条目另有「C-2 身份未绑对象」债族（daemon 身份未绑任务域/dispatch 来源席冒充/调用方键复用）——与评估卷 C2 同名异物。**本件 W0-2 执行口径=CTO 终形卷 §六（C-2 按勘正形执行=撤交互路由件）**；十树联审「身份未绑对象」债属 TOS 写入面深度债·未在本件码面施工范围（本件码面=B1-1 fail-open 清零）——**如实标记候 CTO 域裁**（技术债如实·不隐藏不越权扩面）。

## §四 · C1 勘正形（已 CONFIRM·照载）

- 中继 cancel=client abort 本地面+中继队列面排（session/cancel 协议面 -32601 零支持实锚·W0-1 真谱③）——被打断自动件**同 msg_id 重新入队**（journal 不丢件不双投·Q-2）——显式打断链：CEO「打断」→中继队列面排→turn 边界生效（headless 每 turn 一进程·turn 内 abort=进程级终止+turn 标 interrupted）。

## §五 · UX 映射表勘正行（B10-1 §五 表勘正）

| UX | 勘正形 |
|---|---|
| UX7 | 权限 prompt 子项=**无**（权限=白名单 env+挂起知会·无交互 prompt 面）——交互习惯面余项（租约面/打断面/回执面）照旧 |
| UX5 | 语义精化=**零进程可杀形**（headless 每 turn 一进程·TUI 退出断连接·turn 间本无进程可杀）——硬门不变（退出后无会话损·P3 adopt 续接为重启面兜底） |
| UX1/UX2/UX3/UX4/UX6 | 照旧（UX4 负路径双禁照 M-10 三项） |

## §六 · tcos-bod 现役对照节（W0 门令附钉 3·holder 设计吸取）

- **现役形**：tcos-bod 服务（pid 19362 区段·8709/v1/bod/stream）=现役 dsh stdio 持有方（「内一跳接 dsh」·M-4 归位定性卷 CONFIRM）——唯一 Popen=zstd 历史回放读面·sessions 目录只读·零直连 dsh 写面。
- **吸取点（holder 设计对表）**：①现役=服务进程内长持 stdio 形——holder 终形=turn 调度器（每 turn 短命进程）——**进程生命周期从长持转短命=重启/升级窗会话扰面归零**（relay/holder 升级零碰 turn 间会话态·v1.1 两层拆分初衷兑现）②现役重启行为=活体参照（pid 19362 的重启/续接/会话保持实测形态）——**活体细勘候 W2 施工窗**（零触现役红线·W0 不触活体·本节只载卷面可证信息）③接管时点照 M-4 裁（排 J7 S3 稳定后·8709 服务侧改路由或 bod-chat 单点改指 relay·过渡期零散布改写）。

## §七 · 只读试用期设计节（W1-4·P2 三条承·设计面落卷）

- **用途面**：新接入者（或 CEO 信任验证中成员）先以只读跟随态挂接——只收 update 扇出（§2.3 面）·零输入租约零 prompt 零权限应答——试用期满/信任确认→升级挂接形（租约竞争资格）。
- **鉴权形**：只读跟随挂接**同鉴权**（M-3 细则 5·N-10 采——X-Internal-Token+board 成员头同门·不因只读降门）；**journal 记挂接方**（挂接/解除事件入 journal·含挂接者身份与时间戳——审计面对表）。
- **试用期形**：env 可配（TRLC 面客户端标示只读态+中继面挂接分级——具体判据=挂接 token 的 caller 分级：B10-2 M-3 细则 3 CEO_TOKEN 形扩只读级 token 族·**键名/值面/轮换独立**照管理面分列铁律）——试用时长/转正判据=**候 COO/CPO 产能面定形**（本节只落客户端态标示+中继鉴权/journal 骨架·不越权定管理判据）。
- **客户端面（W1 已落形）**：StatusLine `seatBadge`（席位名段）+`readOnlyFollow`（只读跟随标示段「（只读跟随）」）——W1 静态形（bodMode 恒 true 占位）——W2 中继租约接线后动态化（租约持有者=可写态·无租约挂接=只读态）。
- **与 M-5 两层租约不混用**：只读试用=零租约态（非 relinquishing 非 transferred——状态机外挂接态·L1 队列零入队资格）——租约四态照 m5-lease-state-machine-supplement.md 铁律。



## 使用依据

- CTO M-1 终形卷（39aa0c7d6）§一/§二/§三+M-1 定形裁（6122f124e）定谳门条款
- W0 门令卷（cto-w0-gate-m4-verdict-20261213.md）附钉 2/3
- P3 探针卷（3b507d68e·adopt 实证）·W0-1 契约套卷（a0bce783f·真谱③④⑤⑥）
- M-5 补节（两层租约铁律·m5-lease-state-machine-supplement.md）
- M-4 归位定性（W0 门令 §二·tcos-bod 现役形态）
- v1.1 M-3 条 2/4+M-8（白名单形）+M-10（负路径三项）+细则 5/N-10（只读挂接同鉴权+journal 记挂接方）
- W1-5① 码面实锚（TriCompany commit·callerIdentity 反查形+requireCaller 401/403 二相门）

—— 小全（FSD·m-fsd）·落卷时点锚=git commit 时戳（§七 补节窗·date 现查原值随 commit）
