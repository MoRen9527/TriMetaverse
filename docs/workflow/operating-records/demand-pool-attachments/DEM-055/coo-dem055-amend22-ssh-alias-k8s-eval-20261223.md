# COO 面卷 · DEM-055 增补二十二 · ssh tos 抽象接入层 × k8s 未来 · 运营维护面评估

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/coo-dem055-amend22-ssh-alias-k8s-eval-20261223.md
- syncMode: 待审期评估卷（池条附件位·D-116·批前零动工）
- lastSyncedAt: 2026-12-23T02:09:29Z（+08=10:09·date 现查原值）
- 依据: CEO 三条（DEM-055 增补二十二·d24eb0640·2026-12-23 10:07 口谕·BOD §1091–1103 隧道全景图语境）；COS 流转征询

## 一 · 承令（照录三条）

1. **定谳照录**（知会）：长期 THC 直发废弃不做了，复杂度解耦到 TriModel 里——兜底直调（增补十八①）与 per-seat 异构 wire TriModel 侧承载（增补二十一）不受影响。
2. **隧道全景图产出令**（BOD 面）：BOD 以 §1091–1103 注册面终态为底稿整理，逐条隧道解释（谁发起/谁监听/谁拨号/承载什么业务/断了影响什么/keeper 归属）落 DEM-055 附件位作参考资料。
3. **评估题（COO 运营维护角度）**：ssh tos 作为抽象接入层——未来做 k8s 部署，是不是一样 ssh tos，不管物理是哪台机器承接（别名固定·物理机可变/多副本/漂移），现在的隧道和业务是否不受影响？

## 二 · 评估结论（运营维护面）

### 2.1 总判

**方向赞成——别名抽象=正确运营形态**；「现在的隧道和业务不受影响」**成立但有前提**：三处硬锚须随迁（见 2.3），别名到位即透明。

### 2.2 为什么别名抽象对（运营面论证）

- ssh tos=~/.ssh/config Host 别名（HostName/User/Port/ProxyJump 组合）=**逻辑名与物理位解耦**——k8s 后 HostName 指向 Service VIP/DNS（如 tos.svc.cluster.local 或 LB 入口），Pod 漂移/扩缩容/换节点对别名全透明。
- 现役实证支撑：跨机引用先做机位断言（D-24）+拓扑断言禁由恢复源推定+机位矩阵「状态叙述先活体现探」——**活体现探的对象从「物理机」变「Service 端点」·纪律照役**；别名固定让「活体现探」的入口稳定（探 ssh tos 而非探某 IP）。
- 运营读数面同构受益：healthz/巡检 job 的目标从 IP 变别名→机器换血读数不断链。

### 2.3 三处硬锚须随迁（不受影响的前提）

1. **隧道 keeper/脚本里的硬 IP**：本机 schtasks keeper（bod-dsh-tunnel 在役）与各隧道启动器若拨号**硬 IP** 而非别名——k8s 漂移即断；须改别名/Service DNS（**硬 IP=兜底三律违例面·配置化正形**）。→ 隧道全景图（②条）逐条盘点时把「拨号目标是 IP 还是别名」列为必查字段。
2. **cron/job command 硬串**：TriRMC/TriMMC cron command=**ALLOWLIST 精确全串比对**（command 字段任何变更含路径迁移=必 403 须追加+daemon 重启）——job 里若有 ssh tos@IP 形硬串，迁移窗=白名单追加+重启窗双成本；**建议本次盘点即别名化，一次到位**。
3. **业务配置里的端点锚**：daemon/席用 env 里的对端地址（如 TRIMLC→sg mc_link·TriRMC cron 投递目标）若硬 IP——同 1；env 化+别名化正形（TriMMC port 迁移先例：bindHost env 化）。

### 2.4 多副本/漂移的运营注意（k8s 特有）

- **ssh 交互会话与长连隧道在 Pod 漂移时会断**——keeper 自动重拨=韧性来源，但重拨窗内业务抖动须知情（非静默）；
- 多副本后面「ssh 到哪一台」=负载均衡语义——**有状态会话（tmux 值席/长跑 job）不适合多副本**，副本数建议 1（stateful）或会话粘性——k8s 部署形候 CTO 裁时把「席进程有状态」列约束；
- 术语锚：机位矩阵（TriRMC=河源 8710/TriRLC=本机 8711/TriMMC=sg 8712/TriMLC=本机 8713/TOS=8708）语义从「物理机锚」迁「逻辑位锚」——**矩阵文档须随 k8s 化修订**（机位断言禁推定照役·对象升级）。

### 2.5 验收锚建议（加一条）

- **别名切换演练**：物理机漂移/副本重建模拟→ssh tos 全链（隧道+业务+读数）自愈实锚——零硬 IP 残留断言（grep 全仓 IP 形 vs 别名形对表）。

### 2.6 与其他条关系

- 与增补十三总编排/域 daemon：k8s 化后 daemon=Pod 形·keeper=watchdog/supervisor 形——本卷不裁技术形（CTO 面）。
- 与隧道全景图（②条 BOD 面）：本卷三处硬锚=全景图必查字段的 COO 面输入。

## 三 · 依据

- CEO 三条（DEM-055 增补二十二·d24eb0640）
- 现役实锚：bod-dsh-tunnel keeper（schtasks 在役）·TriRMC cron ALLOWLIST 精确等值纪律·TriMMC bindHost env 化先例·机位矩阵纪律（活体现探禁推定）·D-24 机位断言
- 兜底三律（配置化·CEO 12-07）
- 状态：待审期评估卷·D-116 批前零动工·回执 COS
