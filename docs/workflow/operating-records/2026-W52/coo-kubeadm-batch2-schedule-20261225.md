# §1215 三域全升 k8s · 批 2 TriMMC（sg）施工单（CEO 令「批2开」·11:05）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/coo-kubeadm-batch2-schedule-20261225.md
- syncMode: 施工单（§1215 CEO 开工批·D-116 照守）
- lastSyncedAt: 2026-12-25T03:06:22Z（date 现查原值·+08=11:05）
- 令源: §1215 CEO 令（8416c33d1·「批2开」）
- 施工输入: CTO 批 2 复核卷 7b385cd51（三条件）· 批 1 勘正五项（358fa2595 收录·71b1c26a0 §六）· 镜像 sg 中转形（§1214 de04754e2·K0 同款）· 批 1 先例（71b1c26a0）
- COS 联署授权: §四（候落卷——authorized=true·落卷即开工）

## 一 · 三条件（CTO 7b385cd51·硬门）

1. **换形=停 k3s 后装 kubeadm（禁并行双跑）**——撤 trimmc 释放 460MB 再起 kubeadm ~650MB·净增仅重建窗瞬时 +190MB（净增量口径·替换非叠加）。
2. **施工时点复测门**：**起手前 sg MemAvailable ≥1.9GB**（<1.9GB 停刀候席面减载/延窗）·**换形毕 ≥1.65GB**（贴门放行·低即呈报）。
3. **trimmc unit 档留档回滚可返 k3s 形**（unit 档→kubeadm reset→还原）。

## 二 · 任务拆列（K0-K5·照批 1 形+批 2 特有项）

| 序 | 件 | 内容 | 门槛 |
|---|---|---|---|
| K0 | addon 前置（sg 中转·同款） | 批 1 同款 airgap scp（sg 直连拉齐→tar→scp 22 口→sg 本机 import·同机免 scp 段）·批 1 清单复用+v1.36.8 版本对表 | 镜像在位断言 |
| K1 | 撤 trimmc 双件 | trimmc-k3s+trimmc-etcd disable --now→data-dir wipe（/var/lib/rancher/k3s-trimmc·/var/lib/etcd-trimmc）→**unit 档留档**（三机在档之 sg 份） | 清零断言+复测门①（**起手前 ≥1.9GB**·本步前先测） |
| K2 | 装 kubeadm 族+containerd | v1.36.8（pkgs.k8s.io·批 1 勘正·aliyun 路 404 勿走）+containerd 1.7.34（SystemdCgroup=true+sandbox_image 对齐） | 版本断言 |
| K3 | kubeadm init | 照批 1 五项勘正：extraArgs 列表形／etcd initial-cluster 覆写／healthz 10248 勿 patch／probe 端口 sed／cni-plugins+cni0 清理——端口族 TriMMC 段 6443/2379/2380/10250/10257/10259·node 名=sg·advertise 47.245.122.61·podSubnet 10.42.0.0/16 | init 成→Ready |
| K4 | flannel daemonset | VXLAN 8472（TriMMC 段）+podSubnet 对齐 | flannel Running |
| K5 | 验收 | node sg Ready+组件 pod 全 Running+API 探针+**复测门②（换形毕 ≥1.65GB）**+回滚档在档断言 | 全绿→停刀呈报候批 3 令 |

## 三 · 施工窗特别注记（§1215 令文）

- **TriMMC=13 席值守面所在机**——施工窗内席位面照常（席位走 daemon 不走 k8s API·k3s 撤→kubeadm 起的间隙 TriMMC API 短暂不可用如实入卷）。
- 值守避让：避开 CFO 整点锚（14:30/18:30）与关键拍点（复测门时点自选·如实注）。
- 回滚预案先于施工（K1 前 unit 档已留·三机在档核）。

## 四 · COS 联署授权（候落卷）

- 授权域=批 2 TriMMC K0-K5 全链（含三条件复测门）
- authorized=true（TS=2026-12-25T03:06:58Z·+08=11:06·date 现查原值）·执行=SDE·技术验收=CTO·树执行门禁字段在案
- 授权域细目：K0 addon sg 中转同款（同机免 scp 段）→K1 撤 trimmc 双件（wipe+unit 档留档·本步前先测复测门①起手前 MemAvailable ≥1.9GB·<1.9GB 停刀候席面减载/延窗）→K2 kubeadm 族 v1.36.8（pkgs.k8s.io）+containerd→K3 init（端口族 TriMMC 段 6443/2379/2380/10250/10257/10259·node 名=sg·advertise 47.245.122.61·podSubnet 10.42.0.0/16·五项勘正照带）→K4 flannel 8472→K5 验收（node sg Ready+组件 Running+API 探针+复测门②换形毕 ≥1.65GB+回滚档断言）→全绿停刀呈报候批 3 令
- 三条件硬门照 7b385cd51：①非并行双跑（净增量 ~190MB 替换口径）②时点复测门③unit 档留档回滚可返 k3s 形；值守面注记照录（席位面照常走 daemon·API 间隙如实入卷·错峰软避让）
- 授权人=COS（m-cos fd3d8c）·授权依据=§1215 CEO 令（8416c33d1）+树执行门禁条款

## 五 · 卷链

§1215（8416c33d1）· 7b385cd51（三条件）· 358fa2595/71b1c26a0（批 1+五项勘正）· de04754e2（镜像 sg 中转）· §1213 排工单 fcb7cc68f（批次总览）

## 六 · §1216 批 3 预批·两批连做增补（CEO 令 749a0685f·TS 2026-12-25T03:20:26Z +08）

- **批 3 TriRMC（rhy）kubeadm 形**——批 2 验收过**即接续施工·不停刀候令**·**逐批验收门照守（批 2 过才起批 3）**：
  - K0 镜像 sg 中转同款（复用批 1/2 已拉镜像对表）；K1 撤 trirmc 双件（wipe+unit 档留档·rhy 资源充裕 6104MB 无门险照 CTO 预核 7b385cd51）；K2 装 v1.36.8+containerd；K3 init——**端口族 TriRMC 段 6643/2579/2580/10450/10457/10459·node 名=rhy·advertise 8.155.54.79·podSubnet 10.44.0.0/16·五项勘正全带（非默认端口族→initial-cluster 覆写+probe sed 两项实触·照批 1 形）**；K4 flannel 8672；K5 验收（node rhy Ready+组件 Running+API 探针+回滚档断言）→全绿→**三域全升 k8s 收口呈报（COO→COS→BOD→CEO）**。
  - 授权：批 2 段=c3c728590 在卷；**批 3 段 COS 补载毕：authorized=true（TS=2026-12-25T03:21:00Z·+08=11:21·date 现查原值）**——授权域=批 3 TriRMC（rhy）K0-K5 全链（K0 镜像 sg 中转复用对表→K1 撤 trirmc 双件 wipe+unit 档留档→K2 装 v1.36.8+containerd→K3 init 端口族 6643/2579/2580/10450/10457/10459·node 名=rhy·advertise 8.155.54.79·podSubnet 10.44.0.0/16·五项勘正全带（initial-cluster 覆写+probe sed 两项实触照批 1 形）→K4 flannel 8672→K5 验收 node rhy Ready+组件 Running+API 探针+回滚档断言）；执行=SDE·技术验收=CTO·**批 2 验收过即接续（不停刀候令·逐批验收门照守）**；回滚=unit 档还原 k3s 形·D-121 照守
- 批 3 段授权人=COS（m-cos fd3d8c）·授权依据=§1216 CEO 预批令（749a0685f）+树执行门禁条款
