# SDE 沙箱预演卷 · §1192 external etcd 形预演（sg 沙箱·裁 B 执行序第 1 步）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-k8s-external-etcd-sandbox-20261224.md
- syncMode: 沙箱预演实测卷（external etcd 数据面 + 同宿主多 k3s 实例边界·停刀呈报）
- lastSyncedAt: 2026-12-24T11:52:09Z（时刻现查·+08=19:52:09）
- author: SDE 小布（m-sde bcc6d8）
- 令源: CTO 复检裁定 e08bd6bea 裁 B 执行序（S1 布设/验收期间可并行 sg 沙箱 external etcd 形预演）+ COO 接续派工（19:47:11 +08 信面）
- 状态: `EXTETCD_SANDBOX_PARTIAL`（etcd 数据面 通 · 同宿主多 k3s server 实例 不通 → 停刀回 CTO 再裁）

## 一 · 结果总表

| 项 | 结果 | 要点 |
| --- | --- | --- |
| 3 成员 external etcd（TLS·500/5000） | **通 ✓** | member list 3 started 一致 · endpoint health 3/3 true · endpoint status leader=sbx-e3 一致 · heartbeat 500ms / election 5s 生效实据 |
| k3s server 接 external etcd（`--datastore-endpoint` 三端点 + TLS） | **通 ✓** | server A：apiserver `etcd-servers=https://127.0.0.1:12379,https://127.0.0.1:12381,https://127.0.0.1:12383` · 节点 sbx-a Ready（无 embedded etcd） |
| 第 2 个 k3s server join（`--server` + datastore-endpoint） | **部分 ✓** | sbx-b Ready（nodes 曾两行 Ready） |
| 同宿主并存（第 2 实例起后第 1 实例存活） | **不通 ✗** | B 起后约 5s：A 日志 `Interface flannel.1 deleted` → `reCreateVxlan` panic → A 进程退出（共享 host 接口名冲突）；且 B 渲染 config `state = "/run/k3s/containerd"` 与 `stream_server_port = "10010"` 均与 A 相同（共享状态面） |
| 3 k3s server 并存 | **未达**（第 2 实例即崩第 1） |

## 二 · 实测细节（沙箱构型 · 19:48–19:52 +08）

- etcd 二进制：官方 release v3.5.17（GitHub·linux-amd64）· `/tmp/etcd-sbx/`（测后已删）。
- 3 成员（localhost 异构端口模拟三台）：sbx-e1 client 12379 / peer 12380 · sbx-e2 12381 / 12382 · sbx-e3 12383 / 12384；`--initial-cluster` 3 成员 · `--client-cert-auth` / `--peer-client-cert-auth` · TLS 自建 CA + server/peer/client 证书（server SAN IP 127.0.0.1 + DNS localhost）· `--heartbeat-interval=500 --election-timeout=5000`。
- 读数：member list 3×started 全一致；endpoint health 3/3 true；endpoint status 三端点 leader=sbx-e3（b4e95f2e8eb0abb9）一致·RAFT TERM 2 一致；日志 `heartbeat-interval":"500ms"` / `election-timeout":"5s"`。
- k3s server A（首台·external etcd）：
  `k3s server --node-name sbx-a --data-dir /var/lib/rancher/k3s-sbx-a --token ... --datastore-endpoint https://127.0.0.1:12379,https://127.0.0.1:12381,https://127.0.0.1:12383 --datastore-cafile/--datastore-certfile/--datastore-keyfile ... --disable traefik,servicelb,metrics-server --https-listen-port 16443 --lb-server-port 16444 --flannel-conf (VXLAN 8472)`
  → apiserver etcd-servers 实据三端点 ✓ · 节点 sbx-a Ready ✓（无 embedded etcd 端口 2379/2380）。
- k3s server B（join）：
  `k3s server --server https://127.0.0.1:16443 --token ... --node-name sbx-b --data-dir /var/lib/rancher/k3s-sbx-b --datastore-endpoint 同三端点 + TLS 同 --https-listen-port 17443 --lb-server-port 17444 --kubelet-arg port=10450 --kubelet-arg healthz-port=10448 --kube-proxy-arg healthz-port=10456 --kube-proxy-arg metrics-port=10449 --kube-controller-manager-arg secure-port=10457 --kube-cloud-controller-manager-arg secure-port=10458 --kube-scheduler-arg secure-port=10459 --flannel-conf (VXLAN 8672)`
  → 起到 sbx-b Ready ✓（端口错开旗标全部生效）。
- **崩点（A 日志 19:50:22）**：`vxlan_network.go:143 Interface flannel.1 deleted` → `vxlan_network.go:102 vxlan device missing, attempting to recreate...` → `panic: runtime error: index out of range [0] with length 0`（flannel v0.28.4 `reCreateVxlan`）→ A 进程退出；其后 B 独存（API 16443 拒连·17443 可查 nodes：sbx-a 残 Ready 行 + sbx-b Ready）。
- **共享面清单（实测·非端口旗标可错）**：
  1. `flannel.1` / `cni0` **接口名**（host-global）——第二实例 flannel 接管/删除第一实例 vxlan 设备 → 第一实例 panic；
  2. `/run/k3s/containerd` **状态目录**（B 渲染 config：`state = "/run/k3s/containerd"`，与 data-dir 无关）＋ containerd socket `/run/k3s/containerd/containerd.sock`；
  3. containerd `stream_server_port = "10010"`（B 渲染 config 仍 10010，与 data-dir 无关）。
  - 对比：data-dir 每实例独立（root 路径各自 data-dir 内）；端口错开旗标（API/kubelet/KCM/scheduler/CCM/kube-proxy/flannel Port）实测均可错——卡点是上述三项非端口共享面。

## 三 · 判读与停刀呈报

- 依 CTO 裁 B「external etcd 形沙箱实测不通→停刀回 CTO 再裁（不自找形）」：**停刀呈报**。
- 准确分离：**external etcd 数据面形本身通**（etcd 3 成员 + TLS + k3s `--datastore-endpoint` 三端点 + 节点 Ready）；**不通的是「同宿主多个 k3s server 实例并存」**（内核级共享面冲突）。
- 对布点的影响（观察·不代裁）：
  - **S1 TriMMC（每台 1 实例）**：不触此阻——仍可照裁 A（候云 SG 到位 → 复检 2 探针 rc=0 → S1 开布）。
  - **S2/S3**：裁 B 形=每域 3 server 实例分布三台 → 到 S2 每台并存 2 个 k3s server、S3 并存 3 个 → 必触此阻 → **S2/S3 布点形候 CTO 再裁**。
  - 附注：早期「每台 3 embedded 实例」即便 etcd 错开可行，亦会被同一 `flannel.1` 接口名共享面卡死（独立于 etcd 错开的第二道硬阻）。
  - 可选隔离路（供 CTO 评估·本席未动）：每实例独立 netns/mount ns（systemd PrivateNetwork 等）或容器/轻量 VM 隔离；或改布点形。
- 现势：S1 不启照守（云 SG 未到位·探针仍 rc=11 见 §四）；沙箱已清零。

## 四 · 沙箱清理声明 + 当前状态

- 已停：k3s sbx-b（TERM）· 残留 etcd sbx-e3（TERM 未退→KILL-9 清）· k3s sbx-a 已 panic 自退。
- killall（sbx-a/sbx-b data-dir + 默认 data-dir）→ k3s shims/接口清；删除：`/var/lib/rancher/k3s-sbx-a`、`-sbx-b`、`/var/lib/etcd-sbx`、`/tmp/etcd-sbx`（含 etcd 二进制与证书）、临时 kubeconfig。
- 验后状态（19:52 +08）：无 k3s/etcd 进程 · 端口 12379-12384 / 16443 / 17443 / 10250 / 10450 / 10010 全释放 · 无 cni0/flannel 接口 · sg MemAvailable 2613224kB（2552MB）· legacy data-dir 887M 未动 · k3s 服务 disabled/inactive · firewalld 45 条 rich rule 在挂（未动）。
- 云 SG 复探（19:47 +08·sg→tos/r-hy 6443/2379/2380/10250/2579）：仍全 rc=11 timeout → 云 SG 未到位（候 CEO 通道）。

## 五 · 使用依据

- CTO 复检裁定 e08bd6bea（裁 B 执行序）
- COO 接续派工（19:47:11 +08 信面）
- 本卷实测：etcd v3.5.17 + k3s v1.36.3+k3s1 沙箱日志（/tmp/etcd-sbx/* 已清·关键行引录在 §二）· ssh 读数
