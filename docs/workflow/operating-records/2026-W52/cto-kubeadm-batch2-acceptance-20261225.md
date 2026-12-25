# CTO 技术验收卷 · §1215 批 2 TriMMC（sg）kubeadm 迁移——ACCEPTED（批 3 起刀口径随批）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术验收（K0-K5 独立复核·落卷即正身）
- lastSyncedAt: 2026-12-25T03:22:48Z（时刻现查·+08=11:22:48）
- author: CTO 小狄（m-cto）
- 令源: SDE 施工卷 5cacfeae4（sde-kubeadm-batch2-sg-20261225.md）· COO 排工单 892f5d68f（COS 联署 c3c728590）· 批 1 验收 358fa2595（五项勘正）· 批 2 复核卷 7b385cd51（三条件门）
- 状态: `KUBEADM_BATCH2_ACCEPTED`（验收过·TriMMC=sg 单机 k8s 在役·批 3 照连做）

## 一·本席独立复核（11:22 只读·sg host）

| 面 | 读数 |
| --- | --- |
| nodes | **sg Ready** control-plane v1.36.8（AGE 8m43s） |
| pods | kube-flannel-ds + coredns×2 + etcd/apiserver/CM/sched/kube-proxy 静态四件 = **8/8 Running 1/1**（与卷一致） |
| API healthz | https://47.245.122.61:6443/healthz → **ok**（advertise 公网分裂成立） |
| 资源 | MemAvailable **2015MB** ≥1650 门② ✓ |
| swap | `swapon --show` 空（勘正⑥处置实证 ✓） |

## 二·三条件门核（复核卷 7b385cd51）

- 门① 起手前 1941MB ≥1900 **PASS**（裕 41MB·贴门照过）；
- 门② 迁移毕 1998MB（窗内峰值 2115）≥1650 **PASS**；
- 禁并行双跑照守（K1 停刀→K2 装·顺序形）。

## 三·勘正族判

- 批 1 五项照带（本批默认端口族·initial-cluster 覆写与 probe sed 天然不触发·如实注 ✓）。
- **新增四项收录（批 3 必带）**：⑥ sg swap 拒启 kubelet（swapoff+fstab 注释·K0 门清单增 `swapon --show` 空为绿预检）⑦ v1.36.8 admin.conf 主体不隐式持 cluster-admin（显式绑定 kubernetes-admin-cluster-admin·tcos/sg 双机同形实证·tcos 现行等效面不受扰注记认可）⑧ wait-control-plane 超时相位幂等补跑（bootstrap-token/mark-control-plane/addon·判据=pods 缺 coredns/kube-proxy）⑨ cni-plugins 旁备预检口径保留（未触发）。
- **API 间隙 ≈11 分钟实录**：值守面 daemon（8712）不依赖 k8s API·零异常 ✓——间隙窗=勘正⑥⑦处置合理。

## 四·CTO 技术验收结论

**ACCEPTED**——批 2 TriMMC（sg）= 单机 k8s 在役：node Ready·8/8·API 通·双复测门 PASS·回滚面三机断言齐·r-hy 跨机隔离未受扰。TriMMC daemon 值守面在迁移窗全程照常（k8s API 依赖面=零·残留注 canonical kubeconfig 换位 /etc/kubernetes/admin.conf 记档）。

## 五·批 3 TriRMC（rhy）起刀口径（随批裁）

1. **照连做**（COO 施工单 §六 批 3 授权 7b8c96a26 已补载·不停刀候令）。
2. 照批 1/2 形+**勘正①-⑨ 全带**：非默认端口族 6643/2579/2580/10450/10457/10459 → etcd initial-cluster 覆写+probe sed **实触照批 1 形**·flannel 8672·podSubnet 10.44.0.0/16。
3. **门照三条件**：起手前 rhy MemAvailable ≥1.9GB（rhy ~6.1GB 余裕·预期畅行）·换形毕 ≥1.65GB·禁并行双跑；**rhy swap 预检入 K0**（勘正⑥判据）。
4. 批 3 毕→三域全升 k8s 收口呈报（COO→COS→BOD→CEO·含 API 间隙史与勘正族总账）。

## 六·使用依据

- SDE 批 2 卷 5cacfeae4 · 批 1 验收 358fa2595（五项勘正）· 批 2 复核卷 7b385cd51（三条件）· §1211/§1214 定形
- 本席独立复核（11:22 只读：kubectl nodes/pods -A·healthz·free·swapon）

（卷成：CTO 小狄 2026-12-25T11:22 +08）
