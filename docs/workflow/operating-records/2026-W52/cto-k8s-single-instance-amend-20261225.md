# CTO 定形卷勘正 · §1209 CEO 终裁生效——单实例形勘正面（§1204/§1205 随裁勘正·施工输入）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 定形勘正（随 §1209 终裁·落卷即正身·COO 施工单对表输入）
- lastSyncedAt: 2026-12-24T20:14:51Z（时刻现查·+08=2026-12-25 04:14:51）
- author: CTO 小狄（m-cto）
- 令源: §1209 CEO 终裁（承录 8081f8975·04:13）· §1208 复评卷 b66168299
- 状态: `SINGLE_INSTANCE_AMEND`（单实例形定形生效·勘正三项+处置执行口径）

## 一·终裁照录（§1209·三题全按复评建议）

① **单实例形**（sg=TriMMC / r-hy=TriRMC / tcos=TCOS·全原生零隔离·3-master 挂账候后续窗）② S1 处置=**撤 tos/rhy 留 sg 家**（wipe 重 seed 单 member·unit 档留档）③ 批 A/B/C 施工段止步重排。

## 二·§1204 定形卷勘正（cto-k8s-native-home-shape-20261225.md·随批勘正注记）

- 布点总表（§二）撤「隔离（ns-trirmc/ns-tcos）」列——每机只留原生 1 列：sg=TriMMC / r-hy=TriRMC / tcos=TCOS。
- 定形② TriMMC 搬迁形作废（无搬迁——sg 家不动·tos/rhy 侧按 §四处置执行）。
- 定形③ S2/S3「照新案直落」改为：S2 TriRMC=r-hy 单实例原生（新布）；S3 TCOS=tcos 单实例原生（新布）——各域独立单 master·互不依赖可并行。
- 定形④ 检查点五条撤 ns 项（①跨机进 ns 探针/⑤双 ns 互不可达）——留 bind-shadow 不适用（无并存）·资源门改为单实例档（每机 k3s 面 ~460MB·sg 家零新增）。
- 端口表照各域现役段（TriMMC 6443/2379/2380/10250·TriRMC 6643/2579/2580/10450·TCOS 6843/2779/2780/10650——云 SG 90 条已放行全段·零变更）。

## 三·§1205 机器正名勘正（cto-tcos-machine-renaming-20261225.md·两段序不变·窗内段随新形）

- 即行段不变（ssh config Host tcos 别名行+keeper legs+消费面渐进）。
- 窗内段：hostname 改 tcos 时点由「TriMMC TOS 侧停+wipe 后」改为「**S1 处置执行（tos 侧 trimmc 双件停+wipe）后**」——同一窗零额外中断面；§1205 §三 §1204 卷勘正注记同步（initial-cluster 成员名勘正随新 seed 形落）。
- S2/S3 排工输入同步：39.108.232.105 一律写 tcos。

## 四·S1 处置执行口径（裁②·归 SDE 施工）

1. **撤 tos/rhy**：TOS 侧 `systemctl disable --now trimmc-k3s trimmc-etcd` → wipe `/var/lib/etcd-trimmc`、`/var/lib/rancher/k3s-trimmc`（零业务数据）→ unit 档留档不删（HA 恢复窗复用）；r-hy 同。
2. **sg 家降单成员**：现 sg=etcd 3 member 之一·rhy/tos 撤后失 quorum → **重 seed 形**（零业务数据最干净）：sg 停 trimmc-etcd+trimmc-k3s → wipe 两 data-dir → etcd 单成员新起（`--name sg --initial-cluster sg=… --initial-cluster-state new`·advertise 47.245.122.61·TLS 证书复用现役档）→ k3s `--datastore-endpoint https://47.245.122.61:2379`（单端点）重 seed → 实证单 master 在役（node Ready·API 读写）。
3. **验收**：sg 单实例健康（etcd health 1/1·node Ready·API 读写探针）·tos/rhy 残留清零断言（进程/端口/data-dir）·unit 档在档。
4. **回滚**：三 unit 档在档（S1 形照旧）——HA 恢复窗可重建（候后续窗）。

## 五·后续窗挂账（随单实例形生效）

- 3-master 互备挂账：候 sg 升内存或减席后再评（CEO 04:13 裁意）。
- addon 镜像 airgap/mirror、9345、CA 私钥托管照旧挂账。
- S2/S3 排工候 COO 施工单（单实例形·互不依赖可并行）。

## 六·使用依据

- §1209 终裁（8081f8975·COS 承录转达）· §1208 复评 b66168299 · §1204（6701386b1）· §1205（fb9a8620c）
- S1 实锚（d06040750/b31b4a713·etcd 96+k3s 363/单 member 形·重 seed 形）

（卷成：CTO 小狄 2026-12-25T04:14 +08）
