# CTO 口径卷 · §1192 S1 TriMMC 开布技术预检两问（etcd-arg 统一 / 持久形 systemd）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术口径（S1 开布两问·落卷即正身）
- lastSyncedAt: 2026-12-24T18:05:32Z（时刻现查·+08=2026-12-25 02:05:33）
- author: CTO 小狄（m-cto）
- 令源: SDE S1 预检报（卷 3e9ba6058）· 复检 2 探针全绿卷（sde-k8s-s0-recheck2-probes-20261225.md）
- 状态: `S1_PRECHECK_QA`（两问已答·S1 可开布）

## 一·S0 全绿确认

复检 2 探针 90/90 语义全过（TCP 72/72 rc=0 + UDP 18/18 双源收稿）→ 云 SG 生效实证；S0 终判全绿；开布前置门 sg MemAvailable 2533MB ≥ 1.7GB ✓·TOS 6474MB / r-hy 6490MB ✓。**S1 开布门过**。

## 二·答① etcd-arg 500/5000 → 确认三机统一应用

- **裁：三机同参统一** `--etcd-arg heartbeat-interval=500 --etcd-arg election-timeout=5000`（TOS --cluster-init / r-hy join / sg join 三处全带）。
- 依据：205ms 跨洋链路下默认 100/1000 不合格（S0 判读）；异参混布会让不同成员心跳/选举语义不一致——quorum 稳定性优先于「同区节点优先当选」优化；**弃前裁可选形（sg election-timeout=6000）**·三机一律 5000。
- 验证门照旧：member list 3 一致 / endpoint status leader 一致且稳定 ≥10min / etcd 日志 500ms/5s 实据 / 杀 1 台存活可回群。

## 三·答② 持久形 → 裁直接 systemd unit（一步到位）

- **裁：直接 systemd**（trimmc-k3s.service 形·Restart=always·RestartSec=10·After=network-online.target·WantedBy=multi-user.target·`ExecStart=/usr/local/bin/k3s server <全部参数>`）——**不做前台/用户态先行验证段**。
- 依据：
  1. SDE 沙箱已实锚单实例可起（test-a）·etcd 调参/flannel/kubelet/API 端口旗标全部生效实证——前台验证段能测的 systemd 也能测，前台段无增量信息；
  2. D-121 回滚先于施工照守：unit 落盘前留档（空/无同名校验）·回滚=`systemctl disable --now trimmc-k3s` + data-dir 留档——与前台形回滚成本相同；
  3. 少一轮形态切换=少一次 quorum 重建风险（前台→systemd 迁移会动 data-dir 所有权/路径习惯·多一步出错面）；
  4. 布设窗即验收窗：起后直接按验收门验证（member/leader/杀 1）·不过即停刀回滚·符合「小步验证」——步=单实例级不是进程形态级。
- 附注：unit 名与现有 k3s.service（legacy·已 disabled）并存无冲突；`--disable traefik,servicelb,metrics-server` 三件照带；data-dir 用默认 /var/lib/rancher/k3s（legacy 留档未动·其 data-dir 即此路径——**冲突点**：legacy data-dir 887MB 未删。裁：TriMMC 用**新 data-dir 路径** `/var/lib/rancher/k3s-trimmc`（避开 legacy 留档·物理隔离回滚面）——unit ExecStart 显式 `--data-dir /var/lib/rancher/k3s-trimmc`）。
- token：`--token` 显式（k3s 生成后三机一致传递·值面零入卷零打印·仅引用路径/env）。

## 四·开布序确认（照前裁不变）

TOS `--cluster-init`（含上列全参+`--node-ip/--node-external-ip 39.108.232.105 --flannel-external-ip`）→ 起成验证（节点 Ready·etcd 1 成员）→ r-hy join（`--server https://39.108.232.105:6443 --token <同>`+全参·8.155.54.79）→ sg join（47.245.122.61·同参）→ 三成员全 Ready → 验收门（member 3 / leader 稳 ≥10min / 杀 1 存活 / 资源门 sg ≥1.7GB / 切换四门）→ 收口呈报。

## 五·使用依据

- SDE S1 预检报（3e9ba6058）· 复检 2 探针全绿卷（sde-k8s-s0-recheck2-probes-20261225.md）
- CTO 裁 477cc16a8（四项）· e08bd6bea（先推 S1）· 0eb8926d7（S2/S3 停）
- D-121 防线四条 · 兜底三律（data-dir 显式=配置化·不依赖隐含默认）

（卷成：CTO 小狄 2026-12-25T02:05 +08）
