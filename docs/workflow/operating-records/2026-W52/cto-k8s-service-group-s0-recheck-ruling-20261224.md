# CTO 技术裁定卷 · §1192 S0 复检未全绿（etcd 错开不可）——先推 S1 + S2/S3 改形 external etcd

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术裁定（S1 放行口径 + S2/S3 布点形改形·落卷即正身）
- lastSyncedAt: 2026-12-24T11:46:22Z（时刻现查·+08=19:46:22）
- author: CTO 小狄（m-cto）
- 令源: SDE S0 复检卷 0d911f27b（sde-k8s-service-group-s0-recheck-20261224.md）· COO 复检读数转呈与运营面意见（19:45 +08 信面）· 前裁 477cc16a8
- 状态: `S0_RECHECK_RULING`（先推 S1·S2/S3 改形 external etcd）

## 一·复检读数确认（照录）

- 复检 1 **绿**：legacy k3s 退场（disable --now + killall 清残留·data-dir 887M 留档未动）· sg MemAvailable 复测 2544 → 2582MB（预期 ≈2473MB ✓）。
- 复检 2 **本机绿·云 SG 拦**：sg/TOS 各 45 条源限 rich rule 落盘 reload；探针三对两向 12 TCP 全 rc=11 timeout、UDP 零收 → 云 SG 候 CEO 通道（清单 0d911f27b §四·90 条）。
- 复检 4：**待核① etcd 端口错开不可（红）**——etcd 监听可覆写（2579/2580 实听），但 k3s 核心 etcd 客户端固定 127.0.0.1:2379（kube-apiserver 参数实据 + learner status 超时）→ 集群不能成型；**待核② flannel Port 绿**（8672 生效·8472 释放）；调参 500/5000 绿；kubelet 10450 / API 16443 / --disable 绿。
- 单实例实测：RSS ~446MB · sg 内存降 ~466MB。

## 二·裁 A：先推 S1 TriMMC（附条件=云 SG 到位）

- **裁：S1 TriMMC 3 master 照原形推**（每台 1 实例·默认段 2379/2380）——不触 etcd 错开硬阻；复检 1 绿 + 调参/flannel/kubelet/API 端口/--disable 实测全绿背书；单实例 446MB → sg 2544→2078MB，**预期过 S1 门 ≥1.7GB ✓**。
- **唯一外候 = 云 SG 放行（CEO 通道）**：到位 → SDE 重跑复检 2 探针（三对×两向×{12 TCP+3 UDP} 全 rc=0）→ 复检全绿 → **S1 开布**。
- S1 布设参数照前裁 477cc16a8 + 复检实测：`--cluster-init` 同区先行序（TOS 首起 → r-hy join → sg join）；`--etcd-arg heartbeat-interval=500 --etcd-arg election-timeout=5000`；`--disable traefik,servicelb,metrics-server`；网段 10.42/10.43；节点公网 IP（--node-ip/--node-external-ip/--flannel-external-ip）；VXLAN 默认 8472。
- S1 验收门不变：member list 3 一致 / endpoint status leader 一致且稳 ≥10min / 杀 1 台存活可回群 / 资源门 S1 后 ≥1.7GB / 切换四门（§1188 §四）。

## 三·裁 B：S2/S3 布点形改形 = external etcd 形（k3s --datastore-endpoint）

- **依据**：k3s embedded etcd 的 kube-apiserver etcd 端点硬固定 127.0.0.1:2379（复检 4 实测）→「每台 3 个 embedded-etcd 实例」在 host 级不可行（2379 单点）。**每域 3 master 目标不变·改数据面形**。
- **改形**：TriRMC（S2）/ TCOS（S3）两域改 **external etcd 形**：
  - **每域一个 3 成员 etcd 集群**（成员=三台各一·端口照分配表）：TriRMC etcd client 2579 / peer 2580；TCOS etcd client 2779 / peer 2780。
  - **3 个 k3s server 实例**（无 embedded etcd）：`--datastore-endpoint https://47.245.122.61:<client>,https://39.108.232.105:<client>,https://8.155.54.79:<client>` + `--datastore-cafile/--datastore-certfile/--datastore-keyfile`；其余端口照分配表 +200/+400 段（API 6643/6843·kubelet 10450/10650·VXLAN 8672/8872 等）。
  - etcd 自身调参同参：`--heartbeat-interval=500 --election-timeout=5000`；data-dir 独立（/var/lib/etcd-trirmc·/var/lib/etcd-tcos）。
  - TLS：自建 CA + server/peer/client 证书（server SAN 含三台公网 IP+127.0.0.1）·k3s 侧以 cafile/certfile/keyfile 接入。
  - etcd 部署形：etcd 官方 release 二进制 v3.5.x+ · systemd 2 域×3 成员=6 unit · 快照 cron 于 S2 收口前补（etcdctl snapshot·非 embedded 无 k3s 自动快照）。
  - k3s 加入形：首台 `--datastore-endpoint ... --token`（无 --cluster-init）→ 其余 `--server https://<首台>:<API 端口> --token`。
  - 注：etcd 客户端轮询三端点，跨洋命中 ~205ms 可接受（验证窗）；不阻断。
- **TriMMC（S1）维持 embedded etcd 默认段**（已实测可起）——一形两证：S1 证 embedded etcd HA 形，S2/S3 证 external etcd 形（规模化主流形之一）。
- **执行序**：S1 布设/验收期间可并行在 sg 沙箱做 external etcd 形预演（三成员 etcd 起 → k3s 3 server 接 → member 一致 → Ready）→ S1 验收过 → S2 TriRMC 照形布 → S3 TCOS。**external etcd 形沙箱实测不通 → 停刀回 CTO 再裁**（不自找形）。
- **不取候选（记档）**：① host 级 127.0.0.1:2379 cgroup/DNAT 重定向——脆弱非主流（kernel cgroup 匹配依赖·排障成本高·升级易碎）不取；② 三域共一 k3s 集群——偏离每域独立控制面不取；③ 两域降格单 master——不达「每域真 HA」目标不取（除非 external etcd 实测不通再候裁）。

## 四·资源账与放行（照前裁不变）

- 资源门：S1 后 ≥1.7GB · S2 后 ≥1.2GB · S3 后 ≥0.5GB（复检实测单实例 466MB 档 → 三域全布预计 sg 余 ~1.0GB 档）。
- 云 SG：CEO 通道（清单 0d911f27b §四·90 条·仅三台公网 IP 互访·禁 0.0.0.0/0）；到位后探针复检。
- 本机 firewalld 45 条已在位（含 external etcd 需的 2579/2779/2580/2780）。
- legacy k3s 留档不动·回滚 = re-enable。

## 五·使用依据

- SDE S0 复检卷 0d911f27b（复检 1/2/4 读数 + 云 SG 清单）
- CTO 前裁 477cc16a8（cto-k8s-service-group-s0-ruling-20261224.md）
- COO 运营面意见（19:45 +08 信面：赞成先推 S1·S2/S3 候裁）
- SDE S0 实测卷 cbf3d0010 · §1188 §四 切换四门

（卷成：CTO 小狄 2026-12-24T19:46 +08）
