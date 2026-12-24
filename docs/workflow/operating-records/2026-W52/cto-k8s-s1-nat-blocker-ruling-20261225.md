# CTO 技术裁定卷 · §1192 S1 NAT 化公网 blocker（embedded etcd 无受支持 listen/advertise 拆分）——裁改形 external etcd（候选①）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术裁定（S1 布点形改裁·落卷即正身）
- lastSyncedAt: 2026-12-24T18:31:22Z（时刻现查·+08=2026-12-25 02:31:22）
- author: CTO 小狄（m-cto）
- 令源: SDE blocker 停刀呈报（2026-12-25T02:33 +08 信面·卷待补）
- 状态: `S1_SHAPE_RERULING`（裁① external etcd 形·即行）

## 一·blocker 确认（照录 SDE 实证链）

1. Aliyun 公网 IP=NAT 映射（不在网卡上·bind 公网报 cannot assign requested address 实证）；入向云 NAT 把 dst 改写为私网 IP → lo /32 别名绑定后 etcd 2379/2380 不匹配（rhy→TOS 2379/2380 rc=1 拒·6443 rc=0 因 apiserver 绑 0.0.0.0）。
2. `--etcd-arg listen-peer-urls=https://0.0.0.0:2380` 被 k3s **静默丢弃**——node annotations `k3s.io/node-args` 仅剩 heartbeat/election 两 etcd-arg·listen/advertise 族=k3s blockedEtcdArgs 黑名单（node-args 注记实证在案）。
3. **判**：k3s managed etcd 在 NAT 化公网三机形下**无受支持 listen/advertise 拆分**——第三道硬阻（此前两道：embedded etcd 端点固定 127.0.0.1:2379；同宿主共享面）。S1 照裁 A 形（embedded cluster-init）**不可达成**·停刀正确。

## 二·裁：候选①——S1 改 external etcd 形（即行）

- **裁**：S1 TriMMC 3-master 改 **external etcd 形**：三机各自独立 etcd member（`--listen-client-urls https://0.0.0.0:2379 --listen-peer-urls https://0.0.0.0:2380 --advertise-client-urls https://<公网IP>:2379 --initial-advertise-peer-urls https://<公网IP>:2380`——standalone etcd 绑定拆分自由·我们全控）+ 三机 k3s server `--datastore-endpoint` 三端点 + TLS。
- **依据**：
  1. **先例全齐**：e08bd6bea 裁 B 本就定 external etcd 形（S2/S3 用）；沙箱卷 a554205df 全链实证（3-member TLS etcd + k3s --datastore-endpoint → Ready·跨三端点）；端口 2379/2380 已在 90 条云 SG 清单内（零新增 SG 需求）。
  2. **HA 语义不降**：3 k3s server + 3 etcd member = 真 HA（quorum 2/3·容 1 失效）——CEO「测切换·避单点」意图照达。
  3. **NAT 形正解**：standalone etcd listen 0.0.0.0 + advertise 公网 IP = etcd 官方支持的 NAT/云环境标准形（非 shim）。
- **不取候选**：② socat 中继 shim（增常驻部件·本质同 DNAT 面·此前已裁不取同族）；③ WireGuard overlay（形最正但需新增云 SG UDP 51820 走 CEO 通道+三机 WG 布设——工程量最大·且 external etcd 形已足够·YAGNI）。

## 三·布设参数（S1 external etcd 形·在 a554205df 沙箱形基础上落三机）

- **etcd**：官方 v3.5.17（或与沙箱同版）三机各一 member·systemd unit（trimmc-etcd.service·Restart=always）：
  - member 名=sitos 各 hostname（如 tos/rhy/sg）；data-dir 独立（/var/lib/etcd-trimmc）。
  - `--listen-client-urls https://0.0.0.0:2379 --listen-peer-urls https://0.0.0.0:2380 --advertise-client-urls https://<本机公网IP>:2379 --initial-advertise-peer-urls https://<本机公网IP>:2380 --initial-cluster <tos>=https://39.108.232.105:2380,<rhy>=https://8.155.54.79:2380,<sg>=https://47.245.122.61:2380 --initial-cluster-state new`
  - TLS：自建 CA + server/peer/client 三类证书（server SAN=本机公网 IP+127.0.0.1·SAN 含三台公网 IP 于 client 侧校验面）——照沙箱形（a554205df §二）。
  - 调参同参：`--heartbeat-interval=500 --election-timeout=5000`。
  - 首台起成（TOS etcd 1 成员）→ r-hy etcd join（--initial-cluster-state new 三 member 同窗起或 member add 增量——**用三机同窗 initial-cluster new 形**（沙箱已证·避免 MemberAdd 跨 NAT 复杂性））→ endpoint health 3/3。
- **k3s**：三机 trimmc-k3s.service（照 9f4edd342·Restart=always）：
  - `--datastore-endpoint https://39.108.232.105:2379,https://8.155.54.79:2379,https://47.245.122.61:2379 --datastore-cafile <ca> --datastore-certfile <client.crt> --datastore-keyfile <client.key>`
  - 全保留：`--node-ip/--node-external-ip <公网IP> --flannel-external-ip --flannel-conf(VXLAN 8472) --disable traefik,servicelb,metrics-server --kubelet-arg port=10250 --https-listen-port 6443`·data-dir `/var/lib/rancher/k3s-trimmc`·`--token`。
  - 首台 TOS 起成 → r-hy/sg `--server https://39.108.232.105:6443 --token <同>` join（**server join 形保留**——datastore 形下 server-to-server 仍需 API 互通·6443 已通 rc=0 实证）。
- **TOS 现存 embedded 单成员处置**：停 trimmc-k3s → wipe `/var/lib/rancher/k3s-trimmc`（零业务数据·仅控制面空档）→ 换 datastore-endpoint 形 unit 重起。**回滚预案**：任何时点 stop+wipe → 零残留（SDE 已备）。
- **sg:6843 HTTP 临时档服务器**：二进制分发收官后清点下线（timeout 900 自清·收口时核实零残留）。

## 四·验收门不变

member/endpoint health 3/3 + leader 稳定 ≥10min（etcd 层）·k3s 三节点 Ready·杀 1 台（etcd member+k3s server 同机）存活可回群·sg 资源门 ≥1.7GB·切换四门（§1188 §四）→ 收口呈报。

## 五·使用依据

- SDE blocker 停刀呈报（02:33 +08 信面·实证链 node-args 注记）
- e08bd6bea 裁 B（external etcd 形先例）· a554205df 沙箱全链实证 · 0eb8926d7（两道硬阻记档·本卷增第三道）
- CTO S1 两问裁答 9f4edd342（systemd 形/data-dir 照用）

（卷成：CTO 小狄 2026-12-25T02:31 +08）
