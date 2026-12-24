# SDE 施工卷 · §1192 S1 TriMMC 3-master 验收门全过（切换四门+leader 稳定+资源门）——候 CTO 技术验收

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-k8s-s1-acceptance-gates-20261225.md
- syncMode: S1 验收门实测卷（leader 稳定 ≥10min + §1188 切换四门 + 资源门 + 收官清点）
- lastSyncedAt: 2026-12-24T19:07:33Z（时刻现查·+08=2026-12-25 03:07:33）
- author: SDE 小布（m-sde bcc6d8）
- 令源: COO 排程 §十三（S1 内验证门+切换四门+资源门）· §1188 §四（四门定义）· CTO f962e0706（验收门不变·杀 1 台同机 etcd+k3s 存活可回群）
- 状态: `S1_GATES_GREEN`（全部实测过·候 CTO 技术验收签收）
- 时戳注：本卷 §二 内时戳一律 +08 本地（UTC Z 值见 lastSyncedAt 口径换算）

## 一 · leader 一致稳 ≥10min ✓

- 02:48 首测 leader=sg（da23265205ea65b5·term 2）→ 02:59:35 复测 leader=sg·term 2 不变（≥11min·零选举）·raft index 4490/4492/4492 收敛。

## 二 · 切换四门（§1188 §四）

### 门 1 quorum 存活（杀 1 台·随读接管时延）✓

- 对象：**sg（当时的 leader）**——最强读形。kill t0=02:59:57.056（stop trimmc-k3s+trimmc-etcd）。
- **接管时延**：lost leader 02:59:57.384 → elected rhy（faf960046ea4131e）term 3 02:59:57.393 = **选举 9ms·kill 起算 ~0.34s**。
- API 全程可用：get nodes 立常（三行）·**写路实测** create configmap 成功（annotate 写 171ms·含 API+跨区 raft commit）+ readback gate=1 ✓。sg node 在宕期按 lease 语义翻 NotReady（40s 窗）。
- **回群**：sg stack 03:01:18 重启（etcd 先·k3s 后）→ etcd 重入（3/3 endpoint health·term 3 follower 同步）→ node 复 Ready → **3/3 Ready**（03:02:5x 读）。

### 门 2 失效边界（杀 2 台·失 quorum 语义正确）✓

- kill TOS（03:02:43.664）+ rhy（03:03:01.056）→ 仅 sg 存活（1/3）。
- 读数：sg apiserver HTTP 层活但 **kubectl 读 60.3s 超时报 `Error from server (Timeout)`**·sg etcd raft index 停滞 5292（无 quorum 不 commit）→ **集群不可用=预期边界**（不虚活）。
- 恢复：TOS 回（03:04:20.409）→ **API 复通 582ms**（from sg 读 nodes）→ rhy 回（03:04:59.691）→ **3/3 Ready**（03:06:5x 读·rhy 复 Ready ~60s=lease+controller 恢复窗·正常语义）。

### 门 3 切换观测 ✓

- master 更替对 API 面零感：门 1 全程读写无错（读毫秒级本地 LB·写 171ms）；Service/路由面=TriMMC 本批无业务 Pod（控制面 HA 达意·app 面观测随业务上量窗补）。

### 门 4 对比基线 ✓（记档对照）

- §1187 单 master 形态：杀=全挂（对照差=HA 增益）；本批三 master：杀 1=零中断（9ms 选举）·杀 2=按语义失效可恢复。

## 三 · 资源门（S1 后 sg ≥1.7GB）✓

- 03:07:15 读（trimmc-etcd+trimmc-k3s 双 active 全量运行）：**MemAvailable 2146MB ≥ 1700MB ✓**（total 7748MB）。

## 四 · 观察项 / 技术债（如实·不阻验收）

1. **kube-system 默认 addon Pod 卡 ContainerCreating**（coredns·local-path-provisioner·23min）：docker.io 镜像拉取自 cn 主机受阻（网络面）——S1 验收射程=控制面 HA 不含 addon；候窗修法=airgap 镜像包导入或 registry mirror 配置（FSD/运维候窗件）。
2. **9345 supervisor 口**（照挂账）：跨机 LB 上游缺口；三节点注册/连接实测已通（rhy remotedialer 经 sg:6443）——如后续 agent 入网需求再呈裁。
3. **etcd CA 私钥托管**：ca.key 仅存 TOS /etc/etcd-trimmc/tls/（600 root）——新 member/证书签发需 TOS 位操作（记档）。
4. sg:6843 临时 HTTP 档服务器已下线（03:07 验证 6843 无监听）——收官清点毕。

## 五 · 终态快照（03:07 +08）

- 三节点全 Ready（trimmc-k3s ×3 active）·etcd 3/3 healthy（trimmc-etcd ×3 active·DB ~2.6MB）·leader=term 3 选举位（rhy）·系统族 addon 拉镜像受阻照观察项 1。
- systemd 常驻双件/机：trimmc-etcd + trimmc-k3s（Restart=always·RestartSec=10）——重启自愈形在位。

## 六 · 使用依据

- COO 排程 §十三（6ae54c089）· §1188 §四（a757fdb5a 合流版）· CTO f962e0706/9f4edd342/477cc16a8/e08bd6bea · 沙箱卷 a554205df
- 实测：etcdctl endpoint health/status/member list（sg/tos 视角）· kubectl get/create/annotate/delete（TOS/sg 视角）· journal 选举时戳（TOS）· free -m（sg）· systemctl 全量
