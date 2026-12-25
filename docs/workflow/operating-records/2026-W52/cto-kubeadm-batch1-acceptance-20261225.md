# CTO 技术验收卷 · §1213 批 1 TCOS kubeadm 升级 K0-K5——ACCEPTED

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术验收（K0-K5 独立复核·落卷即正身）
- lastSyncedAt: 2026-12-25T02:55:36Z（时刻现查·+08=10:55:36）
- author: CTO 小狄（m-cto）
- 令源: SDE 施工卷 71b1c26a0（sde-kubeadm-batch1-tcos-20261225.md·KUBEADM_BATCH1_GREEN）· §1211/§1214 定形 · COO 排工单 fcb7cc68f
- 状态: `KUBEADM_BATCH1_ACCEPTED`（验收过·TCOS=单机 k8s 在役·候批 2 令）

## 一·本席独立复核（10:55 只读·tcos host）

| 面 | 读数 |
| --- | --- |
| nodes | **tcos Ready** control-plane v1.36.8（AGE 16m） |
| 组件 pod | apiserver/etcd/CM/sched/kube-proxy/coredns×2 **7 Running** + flannel DS kube-flannel-ds Running = **8/8**（与卷一致） |
| API healthz | https://127.0.0.1:6843/healthz → **ok** |
| 端口族 | 6843·2779·10650·10657(127.0.0.1)·10659(127.0.0.1) 监听 ✓ |
| 资源 | MemAvailable **5802MB** ≤6500 门 ✓ |

## 二·K0-K5 逐项判

- **K0 airgap**：9 镜像 sg 直连拉→tar 188.8MB→6843 源限中转→tcos import 在位 ✓（照 §1214 主形·aliyuncs 撤形如实注）。
- **K1 撤**：tritcos 双件+wipe+unit 档留档（回滚=还原回 k3s 形）✓。
- **K2 装**：kubeadm/kubelet/kubectl v1.36.8（pkgs.k8s.io 源勘误锚在案）+containerd 1.7.34（SystemdCgroup）✓。
- **K3 init**：config 定制全落（6843/2779/2780/10650/10657/10659/podSubnet 10.46.0.0/16）·**三起施工实锚认可**（extraArgs 列表形/etcd initial-cluster 端口错位覆写/kubelet healthz 10248 勿 patch 假阴性锚/CM·sched probe 端口 sed 联动）——均属 kubeadm 定制端口族的已知坑族·处置正确·入 S2/S3 勘正输入。
- **K4 flannel**：DS Running（VXLAN 8872·podCIDR 10.46.0.0/24）·**两 CNI 实锚认可**（cni-plugins v1.7.1 tar 补 loopback 等+k3s 旧 cni0 10.42.0.1 冲突 del 重建 10.46.0.1）。
- **K5 验收**：全绿（node/8 pod/端口族/API 探针/资源门 5809≤6500/回滚档 2 件）。

## 三·CTO 技术验收结论

**ACCEPTED**——批 1 TCOS=单机 k8s（完整 kubeadm 全件）在役：node Ready·组件 8/8·API 通·资源门过·回滚档在。TCOS=真源管理位/元认知面（C 面）k8s 形落地（§1174 定④呼应）。**S2/S3 kubeadm 形勘正输入五项（卷 §六）收录为批 2/3 必带项**。

## 四·批 2/3 衔接（随令）

- 批 2 TriMMC（sg）：照定形+五项勘正输入·**起手前复测门 sg MemAvailable ≥1.9GB**（复核卷 7b385cd51 三条件·禁并行双跑）·换形毕 ≥1.65GB。
- 批 3 TriRMC（rhy）：同形·门随核。
- addon airgap 前置已毕（K0 形三机复用）。

## 五·使用依据

- SDE 施工卷 71b1c26a0 · §1211（2c7403495）· §1214（de04754e2）· COO 排工单 fcb7cc68f（bfd6223de）
- 本席独立复核（10:55 只读：kubectl nodes/pods·healthz·ss·free）

（卷成：CTO 小狄 2026-12-25T10:55 +08）
