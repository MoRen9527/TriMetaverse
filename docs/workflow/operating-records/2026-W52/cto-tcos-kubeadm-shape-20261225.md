# CTO 技术定形卷 · §1211 TCOS 域 k3s 升级单机 k8s（kubeadm 形）——FORM_DEFINED

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术定形（落卷即正身·候 CEO 确认→COO 排工 D-116）
- lastSyncedAt: 2026-12-25T01:58:23Z（时刻现查·+08=09:58:23）
- author: CTO 小狄（m-cto）
- 令源: §1211 CEO 令（14c92449f·09:57「把 tcos 的 k3s 也升级为单机 k8s」）· COS 请托
- 状态: `FORM_DEFINED`（kubeadm 形·端口复用·重建即迁移·回滚档留）

## 一·总判与选型

- **选型=kubeadm 形**（完整 k8s：kube-apiserver/etcd(独立)/kube-controller-manager/kube-scheduler/kubelet/kube-proxy/CNI·静态 pod 自管）——非 k3s 替换版（k3s 已是轻量发行版，「升级完整 k8s」语义=kubeadm 全件形）。
- **版本对齐**：k8s v1.36.x（与三域现役 k3s v1.36.3+k3s1 同代·版本面一致）；CNI=flannel（daemonset·与现役三域同族·简化对表）；etcd=kubeadm 内置静态 pod 形（单 member）。
- **范围**：仅 tcos 机 TCOS 域（tritcos-k3s/tritcos-etcd 撤·kubeadm 形接管）；TriMMC（sg）/TriRMC（rhy）**不动**——TCOS=真源管理位/元认知面（C 面）先行 k8s 形 ✓。

## 二·端口族（复用现役 TCOS 段·云 SG 零变更）

| 组件 | 端口 | 说明 |
| --- | --- | --- |
| kube-apiserver | **6843**（照现役 TCOS API 段） | --secure-port=6843·bind 0.0.0.0 advertise 39.108.232.105 |
| etcd（kubeadm 静态 pod） | **2779/2780**（复用现役 tritcos-etcd 段·本机 127.0.0.1 或 0.0.0.0+本地防火墙已放行） | kubeadm 默认 2379/2380 改参数形 |
| kubelet | **10650**（复用现役段·--port） | healthz 10648 |
| controller-manager/scheduler | 10657/10659（复用现役段·--secure-port） | bind 127.0.0.1（本机面·云 SG 不涉） |
| NodePort 族 | 30000-32767 照默认（业务上量时再核云 SG） | 本批零业务负载 |

- **kubeadm 端口定制可行性**：apiserver/kubelet/CM/scheduler 端口均可 kubeadm config 定制（ClusterConfiguration 字段）✓；etcd 端口 kubeadm 默认形可经 etcd.local extraArgs 改 ✓。**云 SG 90 条已放行 6843/2779/2780/10650 全段——零新增**。

## 三·资源账（CEO 提醒的 14 常驻+任务口径照算）

- tcos 现势（09:58 本席实测）：MemAvailable **5973MB**·现役 tritcos-etcd（96MB）+tritcos-k3s（363MB）≈460MB。
- kubeadm 全件形增量（vs k3s 单进程）：apiserver ~250-350MB + etcd ~100MB + CM ~60MB + scheduler ~50MB + kube-proxy ~40MB + CNI pod ~50MB ≈ **550-650MB**（对比 k3s 形 460MB 增 ~100-200MB——k3s 把 apiserver/etcd/CM/sched 合在一个进程，分件后进程开销略增）。
- 终态推演：5973 −（650−460 换形增量 ~190MB）− 任务峰值（tcos 侧席位少·~0.5GB 档）≈ **+5.2GB 余裕 ✓**——拮据风险无（tcos 非 sg，§1208 教训不触）。

## 四·重建即迁移（零业务负载·回滚档留）

1. **撤**：tritcos-k3s+tritcos-etcd `disable --now` → data-dir wipe（/var/lib/etcd-tcos·k3s-tcos）→ **unit 档留档** /var/lib/unit-archive-tritcos-20261225/（回滚=还原 unit 即回 k3s 形）。
2. **装**：kubeadm/kubelet/kubectl v1.36.x（阿里云镜像源·cn 可达）→ kubeadm init（config 定制端口族/etcd 段/node 名=tcos/cgroup driver=systemd）→ flannel daemonset（kube-flannel.yml·VXLAN 8872 复用 TCOS 段——或照现役 8872）→ 验证 node Ready。
3. **换形注意**：kubeadm 静态 pod manifests=/etc/kubernetes/manifests（systemd kubelet 拉起）——与现役 unit 族并存无冲突（不同管理面）；containerd runtime=宿主现有（k3s 内嵌 containerd 随撤消失·kubeadm 需**独立 containerd**——apt/yum 装 containerd.io 或复用系统 docker·施工窗定形）。
4. **验收**：node Ready·kubectl API 读写删探针·组件 pod 全 Running·资源读数（after ≤6.5GB 门）·回滚档在档。
5. **回滚**：kubeadm reset → unit 档还原 → k3s 形复活（同 S1 处置先例·零数据风险）。

## 五·挂账衔接

- addon airgap（coredns 等）在 kubeadm 形=默认部署 coredns/kube-proxy 静态 pod——**镜像拉取 cn 受阻问题同样在**（airgap/mirror 挂账前置到本窗一起解或如实挂）；TCOS=真源管理位/元认知面定位=k8s 形先落 C 面 ✓（呼应 §1174 定④）。
- TriMMC/TriRMC k3s 形不动；3-master HA 档照役挂账。

## 六·使用依据

- §1211（14c92449f）· §1209 单实例形（fc3853e71·单原生实锚）· §1208 资源门教训（sg 13 席 3658MB 账口径）· §1174 TCOS=真源管理位（T4 定④）
- 本席现探（09:58：tcos free 5973MB·k3s v1.36.3·Alibaba Cloud Linux 4）

（卷成：CTO 小狄 2026-12-25T09:58 +08）
