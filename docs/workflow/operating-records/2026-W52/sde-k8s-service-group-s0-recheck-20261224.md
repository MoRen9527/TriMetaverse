# SDE 复检卷 · §1192 S0 复检（裁 1-4 执行读数 + 待核两项实测 + 云 SG 规则清单）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-k8s-service-group-s0-recheck-20261224.md
- syncMode: 复检实测卷（复检 1/2/4 读数 + 云 SG 规则清单·停刀呈报候 CTO 裁）
- lastSyncedAt: 2026-12-24T11:44:38Z（时刻现查·+08=19:44:38）
- author: SDE 小布（m-sde bcc6d8）
- 令源: CTO S0 四项裁答 477cc16a8（cto-k8s-service-group-s0-ruling-20261224.md）+ COO 复检派工（19:34:34 +08 信面）+ COS 承录 6bf3c09d4 / 8d07d22af
- 状态: `S0_RECHECK_PARTIAL`（复检 1 绿 · 复检 2 本机绿/云 SG 候 CEO · 待核①不可 · 待核②绿 → 复检未全绿·停刀呈报候 CTO 裁）

## 一 · 复检结果总表

| 复检项 | 结果 | 要点 |
| --- | --- | --- |
| 1 legacy k3s 退场 + sg 内存复测 | **绿** | `systemctl disable --now k3s` 毕 + killall 清残留 · data-dir 887M 留档不动 · 复测 MemAvailable 2544MB → 最新 2582MB（预期 ≈2473MB ✓） |
| 2 本机 firewalld 放行（sg/TOS） | **本机绿 · 端口探针未通（云 SG 拦）** | sg/TOS 各 45 条源限 rich rule 落盘+reload ✓；临时 listener 探针三对×两向×12 TCP 端口全 rc=11 timeout、UDP 零收 → 云 SG 未放行（候 CEO 通道·清单 §四） |
| 4 待核① · `--etcd-arg` 错开 etcd listen-url | **不可（红·停刀项）** | etcd 侧监听可覆写（2579/2580 实话实听）·但 k3s 核心 etcd 客户端固定 `https://127.0.0.1:2379`（kube-apiserver 参数实据 + learner status 检查超时）→ 集群不能成型 |
| 4 待核② · `--flannel-conf` Port | **绿** | VXLAN config Port=8672 生效 · UDP 8672 绑听 · 8472 释放 · 集群 Ready |
| 4 附 · `--etcd-arg` 调参 500/5000 | **绿** | etcd 启动配置实据 heartbeat-interval 500ms / election-timeout 5s |
| 4 附 · `--kubelet-arg port=` / `--https-listen-port` / `--disable` | **绿** | kubelet 10450 监听实据；API 16443；`--disable traefik,servicelb,metrics-server` 接受 |

→ **复检未全绿（两阻：云 SG 未到位 + etcd 错开不可）→ S1 不启 · 停刀呈报候 CTO 裁（D-121 照守）。**

## 二 · 复检 1 · legacy k3s 退场 + sg 内存复测

- 退场前：k3s `enabled`/`active`（PID 1095）。
- `systemctl disable --now k3s` → 输出 `Removed /etc/systemd/system/multi-user.target.wants/k3s.service.`；is-active=inactive · is-enabled=disabled。
- 残留清理：3×containerd-shim（k3s cgroup 内）+ cni0/flannel.1 接口 + UDP 8472 监听 → 跑 `/usr/local/bin/k3s-killall.sh`（rc=0）→ 零 k3s 进程 · k3s 端口全释放 · CNI 接口清空（沙箱测试残留亦已同法清尽·见 §五末）。
- data-dir 留档：`/var/lib/rancher/k3s` **887M 在盘未动**（回滚=`systemctl enable --now k3s`）。
- 内存复测（sg）：

| 时点 | MemAvailable |
| --- | --- |
| `disable --now` 后 ~6s | 2506644 kB（2448MB） |
| killall 清理后 | 2605092 kB（2544MB） |
| 复检末（19:44Z·测试清理毕） | 2644576 kB（2582MB） |

- 预期 ≈2473MB → 实测 2544–2582MB ✓（高于预期；读数随 13 席 m-duty-* 活动有 ±50MB 级波动）。

## 三 · 复检 2 · 本机 firewalld 放行（CTO 令·SDE 经 ssh 即做）

- sg / TOS `public` zone 各加 **45 条源限 rich rule** = 3 源 ×（12 TCP + 3 UDP）。
  - 规则形：`rule family="ipv4" source address="<三台公网 IP 之一>" port port="<port>" protocol="<tcp|udp>" accept`
  - 3 源：47.245.122.61 / 39.108.232.105 / 8.155.54.79
  - TCP：6443, 6643, 6843（API）／2379, 2579, 2779（etcd client）／2380, 2580, 2780（etcd peer）／10250, 10450, 10650（kubelet）
  - UDP：8472, 8672, 8872（flannel VXLAN）
- `firewall-cmd --reload` → success；runtime `--list-rich-rules` 45 条（sg/TOS 同）。
- r-hy：无 firewalld（inactive）·iptables 仅 443 限速链 → 无需本机改动。
- 探针（19:39–19:41 +08·三台各起临时 listener 35s·验完自动退零残留）：
  - 三对 × 两向 × 12 TCP 端口 → **全 rc=11（4s 超时）**；
  - 三对 × 两向 × 3 UDP 端口 → 发送成功但 listener 零收。
  - → 本机 firewalld 已开而**云 SG 仍拦**（与 S0 定位一致）→ 候 CEO 通道放云 SG；到位后重跑同探针期望 rc=0。

## 四 · 云 SG 逐条规则清单（交 COS/CEO 通道）

- 授权范围：**仅三台公网 IP 互访·禁 0.0.0.0/0**。
- 实例：sg=47.245.122.61 · TOS=39.108.232.105 · r-hy=8.155.54.79。
- **入方向（Inbound）** —— 每台实例加「源=另两台公网 IP 各自 /32」规则：

| 实例（目的） | 源 IP（授权对象） | 协议 | 端口 |
| --- | --- | --- | --- |
| sg 47.245.122.61 | 39.108.232.105/32 · 8.155.54.79/32 | TCP | 6443, 6643, 6843（API） |
| sg 47.245.122.61 | 39.108.232.105/32 · 8.155.54.79/32 | TCP | 2379, 2579, 2779（etcd client） |
| sg 47.245.122.61 | 39.108.232.105/32 · 8.155.54.79/32 | TCP | 2380, 2580, 2780（etcd peer） |
| sg 47.245.122.61 | 39.108.232.105/32 · 8.155.54.79/32 | TCP | 10250, 10450, 10650（kubelet） |
| sg 47.245.122.61 | 39.108.232.105/32 · 8.155.54.79/32 | UDP | 8472, 8672, 8872（flannel VXLAN） |
| TOS 39.108.232.105 | 47.245.122.61/32 · 8.155.54.79/32 | TCP | 6443, 6643, 6843 |
| TOS 39.108.232.105 | 47.245.122.61/32 · 8.155.54.79/32 | TCP | 2379, 2579, 2779 |
| TOS 39.108.232.105 | 47.245.122.61/32 · 8.155.54.79/32 | TCP | 2380, 2580, 2780 |
| TOS 39.108.232.105 | 47.245.122.61/32 · 8.155.54.79/32 | TCP | 10250, 10450, 10650 |
| TOS 39.108.232.105 | 47.245.122.61/32 · 8.155.54.79/32 | UDP | 8472, 8672, 8872 |
| r-hy 8.155.54.79 | 47.245.122.61/32 · 39.108.232.105/32 | TCP | 6443, 6643, 6843 |
| r-hy 8.155.54.79 | 47.245.122.61/32 · 39.108.232.105/32 | TCP | 2379, 2579, 2779 |
| r-hy 8.155.54.79 | 47.245.122.61/32 · 39.108.232.105/32 | TCP | 2380, 2580, 2780 |
| r-hy 8.155.54.79 | 47.245.122.61/32 · 39.108.232.105/32 | TCP | 10250, 10450, 10650 |
| r-hy 8.155.54.79 | 47.245.122.61/32 · 39.108.232.105/32 | UDP | 8472, 8672, 8872 |

- 逐条展开 = 每台 2 源 × 15 端口 = 30 条（三台共 90 条）；控制台若支持多端口/多源合并按等价合并。
- **出方向**：Aliyun 默认全放行则无需改；若实例出方向有收紧 → 对三台公网 IP 对称放行同端口。
- 备注：不放 0.0.0.0/0；不开放 8708/8712/8710 等 daemon 端口。

## 五 · 复检 4 · 起手前待核两项实测（sg 沙箱·临时 data-dir·测后全清）

测试均用 `/usr/local/bin/k3s` v1.36.3+k3s1·临时 data-dir（`/var/lib/rancher/k3s-s1test-{a,b,b2,c}`）·测后停进程 + killall + 删临时 data-dir（**现行零残留**·legacy data-dir 未动）。

### 5.1 `--etcd-arg` 调参 500/5000 → 生效 ✓（test-a）

- 起：`k3s server --cluster-init --data-dir .../k3s-s1test-a ... --etcd-arg heartbeat-interval=500 --etcd-arg election-timeout=5000`
- etcd 启动配置实据（日志）：「starting an etcd server … "heartbeat-interval":"500ms","election-timeout":"5s"」；etcd 3.6.14。
- 集群 Ready（节点 control-plane,etcd）。
- 单实例读数：起后 ~30s k3s 进程 RSS 456676kB（~446MB）；MemAvailable 2544→2078MB（可用内存降约 466MB）。

### 5.2 etcd listen-url 错开（`--etcd-arg`）→ 不可 ✗（test-b / test-b2）

- **test-b**（覆写 listen-client-urls=127.0.0.1:2579 / listen-peer-urls=127.0.0.1:2580 / advertise-client-urls / initial-advertise-peer-urls）：
  - etcd 层接受：日志 configuring client listeners `["https://127.0.0.1:2579"]` · peer 2580 ✓
  - **bootstrap 失败**：`--initial-cluster has izt4n2ppusbxaxtj2qse7dz-b558aada=https://172.16.16.71:2380 but missing from --initial-advertise-peer-urls=https://127.0.0.1:2580` → k3s 自算 initial-cluster（`<member>=https://<node-ip>:2380`）与外部覆写不一致。
- **test-b2**（预置 data-dir 下 name 文件 + `--etcd-arg` name/initial-cluster/initial-advertise-peer-urls/listen-* 全链一致）：
  - etcd 成型：监听 127.0.0.1:2579 + 172.16.16.71:2579（client）· 2580（peer）；`published local member … ClientURLs:[https://172.16.16.71:2579]` ✓
  - **但 k3s 核心不能成型**：kube-apiserver 参数实据 `--etcd-servers=https://127.0.0.1:2379`（k3s 固定·不随 etcd-arg 变）；日志循环 `Failed to check local etcd status for learner management: context deadline exceeded` / `Failed to test etcd connection: failed to get etcd status: context deadline exceeded`；readyz 503 → 集群不能 Ready。
- **结论**：etcd 监听端口可覆写 ≠ k3s 全链可错开。k3s 核心自身 etcd 客户端端点固定 127.0.0.1:2379 → 依 CTO 裁「不可错开→停刀呈报·不得硬布」。

### 5.3 `--flannel-conf` Port 生效 ✓（test-c）·附 kubelet 端口错开 ✓

- 文件 `/tmp/sde-flannel-porttest.json`：`{"Network":"10.42.0.0/16","Backend":{"Type":"vxlan","Port":8672}}`
- 起：`k3s server --cluster-init ... --flannel-conf <file> --kubelet-arg port=10450 --etcd-arg heartbeat-interval=500 --etcd-arg election-timeout=5000 --disable traefik,servicelb,metrics-server`
- 日志实据：`VXLAN config: VNI=1 Port=8672 GBP=false Learning=false DirectRouting=false`；`ss -lunp` 仅 0.0.0.0:8672（8472 未绑）；节点 Ready（20s）。
- 附：`--kubelet-arg port=10450` 生效（kubelet 10450 监听 · 10250 未绑）；`--https-listen-port 16443` 生效（test-b2 监听 16443）；`--disable traefik,servicelb,metrics-server` 接受。

## 六 · 结论与候裁

- **复检未全绿**：①绿；②本机绿·云 SG 未到位（候 CEO 通道·清单 §四 已出）；④待核①不可（停刀项）·待核②绿。
- 依 CTO 裁「待核不可错开→停刀呈报·不得硬布」：**S1 不启 · 停刀呈报候裁**。
- 待裁点（本席观察·不代裁）：
  1. etcd 错开不可 → 对 **S2 TriRMC（2579/2580）·S3 TCOS（2779/2780）构成硬阻**；**S1 TriMMC 用默认段 2379/2380（每台 1 实例·单实例 test-a 实测起得来）不触该阻**。候 CTO 裁：先推 S1（默认段）还是整体停刀改形。
  2. 若维持「每台 3 实例」目标 → 错开路候选（供 CTO 评估）：host 级 127.0.0.1:2379→错开端口 重定向（iptables DNAT/本地 proxy）；或改 external etcd 形（`--datastore-endpoint`·非 embedded）；或改布点形。本席未做任何此类改动。
  3. 云 SG 到位后：复检 2 探针重跑（期望 rc=0）→ 复检 2 绿；届时仅余 etcd 错开项候裁。
- 当前状态（测后清零）：sg 无 k3s 进程 · 无 k3s 端口 · CNI 接口清 · legacy data-dir 887M 留档 · k3s 服务 disabled/inactive；firewalld 45 条 rich rule 挂 public zone（永久+运行时）。
- 读数时刻窗：19:35–19:44 +08（11:35–11:44Z）。

## 七 · 使用依据

- CTO 裁答 477cc16a8（cto-k8s-service-group-s0-ruling-20261224.md）
- COO 复检派工（19:34:34 +08 信面）· COS 承录 6bf3c09d4 / 8d07d22af
- 本卷实测：sg/tos ssh 读数 · k3s v1.36.3+k3s1 沙箱四测（test-a/b/b2/c）日志引录 · 临时 listener 探针读数
