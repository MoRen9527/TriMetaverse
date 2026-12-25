# CTO 资源门复核卷 · §1213 批 2 TriMMC（sg）升级 k8s——席位内存账口径

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 资源门复核（批 1 验收前备好·落卷即正身·施工时点复测作数）
- lastSyncedAt: 2026-12-25T02:18:13Z（时刻现查·+08=10:18:13）
- author: CTO 小狄（m-cto）
- 令源: §1213 CEO 确认扩围三域全升 k8s（批 1 TCOS→批 2 TriMMC→批 3 TriRMC·addon 前置并入批 1）· COS 请托批 2 资源门复核
- 状态: `GATE2_REVIEW`（贴门·条件通过+换形策略建议）

## 一·sg 现势（10:18 本席实测）

| 项 | 读数 |
| --- | --- |
| MemAvailable | **1953MB**（total 7748） |
| m-duty 13 席 claude RSS | **3951MB**（较昨日 3658MB +293——席位活动波动档） |
| trimmc-etcd + trimmc-k3s（现役 k3s 形） | ~460MB（etcd 96+k3s 363·S1 实锚） |

## 二·批 2 换形账（k3s → kubeadm 全件·照 §1211 定形）

- kubeadm 分件形 ≈650MB vs k3s 单进程 ≈460MB → **增量 ~190MB**。
- **静态推演**：1953 − 190 ≈ **+1763MB ≥ 1.7GB 门 ✓（贴门过·余 63MB）**。
- **波动风险**：席位 RSS 波动 ±300MB（13 席 3951 vs 3658 实测差）→ 贴门余量不足一个波动档 → **静态贴门=不可靠，须动态策略**。

## 三·裁定：批 2 条件通过（三条件·施工时点复测作数）

1. **换形=停 k3s 后装 kubeadm（非并行双跑）**：撤 trimmc 双件（释放 460MB）→ 再起 kubeadm 全件（用 650MB）——**净增量只在重建窗内瞬时 +190MB，终态可比现役更省或持平**（kubeadm 分件实际占用以实测为准）。**禁并行双跑**（k3s+kubeadm 同机共存=+1.1GB 直破门）。
2. **施工时点复测门**：批 2 起手前 MemAvailable **≥1.9GB**（复测作数；若 <1.9GB → 停刀候席面减载或延窗）· 换形毕复测 **≥1.65GB**（贴门放行线·低于即呈报）。
3. **回滚档**：trimmc unit 档留档（S1 先例）——kubeadm reset 后可回 k3s 形。

## 四·可选缓冲（候 COO/CEO 若门紧时的降载项·不在本批默认做）

- sg legacy k3s data-dir 留档 887MB（盘面非内存）——非内存项。
- 席位降载（m-duty 13 席任何裁撤=COO/CHO 面·本席不代裁）。
- swap 兜底：2047MB 未用（k8s 承载面不建议依赖·仅系统级兜底）。

## 五·批 3 TriRMC（rhy）预核（顺手）

- rhy MemAvailable ~6100MB（满 8G）·单原生 k3s→kubeadm 同 +190MB 增量 → 余裕 +5.2GB ✓ **无门险·批 3 畅行**。

## 六·使用依据

- §1213 CEO 扩围确认（COS 知会 10:18 信面）· §1211 定形卷 2c7403495（kubeadm 形/资源账口径）· §1208 资源门教训（14 席账口径）
- 本席实测（10:18：sg free 1953MB·13 席 RSS 3951MB）

（卷成：CTO 小狄 2026-12-25T10:18 +08）
