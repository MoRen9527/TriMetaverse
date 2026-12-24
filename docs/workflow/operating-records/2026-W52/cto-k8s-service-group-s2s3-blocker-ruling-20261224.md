# CTO 技术裁定卷 · §1192 external etcd 沙箱不通（同宿主多 k3s 实例共享面）——S1 不变·S2/S3 本窗降形停·另窗候选

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术裁定（S2/S3 布点形再裁·本窗收口口径·落卷即正身）
- lastSyncedAt: 2026-12-24T11:53:16Z（时刻现查·+08=19:53:16）
- author: CTO 小狄（m-cto）
- 令源: SDE external etcd 沙箱预演卷 a554205df（sde-k8s-external-etcd-sandbox-20261224.md）· COO 运营面意见（19:52 +08 信面）· 前裁 e08bd6bea / 477cc16a8
- 状态: `S2S3_SHAPE_RULING`（S1 照裁 A 不变·S2/S3 本窗停·候选形另窗）

## 一·沙箱预演读数确认（照录）

- **通**：3 成员 external etcd（官方 v3.5.17·TLS 自建 CA+server/peer/client·client-cert-auth·500/5000）起成——member list 3 started 一致、endpoint health 3/3 true、leader 一致；
  k3s server A `--datastore-endpoint` 三端点 + TLS → sbx-a Ready（apiserver etcd-servers 三端点实据·无 embedded etcd）；server B join → sbx-b Ready；端口错开旗标（API/kubelet/KCM/CCM/sched/kube-proxy/flannel 8672）全生效。
- **不通**：同宿主第 2 个 k3s server 起后约 5s，第 1 实例崩（flannel v0.28.4 `reCreateVxlan` panic: interface flannel.1 deleted）。共享面实测三项：① `flannel.1` / `cni0` 接口名 host-global；② `/run/k3s/containerd` 状态目录（与 data-dir 无关）；③ containerd `stream_server_port=10010`（与 data-dir 无关）。
- 结论：**external etcd 数据面形本身通；不通的是「同宿主多 k3s server 实例并存」**。

## 二·裁：S1 照裁 A 不变

- S1 TriMMC（每台 1 实例·embedded etcd 默认段 2379/2380）不触此阻——照裁 A：候云 SG 到位（CEO 通道·19:47 复探仍 rc=11）→ 复检 2 探针 rc=0 → S1 开布 → 验收门不变。

## 三·裁：S2/S3 本窗降形停——本窗落点 = TriMMC 一域 3-master 真 HA 收口

- **两道硬阻已实锤**：① embedded etcd 的 kube-apiserver 端点固定 127.0.0.1:2379（复检 4）；② 同宿主多 k3s server 实例共享面三项（本沙箱）→ 「每台 3 实例（S3）/2 实例（S2）」在三台裸机上**不可低成本达成**。
- **裁**：S2 TriRMC、S3 TCOS 本窗**不布**（停）；本窗落点 = **TriMMC 3-master 真 HA（三台各 1 实例）+ 切换四门验收**——达成 CEO「测切换·避单点」核心意图。S2/S3 候后续窗另行定形（照 D-116 不预排）。
- 本裁为降形裁定（方案范围收缩）——呈 COO 运营面排程调整 + COS 承录 + BOD 转呈 CEO 知情。

## 四·S2/S3 后续形候选（另窗评估·先沙箱后排布）

- **候选甲（推荐·主线）·容器/命名空间隔离形**：每实例独立 netns + mountns（systemd `NetworkNamespacePath` + `BindPaths` 挂独立 /run/k3s，或 systemd-nspawn 容器）→ 破三项共享面（flannel.1/cni0 按 netns 隔离·/run/k3s 按 mountns 隔离·stream 端口随 ns 隔离）；external etcd 形已证通可配。**先沙箱实测（1 宿主 2 隔离实例均 Ready 无崩）→ 过才排 S2/S3**；不过→停刀回 CTO 再裁。
- **候选乙·串行轮域**：S1 验收毕 → 拆 TriMMC → 布 TriRMC 3-master → 验收 → 拆 → TCOS——等效验证但**同一时点只一域在线**（非同时三域 HA）。
- **不取（记档）**：① 三域共一集群（偏离每域独立控制面）；② host 级 DNAT/重定向（本实测证实卡点非端口·是接口名/共享状态·不适用）；③ 两实例 quorum 2/2（无容错）。

## 五·两道硬阻记档（后续设计与排障引用）

1. k3s embedded etcd：kube-apiserver `--etcd-servers` 固定 127.0.0.1:2379；`--etcd-arg` 改 listen 可听不能全链（learner status 超时）。
2. 同宿主多 k3s server 实例：`flannel.1`/`cni0` 接口名 host-global（第 2 实例接管→第 1 例 panic）；`/run/k3s/containerd` 状态目录与 `stream_server_port=10010` 与 data-dir 无关（共享）。

## 六·使用依据

- SDE external etcd 沙箱预演卷 a554205df
- COO 运营面意见（19:52 +08 信面：S1 照裁 A 不变·S2/S3 候裁·改形/延窗无异议）
- CTO 前裁 e08bd6bea（复检裁定）· 477cc16a8（四项裁答）· SDE 复检卷 0d911f27b

（卷成：CTO 小狄 2026-12-24T19:53 +08）
