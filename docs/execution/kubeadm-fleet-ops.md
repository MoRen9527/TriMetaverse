---
sourceOfTruth: docs/execution/kubeadm-fleet-ops.md
syncMode: 常设运维手册（SDE 面·§1219 O1+O4 沉淀·CTO 审面）
lastSyncedAt: 2026-12-25T11:57:00Z
order-source: §1219 运维窗（CEO 令 72cad416c·COS 授权 e595bbd73·COO 排工 12843a453）
供料面: 批1-3 施工卷（71b1c26a0/5cacfeae4/70eb464b2）+ 三 CTO 验收卷（358fa2595/e9a7f09a9/92331fd7b）
---

# 三域 kubeadm 舰队运维手册（TriMMC/TriRMC/TCOS）

时刻轨注：正文 +08，front-matter UTC Z 现读。

## 舰队现势速查（2026-12-25 全升后终态）

| 域 | 机 | node 名 | API 端口 | etcd 端口 | kubelet | CM/sched | flannel | podCIDR/serviceCIDR | 宿主形态 |
|---|---|---|---|---|---|---|---|---|---|
| TCOS | tcos（39.108.232.105·fleet/sudo） | tcos | **6843** | 2779/2780 | 10650（healthz 10248 默认） | 10657/10659（bind 127.0.0.1） | 8872 | 10.46.0.0/16·10.47.0.0/16 | Alibaba Linux·rpm（pkgs.k8s.io）·containerd 1.7.34 |
| TriMMC | sg（47.245.122.61·root） | sg | **6443** | 2379/2380 默认 | 10250 默认 | 10257/10259 默认 | 8472 默认 | 10.42.0.0/16·10.43.0.0/16 | Alibaba Linux·rpm·containerd 1.7.34 |
| TriRMC | rhy（8.155.54.79·fleet/sudo·经 -J sg） | rhy | **6643** | 2579/2580 | 10450（healthz 10248 默认） | 10457/10459（bind 127.0.0.1） | 8672 | 10.44.0.0/16·10.45.0.0/16 | **Ubuntu 24.04·apt**·containerd 2.2.1（v2 线） |

- 三域均单 master（Ready control-plane v1.36.8）；kubeconfig canonical=/etc/kubernetes/admin.conf（+显式绑定 kubernetes-admin-cluster-admin·勘正⑦）；超管面=/etc/kubernetes/super-admin.conf（救急/勘查用）。
- 回滚归档：tcos /var/lib/unit-archive-tritcos-20261225/ + sg /root/unit-archive-trimmc-batch2-20261225/ + rhy /root/unit-archive-trirmc-batch3-20261225/（各 2 件·双 unit disabled/inactive）。
- lo 别名兜底：rhy trirlo-alias.service + tcos tcoslo-alias.service（oneshot·sh -c 幂等壳·勘正⑭ 正形）。

## §1 · addon 升级通道（O1 沉淀·airgap/mirror 常态路径）

### 1.1 通道形态谱（批 1-3 实战沉淀）

| 形态 | 路径 | 适用 | 实锚 |
|---|---|---|---|
| A·sg HTTP 中转 | sg 国际直连 `ctr -n k8s.io images pull`（registry.k8s.io/ghcr.io 原名原 tag）→ `ctr images export` → **sg `python3 -m http.server 6843`** → 目标机 `curl` → md5 对表 → `ctr -n k8s.io images import` | tcos 等可出网达 sg:6843 的机 | 批1（k0 大包）+ §1219 演练（pause 328704B·md5/digest 双侧一致） |
| B·同机直导 | 同机 pull→export→import（k3s ctr 存储池≠standalone 存储池·必两段） | 目标机=sg 本机 | 批2 |
| C·本地管道 | sg `cat` | 本地 `cat >` | 目标机（`ssh -J sg R-HY` 链） | 目标机无直连通道且 HTTP 口未开时 | 批3（k0+cni-plugins 两件·md5 双侧一致） |

**通道铁律**：
1. **tag 严格一致**：kubeadm 默认 tag 表照 §1.2 逐字对表，禁 aliyuncs 改写（§1214 CTO 定形）。
2. **sg 取件位唯一**：sg 国际直连已裁（§1214）；rhy 河源线 GitHub/pkgs 直连 reset（勘正⑬）——一切境外取件经 sg。
3. **存储池分立**：k3s ctr（k3s 内嵌 containerd）与 standalone containerd 存储池互不可见——export/import 必同池对（批2 实锚）。
4. **演练实锚**（§1219 O1·+08 19:5x）：pause:3.10.2 全链实钻 sg→tcos（形态 A）——md5 03ded1bb62c9dbc256ee91a059d60e66 双侧一致·digest sha256:f548e0e8e3dc1... 双侧一致·导入 unpack 成功。演练毕残服清账：sg 6843 遗留监听（批1 遗留 pid 2449240）已杀·端口归零。
5. **卫生门**：HTTP 临时服务用毕必杀+端口归零断言（`ss -tlnp | grep :6843` 空）；`http.server` 只作通道不作常驻。

### 1.2 kubeadm v1.36.8 镜像清单表（原站原 tag·升级对表基准）

| 镜像 | tag |
|---|---|
| registry.k8s.io/kube-apiserver | v1.36.8 |
| registry.k8s.io/kube-controller-manager | v1.36.8 |
| registry.k8s.io/kube-scheduler | v1.36.8 |
| registry.k8s.io/kube-proxy | v1.36.8 |
| registry.k8s.io/coredns/coredns | v1.14.2 |
| registry.k8s.io/pause | 3.10.2 |
| registry.k8s.io/etcd | 3.6.8-0 |
| ghcr.io/flannel-io/flannel | v0.29.0 |
| ghcr.io/flannel-io/flannel-cni-plugin | v1.10.0-flannel1 |
| cni-plugins（二进制 tar·非镜像） | v1.7.1 |

升级 addon 时先改本表，再走 §1.1 通道；导入后 `ctr -n k8s.io images ls` digest 对表。

### 1.3 addon 升级操作序（标准步）

1. sg 侧按 §1.2 表 pull 新 tag → export 单包。
2. 目标机按通道形态（A/B/C 择一）取件 → md5 对表。
3. 目标机 `ctr -n k8s.io images import` → digest 对表。
4. kubectl 侧改 workload 镜像引用（DaemonSet/Deployment patch·tag 与表一致）→ 滚动重启。
5. 活体验证：目标 pods 全 Running 重启 0 + 域 healthz ok（探针脚本 §1.4）。
6. 回滚：旧 tag 镜像若仍在目标机存储池→直接回 patch 引用；不在→反向走通道回补旧 tag。

### 1.4 三域健康探针（O2 消费契约）

- 脚本：`scripts/k8s-fleet-health-probe.sh`（TABLET 本机·bash）——一次运行输出三行 JSON（tcos/sg/rhy 各一）。
- 字段契约：`domain/ts(UTC Z)/healthz(ok|FAIL)/node_ready/pods_running/pods_total/mem_avail_mb/probe_rc`。
- 消费面：COS 巡检拍逐拍调取（一拍=三行）；失败语义=单域隔离不阻其余。
- 语义水位：pods_running==pods_total 且 healthz==ok 且 node_ready==true 为绿；sg mem_avail_mb<1650=门② 破线即报（CTO 批2 口径）。

## §2 · kubeadm 勘正族总账（O4 沉淀·十四项）

> 每项=家族/症状/处置/适用域。全项实证锚在批卷（括注）。

| # | 项 | 症状 | 处置（正形） | 适用域 |
|---|---|---|---|---|
| ① | etcd initial-cluster 覆写 | kubeadm 硬编 `:2380`，非默认 peer 端口时 etcd CrashLoop | etcd.local extraArgs 加 `initial-cluster=<node>=https://<advertise>:<peer端口>` | 非默认端口域（tcos/rhy 实触；sg 默认族免） |
| ② | CM/sched 探针 sed | 探针端口与 secure-port 重映射错位→CrashLoop exit 2 | init 后 sed 静态清单探针段（两形见⑪） | 端口重映射域 |
| ③ | healthzPort 不动 | kubelet healthz 改口→wait-control-plane 假阴 | kubelet patch 只带 `port:`·healthz 留 10248 默认 | 端口重映射域 |
| ④ | cni-plugins tar 解装 | /opt/cni/bin 缺 loopback/bridge→coredns ContainerCreating 卡 | 官方 cni-plugins tar 解 /opt/cni/bin（flannel 镜像只带 flannel 二进制） | k3s 撤除后的裸 host 全适用 |
| ⑤ | cni0 清查 | 遗留 cni0 网段≠目标 podSubnet→flannel 拒启动 | 前置 `ip link del cni0`（先 `ip addr` 对网段） | 同 host 曾跑 k3s 全适用 |
| ⑥ | swap 预检 | swap 开→kubelet fail-swap-on 拒启→wait-control-plane 超时 | K0 门清单 `swapon --show` 空为绿；中招=`swapoff -a`+fstab 注释+restart kubelet | 全域预检（sg 实触） |
| ⑦ | admin.conf 特权面 | v1.36 admin.conf 主体不隐式持 cluster-admin（Forbidden） | super-admin 勘查后补显式绑定 `kubernetes-admin-cluster-admin` | **v1.36 家族全域**（tcos/sg 双实证） |
| ⑧ | init 相位幂等补跑 | init 窗 kubelet 死亡→wait 超时退出·bootstrap-token/mark/addon 未跑 | `kubeadm init phase bootstrap-token|mark-control-plane\|addon all --config 同卷`（幂等）；判据=pods 缺 coredns/kube-proxy | 全域（sg 实触） |
| ⑨ | cni 旁备预检 | /opt/cni/bin 现势存疑 | K0 前预检，缺则启旁备（与④同源） | 全域预检 |
| ⑩ | v1beta4 patches 顶层 | `nodeRegistration.patches`=unknown field strict 拒 | `patches.directory` 放 **InitConfiguration 顶层** | v1beta4 全域（rhy 实触） |
| ⑪ | 探针端口两形 | URL-literal 形（`:10257`）与具名回指形（probe-port→`containerPort: 10257` 带空格）sed 模式不同 | 两形并检：`grep -E '10257\|containerPort'` 双中才安 | 端口重映射域（tcos URL 形/rhy 具名形） |
| ⑫ | containerd 2.x sandbox 键 | 2.x `config default` 不写旧 sandbox_image 键·默认 3.10.1≠kubeadm 期望 | 钉 `[plugins.'io.containerd.cri.v1.images'.pinned_images] sandbox = 'registry.k8s.io/pause:3.10.2'`（dump 复验） | containerd 2.x host（rhy 实触） |
| ⑬ | rhy 取件通道 | 河源线 GitHub/pkgs 直连 reset | 一切境外取件经 sg（通道形态 A/C） | rhy（中国区线） |
| ⑭ | alias oneshot 幂等壳 | systemd 直传裸 `ip addr add`·别名在位时 rc≠0 | ExecStart=/bin/sh -c '... \|\| true' 壳 | lo 别名兜底域全适用（rhy/tcos 双在役） |

## 变更记录

- 2026-12-25 初版（§1219 O1+O4·SDE 小布）——舰队速查/通道谱/镜像表/操作序/探针契约/十四项总账。
