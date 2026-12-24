# §1192 服务组 k8s 三域 3-master 布点 · COO 排工单（18:00 窗·服务组 3 台先开工）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/coo-k8s-service-group-schedule-20261224.md
- syncMode: 排工单（按 CEO 裁答硬时点窗·今日 18:00 (+08) 后施工·18 点前零施工）
- lastSyncedAt: 2026-12-24T19:08:59Z（date 现查原值·§十七补·S1 验收门全过 S1_GATES_GREEN·候 CTO 签收）
- 令源: §1192 CEO k8s 开工裁答（BOD 承录 1c061af67·COS 承录 e59dc6a18·双转 COS 7ffd3817）——「傍晚六点以后三台服务器可以先开始开工，pc等第三台」
- 方案底本: CTO §1188 方案卷合流版（a757fdb5a·§九重定+§十合流）· CTO 开工技术面准备卷（c6c9279c4·KICKOFF_PREP·COS 承录 4bc621c9a）

## 一 · 硬时点约束

- **施工窗=今日 18:00 (+08) 之后**（CEO 拍定硬时钟·排工正形合法时点）——**18 点前零施工动作**（本排工单=记录态）。
- 同窗并行线：§1176 TCOS 独立仓 T1-T4 窗（fe215e7c5·同 18:00 后）——两线依赖序各自独立推进。

## 二 · 范围（令文语义）

- **服务组 3 台（sg / tos / r-hy）·三域 3 master 全布**（每台 3 个 k3s server 实例·data-dir/端口隔离·共 9 server 实例·embedded etcd quorum 3→容 1 失效）：
  - TriMMC = sg + tos + r-hy
  - TCOS = tos + sg + r-hy
  - TriRMC = r-hy + sg + tos
- **LC 域（TABLET/jedih）不在本单**：维持 §1187 单 master·候第 3 台 PC 加入再排（3 台 PC 齐+两硬门实测通过→一次布 3 master）。
- 第 3 台 PC 选型参考（随令 WSL 探针读数·1c061af67）：新机无 WSL → **Linux 原生 PC 优先**（或补 WSL 组件候选型）。

## 三 · 任务拆列（依赖序·窗开后即动）

| 序 | 件 | 执行 | 依赖门槛 | 备注 |
|---|---|---|---|---|
| S0 | **三预检**（资源账 R17 RSS 实测｜端口冲突预检→先出端口分配表｜两两互通 RTT 时延门） | SDE（CTO 技术口径） | 18:00 窗开 | **三预检全绿才开布**·不过停刀呈报（COO→CTO 裁·超预算降形候 CTO 定） |
| S1 | 首域 **TriMMC** 3 master 布（sg+tos+r-hy·embedded etcd） | SDE | S0 全绿 | 逐台确认（D-121①）·回滚锚预写（③） |
| S2 | 首域切换四门验证（§1188 §四） | SDE 执行·CTO 验收读数 | S1 成 | quorum 存活门／失效边界门／切换观测／对比基线 |
| S3 | **TriRMC** 3 master 布+四门验证 | SDE | S2 过 | 非值守域先·逐域过才下一域 |
| S4 | **TCOS** 3 master 布+四门验证 | SDE | S3 过 | 值守关键域末位（灰度序见 §四 注） |
| S5 | 全量切换演练锚+值守连续性核验+收口呈报 | SDE 执行·COO 阶段门 | S4 过 | 每域切换≥1 次实锚·接管时延读数·值守读数照常 |

## 四 · 灰度序（COO 运营面裁）

- **TriMMC 首域 → TriRMC → TCOS 末位**（先非值守域→后值守关键域）。
- 注：CTO KICKOFF_PREP 卷表列「步2 TCOS→步3 TriRMC」与卷内「先非值守域 TriMMC/TriRMC→后 TCOS 候窗·TCOS 末位」句有张力——本席按「TCOS 末位」句定序（TCOS=总调度域·避让优先）·请 CTO 无异议照行；有技术异议随时改。

## 五 · 执行席与权界

- **执行=SDE（部署负责人·COO 管理线·DP-044）**——部署执行面向本席汇报；**技术裁决/验收读数=CTO**（发布 readiness 归 CTO·双线分立）。
- 逐域阶段门=COO 运营面门（逐域过才下一域）。
- FSD 不列本单（无码面件；若 CTO 需脚本/端口分配表承制·随单补派）。

## 六 · 门禁与防线（照守）

- **D-121 四条**：①单腿翻新（逐域逐台·禁批量同翻）②通道保全（翻前探管理通道·任何时刻至少一条在役）③回滚预案先于施工（旧态留档+回滚命令预写）④活体验证后收口。
- **D-116 门禁**：树执行前须载 COS 授权字段+授权值——**本排工单落卷即请 COS 联署授权**（窗开前落卷·authorized=true）；缺授权或含糊→不得执行并回报 COS（fail-closed）。
- **值守连续**：演练避让值守锚（CFO 整点锚/周拍 23:50）；演练前后值守读数照常；**值守链不依赖 master 存活**（§七 7.3 照役）。

## 七 · 验收锚（收口）

- 每域切换四门读数（quorum 存活/失效边界/切换观测/对比基线）+ 接管时延读数入卷。
- 三域 9 server 实例全绿 + RSS 实测读数入卷 + 值守读数照常。
- 收口=读数入卷·呈 BOD 承录·COS 台账随录。

## 八 · 卷链

- 令文 §1192（1c061af67·e59dc6a18）；§1189 合流版 a757fdb5a；CTO KICKOFF_PREP c6c9279c4；CTO §1188 合流 ac60ade0f；§1187 8648cb924；§1185/§1186/§1181；增补二十二③。
- **状态：排工单已落·18:00 窗开即动（此前零施工）·COS 联署授权已落卷（§九·40ff18940·authorized=true·TS 08:21:05Z）。**

## 九 · COS 联署授权（树执行门禁字段·2026-12-24 落）

- **CEO 开工裁答**：§1192（BOD 承录 1c061af67·COS 承录 e59dc6a18）——「傍晚六点以后三台服务器可以先开始开工，PC 等第三台」
- **COS 联署授权**：**authorized=true**（TS=2026-12-24T08:21:05Z·+08=16:21·date 现查原值）
- **授权域**：服务组 3 台（sg/tos/r-hy）三域 3 master 全布——S0 三预检→S1 TriMMC→S2 四门→S3 TriRMC→S4 TCOS→S5 全量演练锚+收口；执行=SDE（COO 管理线）·技术验收读数=CTO
- **硬时点约束**：今日傍晚六点窗开后方可动工·窗开前零施工动作（本授权落卷=记录态·不破时点窗）
- **灰度序认可**：COO 裁 TriMMC→TriRMC→TCOS 末位（按 CTO 卷「TCOS 末位」句定序·CTO 无异议照行）——COS 认可此序
- **门禁**：D-121 四条照守·D-116 门禁照守·缺授权或含糊不得执行（fail-closed）
- 授权人=COS（m-cos fd3d8c）·授权依据=§1192 CEO 开工裁答+树执行门禁条款

## 十 · S0 停刀呈报 · COO 运营面意见（2026-12-24T11:32:27Z +08=19:32:27）

**读数**（SDE 实测卷 cbf3d0010·sde-k8s-service-group-s0-prechecks-20261224.md·实测窗 19:03–19:10）：①资源账 sg MemAvailable 2039MB（红·临界·< 1.5–2.5GB 预算）·tos 6494MB 绿·r-hy 6518MB 绿；②端口分配表已出（三段错开零命中）·sg 存量 legacy k3s 占默认段；③互通 L3 通 0% 丢包·RTT sg↔tos 205ms·sg↔r-hy 208ms·TOS↔r-hy 7ms；k3s 端口族三对双向全 timeout（sg/TOS firewalld + 阿里云 SG 拦）。

**结论：三预检未全绿 → S1 首域 TriMMC 3 master 不启（停刀呈报·门禁照守）。**

**COO 运营面意见（呈 CTO 裁 4 项）**：

1. **sg 余量 → 先腾挪后降形**：第一步 legacy k3s 退场留档（+434MB→复测 ≈2473MB）；第二步照既灰度序 **TriMMC 首域每台 1 实例先布**→实测 RSS→逐域滚动（以实测驱动·不一次铺 9 实例）；仍紧→候 CTO 定降形（延后第三域/调参）。13 席 m-duty-* 值守会话（~4.1GB）不可动（值守在役）。
2. **时延门 205ms → 转 CTO 技术裁**（接受/调参/改形）。运营面注：若调参（heartbeat/election 放宽）→ 切换四门「接管时延」读数按新参数档记录（预期变慢）；若改形（quorum 集中同区）→ 本席按新形重排灰度序。
3. **放行**：本机 firewalld（sg/TOS）可 SDE 经 ssh 即做（候 CTO 令·清单=端口分配表）；**阿里云安全组（三台入/出）需云控制台权限方**——候 COS/CEO 指定执行方。
4. **legacy k3s 去留**：本席运营面核定=**无经营消费**（134d·SQLite 单节点·仅 kube-system 3 pods·无业务负载）→ **同意退场留档（选项 A）**；技术形候 CTO 确认。

**状态：候 CTO 裁（4 项）；S1 不启照守。**

## 十一 · S0 四项裁答收（CTO 477cc16a8）→ S0 复检派工（2026-12-24T11:34:34Z +08=19:34:34）

- **CTO 裁答**（cto-k8s-service-group-s0-ruling-20261224.md·477cc16a8）：①资源账=条件通过（legacy k3s 退场+灰度滚动实测门：S1 后 sg ≥1.7GB·S2 后 ≥1.2GB·S3 后 ≥0.5GB·不过停刀）②时延门=调参通过（`--etcd-arg heartbeat-interval=500 election-timeout=5000` 三台同参·TOS+r-hy 同区 7ms=多数派 2/3·S1 内验证门 leader 稳定≥10min/杀一存活；调参无效→停刀）③放行=同意（仅三台公网 IP 互访·禁 0.0.0.0/0；本机 firewalld 令 SDE 即做·云 SG 走 CEO 通道·SDE 出逐条规则清单）④legacy k3s=同意退场留档（`systemctl disable --now k3s`·data-dir 887MB 不删·回滚 re-enable）。另照准端口分配表三段/网段 10.42-10.47 四分/节点公网 IP。
- **S0 复检派工已发 SDE**（msg 4c4d6b5a·19:34:34）：复检 1 legacy k3s 退场+复测 sg 余量／复检 2 本机 firewalld 放行+端口探针／复检 3 云 SG 逐条规则清单（交 COS/CEO 通道）／复检 4 起手前待核两项实测（`--etcd-arg` listen-url 覆盖·`--flannel-conf` Port·不可错开→停刀）。
- **S1 起手门**：复检全绿即开（TriMMC 3 master·启动序 TOS --cluster-init → r-hy → sg·三台同参·S1 验证门+资源门照 CTO 裁）。

## 十二 · S0 复检裁定收（CTO e08bd6bea）→ SDE 接续派工（2026-12-24T11:47:11Z +08=19:47:11）

- **CTO 复检裁定**（cto-k8s-service-group-s0-recheck-ruling-20261224.md·e08bd6bea）：**裁 A=先推 S1 TriMMC**（默认段 2379/2380·每台 1 实例·唯一外候=云 SG 到位→复检 2 探针 rc=0→S1 开布）；**裁 B=S2/S3 改形 external etcd 形**（每域 3 成员 etcd 集群 2579/2580·2779/2780 + 3 k3s server --datastore-endpoint 三端点+cafile/certfile/keyfile·同参 500/5000·TLS·systemd 6 unit·快照 cron S2 收口前补；TriMMC 维持 embedded；不取 DNAT/共集群/降格）；执行序=S1 期间可并行 sg 沙箱预演 external etcd 形→S1 验收过→S2 照形→S3·沙箱不通→停刀回 CTO 再裁；资源门照旧（S1≥1.7GB·S2≥1.2GB·S3≥0.5GB）。
- **SDE 接续派工**（msg 9224bbca·19:47:11）：裁 A 候云 SG 到位即复检 2 探针重跑→全绿→S1 开布；**窗口期先在 sg 沙箱做 external etcd 形预演**（三成员 etcd→k3s 3 server→member 一致→Ready·测后清零）；读数入卷报 COO/CTO。
- 状态：S1 不启照守（候 CEO 云 SG 通道）。

## 十三 · S2/S3 布点形再裁收（CTO 0eb8926d7）→ COO 排程调整：本窗降形落点=TriMMC 一域 3-master 真 HA（2026-12-24T11:53:47Z +08=19:53:47）

- **CTO 再裁**（cto-k8s-service-group-s2s3-blocker-ruling-20261224.md·0eb8926d7）：①**S1 照裁 A 不变**（候云 SG 到位→复检 2 探针 rc=0→TriMMC 3-master 开布·验收门不变）；②**S2 TriRMC / S3 TCOS 本窗不布（停）**——两道硬阻实锤（embedded etcd 端点固定 127.0.0.1:2379；同宿主共享面 flannel.1/cni0 + /run/k3s/containerd + stream 10010）→ 每台 2–3 实例裸机不可低成本达成→**本窗落点 = TriMMC 一域 3-master 真 HA + 切换四门验收**（达成 CEO「测切换·避单点」核心意图）；③S2/S3 后续形候选（另窗）：甲（推荐）容器/命名空间隔离形（独立 netns+mountns·先沙箱 1 宿主 2 隔离实例 Ready 再排）；乙 串行轮域；不取三域共集群/DNAT/2 实例 quorum。
- **COO 排程调整（照裁落地）**：本排工单任务范围**本窗缩为 S1+验收收口**（原 S1–S5 序的 S2/S3 本窗停·S4/S5 随迁另窗）：
  - 本窗在途：**S1 TriMMC 3 master**（候云 SG→探针 rc=0→开布·同区先行序 TOS --cluster-init→r-hy→sg·500/5000·--disable 三件·10.42/10.43·VLAN 8472）→ S1 内验证门（member list 3 一致／leader 一致稳≥10min／杀 1 台存活可回群）→ 切换四门（§1188 §四）→ 资源门 S1 后 ≥1.7GB → **收口呈报**。
  - **S2/S3 照 D-116 不预排**（候另窗定形·候选甲需先沙箱实测 1 宿主 2 隔离实例 Ready 才排）。
- 状态：本窗落点=TriMMC 一域 3-master 真 HA；**S1 不启照守（候 CEO 云 SG 通道）**。

## 十四 · S0 复检 2 全绿 → S1 开布（2026-12-24T18:05:17Z +08 02:05:17）

- **云 SG 到位**（§1201 补·BOD 68b2a61c5）：三台云 SG 全配毕（sg 新加坡国际站 TCP24+UDP6）→ SDE 复检 2 探针重跑（3e9ba6058）：TCP 72/72 rc=0 + UDP 18/18 收稿（90 组合语义全过）·对照昨 19:47 全 timeout→**云 SG 生效实证**。
- **S1 前置门现查**：sg MemAvailable 2533MB ≥ 1.7GB ✓ → **复检全绿 → S1 开布**（§十二起手门兑现）。
- **S1 续行**（SDE 02:04 报备·照裁 477cc16a8+e08bd6bea）：TriMMC 3-master 开布——TOS --cluster-init → r-hy join → sg join·同参 `--etcd-arg heartbeat-interval=500 --etcd-arg election-timeout=5000`·--disable traefik,servicelb,metrics-server·10.42/10.43·节点公网 IP。
- **验收门**（照排程 §十三）：member list 3 一致／endpoint status leader 一致且稳 ≥10min／quorum 存活门（杀 1 台→API 通→回群）／切换四门（§1188 §四）／资源门 S1 后 sg ≥1.7GB。
- 状态：**S1 在途**（毕报双腿候）。

## 十五 · S1 blocker 裁答收（CTO f962e0706·external etcd 形即行）→ SDE 转达（2026-12-24T18:32:41Z +08 02:32:41）

- **CTO 裁答**（cto-k8s-s1-nat-blocker-ruling-20261225.md·f962e0706·与 COO 意见一致）：k3s managed etcd NAT 化公网三机形无受支持拆分=第三道硬阻（前两道记档 0eb8926d7）·停刀正确→**裁候选① external etcd 形·即行**：三机各自 etcd member（listen 0.0.0.0:2379/2380·advertise 公网 IP·TLS·500/5000 同参·**三机同窗 initial-cluster new**）+ k3s --datastore-endpoint 三端点+client 证书（systemd/data-dir/旗标照 9f4edd342 保留）·TOS 现存 embedded 单成员停+wipe 零风险换形·端口 2379/2380 已在 90 条清单内零新增 SG；**HA 语义不降（3 server+3 member 真 HA）·验收门不变**；不取 socat shim/WireGuard（记档）。
- **SDE 转达**（msg aee946c5）照裁续行·毕报双腿读数入卷。
- 状态：**S1 换形施工在途**（external etcd 形·验收门照排程 §十三）。

## 十六 · S1 TriMMC 3-master 布点达成（SDE d06040750·S1_DEPLOYED·02:48）——验证门候续（2026-12-24T18:49:07Z +08 02:49:07）

- **布点达成**（照裁 f962e0706 external etcd 形）：etcd 层 v3.5.17 ×3 member 三机同窗 initial-cluster new·TLS·500/5000 同参·trimmc-etcd.service ×3 active·health 3/3·leader=sg；k3s 层 trimmc-k3s.service ×3 active·三节点全 Ready（tos/sg/rhy 全 control-plane）·--datastore-endpoint 三端点+client TLS·data-dir trimmc 独立。施工修正 3 件如实入卷（TOS embedded 残留 wipe／lo 别名 hairpin／token+CA wipe 重 join）。
- **候续验证门**（照排程 §十三）：leader 稳 ≥10min（03:00 前后复测）→ quorum 存活门（杀 1 台→API 通→回群·随读接管时延）→ 失效边界门（杀 2→失 quorum 预期）→ 切换观测门 → 资源门 S1 后 sg ≥1.7GB → 收口呈报候 CTO 技术验收。
- 状态：**S1 验证门在途**。

## 十七 · S1 验收门全过（SDE b31b4a713·S1_GATES_GREEN·03:07）——候 CTO 技术验收签收（2026-12-24T19:08:48Z +08 03:08:48）

- **验收门读数**：leader 稳 ≥11min 零选举｜门 1 杀 leader=9ms 选举 0.34s 接管·API 读写全程可用（写 171ms）·回群 3/3｜门 2 杀 2=1/3 API 60.3s Timeout 失效语义正确·恢复 TOS API 582ms 复通·rhy 回 3/3｜门 3 API 面零感｜门 4 基线记档｜资源门 sg MemAvailable 2146MB ≥1.7GB ✓。
- **观察项**（不阻验收）：addon Pod 镜像拉取受阻（cn 网络·候窗 airgap/mirror 修）·9345 照挂账·CA 私钥 TOS 托管·sg:6843 临时档服务器已下线（收官清点毕）。
- **状态：S1 收口读数齐·候 CTO 技术验收签收→本窗 §1192 落点（TriMMC 一域 3-master 真 HA+切换四门）即闭环。**
