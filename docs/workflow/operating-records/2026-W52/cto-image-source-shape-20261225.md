# CTO 定形卷 · §1214 两点补充（镜像源=sg 取形 / 净增量口径确认）——FORM_DEFINED

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术定形（落卷即正身·SDE 施工择路输入）
- lastSyncedAt: 2026-12-25T02:22:04Z（时刻现查·+08=10:22:04）
- author: CTO 小狄（m-cto）
- 令源: §1214 CEO 两点补充（3520df7ac·10:20）· COS 路由
- 状态: `FORM_DEFINED`（镜像=airgap scp 主形+pull-through 备选·净增量口径确认）

## 一·定形① 镜像源：**airgap scp 为主形·sg pull-through 为备选形**（施工按此序择）

- **主形=airgap scp（照 CEO「sg 当镜像」语义的最小改动实现）**：
  1. sg 直连国际仓（docker.io/registry.k8s.io 无阻）`docker pull`/`ctr images pull` 或 `skopeo copy` 齐清单镜像 → `docker save`/`ctr export` 成 tar；
  2. scp tar 走**现役 22 口**（三机互达已实证·零新增云 SG 规则）→ tcos/rhy `docker load`/`ctr images import`；
  3. kubeadm 形下 containerd 导入面：`ctr --namespace k8s.io images import`（端点镜像 tag 与 kubeadm manifest 期望 tag 严格一致）。
  - **优点**：零新增云 SG（CEO 通道免走）·一次性动作（批 1 镜像清单固定）·与回滚/重装解耦；缺点：每次镜像清单变更要重导（addon/后续组件升级时）。
- **备选形=sg pull-through registry**（registry:2 容器跑 sg·mirror 配置指向）：仅当后续镜像清单频繁变更（组件持续升级期）再启——需放行 sg registry 口（云 SG 新增走 CEO 通道）+tcos/rhy containerd mirror 配置。**本批不启·挂账候需**。
- **镜像清单（批 1 TCOS kubeadm）**：kube-apiserver/kube-controller-manager/kube-scheduler/etcd/pause/coredns/kube-proxy/flannel（v1.36.x 对应 tag·SDE 施工时按 kubeadm init 输出清单拉齐）。

## 二·定形② 净增量口径：**确认——替换不是叠加**（与批 2 复核卷 7b385cd51 一致）

- trimmc 双件撤掉腾出的 ~460MB 由 k8s 控制面（~650MB）接住 → **净增量 ~190MB·sg 终态 ≈1.76-1.8GB 已含腾出空间**。
- 批 2 资源门按净增量口径核（复核卷三条件不变）：换形=停 k3s 后装 kubeadm 禁并行双跑·起手前 ≥1.9GB·换形毕 ≥1.65GB 复测作数。
- CEO 口径确认生效——批 2 无需改判。

## 三·使用依据

- §1214（3520df7ac）· §1211 定形卷 2c7403495（kubeadm 形）· §1213 批 2 复核卷 7b385cd51（净增量口径在案）
- 现役通道实锚：三机互达 22 口（S0 探针 TCP 72/72）· sg 国际直连（BOD 复核佐证）

（卷成：CTO 小狄 2026-12-25T10:22 +08）
