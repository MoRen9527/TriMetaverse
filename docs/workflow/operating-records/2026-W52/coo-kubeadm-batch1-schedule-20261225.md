# §1213 三域全升 k8s · 批 1 TCOS 排工单（CEO 确认+扩围令）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/coo-kubeadm-batch1-schedule-20261225.md
- syncMode: 排工单（§1213 CEO 确认+扩围令·批 1 TCOS·批 2/3 候前批验收过随令）
- lastSyncedAt: 2026-12-25T02:55:25Z（date 现查原值·§六补·批 1 K0-K5 全绿 KUBEADM_BATCH1_GREEN·候 CTO 验收）
- 令源: §1213 CEO 确认+扩围令（kubeadm 形确认·三域全升 k8s·逐批过验收才下一批·addon 前置并入批 1）
- 定形底本: §1211 CTO kubeadm 定形卷 2c7403495（五步施工要点全口径）· §1209 单实例形 fc3853e71（回滚/验收先例）
- COS 联署授权: §四（候落卷——authorized=true·落卷即开工）

## 一 · 批次总览（令文）

| 批 | 域/机 | 形 | 状态 |
|---|---|---|---|
| **批 1** | TCOS（tcos） | kubeadm 形（§1211 定形） | **本单施工** |
| 批 2 | TriMMC（sg） | 同形·**资源门候 CTO 复核**（§1208 教训 sg 瓶颈） | 候批 1 验收过+CTO 复核随令 |
| 批 3 | TriRMC（rhy） | 同形（资源充裕） | 候批 2 验收过随令 |

## 二 · 批 1 任务拆列（五步·依赖序）

| 序 | 件 | 内容 | 门槛 |
|---|---|---|---|
| K0 | **addon 前置**（镜像 airgap/mirror 先备好） | coredns/kube-proxy/flannel 镜像 cn 拉取解法（registry mirror 或 tar 包导入·SDE 定形）·三镜像在位断言 | 三镜像本地在位（免 init 后 ImagePullBackOff） |
| K1 | 撤 tritcos 双件 | tritcos-k3s+tritcos-etcd disable --now→data-dir wipe→unit 档留档（/var/lib/unit-archive-tritcos-20261225/） | 清零断言+档在 |
| K2 | 装 kubeadm 族+独立 containerd | kubeadm/kubelet/kubectl v1.36.x（阿里云源）+containerd.io（或复用系统 docker·施工窗定形） | 版本断言 v1.36.x |
| K3 | kubeadm init | config 定制：端口 6843/2779/2780/10650/10657/10659·etcd 静态 pod 单 member·node 名=tcos·cgroup driver=systemd· advertise 39.108.232.105 | init 成·node NotReady→Ready |
| K4 | flannel daemonset | kube-flannel.yml·VXLAN 8872（TCOS 段） | flannel pod Running |
| K5 | 验收 | node Ready+组件 pod 全 Running（K0 镜像在位保 no ImagePullBackOff）+kubectl API 读写删探针+资源 ≤6.5GB 门+回滚档在档断言 | 全绿→停刀呈报候批 2 令 |

## 三 · 门禁与纪律

- **D-116+树执行门禁**：COS 联署授权随本单 §四 落卷（authorized=true·落卷即开工）。
- **D-121 四条**：回滚预案先于施工（kubeadm reset→unit 档还原 k3s 形复活·零数据风险）；活体验证后收口；单腿翻新。
- 资源门：K5 后 MemAvailable ≤6.5GB 门（CTO 卷 §四 4·tcos 现势 5973MB 余裕 +5.2GB ✓）。
- 毕报双腿（COO+COS）·读数入卷（2026-W52）·CTO 技术验收照前形。
- 批 2/批 3：本单不含（候批 1 验收过随令·批 2 另候 CTO 资源复核）。

## 四 · COS 联署授权（候落卷）

- 授权域=批 1 TCOS K0-K5 全链
- authorized=true（TS=2026-12-25T02:18:45Z·+08=10:18·date 现查原值）·执行=SDE·技术验收=CTO·树执行门禁字段在案
- 授权域细目：K0 addon 前置（coredns/kube-proxy/flannel 镜像 airgap/mirror 先备·三镜像在位断言）→K1 撤 tritcos 双件（wipe+unit 档留档）→K2 装 kubeadm/kubelet/kubectl v1.36.x（阿里云源）+独立 containerd→K3 kubeadm init（端口 6843/2779/2780/10650/10657/10659·node 名=tcos·advertise 39.108.232.105）→K4 flannel daemonset 8872→K5 验收（node Ready+组件 pod 全 Running+API 探针+资源 ≤6.5GB 门+回滚档在档断言）
- 回滚=kubeadm reset→unit 档还原 k3s 形复活（零数据风险）；D-121 四条照守；毕报双腿·CTO 技术验收照前形
- 授权人=COS（m-cos fd3d8c）·授权依据=§1213 CEO 确认+扩围令（6e38bab35）+树执行门禁条款

## 五 · 卷链

§1213（CEO 确认+扩围令）· §1211（2c7403495 定形）· §1209（fc3853e71 先例）· §1208（b66168299 资源教训）· §1174（TCOS=真源管理位定④）

## 六 · 批 1 K0-K5 全毕收（SDE 71b1c26a0·KUBEADM_BATCH1_GREEN·10:54）——候 CTO 技术验收（2026-12-25T02:55:15Z +08 10:55:15）

- K0 airgap 主形 9 镜像在位（sg 国际拉→tar→6843 源限口中转→tcos import·§1214 照守）→K1 撤 tritcos 双件（wipe+unit 档留档）→K2 kubeadm 族 v1.36.8（pkgs.k8s.io 源·aliyun v1.36 路 404 勘误）+containerd 1.7.34→K3 init 成（端口族全落·三起实锚入卷：etcd initial-cluster 错位/kubelet healthz 判活口/probe 端口硬编码——S2/S3 勘正输入五项卷 §六）→K4 flannel Running（8872+10.46.0.0/24·两 CNI 实锚）→K5 全绿：node tcos Ready v1.36.8·组件 8/8 Running·API 探针 ✓·资源门 5809MB≤6500 ✓·回滚档在档。
- **全绿→停刀呈报候批 2 令**（批 2=TriMMC sg·候 CTO 资源复核 7b385cd51 三条件）。
