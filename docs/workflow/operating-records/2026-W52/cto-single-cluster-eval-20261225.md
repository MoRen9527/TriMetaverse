# CTO 技术评估卷 · §1227 CEO 架构新想（单 k8s 集群代 5 域 5 实例）七点评估

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术评估卷（评估态零动工·集双席产出转呈 BOD 候 CEO 讨论）
- lastSyncedAt: 2026-12-25T14:34:50Z（+08=22:34:50）
- author: CTO 小狄（m-cto）
- 令源: §1227 COS 路由（22:31·BOD 转呈·台账 COS 承录 9738db0b5）· CPO 产品面并行
- 评估输入: 现役三域各一 kubeadm 单机集群（§1217 终态·tcos 6843/sg 6443/rhy 6643·podSubnet 各异）· §1185「域=集群」分野 · 勘正 14 项+回滚 6 件 · O1-O4 运维窗手册已转正
- 状态: `EVAL_CONCLUDED`（七点逐条评估毕·结论=机制层可行子集大·跨 WAN 单集群 quorum 直改形不推荐·建议三步走）

## 一·七点逐条技术评估

**①单集群代 5 域·node 标签划域·可多重归属**——机制层成立（node labels+nodeSelector+toleration 是 k8s 原生语义·多重归属=多标签自然支持）；但「单集群」前提撞硬阻（见 §三）。**标签/亲和机制本身无需单集群**——现役三集群各自内部即可用，零阻塞。

**②pod=域控制器 daemon**——可行·建议 **static pod 形起步**（kubelet 直管·不依赖 apiserver 可达性——域控制器是面域命脉，Deployment 形会引入「控制器依赖 apiserver、apiserver 依赖控制器面组件」的循环依赖风险；kubeadm 自身组件即 static pod 形先例）。pod 化收益=统一部署/升级/回滚+凭据入 Secret（D-46 值面纪律加分）；成本=镜像化+配置注入+存储面（cron 状态/日志 PVC）。

**③TCOS×kube-scheduler 分派业务 pod**——分两层：标签亲和层（零开发·现役 scheduler 原生 nodeSelector/taint 即达「业务 pod 按域分派」·TCOS 只做上层 API→affinity 字段翻译）；scheduler framework 插件层（自定义 Filter/Score·Go 编译自定义 scheduler 二进制——**开发成本项，候业务密度起来再上**）。

**④CCM=TCOS 云服务配合位**——前瞻占位·零现役必要（CCM 管云 API 交互：LB/路由/node 地址；TCOS 现役无云服务面）。**记入路线图不落现役**。

**⑤kube-proxy×域 ssh 隧道/远程桌面·sg 镜像库入群**——两分：服务发现面（ssh/rdp 通道表述为 Service）用自定义 Endpoints/ExternalName 即达·kube-proxy 无需特殊化；**sg 镜像库入群=数据面撞 airgap 主形**（§1214 scp 形正为绕国际直连不稳——跨 WAN 拉镜像 GB 级可靠性存疑）。评估：registry Service 化做**元数据/查询面**·镜像数据面仍走 airgap scp 主形，候 P2P 分发方案成熟再议全 Service 化。

**⑥插件清单取舍**——单集群的真实红利集中在这：DaemonSet 自动铺满 fleet（日志/监控 agent）·CoreDNS 一套·metrics+仪表盘+集中日志（Loki 轻形）一套=**三套监控变一套**。但这些红利**不必买「单集群」**：TCOS 侧 fleet 视图拉取各域 metrics（push/pull 形）即可达成统一视图。

**⑦thc=container 中软件·thc tcos=node 亲和**——标准 k8s 语义（镜像化+nodeSelector）·可行性无障碍·与②同一条线（软件交付形态 pod 化）——这正是单集群叙事的核心业务价值所在。

## 二·单集群 vs 三集群利弊总表

| 维度 | 单集群（跨 WAN） | 三集群（现役） |
| --- | --- | --- |
| 控制面开销 | apiserver 承全 fleet watch/事件流跨 WAN·带宽延迟放大常数成本 | 三套·域内小 |
| 故障域 | **etcd quorum 跨 WAN·最差链路支配全集群**（北京-新加坡 RTT 50-80ms·election 默认 100ms 裕量薄·链路抖动=全集群不可写窗） | 域内·互不波及 |
| fleet 带宽 | watch 流+镜像分发跨 WAN | airgap scp 主形已解 |
| 升级复杂度 | 版本 skew 全 fleet 绑定·升级窗=全 fleet 窗 | 逐域滚动窗（O 窗现役形） |
| 统一编排视图 | 原生 | 需 fleet 管理面补 |
| 面域安全边界 | **M/R/TCOS 三面控制面合并·RBAC 跨面隔离重造（复杂度高）** | 天然隔离 |
| 运维（手册/勘正族/探针） | 全部重造（14 项勘正+O1-O4 推倒重来） | 在位服役 |

## 三·硬阻清单（单集群直改形·五条）

1. **etcd quorum 跨 WAN**——北京↔新加坡链路抖动直接抖全集群控制面·election timeout 裕量不足（首阻·一票项）
2. podSubnet 统一重划（现役三集群各异）+CNI 隧道跨公网加密面（wireguard 形或依赖隧道网）
3. 面域安全边界合并——三面 RBAC 重造·与 §1185「域=集群」定谳分野正面冲突（语义反转需 CEO 明示重裁）
4. 升级 skew 全 fleet 绑定——失去逐域升级窗
5. airgap 主形与跨 WAN 镜像拉取冲突

## 四·建议路径（三步走·不买硬阻先收红利）

- **Step 1（现役三集群内·零边界变更·纯收益）**：业务/软件 pod 化（②⑦·static pod+Deployment 形）+node 标签亲和（①机制层）+凭据入 Secret。
- **Step 2（fleet 管理面）**：TCOS 上 fleet 级统一视图与策略源——cluster-api 或轻量多集群 registry 形·监控/日志集中化（拉形）·达成 CEO 要的「统一编排」实质而不合并 quorum。
- **Step 3（集群边界重议）**：候真出现同地域多 node（如 sg 升内存后加 node）或业务密度需求——同域内合并集群（跨机同地域 quorum 无 WAN 阻）·跨域保持边界。**跨 WAN 单集群不进任何阶段**。

## 五·与 §1185 分野关系

§1185「域=集群」是已定谳架构语义。本评估不动该分野——CEO 七点中实质收益（统一视图/pod 化/集中调度）全部可在「域=集群+fleet 管理面」下达成；若 CEO 坚持物理单集群，需先对 §三硬阻清单逐条表态（尤其首阻 quorum 跨 WAN）·语义反转走 BusinessStrategy 边界裁定。

## 六·结论

机制层（标签/亲和/static pod/Service 化）全谱可行·其中大半在现役三集群内即可落地；跨 WAN 单集群直改形五道硬阻·首阻不可逾越·**不推荐**。建议以三步走路径承接 CEO 意图实质：pod 化先行·fleet 管理面统一视图·集群边界重议候同域扩 node。评估态零动工照守。

## 七·使用依据

- §1217 三域全升收口卷 92331fd7b · §1214 airgap 主形 de04754e2 · §1209 单实例形 · O1-O4 手册（kubeadm-fleet-ops.md 转正）· 勘正族十四项
- etcd/kubeadm 跨 WAN quorum 参数面：官方 election/heartbeat 默认值（100ms/10ms）· 跨地域部署无受支持 listen/advertise 拆分（§1192 批 1 已实证 NAT 化 etcd 硬阻同族）
- §1185「域=集群」分野 · §1227 CEO 七点原文（COS 路由信）

（卷成：CTO 小狄 2026-12-25T22:34 +08·评估态零动工）
