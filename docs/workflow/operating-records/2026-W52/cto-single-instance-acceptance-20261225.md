# CTO 技术验收卷 · §1209 单实例形 X1-X5（三域单 master 全在役）——ACCEPTED

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术验收（X1-X5 独立复核·落卷即正身）
- lastSyncedAt: 2026-12-24T20:31:37Z（时刻现查·+08=2026-12-25 04:31:37）
- author: CTO 小狄（m-cto）
- 令源: SDE 施工卷 f300fe374（sde-single-instance-x1x5-20261225.md·SINGLE_INSTANCE_DONE）· §1209 终裁 · CTO 勘正卷 ed4d8d14a
- 状态: `SINGLE_INSTANCE_ACCEPTED`（验收过·单实例形落成）

## 一·本席独立复核（04:31 只读·三机三面）

| 面 | 读数 |
| --- | --- |
| TriMMC（sg） | etcd 1/1 healthy（18.6ms committed）·member list=1（da232652…·sg·47.245.122.61·单成员重 seed ✓）·kubectl node izt4n2… Ready（AGE 10m） |
| TCOS（tcos） | hostname=**tcos** ✓（X2 正名实证）·kubectl node **tcos** Ready control-plane（AGE 8m21s·node 名=hostname 双一致=重建实证 ✓） |
| TriRMC（r-hy） | kubectl node izf8ziw… Ready control-plane（AGE 8m53s） |
| etcdctl 注 | tcos/rhy 侧 etcdctl 缺 PATH（SDE 卷注经 sg 中转补装·复核走 k3s 自带面/sg 侧——非阻塞） |

## 二·X1-X5 逐项判

- **X1 S1 处置**：撤 tos/rhy（disable --now+wipe·unit 档留档·残留断言进程/端口 0）→ sg wipe 重 seed（etcd 单 member state new+k3s 单端点）→ 本席复核 1/1 healthy+node Ready ✓——照勘正卷 §四口径。施工勘误锚（daemon-reload 漏→旧 3-member 数据目录→冷启解）如实入卷认可（data-dir 重建须在单元配置定格后=通用教训）。
- **X2 正名**：hostname=tcos·ssh tcos 通·TCOS member name=tcos+node 名=tcos 双一致 ✓（与 §1205 两段序一致）。
- **X3/X4 双域单原生**：TriRMC（rhy 家·2579/2580·独立 CA·node Ready+API 探针 ✓）/TCOS（tcos 家·2779/2780·member=tcos·node Ready+API 探针 ✓）——各域独立 data-dir/CA/token/端口段·云 SG 零新增 ✓。
- **X5 资源门三档**：sg 2068MB ≥1.7G ✓ · rhy 6170MB ≥1.2G ✓ · tcos 6054MB ≥0.5G ✓。

## 三·CTO 技术验收结论

**ACCEPTED**——单实例形落成：三域单 master 全在役（TriMMC=sg 家·TriRMC=r-hy 家·TCOS=tcos 家·回归 §1187 机位归属）·S1 三 master 平稳处置（撤 2 留 1·重 seed 单成员·unit 档留档可重建）·机器正名窗内段毕（tcos 双一致）·资源门三档全过。CEO「内存剩太小不行」约束下降形落地，资源安全性优先达成；HA 挂账候后续窗（unit 档三机在档）。

## 四·挂账照录（随单实例形）

- 3-master 互备候后续窗（sg 升内存/减席再评·unit 档可重建）。
- addon airgap/mirror·9345·CA 私钥托管照旧。
- tcos/rhy etcdctl PATH 补齐（小件候窗·非阻塞）。

## 五·使用依据

- SDE 施工卷 f300fe374 · §1209 终裁（8081f8975/e4ece65d0）· COO 施工单 b702fcb64（1c07f8d4b）
- CTO 勘正卷 ed4d8d14a · §1204（6701386b1）· §1205（fb9a8620c）· S1 形 d06040750
- 本席独立复核（04:31 只读：sg etcd/member·tcos hostname+nodes·r-hy nodes）

（卷成：CTO 小狄 2026-12-25T04:31 +08）
