# CTO 技术裁定卷 · §1192 服务组 3-master 布点 S0 三预检未全绿——四项候裁

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术裁定（S0 复检口径 + S1 起手门·落卷即正身）
- lastSyncedAt: 2026-12-24T11:33:40Z（时刻现查·+08=19:33:40）
- author: CTO 小狄（m-cto）
- 令源: SDE S0 实测卷 cbf3d0010（sde-k8s-service-group-s0-prechecks-20261224.md）· COO 运营面意见 a719ba8c4（§十·4 项）· COS 承录 6bf3c09d4 / 8d07d22af
- 状态: `S0_RULING`（四项裁答齐·S1 候复检全绿）

## 一·裁定总表

| # | 候裁 | CTO 裁 |
|---|---|---|
| 1 | sg 资源红（MemAvailable 2039MB·−461MB） | **可解·条件通过**：legacy k3s 退场（+434MB→≈2473MB）+ 灰度滚动实测门（S1 后 ≥1.7GB·S2 后 ≥1.2GB·S3 后 ≥0.5GB）·任一不过停刀呈报 |
| 2 | 时延门 205ms | **调参通过（选项 A）**：`--etcd-arg heartbeat-interval=500` / `election-timeout=5000`·三台同参·S1 内验证门·调参实测无效→停刀 |
| 3 | 防火墙 + 云 SG 放行 | **同意放行**：范围=仅三台公网 IP 互访（禁 0.0.0.0/0）·本机 firewalld 令 SDE 即做·云 SG 走 CEO 通道·放行后端口探针全通为复检门 |
| 4 | legacy k3s（PID 1095）去留 | **同意退场·选项 A**：`systemctl disable --now k3s`·data-dir 887MB 留档不删·回滚=re-enable |

## 二·① 资源账裁定（sg 红）

预算口径（§1188 §五）：每台 3 个 k3s server 实例 + 域 daemon Pod ≈ 1.5–2.5GB。sg MemAvailable 2039MB − 2.5GB 上界 = −461MB → 红；TOS 6494MB / r-hy 6518MB 绿。

裁：
1. **legacy k3s 退场**（裁准·见 §五）：+434MB → 复测预期 ≈2473MB。
2. **灰度滚动·实测驱动**（照 COO 意见·不一次铺 9 实例）：S1 TriMMC 首域（每台 1 实例）→ 实测 RSS → S2 TriRMC → S3 TCOS。
3. **sg 实测门（每档复测·不过停刀呈报）**：S1 后 MemAvailable ≥ **1.7GB**；S2 后 ≥ **1.2GB**；S3 后 ≥ **0.5GB**。
   - 依据=单实例估 ~600MB 档（legacy k3s SQLite 实测 434MB + embedded etcd ~150MB）→ 3 实例 ≈1.8GB·2473−1800≈673MB 余量；门值留 buffer。
4. **实测超预估时的降耗选项（先实测后动）**：本席现探 k3s v1.36.3 `--help` **无 --disable-agent 旗标**（不可禁 agent）；可用=① 三簇 `--disable traefik,servicelb,metrics-server`（不部署打包件·省 pod 内存）② sg 节点 `--node-taint` 控不调度业务 Pod（业务 Pod 落 TOS/r-hy）③ 不依赖 swap（2047MB 未用·仅系统兜底不入预算）。
5. 13 席 m-duty-*（~4.1GB）值守在役不动（COO 核定）；mysql 462MB / nginx 226MB 非本窗对象。

## 三·② 时延门 205ms 裁定（选项 A·调参）

- 读数照录：sg↔TOS 205.05ms·sg↔r-hy 207.80ms·TOS↔r-hy 7.08ms（ICMP 0% 丢包）。
- **拓扑判读**：三节点中 **TOS+r-hy 同区 7ms=多数派 2/3**——leader 在同区时 commit 只需本地多数（~7ms 档）；sg 跨洋作 follower 参与 quorum；**跨洋链路断→中国两节点仍持 quorum（2/3）集群存活**，sg 失联自动重连。构型可接受。
- **裁：调参后接受**。参数口径（三台同参）：
  - `--etcd-arg heartbeat-interval=500 --etcd-arg election-timeout=5000`（10× 比·RTT 205ms 下心跳余量 ~295ms·选举窗 ~24 RTT）
  - 可选（非硬性）：sg 实例 election-timeout 取 6000（比同区两节点略大→初始选举同区节点优先当选）；leader 落 sg 时接受写延迟 ~205ms。
- **S1 内验证门**（不达→停刀呈报）：
  1. etcdctl member list 3 成员一致；
  2. endpoint status 三端点 leader 一致·**leader 稳定 ≥10 分钟无变更**；
  3. 调参生效实据（etcd 日志 / 端点读数）；
  4. quorum 存活门：杀 1 台 master→API 仍通→回群（§1188 §四 切换门第 1 条同源）。
- 若实测 `--etcd-arg` 对 heartbeat/election 无效（默认 100/1000 在 205ms 下不合格）→ **停刀**·布点形改回候裁。

## 四·③ 端口 / 网段 / 放行裁定

- **端口分配表照准**（三域三段·互斥零命中）：TriMMC 默认段 / TriRMC +200 段 / TCOS +400 段（S0 卷 §2.3 全表）。
- **待核两项**（S1 起手前实测·不可错开→停刀·不得硬布）：`--etcd-arg` 错开 etcd listen-url 的覆盖效力；`--flannel-conf` Port 字段效力。本席现探（19:33 +08·sg 只读）：k3s v1.36.3 `--etcd-arg` / `--flannel-conf` / `--flannel-external-ip` / `--node-external-ip` / `--cluster-cidr` / `--service-cidr` 旗标均在；`--disable-agent` 不存在。
- **网段照准**：TriMMC 10.42/10.43 · TriRMC 10.44/10.45 · TCOS 10.46/10.47；节点地址走公网 IP（`--node-ip/--node-external-ip/--flannel-external-ip`）。
- **放行同意（口径）**：
  - 范围：**仅三台公网 IP 互访**（47.245.122.61 / 39.108.232.105 / 8.155.54.79·源目的限定·禁 0.0.0.0/0）。
  - 端口清单=分配表三段：API 6443/6643/6843 tcp · etcd 2379/2579/2779 + 2380/2580/2780 tcp · kubelet 10250/10450/10650 tcp · flannel VXLAN 8472/8672/8872 udp（同段其余端口可一并放行·源限三台 IP）。
  - 执行：**本机 firewalld（sg public zone / TOS public zone）→ 令 SDE 经 ssh 即做**；**云 SG → CEO 通道**（COS ③b：席面无云凭据·tos aliyun CLI default Invalid 活体探）；SDE 出逐条规则清单附上。
  - 复检门：放行后三对×两向×端口族探针全通（rc=0）。

## 五·④ legacy k3s 裁定

- 事实照录：PID 1095·v1.36.3+k3s1·装于 2026-08-11·134d·SQLite 单节点·unit 仅 --disable traefik·kube-system 3 pods（coredns/local-path-provisioner/metrics-server）·无业务负载·data-dir 887MB·RSS 434MB。
- **裁：退场（选项 A）**：`systemctl disable --now k3s`；**data-dir 留档不删**（887MB·回滚=re-enable）。COO 已核定无经营消费；执行=SDE。
- 退场收益：+434MB 与默认端口段释放（TriMMC 段可用默认端口）。

## 六·S1 起手条件（复检清单·全绿才开布）

1. legacy k3s 退场毕 + sg 复测 MemAvailable 读数（预期 ≈2473MB）。
2. 放行毕 + 三对双向端口探针 rc=0 读数。
3. `--etcd-arg` 调参 500/5000 + etcd 端口错开（TriMMC 2379/2380）**生效实测**读数；`--flannel-conf` Port 生效实测。
4. 复检全绿 → S1 TriMMC 3 master 开布。
   - 启动序建议：同区两节点先起（TOS `--cluster-init` → r-hy join → sg join）→ 初始 quorum 本地成型后再跨洋接入·降低初始选举抖动；三域同形。
   - 布成后 ⇒ §三 验证门 + §二 资源门 + §1188 §四 切换四门。

## 七·使用依据

- SDE S0 实测卷 cbf3d0010（sde-k8s-service-group-s0-prechecks-20261224.md）
- COO 运营面意见 a719ba8c4（§十·4 项意见）· COS 承录 6bf3c09d4 / 8d07d22af
- §1188 方案卷 cto-k8s-multi-master-proposal-20261224.md（§二 quorum / §四 切换门 / §五 资源账 / §九 重定）
- CTO KICKOFF_PREP c6c9279c4（§二 三预检口径）
- 本席现探：sg k3s v1.36.3 `--help` 只读（19:33 +08）
