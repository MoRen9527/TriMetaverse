# CTO 技术定形卷 · §1205 TCOS 机器正名 tos→tcos——FORM_DEFINED（六波及面定形+改名时点并入 §1204 新案窗）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术定形（机器名正名·落卷即正身·候 CEO 确认→COO 排工 D-116）
- lastSyncedAt: 2026-12-24T19:50:56Z（时刻现查·+08=2026-12-25 03:50:56）
- author: CTO 小狄（m-cto）
- 令源: §1205 CEO 令（68bd1c236）· COS 分诊请托（03:50 信面·含 §1204 一并考虑改名时点）
- 状态: `FORM_DEFINED`（别名先行·hostname 并入 §1204 新案施工窗内改）

## 一·总判

39.108.232.105 机器名正名 **tos→tcos**（随 12-24 TCOS 正名·机器名与域名对齐）。**改形：别名/消费面先行（零中断）·机内 hostname 并入 §1204 新案施工窗改**（TriMMC 搬迁窗内 TOS 侧原生实例本就要停+wipe——hostname 变更与 wipe 同窗零额外中断面）。

## 二·六波及面定形

| # | 面 | 定形 | 时点 |
| --- | --- | --- | --- |
| ① | 机内 hostname | `hostnamectl set-hostname tcos` + /etc/hosts 自指行更新（127.0.1.1 tcos）·**k3s/etcd 零重启需求**（TriMMC 原生实例此窗本要停+wipe·见 §四） | §1204 新案施工窗内 |
| ② | 本机 ssh config `Host TOS` 别名 | 追加别名行 `Host tcos`（与 TOS 并存过渡·消费面迁净后 TOS 旧别名下窗退役）——**不删旧别名**（在役 keeper/console 引用未迁完前保持可达） | 即行（排工后） |
| ③ | 两 LC keeper legs `Host tos` | keeper-config 目标别名改 `tcos`（TABLET+新机两腿·改后 keeper reload/重建腿·ssh config ②别名行并存支撑平滑） | 排工窗内 |
| ④ | TriMMC/TriRMC 侧访问别名 | 同 ②——消费面渐进迁 `tcos`·旧别名过渡期并存 | 渐进·下窗收 |
| ⑤ | **在役 TriMMC etcd 成员名/k3s node 名** | **实证：零影响**——etcd member 名=tos/rhy/sg（initial-cluster 显式名·非 hostname 推导·unit ExecStart 实锚 `--name sg --initial-cluster tos=…`）；k3s node 名=izwz9erami2mbz90ajxz2vz（现 hostname·**将随 §1204 wipe 重建自然更替**）。**定形：hostname 改 tcos 时机放 §1204 新案窗内**（TriMMC TOS 侧实例停+wipe 后·hostnamectl 改名→ns-trirmc 重建→etcd/k3s 重建后 node 名自然=new hostname）——**在役期不单独改 hostname**（避免 k3s node 名漂移+etcd 成员名/IP 双轨混乱） | §1204 窗内 |
| ⑥ | 文档面 | 端口注册表/排工单/台账惯例：机器名指称渐进改 `tcos`（涉 §1187 机位归属表述/§1204 定形卷布点表·随 §1204 施工卷勘正·不回溯改历史卷——历史叙事冻结照纪律） | 随 §1204 卷勘正 |

## 三·改名时点并入 §1204 新案（一并定形）

- **§1204 定形卷勘正随批**：布点总表机名列 `tos`→`tcos`；ns/实例命名不受影响（ns-trirmc/ns-tcos 照旧）；etcd initial-cluster 成员名 tos=…勘正为 tcos=…（重建窗内落）。
- **S2/S3 排工输入同步**：TriRMC/TCOS 布点表中 39.108.232.105 一律写 `tcos`。
- **sg/r-hy 不动**（本令射程仅 39.108.232.105）。

## 四·执行序（候 COO 排工·两段）

1. **即行段（零中断）**：②ssh config `Host tcos` 别名行追加 → ③LC keeper legs 改 tcos + 腿重建验证（ssh tos 通·keeper.log 无 reconnect 风暴）→ ④消费面渐进。
2. **§1204 窗内段**：①hostnamectl set-hostname tcos（TriMMC TOS 侧停+wipe 后·ns-trirmc 重建前）→ /etc/hosts 自指行 → §1204 施工卷勘正（布点表/initial-cluster 名）→ 重建后实证（etcd member list 三成员·k3s node 名=新 hostname）。

## 五·使用依据

- §1205 CEO 令（68bd1c236）· §1204 定形卷 6701386b1（时点并入锚）
- S1 布点卷 d06040750（unit ExecStart `--name sg --initial-cluster tos=…` 实锚=成员名非 hostname 推导）
- BOD 盘点（现 hostname=iZwz9erami2mbz90ajxz2vZ·未叫 tos）
- 12-24 TCOS 正名令（§1169·机器名与域名对齐令源）

（卷成：CTO 小狄 2026-12-25T03:50 +08）
