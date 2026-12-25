# SDE 施工卷 · §1213 批 1 TCOS kubeadm 升级 K0-K5（node Ready+组件全 Running·全绿）——候 CTO 技术验收

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-kubeadm-batch1-tcos-20261225.md
- syncMode: 批 1 施工记录（K0 airgap→K1 撤→K2 装→K3 init→K4 flannel→K5 验收·含三起施工实锚）
- lastSyncedAt: 2026-12-25T02:54:06Z（时刻现查·+08=10:54:06）
- author: SDE 小布（m-sde bcc6d8）
- 令源: §1213 CEO 确认+扩围令 · COO 排工单 fcb7cc68f（COS 联署 bfd6223de authorized=true）· §1211 CTO 定形 2c7403495 · §1214 CTO 镜像取形定形 de04754e2（airgap scp 主形）
- 状态: `KUBEADM_BATCH1_GREEN`（五步全绿·停刀呈报候批 2 令）

## 一 · K0 addon 镜像前置 ✓（airgap scp 主形·照 §1214 定形）

- **清单元形**（kubeadm 1.36.8 默认 registry 输出·9 镜像）：registry.k8s.io/{kube-apiserver,kube-controller-manager,kube-scheduler,kube-proxy}:v1.36.8 · registry.k8s.io/coredns/coredns:v1.14.2 · registry.k8s.io/pause:3.10.2 · registry.k8s.io/etcd:3.6.8-0 · ghcr.io/flannel-io/{flannel:v0.29.0,flannel-cni-plugin:v1.10.0-flannel1}（flannel 版 pin=官方 master kube-flannel.yml·VXLAN Port 8872+podSubnet 10.46.0.0/16 已随 yaml 改定）。
- **取形**：sg 国际面 `k3s ctr images pull` 9 张 → `ctr images export` 单 tar（188.8MB）→ sg:6843 临时 HTTP（源限云 SG 已放行口）→ tcos `curl -C -` 续传拉取 → `ctr -n k8s.io images import` → 9 ref 本地在位断言 ✓。
- 中途形变注（如实）：初版 aliyuncs imageRepository 路（7 镜像预拉）随 §1214 定形**撤**（镜像已删·containerd sandbox_image 归位 registry.k8s.io/pause:3.10.2）。

## 二 · K1 撤 tritcos 双件 ✓ · K2 装 kubeadm 族+containerd ✓

- **K1**：disable --now 双件→wipe（etcd-tcos·k3s-tcos·rancher-k3s-tcos kubeconfig 档）→**unit 档留档 /var/lib/unit-archive-tritcos-20261225/（tritcos-etcd+tritcos-k3s·回滚=还原即回 k3s 形）**→清零断言（进程 0·四端口 0）。
- **K2**：kubeadm/kubelet/kubectl **v1.36.8**（源勘误锚：aliyun kubernetes-new v1.36 路已 404·改 **pkgs.k8s.io**（302→CDN 200 可达·GPG key 文件式 import·repo_gpgcheck=0/包 gpgcheck=1））+ containerd **1.7.34**（阿里云 base repo 直装·无需 docker-ce repo）→ config：SystemdCgroup=true·sandbox_image=registry.k8s.io/pause:3.10.2·active ✓。版本断言 v1.36.x ✓。

## 三 · K3 kubeadm init ✓（config 定制全落·三起施工实锚如实记）

- **config**（v1beta4·validate ok）：InitConfiguration bindPort **6843**+advertiseAddress 39.108.232.105+node 名=tcos+criSocket containerd+patches 目录；ClusterConfiguration podSubnet **10.46.0.0/16**+serviceSubnet 10.47.0.0/16+CM secure-port **10657**/sched **10659**（bind 127.0.0.1）+etcd.local（dataDir /var/lib/etcd-tcos·listen 0.0.0.0:2779/2780·advertise 公网·500/5000·SAN 127.0.0.1+39.108.232.105）；Kubelet patch **port 10650**。v1beta4 勘误锚：extraArgs=**列表 Arg 形**（name/value map 形拒）。
- **实锚 1·initial-cluster 端口错位**：kubeadm 自动生成 `--initial-cluster=tcos=…:2380`（默认 peer 口）与 listen 2780 错位→etcd CrashLoop。修=extraArgs 追加 `initial-cluster=tcos=https://39.108.232.105:2780`（etcd flag last-wins 覆写 kubeadm 计算值）。
- **实锚 2·kubelet healthz 判活口**：kubeadm wait-control-plane 硬查 127.0.0.1:**10248**/healthz（kubeadm 默认）——patch healthzPort 10648 会使 init 误判 kubelet 不在（假阴性）→ 撤 healthzPort 项（默认 10248 本地面·§1211 表 10648 项如实偏离注记·dispatch 端口清单未含 10648）。
- **实锚 3·probe 端口错位**：kubeadm 生成的 CM/sched 静态 pod **liveness/startup probe 硬编码 10257/10259**（不随 extraArgs secure-port 联动）→ CrashLoop（exit 2·Unhealthy events 实锚）→ 修=manifests sed 10257→10657·10259→10659（probe 端口随 secure-port 手动联动=S2/S3 kubeadm 形必带勘正项）。
- init 完成锚：`Your Kubernetes control-plane has initialized successfully`（join token 面=零业务负载单机·未用）。

## 四 · K4 flannel ✓ · CNI 插件补装（如实记）

- flannel daemonset apply（yaml 已改 podSubnet 10.46.0.0/16+VXLAN 8872）→ kube-flannel-ds **1/1 Running**（vxlan watcher 起·node lease PodCIDR 10.46.0.0/24）。
- **实锚 4·CNI 插件缺环**：flannel-cni-plugin image 只装 flannel 二进制；sandbox 报 `plugin type="loopback" failed: failed to find plugin "loopback" in /opt/cni/bin`→ 补装 containernetworking/plugins **v1.7.1** 官方 tar（sg GitHub 拉→6843 中转→tcos 解压 /opt/cni/bin·loopback/bridge/ptp/host-local/portmap 全）。
- **实锚 5·cni0 旧址冲突**：k3s 时代遗留 cni0（10.42.0.1/24）与 flannel podSubnet 10.46.0.1/24 冲突（`failed to set bridge addr`）→ `ip link del cni0`→flannel 重建（10.46.0.1/24）✓。

## 五 · K5 验收全绿 ✓

| 项 | 读数（10:54 +08） |
| --- | --- |
| node | **tcos Ready**（control-plane·v1.36.8·AGE 15m） |
| 组件 pod | **8/8 Running**（etcd/apiserver/CM/sched/kube-proxy/coredns×2/flannel·0 非在役） |
| 端口族 | 6843·2779·2780·10650·10657(127.0.0.1)·10659(127.0.0.1) 全监听 + flannel UDP 8872 ✓ |
| API 探针 | create/readback/delete（k5-final-probe）✓ |
| 资源门 | MemAvailable **5809MB ≤ 6500MB** ✓ |
| 回滚档 | unit-archive-tritcos 2 件在档 ✓（kubeadm reset→unit 还原=回 k3s 形） |

## 六 · S2/S3 kubeadm 形勘正输入（批 2/3 必带五项）

1. extraArgs 用 v1beta4 **列表 Arg 形**（map 拒）。
2. etcd 非 2379/2380 端口须 extraArgs 加 `initial-cluster=<name>=https://<advertise>:<peer口>` 覆写。
3. kubelet healthz 保持默认 10248（kubeadm 判活口·勿 patch）。
4. **CM/sched probe 端口 sed 联动**（secure-port 定制后 manifests probe 手动改号）。
5. /opt/cni/bin 需官方 cni-plugins tar（flannel image 只带 flannel 二进制）+ 清理旧 k3s cni0（subnet 冲突）。

## 七 · 使用依据

- §1213 CEO 确认+扩围令 · COO 排工单 fcb7cc68f（bfd6223de）· §1211 定形 2c7403495 · §1214 定形 de04754e2（airgap 主形）· §1209 fc3853e71（回滚/验收先例）
- 实测：kubeadm/kubelet/containerd 版本断言·ctr images pull/export/import·kubectl 全量·journal 三实锚·free -m·ss 端口族·unit-archive 清点
