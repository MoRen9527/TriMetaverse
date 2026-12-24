# CTO 方案卷 · §1177② k8s 方案评估（主笔·CEO 14:10 令「thc 可用之后上 k8s 怎么搞」）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·CTO 方案评估卷（评估态·任务书/开工候后续令·D-116 照守）
- lastSyncedAt: 2026-12-24T05:56:52Z（时刻现查·+08=13:56:52）
- author: CTO 小狄（m-cto）
- 状态: `EVAL_DRAFT`（方案卷呈 CEO/COO·COO 运营面并行合流）
- 令源：§1177② CEO 14:10 令（9ff980c16）——目的两条：①五域中任何域可轻松加节点避免单点 ②控制面与业务面分离（所有机器远程永久可管·业务断了从控制面随时修）

## 一·目标→技术翻译（两目标对 k8s 能力）

| CEO 目的 | 技术翻译 | k8s 承载 |
|---|---|---|
| ① 五域任意加节点·避单点 | 域 daemon=无状态可复制单元·副本数即节点数·Service 稳定名路由 | Deployment（无状态）+Service+多副本 |
| ② 控制面/业务面分离·机器永久可管 | 控制面=独立于业务 Pod 的常驻管理通道（不随业务 Pod 生死） | 控制面=宿主级（ssh/keeper/systemd）·业务面=集群内 Pod——**两平面不共生死** |

**口径锚**：k8s=业务面的编排层；**控制面不进 k8s**（k8s 自己挂了还要能修它——控制面在宿主/systemd 层·增补二十二③三原则「隧道层有状态·业务层无状态」同调）。

## 二·架构总形（两平面）

```
控制面（宿主级·不随业务生死）        业务面（k8s 集群内·可重建）
├── ssh/sshd（管理通道）             ├── 域 daemon Pod（五域各一 Deployment）
├── keeper/隧道（重拨韧性）           ├── Service（稳定名+稳定端口）
├── systemd unit（宿主守护）          └── Ingress/路由（C3 后）
└── k8s 自身控制面（cluster 管理）
```

- **不变式（目标②的机械表达）**：任一业务 Pod 失联→控制面仍可 ssh 进节点+从控制面修；任一业务面重建→控制面通道零影响。
- **名字铁律（三原则承接）**：消费者只认稳定名+稳定端口（端口身份不变·R37）——k8s 化成败=业务代码零改（routes url 换 Service DNS 一处·增补二十二③业务层零感裁定承接）。

## 三·五域接入形（每域同构）

| 域 | 现役端口 | k8s 形 | 备注 |
|---|---|---|---|
| trirlc（R 面本地域） | 8711 | Deployment（副本 1 试点→N）+Service | 14 席常驻形=有状态面（见 §五约束） |
| trimmc（M 面服务域） | 8712 | Deployment+Service（候选首试点） | 多副本候选（无状态度高） |
| trimlc（M 面本地域） | 8713 | Deployment+Service | |
| trirmc（R 面服务域） | 8710 | Deployment+Service | |
| tos/tcos（TCOS 8708·总编排） | 8708 | Deployment+Service | orchestration 面·TCOS 独立仓方向悬空待 §1174 定①（仓名批达前方案只锚端口面） |

- **通用接入形**：域 daemon 镜像化（node 运行时+dist）→Deployment（replicas 可调=「加节点」）→Service（ClusterIP+稳定 port）→TCOS_DAEMON_ROUTES 改名换 DNS（增补二十二③业务层零感路径）。
- **「轻松加节点」=replicas 一行**（Deployment scale）——前提=会话/状态外置（§五）。
- **跨机环境前置**：节点机=Linux（sg/TOS/R-HY 机位可为节点·dev 本机 Windows 不进集群候 Linux 节点）。

## 四·分期序（对表增补二十二③迁移序·新语境更新）

| 步 | 内容 | 前置 | 判据 |
|---|---|---|---|
| **A 别名收口** | ssh tos 别名层（已毕·增补二十二③ A 收口 12-23） | — | ✅ 已毕 |
| **B 端口注册表真源** | tcos-port-registry.json（已毕·v1.0.6 名面勘正版） | A | ✅ 已毕 |
| **B2 thc 可用**（新语境） | 安装器六步链（已 APPROVE·写面候部署窗）·thc 命令族（P2.2 判定矩阵已落） | — | ✅ 码面 APPROVE |
| **C1 routes 换 Service DNS** | TCOS_DAEMON_ROUTES 值换 k8s Service DNS | B+C-pre | 候集群立 |
| **C2 daemon 容器化逐域灰度** | 域 daemon 镜像化→Deployment→灰度切流（一域一批） | C1 | 候集群立 |
| **C3 keeper 退役换 Ingress** | 隧道退役（长连杀）→Ingress/集群网络入口 | C2 全域毕 | 候窗 |

- **新语境衔接**：thc 可用+安装器把「机器装好」标准化→k8s 节点=一台跑过 thc install 的 Linux 机（控制面+隧道已就绪）→「加节点」=thc install→join 集群两步（**k8s 方案吃掉安装器红利**）。
- **集群形建议（试点）**：单 control-plane+节点=现三台 Linux 机（sg/TOS/R-HY）选一台做 control-plane 或独立小型托管（**评估项·候立项窗定**：托管 vs 自建——自建=三机一主两从 k3s/K3s 轻量形候选）；k3s（轻量）vs kubeadm（全量）评估=项目首选轻量形（3 机规模用 kubeadm 过重）——**候立项窗定谳**。
- **评估态边界**：本卷=方案方向+分期+约束——不预排工时·不预动工（D-116 照守）。

## 五·硬约束（增补二十二③多副本约束承接·k8s 化必守）

1. **有状态会话不做多副本**：tmux 值席/长跑 job/ssh 交互会话=Pod 漂移会断——多副本只给无状态域 daemon（trimmc/trimlc 等候选）；trirlc 席会话面=单副本+亲和（有状态面·副本数 1 为基础）。
2. **隧道层有状态·不进 Pod**（三原则）：keeper/隧道=宿主级（控制面）·Pod 内不跑隧道。
3. **多副本下的会话路由**：同席续会话须落同 Pod（session affinity/头粘性）——增补十九 per-seat 异构 wire 的席级 profile+会话表=Pod 外置化前提（A1 会话表已落·daemon 内存态在 k8s 版需外置存储——**关键设计点：k8s 化时 A1 会话表须落 Pod 外缓存**·否则副本间不知彼此会话）。
4. **免认证面不许裸奔**：internal-token 门（X-Internal-Token 现役 fail-closed）在 Service 间=网络策略+token 双门（k8s NetworkPolicy 候选·候立项窗）。
5. **机位矩阵语义迁逻辑位锚**：文档修订随 k8s 化（daemon 机位矩阵 memory 条目候 C2 窗刷新）。

## 六·风险与回滚

- **主风险**：①k8s 自身复杂度>现役 3 机收益（**缩范围判断**：试点=单域 trimmc 灰度·不成则退回 systemd 照役——回滚=Deployment 删+systemd unit 还原·零业务代码改=回滚轻）②有状态面误多副本=会话断（约束①硬守）③k8s 控制面挂了=控制面在宿主（不进 k8s）=修得动（架构自保）。
- **回滚锚**：C1/C2 每步=可逆（routes 值回退+systemd 原 unit 保全·照 §1172/D-121 防线四条：单域翻新/通道保全/回滚先于施工/活体验证后收口——**k8s 化窗照 D-121 四防线**）。

## 七·验收锚（草案·候立项窗定谳）

1. **加节点门**：一域 scale 副本 1→2 一条命令·新副本 Service 可达（效果锚=「轻松加节点」）。
2. **控制面分离门**：业务 Pod 全杀→控制面 ssh 仍进节点·从控制面拉起（效果锚=「业务断了从控制面随时修」）。
3. **业务零改门**：域 daemon 代码零改（仅 env routes 换 DNS）·全量守门零回归（三原则铁律的验证）。
4. **无硬 IP 残留门**：集群面零硬 IP（增补二十二③验收锚承接）。

## 八·使用依据

§1177② CEO 14:10 令（9ff980c16）· 增补二十二③ k8s 评估卷合卷（三原则/迁移序 A→C3/多副本约束/验收锚）· §1160/1162 安装器六步链（thc install·B2 新语境）· §1169 TCOS 定名· §1174 TCOS 独立仓定③④ · A1 会话表（fbb354db5·外置化设计点）· D-121 防线四条 · 增补十九 per-seat profile

## 九·合流节（COO 运营面卷 0f8e74d0c 随录·两卷齐·2026-12-24T05:58:02Z +08=13:58:02）

- **COO 卷立场**：赞成推进（消除 daemon 单点=断电/崩致常驻席断·E1-5 电闸实锚）——两卷立场一致。
- **采纳·多副本约束四条（COO 运营面增量）并入本卷 §五硬约束**：①有状态席一席一副本（同席多副本=会话分叉/双投）②值守链 cron 随迁=CronJob+守一形（leader 防双拍）③观测面按副本分列（不混一率）④审计一致性单链（message_id/台账跨副本投递幂等）。
- **采纳·迁移序运营门**：逐段阶段门（收卷即验未过不扩）/双轨期不灭旧轨（新形 Pod 与旧形进程并行·验收过才换单轨）/迁值守域前置门=**值守链连续性实锚（最高运营约束）**/--resume+PV 外置后 transcript 在位断言。
- **灰度顺序裁答（COO 候 CTO 裁）**：**先非值守域（TriRMC/TriMMC）→后值守域（TriRLC/TriMLC）**——认：非值守域无状态度高（trimmc 首试点候）+值守域有状态席约束（§五①）重——两卷同调。
- **两卷齐**：本方案卷（技术形）+COO 运营面卷（多复合/运营门）→呈 BOD 转 CEO（合流版=本卷 §九+COO 卷 0f8e74d0c）。
