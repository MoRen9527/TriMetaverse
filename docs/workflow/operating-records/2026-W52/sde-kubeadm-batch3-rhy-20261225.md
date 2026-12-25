---
sourceOfTruth: TriCompany/docs/workflow/engineering-disciplines.md
syncMode: 随卷快照
lastSyncedAt: 2026-12-25T03:40:39Z
executor: SDE（小布）
order: §1216 批3 TriRMC（rhy）kubeadm 迁移（CTO 批2 ACCEPTED 随批起刀口径①-⑤）
dispatch: §1216 连做令（COS 7b8c96a26·authorized=true + COO 派工细目）+ cto-kubeadm-batch2-acceptance-20261225.md（e9a7f09a9）
shape: 批1/批2 施工卷勘正族（71b1c26a0·5cacfeae4）+ §1211 形
---

# §1216 批3 施工卷：TriRMC（rhy）k3s → kubeadm v1.36.8 迁移（K0–K5）·三域全升收口

时刻轨注：正文时刻 +08（rhy/sg 现读贴录）；front-matter UTC Z 现读。

## 一、范围与形

- 对象：rhy（R-HY-8.155.54.79，经 -J sg；**Ubuntu 24.04**——apt 形，与 sg/tcos 的 Alibaba Linux rpm 形分轨）。
- 端口族：6643/2579/2580/10450/10457/10459（非默认族）；advertise=8.155.54.79；podSubnet 10.44.0.0/16、serviceSubnet 10.45.0.0/16（段对位 TriMMC 42/43 形）；flannel VXLAN Port **8672**；node 名=rhy；clusterName=rhy。
- 门：三条件（门① ≥1900MB / 门② ≥1650MB / 禁并行）；swap 预检（CTO 口径④ swapon 空=绿）。
- 勘正①-⑨ 全带（initial-cluster 覆写+probe sed 实触）；值守面 daemon 照常，API 间隙如实入卷。

## 二、执行记录（K0→K5）

- **K0**（11:24–11:25）：门① rhy_avail=**6056MB** ≥1900 PASS；swapon --show **0 行=绿**（口径④）；镜像 sg /tmp/k0-batch2.tar 复用转 rhy（sg→rhy 直连双用户 publickey 拒→本地管道两件：k0-batch3.tar + cni-plugins.tgz 55.9MB）——**md5 双侧逐字一致**（950dcd67…/84c43dfb…）。
- **K1**（11:26–11:27）：unit 正身先读（k3s data-dir /var/lib/rancher/k3s-trirmc·etcd /var/lib/etcd-trirmc·ExecStartPre lo /32 别名技巧在册）；归档 `/root/unit-archive-trirmc-batch3-20261225/`（2 件）；`disable --now` 双件→inactive；**trirmc（daemon 8710）+ trirmc-tos-register active 未扰**；端口/进程双零断言过；数据面清空 3 路径（etcd-trirmc/k3s-trirmc/k3s-trirmc kubeconfig 目录）；cni0（10.42 错位）删除；**API 间隙 11:26 起算**。
- **K2**（11:27–11:34）：Ubuntu apt 形——trirlo-alias.service oneshot 建（lo 别名重启持久化·sh -c 幂等壳·active）；pkgs.k8s.io deb repo（HTTP 302 可达）+ keyring；kubeadm/kubelet/kubectl **v1.36.8-1.1** + kubernetes-cni 1.9.1 全装+hold；containerd **2.2.1**（Ubuntu 24.04 v2 线）装；config SystemdCgroup=true；**sandbox 钉 pause:3.10.2**（2.x 键形=pinned_images.sandbox，默认 3.10.1——见勘正⑫）；导入 k0-batch3.tar imgs=17（flannel v0.29.0/etcd 3.6.8-0/pause 3.10.2 断言在册）。
- **K3**（11:35–11:37）：/opt/cni/bin 解装 cni-plugins（批1 实锚4 实触·loopback/bridge/host-local 三件断言）；hosts 127.0.0.1 rhy；patches 目录+kubelet patch（port 10450·healthz 默认不动）；kubeadm-init.yaml v1beta4（**patches=InitConfiguration 顶层**——见勘正⑩；etcd.local 五 extraArgs 含 initial-cluster=rhy=https://8.155.54.79:2580 覆写——批1 实锚1）；dry-run 校验后 **init 一次成**（"initialized successfully"·admin.conf 在位）；probe sed（secure-port 参数已由 extraArgs·探针段见勘正⑪）；勘正⑦ 显式绑定补；kubeconfig admin.conf→~/.kube/config。**API 面恢复 11:37。**
- **K4**（11:37–11:40）：GitHub raw 自 rhy 直连 **Connection reset**（河源线）→ 改 sg 侧取件+本地管道（见勘正⑬）；双 sed（10.244.0.0/16→10.44.0.0/16 + `"Port": 8672` 入 Backend）断言后 apply 八件全成；flannel 1/1 Running；coredns×2 转 Running；node rhy **Ready**。
- **K5**（11:41–11:43）：pods **8/8 Running**（flannel+coredns×2+proxy+静态四件·重启 0）；API readyz+healthz 双 ok（https://8.155.54.79:6643·advertise 分裂成立）；写路径冒烟 CM create/get/delete 全通；门② **6072MB** ≥1650 PASS；镜像零外拉。**三域互证：sg Ready 26m + tcos Ready 61m（批1/批2 形稳定运行中）。**

## 三、本批勘正（批3 新增·⑩-⑭）

- **⑩ v1beta4 `patches` 字段位=InitConfiguration 顶层**（nodeRegistration 下=strict 解码 unknown field 拒——批2 挂 nodeRegistration 下未爆只因默认端口族未真用 patches；批3 kubelet 10450 真用即爆。批后形修正且批2 sg 无此需（kubelet 默认 10250）不受扰）。
- **⑪ 探针端口具名形**：本 build CM/sched 清单探针用具名端口 `probe-port` 回指 `containerPort: 10257`（带空格）——批1 形 sed（URL literal :10257）不中；正形=sed `containerPort: 10257→10457` 全字替换（两形并档：URL literal 形与具名回指形均须覆盖）。
- **⑫ containerd 2.x 键形**：2.2.1 `config default` 不写旧 `sandbox_image` 键；sandbox 钉位=`[plugins.'io.containerd.cri.v1.images'.pinned_images]` 段 `sandbox = 'registry.k8s.io/pause:3.10.2'`（默认 3.10.1 与 kubeadm 期望错位，airgap 必显式钉；dump 复验在卷）。
- **⑬ rhy 河源线 GitHub raw 直连 reset**：模板取件通道=sg 国际直连取件→本地管道转 rhy（K0 镜像同法）；rhy 不作国际直连取件位。
- **⑭ alias oneshot unit 须 /bin/sh -c 幂等壳**（裸 `ip addr add` 于别名在位时失败；批2 S1 勘误族复触实证）——trirlo-alias.service 正形在卷。

## 四、门禁读数表

| 门 | 判据 | 读数 | 判 |
|---|---|---|---|
| 门① | rhy avail ≥1900MB | 6056MB（11:24） | PASS |
| swap 预检 | swapon --show 空 | 0 行（11:24） | PASS |
| 门② | 迁移毕 avail ≥1650MB | 6072MB（11:43） | PASS |
| K5-pods | 全 Running | 8/8（重启 0） | PASS |
| K5-API | readyz+healthz | 双 ok（8.155.54.79:6643） | PASS |
| K5-写路径 | CM create/get/delete | 全通 | PASS |
| K5-三域互证 | sg/tcos 未受扰 | sg Ready 26m·tcos Ready 61m | PASS |

## 五、回滚面

- rhy：`/root/unit-archive-trirmc-batch3-20261225/`（trirmc-k3s.service + trirmc-etcd.service）在位；两 unit disabled/inactive；回滚链=kubeadm reset→归档 unit 回位→trirmc-k3s/etcd 重启（lo 别名由 trirlo-alias.service 持续兜底）。数据面 TriRMC k3s 状态以 daemon 面为准（批1/批2 同口径）。
- 三机归档总账：sg（trimmc-batch2 2 件）+ tcos（tritcos 2 件·/var/lib/）+ rhy（trirmc-batch3 2 件）全在位。
- daemon 面：trirmc（8710）+ trirmc-tos-register 全程 active（K1 断言+K5 复验），TriRMC 值守零窗。

## 六、API 间隙实录

- TriRMC k8s 间隙：11:26（K1 停刀）→ 11:37（kubectl 恢复读写），**≈11 分钟**，内含 K2 apt 安装+K3 init 全程。
- 值守面：TriRMC daemon（8710）走自身面不依赖 k8s API（批2 同判形）——daemon+register 全程 active，零异常信号。

## 七、残留注与候裁项

- **tcos lo 别名持久化 latent**：tcos 39.108.232.105/32 lo 别名原依附已归档 unit（tritcos-k3s）——**bind-all 形下非硬依赖**（0.0.0.0 监听+cloud NAT dst 改写可达），当前集群运行不受扰；重启后别名消失亦不碍 etcd/apisever（bind-all 兜住私网 dst）。如需 reboot 级兜底，可照 rhy trirlo-alias.service 形补 oneshot unit——**候 CTO 裁**（批1 已验收域，本席不越批扩改）。
- rhy legacy 残留：/var/lib/rancher/k3s（非现役 default 目录，含 data 子目录）未触——仅盘面残留，无 unit 挂靠。
- 勘正族总账：批1 五项（①etcd initial-cluster 覆写 ②CM/sched 探针 ③healthzPort 不动 ④cni-plugins tar ⑤cni0 清查）+ 批2 四项（⑥swap ⑦admin.conf 特权 ⑧相位幂等 ⑨cni 旁备）+ 批3 五项（⑩patches 顶层 ⑪探针具名形 ⑫containerd 2.x sandbox 键 ⑬rhy 取件通道 ⑭alias 幂等壳）=**十四项**，三域 kubeadm 形终态全录。

## 八、三域全升 k8s 收口

- TCOS（tcos）：kubeadm v1.36.8 Ready control-plane（批1·358fa2595 ACCEPTED）。
- TriMMC（sg）：kubeadm v1.36.8 Ready control-plane（批2·e9a7f09a9 ACCEPTED）。
- TriRMC（rhy）：kubeadm v1.36.8 Ready control-plane（本卷·候 CTO 验收）。
- 三域端口族全录：tcos 6843/2779/2780/10650/10657/10659·sg 6443 默认族·rhy 6643/2579/2580/10450/10457/10459；flannel 8872/8472 默认/8672；podCIDR 10.46/10.42/10.44。
- 本席批3 毕即全链停刀候验收；三域 kubeadm 形后续运维窗（addon airgap/HA 扩展/监控位）候 CTO 总验收后另排。
