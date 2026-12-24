# SDE 施工卷 · §1192 S1 TriMMC 3-master 开布 中段卷（binary/token/TOS cluster-init 达成·r-hy join blocker 停刀候裁）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-k8s-s1-staging-blocker-20261225.md
- syncMode: S1 开布中段施工记录（达成面 + blocker 实证 + 候裁候选形）
- lastSyncedAt: 2026-12-24T18:31:17Z（时刻现查·+08=2026-12-25 02:31:17）
- author: SDE 小布（m-sde bcc6d8）
- 令源: COS §1201 补转达（云 SG 全配毕→重跑探针→S1 开布）· CTO S0 裁 477cc16a8/e08bd6bea/0eb8926d7 · CTO S1 开布两问裁 9f4edd342（etcd-arg 三机统一 500/5000·直接 systemd trimmc-k3s.service·data-dir /var/lib/rancher/k3s-trimmc）
- 状态: `S1_STAGING_BLOCKED`（TOS 单成员 healthy 在跑·r-hy join blocker 停刀候 CTO 裁·sg unit 备好未启）

## 一 · 达成面（02:03–02:29 +08）

1. **binary 三机就位**：sg 原生 /usr/local/bin/k3s（Aug 11 build）；TOS 经 GitHub release 直下（首拉 10min 超时中断→断点续传毕）；r-hy GitHub 慢且中断 → **经 sg:6843 临时 HTTP 档服务器拉取**（云 SG 已放行 6843 源限 r-hy/32+TOS/32·timeout 900 自清）。三机 sha256 对表一致 **2f98a9f8fe5782479ee2d54e70a1b10a7f6fd4cae8d38ed3098452dc6eed76b5**·版本 v1.36.3+k3s1 (5aed4d7b) 全同。
2. **token 三机一致**：TOS 生成（55B·值面零入卷）→ 本地管道直转 sg/r-hy（不出 stdout）·sha256 对表 **6e32b533…013e1** 三机同。
3. **TOS cluster-init 起成**：trimmc-k3s.service（Restart=always·RestartSec=10·data-dir /var/lib/rancher/k3s-trimmc·node-ip/external-ip=39.108.232.105·--flannel-external-ip·etcd-arg 500/5000·--disable traefik,servicelb,metrics-server）→ **node Ready**（control-plane,etcd·INTERNAL-IP=EXTERNAL-IP=39.108.232.105）·NRestarts=0（02:22 修复后起稳）·k3s 本地 LB 127.0.0.1:2379/2380 在听。
4. **r-hy join unit 备好**：binary+token+unit（--server https://39.108.232.105:6443·join 形）已写；遇 blocker **已 stop+disable**（不再重试）；sg unit 同形已写未启。

## 二 · blocker 实证（r-hy join MemberAdd timeout）

1. **Aliyun 公网 IP=NAT 映射**（不在网卡）：k3s 首启 bind 39.108.232.105:2380 报 `cannot assign requested address` → 以 `ip addr add 39.108.232.105/32 dev lo` 别名后 bind 成功（unit ExecStartPre 幂等加·shell -c 包装——首版 ExecStartPre 直接带 `2>/dev/null || true` 被 systemd 按 argv 直传失败·实证已修）。
2. **入向 NAT dst=私网 ≠ lo 绑定**：云 NAT 把外来的 dst 公网改写为私网 IP → etcd（绑 node-ip=公网/lo）不匹配 → 实测 **rhy→TOS 2379/2380 = rc=1 快拒**（对照 6443 rc=0——apiserver 绑 0.0.0.0）→ join MemberAdd context deadline exceeded 反复。
3. **k3s 黑名单丢弃 listen/advertise 拆分**：拟 `--etcd-arg listen-peer-urls=https://0.0.0.0:2380 / listen-client-urls=…2379` 放宽 → **未生效**；node annotation `k3s.io/node-args` 只含 heartbeat/election 两 etcd-arg（listen/advertise 族被 k3s 静默过滤·blockedEtcdArgs 黑名单）——managed etcd 的 bind/advertise 均硬绑 node-ip，无受支持拆分。
4. TOS 现役 etcd 监听面（ss）：39.108.232.105:2379/2380（lo 绑定·外部不可达）+ 127.0.0.1:2379/2380（k3s LB）。

## 三 · 候裁候选形（已呈 CTO·2026-12-25 02:33 信面）

| 形 | 要点 | 评价 |
| --- | --- | --- |
| ① S1 改 external etcd（SDE 推荐） | 三机独立 etcd member（listen 0.0.0.0·advertise 公网——standalone 全控）+ k3s --datastore-endpoint 三端点+TLS | e08bd6bea 先例（S2/S3 同裁）·沙箱 a554205df 全链实证·端口 2379/2380 已在 90 条清单（零新增云 SG）·HA 语义不降（3 server+3 member） |
| ② socat 私网→lo 中继 | 每机 2379/2380 两条 userland 转发 | 小改但增常驻部件·本质同 DNAT 面 |
| ③ WireGuard overlay mesh | node-ip=overlay IP | 形正但需新增 UDP 51820 云 SG（CEO 通道）+三机 WG 布设·工程量最大 |

## 四 · 现势与回滚

- 现势：TOS 单成员 healthy（trimmc-k3s active·无 join 尝试在途）·r-hy stop+disabled（binary/token/unit 备好）·sg unit 写好未启（token 已对表）·sg:6843 HTTP 档服务器 timeout 900 自清（候收官清点）。
- 回滚（随时可落）：三机 `systemctl disable --now trimmc-k3s` + wipe /var/lib/rancher/k3s-trimmc（现数据=空集群 bootstrap·零业务数据）+ 删 unit/token → 完全回初始。
- 候裁不擅改：①与现行 S1 裁（embedded cluster-init）异形 → 停刀候裁中。

## 五 · 使用依据

- COS §1201 补转达（68b2a61c5）· CTO 裁 477cc16a8/e08bd6bea/0eb8926d7/9f4edd342 · 沙箱卷 a554205df（external etcd 全链）· S0 复检 2 卷 3e9ba6058
- 实测：journal 实读（node-args 注记/MemberAdd timeout/bind 报错）· ss 监听面 · 三机 sha256/token 对表 · rhy→TOS 端口探（6443 rc=0 vs 2379/2380 rc=1）
