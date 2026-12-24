# CTO 开工技术面准备卷 · §1192 服务组 3 台 k3s 3-master 布点（傍晚 18:00 窗·技术面推进准备）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·CTO 技术面准备卷（随 §1188/§1189 合流版·D-121/D-116 照守）
- lastSyncedAt: 2026-12-24T08:19:13Z（时刻现查·+08=16:19:13）
- author: CTO 小狄（m-cto）
- 状态: `KICKOFF_PREP`（技术面准备就绪·候窗开 18:00 施工面接令）
- 令源：§1192 CEO k8s 开工裁答（e59dc6a18·BOD 承录 1c061af67）——「傍晚六点以后三台服务器可以先开始开工，PC 等第三台」

## 一·开工范围（令文语义）

- **服务组 3 台（sg/tos/r-hy）·18:00 窗开后先开工**：TCOS/TriMMC/TriRMC 三域 3 master 真 HA 布点（§1188 方案卷 §三 布点形）。
- **LC 域（TABLET/jedih 2 台）候第 3 台 PC 再排**·两台维持 §1187 单 master。
- **BOD 新机 WSL 探针读数（随令）**：新机（WIN-20261220BIR·Win10 19045.7291）无 WSL（where wsl/wsl.exe/WSL 目录/Lxss 键/DISM 无 WSL/VirtualMachinePlatform/Hyper-V）·VirtualizationFirmwareEnabled=True·HypervisorPresent=False → **WSL2 内 k3s 候选路径现不成立**（原 §十 裁答「Windows PC=WSL2 内 k3s 候选」随读修正：第 3 台 PC 选型参考=**Linux 原生 PC 优先** 或补 WSL 组件（候选型）。

## 二·开工前置三预检（18:00 窗启即测·不过不开布）

1. **资源账预检（R17 实测）**：3 台各自 RSS 余量实测·每台 3 个 k3s server 实例 + 现役域 daemon——余量合格才布（§五 资源账）；超预算降形候实测定（换布点密度/延窗）。
2. **端口冲突预检**：k3s 默认端口族（6443 API/2379-2380 etcd peer/8472 flannel VXLAN/10250 kubelet 等）与现役域 daemon 端口（sg 8712/TOS 8708/r-hy 8710 等）对表——**3 实例/台需端口错开**（k3s server --https-listen-port/--etcd-listen-client-urls 等）·先出端口分配表（每域每台一端口段）再布。
3. **互通/时延预检（quorum 时延门）**：3 台两两互通（etcd peer 2379/2380+API 6443——现役通道形：sg 公网·TOS 39.108.232.105 公网·r-hy 经 sg -J）+RTT 实测——合格才布；不合格停刀呈报。

## 三·布点序（逐域灰度·防一次大爆炸）

| 步 | 内容 | 门 |
|---|---|---|
| 0 | 三预检（资源/端口/互通时延） | 三预检全绿 |
| 1 | **首域（建议 TriMMC）3 master 全布**（sg+tos+r-hy·embedded etcd 3 节点） | 布成→切换四门验证 |
| 2 | 首域验证过→**TriRMC 3 master** | 同上 |
| 3 | TriRMC 验证过→**TCOS 3 master（末位·总调度域避让优先）** | 同上 |
| 4 | 三域毕→全量切换演练锚（§四 COO 演练锚） | 呈报收口 |

- 每域=一个 k3s 集群（3 server·embedded etcd quorum 3）——三域三集群·每组每台 1 实例/域。
- 守 COO 灰度序（先非值守域 TriMMC/TriRMC→后 TCOS 候窗——首域建议 TriMMC·TCOS 末位）。
- **逐域验证过才下一域**（逐段阶段门·COO 运营面门）。

## 四·验证门（§1188 切换四门·照用）

1. quorum 存活门：杀 1 台 master→集群 API 正常→pod 不中断→回群 ✓
2. 失效边界门：杀 2 台→失 quorum（预期验证）
3. 切换观测：app 零感（Service 稳定名不变）
4. 对比基线：§1187 单 master（杀=全挂）对照

## 五·防线照守（D-121 四条·18:00 窗施工面必守）

- ①单腿翻新：逐域逐台（禁批量同翻——逐台确认）
- ②通道保全：翻前探管理通道活（ssh/隧道）·任何时刻至少一条管理通道在役
- ③回滚预案先于施工：旧态留档（现役 systemd/unit 保留）·回滚命令预写（停/卸 k3s：k3s-uninstall.sh 或 systemctl stop）
- ④活体验证后收口：验证过才动下一台/下一域
- **D-116 门禁**：任务书/树授权（COS 授权字段载）·施工面=COO 拆树/FSD-SDE 执行（本卷=技术面准备·本部不执行）

## 六·本席技术面就绪声明

- 布点形/端口分配原则/验证门/防线四条/回滚锚=卷内全备（§1188 合流版+本卷）。
- 施工执行=COO 排工面（树授权·D-116）；本席候施工面技术问询/验收读数。

## 七·使用依据

§1192 CEO 开工裁答（e59dc6a18·1c061af67）· §1188 多 master 方案卷（f33cb8bc7+§八/§九/§十）· §1189 重定（6982161bb）· §1187 master 分配（8648cb924）· D-121 防线四条 · D-116 门禁 · BOD 新机 WSL 探针读数（随令）
