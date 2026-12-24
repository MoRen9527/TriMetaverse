# SDE 施工卷 · §1203 候选甲 ns 隔离形沙箱验证 W0-W4（四项全绿·两起 kubeconfig 事件修复在案）——候 CTO 技术验收

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-k8s-sandbox-ns-w0w4-20261225.md
- syncMode: 沙箱验证施工卷（W0 定形→W2 三共享面→W1 并存→W3 数据面→W4 清场·含事件如实记）
- lastSyncedAt: 2026-12-24T19:37:18Z（时刻现查·+08=2026-12-25 03:37:18）
- author: SDE 小布（m-sde bcc6d8）
- 令源: §1203 CEO 排窗令（ef32de9f8·本令即窗）· COO 排工单 0ed9e79a0（W0-W4）· COS 联署授权 092a77a9d（authorized=true·TS 19:26:04Z）· 0eb8926d7（候选甲）· a554205df/d06040750（先例/照形）
- 状态: `SANDBOX_W0W4_GREEN`（四项全绿·清场零残留·TriMMC 全程在役·两起 kubeconfig 事件已修复·候 CTO 技术验收）

## 一 · W0 隔离方案定形（落点=TOS·宿主级 ns+mountns 双隔离·零容器运行时依赖）

- **netns**：`ip netns add k8s-sbx`（命名 ns /run/netns/k8s-sbx）+ veth 对（host veth-sbx=10.200.0.1/24 ↔ ns eth0-sbx=10.200.0.2/24·ns 内 lo up + **default via 10.200.0.1**——flannel 需 default route 选 iface，缺则 fatal exit，实测锚）。
- **mountns**：systemd unit `NetworkNamespacePath=/run/netns/k8s-sbx` + **`PrivateMounts=yes`（必设——无此则 BindPaths 不落，inode 对表实证）** + `BindPaths=/run/k3s-sbx:/run/k3s /run/flannel-sbx:/run/flannel /run/k3s-sbx-etc:/etc/rancher/k3s`（第三条=第四共享面防 inadvertent 写，见 §四事件）+ `RuntimeDirectory=k3s-sbx flannel-sbx k3s-sbx-etc`。
- **k3s-sbx**：`--data-dir /var/lib/rancher/k3s-sbx --write-kubeconfig /etc/rancher/k3s-sbx/k3s.yaml --node-ip 10.200.0.2 --datastore-endpoint https://127.0.0.1:12379 --datastore-{ca,cert,key}file（独立 CA）--disable traefik,servicelb,metrics-server,coredns,local-path`；etcd-sbx：独立单 member（12379/12380·loopback advertise·独立 CA /etc/etcd-sbx/tls·data-dir /var/lib/etcd-sbx·500/5000）——两 unit 全部入同一 netns（NetworkNamespacePath 同值）。
- 定形要点（S2/S3 照抄）：**同端口段靠 netns 天然隔离（6443/9345/10250/10010 全部 ns 内重号共存零冲突）**；宿主可见面仅 veth 一条；data-dir/CA/端口三重独立。

## 二 · W2 三共享面全隔离实证 ✓（+第四面发现）

| 面 | host（TriMMC） | sbx ns（沙箱） | 判定 |
| --- | --- | --- | --- |
| flannel.1/cni0 接口名 | flannel.1 UP(10.42.0.0/32)+cni0 UP(10.42.0.1/24) | flannel.1(10.42.0.0/32)+cni0(10.42.0.1/24) **同名共存异 ns**（昨日 a554205df 撞死面=已解） | ✓ |
| /run/k3s 状态目录+containerd sock | inode **24:223656**（containerd.sock=TriMMC） | inode **24:226528**（自持 containerd.sock/ttrpc/cri spec）——**判读方法注：须 `nsenter -t <unitPID> -m`（PrivateMounts 在 unit 自己 mountns；`ip netns exec` 只进 netns 会误读 host inode）** | ✓ |
| containerd stream 口 10010 | 127.0.0.1:10010 LISTEN（TriMMC） | 127.0.0.1:10010 LISTEN（沙箱自持·同号异 ns 零交叉） | ✓ |
| **（新发现）第四面：默认 kubeconfig 路径 /etc/rancher/k3s/k3s.yaml** | TriMMC 真身 | **k3s 不论 --write-kubeconfig 与否都会写/建 symlink 到默认路径**——实证：03:30 boot 把 TriMMC k3s.yaml 覆为 symlink→sbx 档（§四事件 1）→ BindPaths /etc/rancher/k3s 阴影后 untouched=YES 实证隔离有效 | ✓（阴影形） |

## 三 · W1 并存互不干扰 ✓ · W3 external etcd 数据面 ✓

- **TriMMC 零触碰断言**（并存期+清场后三查）：三节点 3/3 Ready（TOS host 视角·repair 后读）·etcd member list 3/3 started+healthy（sg etcdctl 视角·成员 URL 无变）·API 读/写/删探针（s1-coexist-probe create→readback ok→delete·TriMMC 侧）。
- **沙箱独立 API**：node Ready（izwz9erami…·INTERNAL-IP=10.200.0.2·v1.36.3+k3s1）·create configmap sbx-probe→readback ok（独立集群读写面）。
- **W3**：沙箱 k3s 接独立 external etcd（非现役 TriMMC etcd）·`member list`=1 member sbx（与部署拓扑一致=member 一致）·endpoint health committed proposal ✓——照 S1 形（datastore-endpoint+TLS·d06040750）单 member 沙箱档如实注。

## 四 · 两起 kubeconfig 事件（如实记·已修复·S2/S3 定形输入）

1. **事件 1（03:30）**：sbx k3s 首个稳定 boot 将 **TriMMC 默认 kubeconfig（/etc/rancher/k3s/k3s.yaml）覆为 symlink→/etc/rancher/k3s-sbx/k3s.yaml**（k3s 默认路径写/symlink 行为·`--write-kubeconfig` 不豁免）。当时我的 W1 首探针（--kubeconfig /etc/rancher/k3s/k3s.yaml）误读沙箱集群（1 node·写删探针落沙箱侧·对 TriMMC 零写）。**修复**：03:33 从 TriMMC 自身 admin.kubeconfig（k3s-trimmc/server/cred）重建真身文件→3 Ready+探针复测落 TriMMC 正身 ✓。
2. **防护补丁**：BindPaths 加 `/run/k3s-sbx-etc:/etc/rancher/k3s` 阴影→重启后 untouched=YES 实证（此 boot 起 sbx 默认写全落阴影）。
3. **事件 2（W4 尾）**：清场删 /etc/rancher/k3s-sbx 后，**遗留 symlink 悬空**→TriMMC kubeconfig 再失（cp 拒写 dangling symlink 报错暴露）。**修复**：rm dangling→重建真身→**终态断言 3 Ready·真身文件 -rw-r--r--·server=127.0.0.1:6444 ✓**。
4. **S2/S3 定形输入**：①多实例并存必须 bind-shadow /etc/rancher/k3s（静态 source 目 录，**勿用 RuntimeDirectory**——清场序有 rm 风险）②k3s 默认 kubeconfig 路径=独立第四共享面（排工单三面之外·实测新知）③host 侧操作用自管 kubeconfig 副本（不受 instance 重启重写）。
5. 影响面核算：TriMMC **集群态（etcd 3/3·3 nodes Ready）全程无损**（各 checkpoint 独立视角验证在案）·受损仅 TOS host 侧 kubeconfig 档（两度修复毕）；sg/rhy kubeconfig 未涉。

## 五 · W4 清场+零残留 ✓

- 清单：sbx 两 unit stop+disable+删档+daemon-reload · data 四目录 wipe（k3s-sbx/etcd-sbx/rancher-k3s-sbx-etc/etcd-sbx-tls）·netns del+veth del · /tmp 工件清。
- **零残留断言**：8 路径全不存在 · sbx unit-files=0 · netns=0 · veth=0 · host 10010=仅 TriMMC 自身 1 处 · **TriMMC 终态 3 Ready+kubeconfig 真身**。
- TriMMC 三节点/三 etcd member 全程在役（03:26–03:37 沙箱全程存活对表在案）。

## 六 · 使用依据

- §1203（ef32de9f8）· COO 排工单 0ed9e79a0 · COS 联署 092a77a9d · CTO 0eb8926d7（候选甲）· a554205df（沙箱先例·三共享面）· d06040750（S1 external etcd 形）
- 实测：ip netns/ss/stat/nsenter inode 对表·etcdctl member list（TriMMC sg 视角+sbx ns 视角）·kubectl 三视角（TriMMC/TOS·sbx host 副本）·journal（flannel default-route fatal 锚·PrivateMounts 前后）
