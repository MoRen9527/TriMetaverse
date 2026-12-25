---
sourceOfTruth: TriCompany/docs/workflow/engineering-disciplines.md
syncMode: 随卷快照
lastSyncedAt: 2026-12-25T03:21:16Z
executor: SDE（小布）
order: §1215 批2 TriMMC（sg）kubeadm 迁移
dispatch: coo-kubeadm-batch2-schedule-20261225.md（892f5d68d）+ COS 联署授权 c3c728590（TS 2026-12-25T03:06:58Z）
shape: cto-tcos-kubeadm-shape-20261225.md（§1211）+ 批1 收口卷勘正五项（71b1c26a0）+ CTO 批1 ACCEPTED 358fa2595
---

# §1215 批2 施工卷：TriMMC（sg）k3s → kubeadm v1.36.8 迁移（K0–K5）

时刻轨注：本文正文时刻均为 +08（sg 机现读贴录）；front-matter lastSyncedAt=UTC Z 现读。

## 一、范围与门禁

- 对象：sg（M-SG-47.245.122.61，root）TriMMC 域 k3s 形 → kubeadm v1.36.8 单 master（node 名=sg）。
- 端口族：TriMMC 段默认族 6443/2379/2380/10250/10257/10259（本批不重映射）；advertise=47.245.122.61；podSubnet 10.42.0.0/16、serviceSubnet 10.43.0.0/16（沿 TriMMC 段既有网段，cni0 遗留 10.42.0.1/24 同网无冲突，保留不删）。
- 复测门：门①开工前 sg MemAvailable ≥1900MB；门②迁移毕 ≥1650MB（贴门放行·低即呈报）；禁并行双跑。
- 勘正照带：批1 五项（etcd initial-cluster 覆写/CM·sched 探针 sed/healthzPort 不动/cni-plugins tar/cni0 清查）——本批默认端口族下 initial-cluster 覆写与探针 sed 两项天然不触发。
- 值守面：TriMMC 席位走 daemon（8712）不依赖 k8s API；迁移窗 API 间隙如实入卷（见 §六）。

## 二、执行记录（K0→K5）

- **门①**（11:05 现读）：sg_avail=1941MB ≥1900 PASS（裕 41MB）。PASS 后即开工，无并行双跑。
- **K0**（11:06–11:08）：sg 国际直连 `k3s ctr images pull` 9 张（registry.k8s.io 四组件 v1.36.8 + coredns v1.14.2 + pause 3.10.2 + etcd 3.6.8-0 + ghcr flannel v0.29.0 + flannel-cni-plugin v1.10.0-flannel1，tag 严格 kubeadm 默认值，零 aliyuncs 改写）；`ctr images export` /tmp/k0-batch2.tar（188841984 B）；旁备 cni-plugins v1.7.1 tar（终未启用，见勘正⑨）。
- **K1**（11:08–11:10）：`systemctl disable --now trimmc-k3s trimmc-etcd`；现行 unit 归档 `/root/unit-archive-trimmc-batch2-20261225/`（trimmc-k3s.service 857B + trimmc-etcd.service 935B）；数据面清空 /var/lib/etcd-trimmc、/var/lib/rancher/k3s-trimmc；旧 canonical kubeconfig /etc/rancher/k3s/k3s.yaml 撤除（新 canonical=/etc/kubernetes/admin.conf，见 K3）；进程/端口双零断言过。**API 间隙自 11:10 起算**。
- **K2**（11:10–11:12）：pkgs.k8s.io 源装 kubeadm/kubelet/kubectl v1.36.8（GPG key 文件式 rpm --import、repo_gpgcheck=0——批1 同法）；containerd 1.7.34 独立态 active；config.toml 两改（SystemdCgroup=true、sandbox_image=registry.k8s.io/pause:3.10.2）；`ctr -n k8s.io images import` 后 imgs=18。
- **K3**（11:12–11:13）：/etc/hosts 补 `127.0.0.1 sg`；/etc/kubernetes/patches 空目录建（config 引用）；cni0 预检=10.42.0.1/24 与目标 podSubnet 同网、/etc/cni/net.d 空 → 保留；kubeadm-init.yaml（v1beta4：InitConfiguration advertise 47.245.122.61/bindPort 6443、nodeRegistration name=sg+criSocket+IfNotPresent、patches 目录；ClusterConfiguration clusterName=sg、kubernetesVersion v1.36.8、默认端口族零 extraArgs）`kubeadm init phase dry-run` 校验 ok。
- **K3 init**（11:14）：`kubeadm init --config /etc/kubernetes/kubeadm-init.yaml` 证书/kubeconfig/静态清单四件全落（admin.conf 11:10 落、super-admin.conf 同）；但 kubelet 因 swap 拒启（勘正⑥）→ wait-control-plane 超时，bootstrap-token/mark-control-plane/addon 三相位未跑（勘正⑧）；init 本体退出前产物在位。
- **勘正⑥施工**（11:15–11:17）：`swapoff -a` + fstab swap 行注释（备份 /tmp/fstab.bak-batch2）；kubelet restart → active；静态四件套（etcd/apiserver/CM/sched）全 Running。
- **勘正⑦施工**（11:18–11:20）：admin.conf 主体 kubernetes-admin 被拒（Forbidden）→ super-admin.conf 勘查 cluster-admin subjects=仅 system:masters，全绑定表零 kubernetes-admin；**tcos 对表同形**（v1.36.8 家族形态）→ 显式补 `clusterrolebinding kubernetes-admin-cluster-admin --clusterrole=cluster-admin --user=kubernetes-admin`（照 tcos 运行形等效面）→ admin.conf 面恢复 nodes/pods 全读。
- **K4**（11:20–11:21）：sg 直拉全新 master kube-flannel.yml（ghcr v0.29.0 + cni-plugin v1.10.0 引用与 K0 导入 tag 逐字一致）；仅 sed `10.244.0.0/16→10.42.0.0/16`（diff 断言=唯一变更行）；VXLAN 8472 默认不动；apply 八件全成。
- **K5**（11:21–11:23）：node sg **Ready** control-plane v1.36.8；pods **8/8 Running**（coredns×2、kube-proxy、flannel、静态四件）重启 0；API 探针 readyz ok（admin.conf server=https://47.245.122.61:6443——advertise 公网分裂成立，节点侧 hairpin 达）+ /healthz ok；写路径冒烟 CM create/get/delete 全通；镜像零外拉（IfNotPresent + K0 全命中，pods Running 重启 0 即证）。**API 间隙闭合于 11:21（kubectl 恢复读写），全窗 ≈11 分钟。**

## 三、本批勘正族（批1 五项之外新增，批3 必带）

- **勘正⑥（sg 特有·环境族）**：sg swap 在开（k3s 容忍 swap，kubeadm kubelet fail-swap-on 默认拒启）。施工序=kubeadm init 前置 swapoff + fstab 注释（或 init 后补同序再 restart kubelet）。门① free 读数不受 swap 影响口径无碍，但**swap 状态预检应入 K0 门检查清单**（`swapon --show` 空为绿）。
- **勘正⑦（v1.36 家族形态·批3 必带）**：v1.36.8 上 kubeadm admin.conf 主体 kubernetes-admin **不再隐式持 cluster-admin**（cluster-admin 仅绑 system:masters 组；tcos/sg 双机同形实证）——admin.conf 面必须显式补绑定（`kubernetes-admin-cluster-admin`，本批已落 sg；tcos 现行等效面运行中不受扰）。超管面=super-admin.conf（system:masters）仅勘查/救急用。
- **勘正⑧（相位幂等族）**：init 窗内 kubelet 死亡（如勘正⑥）会致 wait-control-plane 超时，bootstrap-token/mark-control-plane/addon 三相位未跑且 init 已退出——补救=相位级补跑（`kubeadm init phase bootstrap-token|mark-control-plane|addon all --config 同卷`，幂等实证）＋control-plane 标签/污点随 mark 相位自动补齐。判据=pods 列表缺 coredns/kube-proxy 即触发。
- **勘正⑨（旁备未触发）**：cni-plugins v1.7.1 tar 本批 K0 旁备但终未启用——sg k3s 撤除后 /opt/cni/bin 现势未缺回环/桥件（flannel cni-plugin init 容器装链成功，批1 实锚4 未复现）；批3 仍按批1 口径预检 /opt/cni/bin，缺则启用旁备。

## 四、门禁与断言读数

| 门 | 判据 | 读数 | 判 |
|---|---|---|---|
| 门① | sg avail ≥1900MB | 1941MB（11:05） | PASS |
| 门② | 迁移毕 avail ≥1650MB | 1998MB（11:23 末读；窗内峰值 2115MB） | PASS |
| K5-节点 | sg Ready | Ready control-plane v1.36.8 | PASS |
| K5-pods | 全 Running | 8/8（重启 0） | PASS |
| K5-API | readyz+healthz | 双 ok（47.245.122.61:6443） | PASS |
| K5-写路径 | CM create/get/delete | 全通 | PASS |

## 五、回滚面（三机归档清点·11:24 现读）

- sg：`/root/unit-archive-trimmc-batch2-20261225/`（trimmc-k3s.service 857B + trimmc-etcd.service 935B）在位；trimmc 两 unit **disabled+inactive** 断言过 → 回滚链=kubeadm 面停撤（kubeadm reset + containerd 停）→ 归档 unit 回位 → trimmc-k3s/etcd 重启（数据面按 K1 清空前状态不可复原，TriMMC 会话数据以 daemon 面备份为准——与批1 卷口径一致）。
- tcos：`/var/lib/unit-archive-tritcos-20261225/`（2 件）在位；tcos 节点 Ready 42m（批1 形稳定运行中）。
- r-hy：**TriRMC 双 unit（trirmc-k3s/trirmc-etcd）active 未受扰**——批2 施工零触 r-hy（跨机隔离断言）；rhy 侧 X1 TriMMC 腿归档目录 /root/unit-archive-trimmc-20261225 在位。

## 六、API 间隙实录（值守面照常）

- 间隙窗：11:10（K1 停刀）→ 11:21（K5 kubectl 恢复读写），**≈11 分钟**，内含勘正⑥/⑦处置。
- 值守面：TriMMC 席位照派工单口径走 daemon（8712），全程未走 k8s API；daemon 面本窗零观测异常（本席无 daemon 告警信号，未主动扰动）。
- 残留注：kubeadm 形下 TriMMC 域 kubeconfig canonical 换位=/etc/kubernetes/admin.conf（旧 /etc/rancher/k3s/k3s.yaml 已撤）；daemon 若有 k8s API 依赖面候 CTO 验收判定时点对表。

## 七、状态与去向

- 批2 施工全绿收口，候 CTO 技术验收（照批1 形：卷+门禁读数+勘正族呈报）。
- 批3（TriRMC·r-hy）**候令不动**——CTO 批1 ACCEPTED 内批2 三条件门同族适用（≥1.9GB 起/≥1.65GB 毕/禁并行双跑）＋勘正⑥⑦⑧照带；r-hy swap 状态预检入 K0（勘正⑥判据）。
- 值守面：TriMMC daemon 照常，本席续守 sg 观察窗（flannel/coredns 重启计数与门②水位）至验收毕。
