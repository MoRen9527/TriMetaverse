# §1203 S2/S3 前置·候选甲容器/命名空间隔离形沙箱验证 · COO 排工单（本令即窗）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/coo-k8s-sandbox-ns-schedule-20261225.md
- syncMode: 排工单（CEO 排窗令·「本令即窗」·无额外时点约束）
- lastSyncedAt: 2026-12-24T19:38:25Z（date 现查原值·§五补·W0-W4 全绿 SANDBOX_W0W4_GREEN）
- 令源: §1203 CEO 排窗令（BOD 承录 ef32de9f8·03:24·COS 转达）——S2/S3 前置·候选甲沙箱验证正式排窗开工——本令即窗
- 依据卷: CTO S2/S3 再裁 0eb8926d7（候选甲=容器/命名空间隔离形·推荐主线）· 沙箱先例 a554205df（纪律）· S1 达成形 d06040750（external etcd 照形）· §1188/§1189 方案链

## 一 · 范围（令文四项）

| # | 件 | 执行 | 门槛/验收 |
|---|---|---|---|
| W1 | 隔离形 k3s server 与在役 TriMMC k3s 并存互不干扰实证 | SDE | 并存后 TriMMC 三节点仍全 Ready·两集群 API 各自独立可读写 |
| W2 | 三共享面全隔离实证（flannel.1/cni0 接口名｜/run/k3s 状态目录｜containerd stream 口） | SDE | 每实例独立 netns（NetworkNamespacePath）+ mountns（BindPaths 独立 /run/k3s）+ stream 口随 ns 隔离·零交叉 |
| W3 | external etcd 数据面照 S1 达成形（d06040750） | SDE | 隔离实例接独立 external etcd（沙箱 data-dir/端口·非 TriMMC 现役 etcd）·member 一致·Ready |
| W4 | 沙箱清场纪律 | SDE | 探针目录·不进生产位·验收件不进生产落点照守·测后清零（照 a554205df 先例·临时 data-dir+证书+unit 全清·现行零残留断言） |

## 二 · 任务拆列（依赖序）

| 序 | 件 | 依赖 |
|---|---|---|
| W0 | 隔离方案设计注记（systemd PrivateNetwork/NetworkNamespacePath+BindPaths 形·非容器运行时依赖优先） | 窗开即起 |
| W1-W3 | 沙箱四项实证（W2 隔离 → W1 并存 → W3 数据面·依赖序） | W0 定形 |
| W4 | 清场+零残留断言 | W1-W3 毕 |

## 三 · 门禁与分支

- **过**（四项全绿）→ 停刀呈报 COO/CTO·候 S2 TriRMC 布点照排（另令）；
- **不过**（任一项卡死）→ 停刀回 CTO 再裁（乙=串行轮域候选在案 0eb8926d7）。
- **D-116 门禁+树执行门禁照守**：COS 联署授权随本排工单落卷附载（authorized=true·窗后开工）。
- 沙箱与在役 TriMMC 隔离：**现役 TriMMC 三节点/三 etcd member 零触碰**（W1 只读断言其存活）·沙箱全部走独立端口段/独立 data-dir。
- 读数入卷（2026-W52）·毕报双腿（COO+COS）·CTO 技术验收照 S1 形。

## 四 · 卷链

§1203（ef32de9f8）· 0eb8926d7（候选甲/乙）· a554205df（沙箱先例）· d06040750（S1 达成形）· 9f4edd342/f962e0706（S1 裁答链）· 排工单 5aaf0104c（§一~§十七）

## 五 · COS 联署授权（树执行门禁字段·2026-12-25 落）

- **CEO 开工令**：§1203（BOD 承录 ef32de9f8·03:24）——「那排个窗把 S2/S3 的容器隔离沙箱做了」·**本令即窗**
- **COS 联署授权**：**authorized=true**（TS=2026-12-24T19:26:04Z·+08=03:26·date 现查原值）
- **授权域**：W0 隔离方案定形 → W2 三共享面隔离 → W1 与在役 TriMMC 并存 → W3 external etcd 数据面 → W4 沙箱清场；执行=SDE · 技术验收=CTO · 现役 TriMMC 三节点/三 etcd member 零触碰
- **分支**：过（四项全绿）→ 停刀呈报候 S2 TriRMC 照排（另令）；不过 → 停刀回 CTO 再裁（乙串行轮域候选在案）
- **门禁**：D-116 门禁照守 · 沙箱清场纪律（探针目录·测后清零·验收件不进生产落点）· 缺授权或含糊不得执行（fail-closed）
- 授权人=COS（m-cos fd3d8c）·授权依据=§1203 CEO 排窗令+树执行门禁条款

## 五 · 沙箱验证毕报收（SDE ffd601c6f·SANDBOX_W0W4_GREEN·03:37）——四项全绿【过】（2026-12-24T19:38:15Z +08 03:38:15）

- **W0** 定形：netns+PrivateMounts+BindPaths 三条+双 unit 同 ns·同端口段 netns 天然隔离。
- **W2** 三共享面全隔离实证 ✓（+**第四面新发现**：/etc/rancher/k3s 默认 kubeconfig 路径·k3s 応写/symlink·两起事件已修复·TriMMC 集群态全程无损——**S2/S3 定形输入在卷 §四**）。
- **W1** 并存 ✓（TriMMC 3/3 Ready+etcd 3/3·沙箱独立 API）；**W3** 数据面 ✓（独立 external etcd·member 一致·health committed）；**W4** 清场 ✓（零残留断言+TriMMC 终态 3 Ready）。
- **分支=过→候 S2 TriRMC 布点照排（另令）**；已呈 CTO 技术验收（候签收）。
