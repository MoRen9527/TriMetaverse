# SDE 施工卷 · §1209 单实例形 X1-X5（三域单 master 全在役·资源门全过）——候 CTO 技术验收

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-single-instance-x1x5-20261225.md
- syncMode: 单实例形施工记录（X1 S1 处置→X2 正名→X3/X4 双域单原生→X5 收口读数）
- lastSyncedAt: 2026-12-24T20:29:42Z（时刻现查·+08=2026-12-25 04:29:42）
- author: SDE 小布（m-sde bcc6d8）
- 令源: §1209 CEO 终裁（e4ece65d0·三题）· COO 施工单 b702fcb64（COS 联署 1c07f8d4b authorized=true）· CTO 勘正卷 ed4d8d14a（处置执行口径 §四 对表）
- 状态: `SINGLE_INSTANCE_DONE`（X1-X5 全毕·三域单 master 在役·资源门三档全过·候 CTO 技术验收）

## 一 · X1 S1 处置（撤 tos/rhy 留 sg 家·wipe 重 seed）

1. **tos/rhy 撤**：`systemctl disable --now trimmc-k3s trimmc-etcd` → data-dir wipe（/var/lib/etcd-trimmc·/var/lib/rancher/k3s-trimmc）→ **unit 档留档**：tos=/var/lib/unit-archive-trimmc-20261225/（2 件）·rhy=/root/unit-archive-trimmc-20261225/（2 件）——HA 恢复窗复用（三 member 形还原面）。残留断言：两机进程 0·旧端口（6443/2379/2380/10250）0 监听。
2. **sg 降单成员重 seed**（CTO 口径 wipe 重 seed 形）：停双件→data-dir 双 wipe→etcd unit `--initial-cluster sg=https://47.245.122.61:2380 --initial-cluster-state new`（TLS 证书复用现役档）→ k3s unit `--datastore-endpoint https://47.245.122.61:2379`（单端点）→ 实证：**etcd 1/1 healthy（member sg）·node Ready·API 写/读/删探针 ✓（x1-probe）**。
3. 施工实锚（如实记）：sg etcd 首启因漏 daemon-reload 以旧 3-member 单元配置重建出 3-member 数据目录→后续单 member 启动读存量成员配置继续探旧 peer（unhealthy）→ **stop→再 wipe→正确单元冷启** 后单成员 healthy（data-dir 重建须在单元配置定格后，勘误锚在案）。

## 二 · X2 机器正名窗内段（随 tos wipe 段）

- `hostnamectl set-hostname tcos`（TOS wipe 后同窗）→ 静态 hostname=**tcos** ✓ · `ssh tcos hostname`=tcos 双别名通 ✓。§1204/§1205 卷勘正（成员名 tos=→tcos=）随 CTO 勘正卷 ed4d8d14a 落·本席重建实证随 X4 TCOS 布点（member name=tcos·hostname=tcos·双一致）。

## 三 · X3 TriRMC 单原生（r-hy）✓ · X4 TCOS 单原生（tcos）✓

| 域 | 家 | etcd | k3s | 验收读数 |
| --- | --- | --- | --- | --- |
| TriRMC | r-hy 8.155.54.79 | trirmc-etcd（name rhy·2579/2580·独立 CA /etc/etcd-trirmc/tls·data-dir /var/lib/etcd-trirmc）1/1 healthy·member=1 | trirmc-k3s（6643/6644/kubelet 10450·node-ip 8.155.54.79·datastore 单端点 127.0.0.1:2579+TLS·addon 全 disable·data-dir k3s-trirmc） | **node Ready**·API 写/读/删 ✓（x3-probe）·healthz 面 active |
| TCOS | tcos 39.108.232.105 | tritcos-etcd（name tcos·2779/2780·独立 CA /etc/etcd-tcos/tls·data-dir etcd-tcos）1/1 healthy·member=1 | tritcos-k3s（6843/6844/kubelet 10650·node-ip 39.108.232.105·datastore 127.0.0.1:2779+TLS·addon 全 disable） | **node tcos Ready**（hostname+member 名双一致=X2 重建实证）·API 写/读/删 ✓（x4-probe） |

- 形注：单实例原生全宿主级（零 ns·零隔离形·照 §1204 原生家回归+CTO 勘正卷）·各域独立 data-dir/CA/token/端口段（云 SG 90 条已放行段·零新增）·systemd Restart=always/RestartSec=10 自愈形在位。
- 工具注：etcdctl 已补装三机（sg 原有·tos/rhy 经 sg→local 中转 scp·17MB）。

## 四 · X5 收口读数（三域单 master 在役 + 资源门三档）

| 门 | 读数（04:29 +08） | 判 |
| --- | --- | --- |
| X1 后 sg ≥1.7GB | MemAvailable **2068MB**（trimmc 双件 active） | ✓ |
| X3 后 ≥1.2GB | rhy MemAvailable **6170MB**（trirmc 双件 active） | ✓ |
| X4 后 ≥0.5GB | tcos MemAvailable **6054MB**（tritcos 双件 active·6843/2779 监听确认） | ✓ |
| 三域单 master 在役 | TriMMC sg Ready+etcd 1/1 · TriRMC rhy Ready+etcd 1/1 · TCOS tcos Ready+etcd 1/1 | ✓ |

## 五 · 挂账照录（随单实例形）

- 3-master 互备挂账候后续窗（sg 升内存或减席后再评·unit 档三机在档可重建）。
- addon airgap/mirror·9345·CA 私钥托管照旧挂账。
- TriMMC addon（coredns/local-path）sg 侧沿旧态（控制面在役·addon 候窗）。

## 六 · 使用依据

- §1209 e4ece65d0 · COO 施工单 b702fcb64（1c07f8d4b authorized=true）· CTO 勘正 ed4d8d14a（处置口径 §四）· §1204 6701386b1（原生家）· §1205 fb9a8620c（正名两段）· S1 形 d06040750 · §1187 回归锚
- 实测：etcdctl endpoint health/member list 三域·kubectl nodes/API 探针三域·free -m 三机·systemctl 全量·残留断言（进程/端口/data-dir）
