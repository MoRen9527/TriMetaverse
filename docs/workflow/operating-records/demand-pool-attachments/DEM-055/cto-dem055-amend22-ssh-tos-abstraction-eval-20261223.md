# CTO 面评估卷 · DEM-055 增补二十二③：ssh tos 作为抽象接入层（k8s 迁移 / 物理承接可变 · 技术面）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/cto-dem055-amend22-ssh-tos-abstraction-eval-20261223.md
- syncMode: 待审期评估卷（池条附件位·D-116·批前零动工）；CTO 技术面
- lastSyncedAt: 2026-12-23T02:11:00Z（+08=10:11·date 现查原值）
- 依据: CEO 2026-12-23 10:07 口谕（增补二十二 d24eb0640·BOD §1105 56d0abdbd·转 COS a40617cd）③ 评估题：「我们可以直接以 ssh tos 的方式登陆 tos，未来做 k8s 部署，是不是一样 ssh tos，不管物理是哪台机器承接，现在的隧道和业务不受影响」——COO（运营维护角度）+CTO（技术面）双评
- 域界: 技术面（别名解析 / 隧道拨号方 / 端口注册面 / k8s 迁移路径 / 业务连续性判据）
- 实锚: 2026-12-23 10:09–10:11 活体现探（ssh tos / TOS systemd / ss -tlnp / TCOS_DAEMON_ROUTES / dev keeper.ps1）

## 〇 · 结论先行

1. **`ssh tos` 抽象层可行性：高**——`ssh tos` 走本机 `~/.ssh/config` 别名解析（Host tos → HostName 39.108.232.105），**别名到物理机的映射点只有一处**；换物理机 = 改 config 一行（或 DNS/hosts 别名）·上层命令、脚本、习惯零变。**「一样 ssh tos」成立**。
2. **但「隧道和业务不受影响」不是别名层单独能保证的**——隧道连接面分三类：**带 IP/端口字面量的配置**（tcos.env routes、ssh config 的隧道目标、reverse leg 目标、keeper 脚本、dev/sg/TOS 三侧 systemd unit 的 HostName）才是断裂点。抽象层的完整版=**别名面（ssh）+ 服务面（端口/路由表注册）双层别名化**。
3. **k8s 迁移的本质变化**：现在「一进程一端口一机位」→ k8s 后「Service/Ingress 承接端口·Pod 漂移」。**业务不受影响的判据 = 所有消费者只认「稳定名+稳定端口」，不认 Pod IP/主机 IP**。现役架构里 TCOS 路由表（TCOS_DAEMON_ROUTES·127.0.0.1 端口）已经接近这个形态——迁移路径是把 routes 的 url 从 `127.0.0.1:<port>` 换成 `<service-dns>:<port>`，业务层零改。
4. **建（候批后）**：分三步走——A 先把「物理机地址」从配置里全部别名化（ssh config tos 别名已就绪·tcos env/keeper/unit 内 IP 字面量收口为别名/DNS）；B 端口注册面固化成一张**端口注册表真源**（BOD §1091–1103 底稿·增补二十二② 隧道全景图承载）；C k8s 时点把 127.0.0.1 换 Service DNS。**工作量估：A ≈0.5 人日 · B ≈0.5–1 人日（随② 全景图） · C = k8s 立项时评估（不预排）**。

## 一 · ssh tos 别名层现状（实锚）

- **解析点唯一**：本机 `~/.ssh/config` `Host tos → HostName 39.108.232.105 / User fleet / IdentityFile ~/.ssh/id_ed25519`（实查 :93-96）。别名族并存：`TOS star-city-fleet new-server-39.108.232.105`（:76）· `star-city-server/root`（:44/:87）——同一物理机的多个别名。
- **活体验证**（2026-12-23 10:09Z）：`ssh tos hostname` → `iZwz9erami2mbz90ajxz2vZ`（阿里云 ECS 实例名）· 内网 IP 172.23.41.224——别名→物理机映射现行有效。
- **结论**：别名层已是抽象接入层（ssh 原生能力）——换机/迁移只改 `HostName` 一行；`ssh tos` 使用方（人/脚本/BOD 派工）零感知。**风险**：使用方绕过别名直用 IP 字面量的地方（脚本/文档/记忆）= 失效点。

## 二 · 现役隧道全景（与增补二十二② 对表·技术面摘录）

**机位语义**（daemon 机位矩阵·D-24）：TOS=39.108.232.105（TriCompany OS·8708 TCOS 统一调度）｜sg=47.245.122.61（M 面服务域·8712）｜R-HY=8.155.54.79（R 面·8710）｜dev=本机 Windows（8711 TriRLC / 8713 TriMLC·目标机 172.16.221.78）。

| 隧道腿 | 拨号方→承接方 | 端点形 | 承载业务 | 断了影响 |
|---|---|---|---|---|
| tcos-tunnel-tos-r | TOS→sg（ssh -R 18708→TOS:8708） | TOS systemd unit·active | sg 侧反达 TCOS 8708 调度门 | sg→TOS 调度断（routes 经 TOS 的域派工） |
| dev keeper 五腿（keeper.ps1·每 60s 环） | dev→TOS | dev 本机进程 | legR=-L 8712 feed（dev 8712→TOS 8712→sg TriMMC 注册）·legS=-R 8713（dev TriMLC 反向注册上 TOS）·legD=-R 13390 RDP（dev→TOS 13390·目标机 RDP 镜像）·legX=-R 18723 sshd·legC=-L 8708 TCOS 门 | dev 侧各腿业务断（各腿独立·单腿断单业务） |
| TOS sshd 反向腿（sshd 监听） | 各机拨入 TOS | sshd 远端转发 | 8710/8711/8712/13389/18722 全在 sshd 名下=拨入型反隧道 | 对应拨入方断 |
| tcos-relay-8713 | TOS 本机 socat relay | systemd·**failed（01:13:31 信号 15 停·disabled）** | TOS 8713→127.0.0.1:18713 dev TriMLC feed 腿 | 已停（与现役 keeper legS 改形相关·候 SDE 清理窗定） |
| tcos-tunnel-dev / tcos-tunnel-sg | TOS→dev / TOS→sg | systemd·inactive+disabled | 旧 -L 形（8713→18713 / 8712 feed） | 无（已退役态· keeper 五腿替代） |

- **TCOS 路由表**（tcos.env `TCOS_DAEMON_ROUTES`·活体现探）：`r-duty-→127.0.0.1:8710 · r-→127.0.0.1:8711 · m-duty-→127.0.0.1:8712 · m-→127.0.0.1:8713`——**全部 loopback 端口语义**（各域 daemon 已被隧道汇聚到 TOS 本机回环）。
- **8708/8714/8715 = node 进程**（tcos 主服务 / bod-relay / 8715 node 面）·其余 loopback 端口=sshd 反向腿。

## 三 · 逐问评估（照 CEO 评估题）

### 3.1 未来 k8s 部署，是不是一样 ssh tos？

- **是**——ssh 别名层与容器编排层正交：k8s 后 `Host tos` 的 HostName 改指 k8s 集群的**入口/bastion/Service NodePort/LoadBalancer IP**，`ssh tos` 照常可达（进 bastion Pod 或 Node）。前提：那个入口地址稳定（LB IP/DNS）。
- 补充：k8s 里 ssh 语义变化（ssh 进的是 Node/bastion，不是 Pod）；若未来要「ssh 直达某服务 Pod」，走 `kubectl exec`/Service DNS，ssh 别名层不背这职责。

### 3.2 不管物理是哪台机器承接，隧道和业务是否不受影响？

**分三层判**：

| 层 | 受影响？ | 判据 |
|---|---|---|
| **别名层（ssh tos）** | 不受影响 | 换机=改 HostName 一行（或换 DNS）；使用方零变 |
| **隧道层** | **会断·须迁移动作** | 三类字面量：① 三侧 systemd unit 的 `fleet@<IP>` 目标（tcos-tunnel-tos-r 指 47.245.122.61·dev keeper 指 39.108.232.105 等）② dev keeper.ps1 的 SSH 参数 ③ ssh known_hosts/authorized_keys 与 per-host 密钥（tcos-tunnel-key）。换物理机=这些目标 IP 全要跟着改——**别名化（统一走 ssh config 别名+ProxyJump）可把改动面收口到 config 一处** |
| **业务层（TCOS routes→各 daemon）** | **基本不受影响（设计已对）** | TCOS_DAEMON_ROUTES 全是 `127.0.0.1:<port>` loopback 语义——只要「各域 daemon 在 TOS 本机回环可达」这个不变量保持（由隧道层重接保证），routes/上层派工/席位业务零改。k8s 后把 routes url 换 `<service-dns>:<port>` 即可，**业务代码零改**（token 仍 env 键名引用·tokenEnv 不变） |

- **一句话**：业务不受影响的保证不在 ssh 别名，而在 **「稳定名+稳定端口」消费原则**——现役 routes 表已按此设计；隧道层的 IP 字面量是唯一需迁移动作的面。

### 3.3 涉及四点的技术面逐项

1. **别名解析**：现 ssh config 单点别名——已够；升级形=DNS/hosts 记录（`tos.internal` 等）+ ssh config `HostName tos.internal`，多机共享（sg/dev/TOS 互连全走别名）。**多副本**：ssh 只能指一个入口——多副本承接须 LB/浮动 IP/DNS 轮转，别名仍指「入口名」不变。
2. **隧道拨号方**：现役拨号方=dev keeper（Windows 进程）+ TOS unit（tcos-tunnel-tos-r）+ 各机拨入 TOS。**拨号方配置全部走 ssh config 别名化后**，换机动作=只改 config；keeper.ps1/unit 的 ssh 参数改为 `ssh -N tos`（无 IP 字面量）→ 拨号方配置零 IP。**注意**：Windows keeper 的 ssh.exe 读 `C:\Users\jedih\.ssh\config`（现役同文件·别名可用）；Linux unit 环境（systemd）需显式 `-F /home/fleet/.ssh/config`（unit 里加一行）。
3. **端口注册面**：端口号语义=「服务身份」（8708 TCOS/8710 RMC/8711 RLC/8712 MMC/8713 MLC）——**端口不变·物理承接可变**。固化动作=端口注册表真源（BOD §1091–1103 底稿→增补二十二② 隧道全景图承载·一张表：端口/服务/监听位/拨号腿/keeper/断影响）；k8s 时点=Service port 映射同号（外部消费者零感知）。
4. **k8s 迁移路径**（候 k8s 立项时细化·现在只定原则）：
   - 原则一：**消费者只认稳定名+稳定端口**（不认 Pod IP/Node IP）。
   - 原则二：**先别名化后容器化**——A 步（别名收口）完成前不动 k8s；否则迁移面翻倍。
   - 原则三：**隧道层有状态，业务层无状态**——daemon/TCOS 无本地会话强绑定（会话档在 TriRLC 层·resume 机制在），可 Pod 化；ssh 隧道/keeper 属「边车/宿主级」组件，k8s 里对应 Ingress/Service/NodePort 或保留宿主 keeper。
   - 迁移序（草案）：宿主别名收口（A）→ 端口注册表固化（B）→ TCOS routes 换 Service DNS（C1·零代码改）→ daemon 容器化逐域灰度（C2）→ keeper 退役/换 Ingress 形（C3）。

## 四 · 风险（R35–R38）

- **R35 别名未全域采用**：现存 IP 字面量散在 unit/keeper/文档/known_hosts——别名收口前换机会漏点。缓解：A 步一次性收口+扫描（`grep -rE "39\.108\.232\.105|47\.245\.122\.61|8\.155\.54\.79"` 面向配置面·文档随② 全景图）。
- **R36 隧道层单腿故障域**：keeper 五腿各独立（单腿断单业务·现役已分腿）——k8s 后由 Service 探活替代 keeper 环；过渡期 keeper 照旧。
- **R37 端口号漂移**：若 k8s 里端口被 Service 随机化=消费面全断——**定谳：端口身份不变**（Service 固定同号）。
- **R38 tcos-relay-8713 failed 残留**（01:13:31 停·disabled·keeper legS 改形后遗留）——候 SDE 清理窗（与 18713 腿半开探活挂账同窗），不入本评估主体。

## 五 · 工作量与分期（候批后·D-116 批前零动工）

- **A 别名收口**（三侧 ssh config 别名化 + unit/keeper 去 IP 字面量 + 扫描）≈ **0.5 人日**。
- **B 端口注册表真源**（随增补二十二② 隧道全景图产出·BOD 底稿+CTO 对表）≈ **0.5–1 人日**。
- **C k8s 迁移** = k8s 立项时评估（原则已定·不预排不预裁）。
- ① 定谳（长期 THC 直发废弃·复杂度解耦 TriModel）与 per-seat 异构 wire TriModel 侧承载（增补二十一）/兜底直调（增补十八①）不受影响——技术面记录照承（amend18/amend19 卷现行）。

## 使用依据

- CEO 2026-12-23 10:07 口谕 增补二十二 d24eb0640（BOD §1105 56d0abdbd·转 COS a40617cd）· BOD §1091–1103（TOS 隧道整理链·BOD 台账）
- 活体现探（2026-12-23T02:09–02:11Z）：本机 ~/.ssh/config（Host tos :93-96）· `ssh tos hostname/hostname -I` · TOS `systemctl list-units`（tcos/tcos-tunnel-tos-r/bod-relay/tcos-relay-8713 failed/tcos-tunnel-dev·sg inactive+disabled）· `ss -tlnp`（8708/8714/8715 node·8710/8711/8712/13389/18722 sshd）· TCOS_DAEMON_ROUTES（tcos.env）· dev keeper.ps1 五腿注（legR/legS/legD/legX/legC）
- 关联：增补二十/二十一（直发关闭·TriModel 承载）· daemon 机位矩阵（D-24）· M-001 报时纪律（落款现查）
