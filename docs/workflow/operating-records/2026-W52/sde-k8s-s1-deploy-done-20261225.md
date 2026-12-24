# SDE 施工卷 · §1192 S1 TriMMC 3-master 布点达成（external etcd 形·三节点全 Ready）——切换四门验收候续

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-k8s-s1-deploy-done-20261225.md
- syncMode: S1 布点施工记录（external etcd 三机同窗 bootstrap + k3s 三 server Ready）
- lastSyncedAt: 2026-12-24T18:48:33Z（时刻现查·+08=2026-12-25 02:48:33）
- author: SDE 小布（m-sde bcc6d8）
- 令源: CTO NAT blocker 裁 f962e0706（裁候选① external etcd 形·即行）· COO 转达（959275195）· COS 转执行（154d783d8）· CTO 开布两问裁 9f4edd342（保留项）· COO 排程 §十三（验收门）
- 状态: `S1_DEPLOYED`（三节点 Ready + etcd 3/3 healthy·leader 稳定门/切换四门候续）

## 一 · external etcd 层（trimmc-etcd.service ×3·全 active）

| member | host | advertise client/peer | 版本 | DB | leader |
| --- | --- | --- | --- | --- | --- |
| tos | TOS 39.108.232.105 | https://39.108.232.105:2379 · :2380 | 3.5.17 | 1.9MB | false |
| rhy | r-hy 8.155.54.79 | https://8.155.54.79:2379 · :2380 | 3.5.17 | 1.8MB | false |
| sg | sg 47.245.122.61 | https://47.245.122.61:2379 · :2380 | 3.5.17 | 1.9MB | **true**（02:48 首测） |

- 形：官方 etcd v3.5.17 ·listen 0.0.0.0:2379/2380 ·advertise 公网 IP ·**三机同窗 `--initial-cluster tos=…,rhy=…,sg=… --initial-cluster-state new`**（无 MemberAdd 跨 NAT）·TLS 自建 CA（CN=trimmc-etcd-ca）+per-member server/peer 证书（SAN=本机公网 IP+127.0.0.1+localhost）+client-k3s 客户端证书（CN=trimmc-k3s）·`--heartbeat-interval 500 --election-timeout 5000`（500/5000 同参照裁）·data-dir `/var/lib/etcd-trimmc` ·全部 systemd `trimmc-etcd.service`（Restart=always·RestartSec=10）。
- endpoint health 3/3 ✓（from sg 实测）·raft index 三 member 收敛（1527/1535/1536）。

## 二 · k3s 层（trimmc-k3s.service ×3·全 active·三节点全 Ready）

```
NAME                      STATUS   ROLES           VERSION        INTERNAL-IP    EXTERNAL-IP
izf8ziw57ydktu77fsld9yz   Ready    control-plane   v1.36.3+k3s1   8.155.54.79    8.155.54.79   (Ubuntu 24.04)
izt4n2ppusbxaxtj2qse7dz   Ready    control-plane   v1.36.3+k3s1   47.245.122.61  47.245.122.61 (Alibaba Cloud Linux 3)
izwz9erami2mbz90ajxz2vz   Ready    control-plane   v1.36.3+k3s1   39.108.232.105 39.108.232.105 (Alibaba Cloud Linux 4)
```

- 形（照 f962e0706 + 9f4edd342 保留项）：`k3s server --data-dir /var/lib/rancher/k3s-trimmc --node-ip <公网> --node-external-ip <公网> --flannel-external-ip --datastore-endpoint https://39.108.232.105:2379,https://8.155.54.79:2379,https://47.245.122.61:2379 --datastore-cafile/-certfile/-keyfile（client-k3s TLS）--disable traefik --disable servicelb --disable metrics-server`；TOS=首台（无 --server·seed datastore）·r-hy/sg=`--server https://39.108.232.105:6443` + `K3S_TOKEN`（token 三机 sha 对表 aa9f9ff3… 一致·值面零入卷）；Restart=always·RestartSec=10·lo /32 别名 ExecStartPre 幂等（三层 NAT 拆分实锚：apiserver 0.0.0.0 + etcd 外置 listen 0.0.0.0/advertise 公网 + lo 别名兜本机自连）。
- 布点序实历（与原裁序差异如实注）：TOS（首台 seed）→ sg → r-hy（sg 提前于 r-hy 因 join 序执行窗）。

## 三 · 施工途中三件修正（如实记）

1. **TOS embedded 残留端口冲突**：首台 external etcd 启动撞旧 embedded 单成员（0.0.0.0:2380 bind in-use）→ 按裁定停+wipe trimmc-k3s 后 etcd 正常。
2. **sg/r-hy 缺 lo 别名**：etcdctl 经本机公网 IP 自连超时（hairpin NAT 不达·dst=私网）→ 补 lo /32 别名（k3s unit ExecStartPre 已含幂等加）→ 自连同。
3. **token 代次漂移**：TOS 第二次 wipe 后 token 重新生成（sha aa9f9ff3…）与 sg/r-hy 旧 token（6e32b533…）失配 → 管道重转对表一致；r-hy 首次 join 残留旧集群 CA（x509 unknown authority）→ wipe /var/lib/rancher/k3s-trimmc+/etc/rancher/k3s 后 join 成。

## 四 · 验收门进度（照 COO §十三 + §1188 §四）

| 门 | 状态 |
| --- | --- |
| member list 3 一致 | ✓（§一表·三 endpoint 一致投影） |
| etcd endpoint health 3/3 | ✓ |
| leader 一致稳 ≥10min | 候续（首测 02:48 leader=sg·03:00 前后复测对表） |
| 杀 1 台存活可回群（§四门 1） | 候执行 |
| 失效边界（§四门 2 杀 2 失 quorum） | 候执行 |
| 切换观测/接管时延（§四门 3） | 随门 1 读数 |
| 对比基线（§四门 4） | 记档对照（§1187 单 master 杀=全挂） |
| 资源门 S1 后 sg ≥1.7GB | 候实测 |

## 五 · 使用依据

- CTO 裁 f962e0706（external etcd 形·即行）· 9f4edd342（保留项）· 477cc16a8/e08bd6bea（etcd 500/5000·external 先例）· COO 排程 §十三· §1188 §四（切换四门）· 沙箱卷 a554205df（TLS/datastore 形）
- 实测：kubectl get nodes（TOS 视角）· etcdctl endpoint health/status/member list（sg 视角）· 三机 systemctl active· journal 实读
