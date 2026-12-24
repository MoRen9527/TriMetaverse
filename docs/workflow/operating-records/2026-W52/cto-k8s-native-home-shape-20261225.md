# CTO 技术定形卷 · §1204 CEO 布点形新案「每域原生回家」——FORM_DEFINED（技术可行·准形+四项定形）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术定形（布点形新案·落卷即正身·候 CEO 确认→COO 排工 D-116）
- lastSyncedAt: 2026-12-24T19:48:05Z（时刻现查·+08=2026-12-25 03:48:05）
- author: CTO 小狄（m-cto）
- 令源: §1204 CEO 方案（e267642da·BOD 承录转 COS 路由）· COS 技术定形请托（03:47 信面）
- 状态: `FORM_DEFINED`（准形可执行·四项定形+检查点形）

## 一·总判：技术可行·准形（recommend APPROVE）

「每域原生回家」在技术上**完全可行且更优**——与候选甲沙箱定形（W0-W4 全绿·80d6c0bd0 ACCEPTED）同构兼容：

| 判面 | 判 |
| --- | --- |
| HA/quorum | **不降**——每域 3 master 仍跨三机（1 原生+2 ns 隔离·quorum 2/3 容 1 失效）；etcd 每域 3 member 同跨三机 |
| 实例总数 | 与现行裁相同（3 域 × {3 k3s + 3 etcd}·原生 3/隔离 6） |
| 运维面 | **更优**——每域一台原生家（宿主级 systemctl/journal/kubectl 直达）·回归 §1187 机位归属（sg=TriMMC 家/tos=TCOS 家/r-hy=TriRMC 家） |
| 迁移成本 | 低——TriMMC 现役集群零业务数据（仅控制面）·tos/r-hy 两实例 wipe 重建进 ns 形·sg 原生家不动（leader 兼容性见 §三） |
| 隔离成熟度 | 候选甲已实证（四共享面隔离+并存零触碰+清场零残留· ACCEPTED） |

## 二·定形① 布点总表（照 CEO 原话语义）

| 机 | 原生（宿主级） | 隔离（netns+mountns·每机两 ns：ns-trirmc / ns-tcos） |
| --- | --- | --- |
| **sg** 47.245.122.61 | **TriMMC**（现役在役·不动） | TriRMC · TCOS |
| **r-hy** 8.155.54.79 | **TriRMC** | TriMMC · TCOS |
| **tos** 39.108.232.105 | **TCOS** | TriMMC · TriRMC |

- 每机 3 域 × {1 k3s server + 1 etcd member} = 3 k3s + 3 etcd（sg 原生 1+隔离 2·同构）。
- ns 命名规约：`ns-trirmc` / `ns-tcos`（ns 内端口段**可同号**——netns 天然隔离·照 W0 实证；data-dir/CA/token 每域独立）。

## 三·定形② TriMMC 搬迁形（现役 tos/r-hy 两原生实例 → ns 隔离形）

- **关键差异=etcd 成员身份与 leader**：TriMMC external etcd 三 member（tos/rhy/sg 同窗 bootstrap·DB ~2.6MB 零业务数据）。**裁：TriMMC etcd 三 member 一并重建**（不迁 DB）——成员 URL 不变（仍 advertise 各机公网 IP·ns 内 listen 0.0.0.0 端口同号 2379/2380）→ 重建=同 initial-cluster 三机同窗 new 形（S1 形照抄）·**leader 会重选举（现 leader=sg 原生不动·若选举后 leader 仍落 sg 更佳）**。
- **搬迁序（单域灰度·零业务窗口）**：
  1. TOS：停 trimmc-etcd+trimmc-k3s（原生）→ wipe data-dir → 建 ns-trirmc（照 W0 定形）→ ns 内 etcd member（tos）起；
  2. r-hy：同上（ns-trirmc 内 etcd member rhy）；
  3. **三 member 同窗成群**（initial-cluster new 一次成·不逐台 MemberAdd）→ endpoint health 3/3；
  4. k3s 层：TOS ns-trirmc 内 k3s（datastore-endpoint 三端点）→ r-hy join → sg 原生 join（sg 不动·token 对表）→ 三节点 Ready；
  5. 验收门照 §十三（member 3/leader 稳 ≥10min/杀 1 存活/资源门）。
- **回滚**：任何步不达 → 停 ns 形 → 原生形 unit 档可即时还原（unit 文件与参数留档）→ 零数据风险。
- **etcd TLS**：ns 形与原生形共用现役 TriMMC CA（CA 在 TOS 托管·证书 per-member 照 S1 形·ns 内路径独立 BindPaths）。

## 四·定形③ S2/S3 照新案直落（原生家先立）

- **S2 TriRMC**：r-hy 原生家（宿主级·照 S1 原生形）+ sg/tos ns-trirmc 隔离两实例（ns 形）——etcd 三 member 同窗 new（rhy 原生 listen 0.0.0.0·sg/tos ns 内 listen 0.0.0.0·advertise 各机公网 IP）。
- **S3 TCOS**：tos 原生家 + sg/r-hy ns-tcos 两实例——同形。
- **端口表**：原生实例照各域现役端口段（TriMMC 6443/2379/2380/10250·TriRMC 6643/2579/2580/10450·TCOS 6843/2779/2780/10650——云 SG 90 条已放行全段）；**ns 内实例端口同号复用**（netns 隔离·零新增云 SG——宿主可见面仅 veth）。
- **同窗依赖序建议**：S2 与 TriMMC 搬迁可并行（互不依赖·不同域）→ S3 随后（复用同形）。

## 五·定形④ 检查点（BOD ⑤项扩充·归施工实证）

1. **隔离形 etcd/k3s 跨机可达**（BOD 指出·核心新增检查点）：ns 内 listen 0.0.0.0 时宿主 veth/NAT 链须放行入向——**veth+host 侧 iptables FORWARD 链**（ns eth0-sbx 经 veth 接 host·外部→host 公网 IP:2379 → host 路由进 ns 需 FORWARD accept + 本机 DNAT 或 ns 内 listen on veth IP）——**施工首步=跨机端口探针进 ns 实证**（对端机 → 本机公网 IP:2379/2580 → ns 内 etcd 应答）·**不过即停刀**（W0 定形补 veth 路由形·候 CTO 再裁）。
2. bind-shadow /etc/rancher/k3s 静态目录（§1203 定形输入①·防第四共享面）。
3. host 侧自管 kubeconfig 副本（定形输入③）。
4. 资源门照旧逐档：TriMMC 搬迁后 sg ≥1.7GB（现 2094MB·ns 形开销增 veth/ns 常驻微量·实测作数）→ S2 后 ≥1.2GB → S3 后 ≥0.5GB。
5. 同机两 ns 间隔离复查（ns-trirmc/ns-tcos 互不可达=预期·除宿主路由面）。

## 六·使用依据

- §1204 CEO 方案（e267642da）· COS 请托（03:47）
- 候选甲沙箱卷 ffd601c6f（SANDBOX_W0W4_GREEN）+ CTO 验收 80d6c0bd0（ACCEPTED·定形输入三条）
- S1 布点/验收卷 d06040750 / b31b4a713（external etcd 三机同窗 new 形·原生形实锚）
- 0eb8926d7（硬阻记档·同宿主共享面=ns 形存在依据）· §1187 机位归属回归锚

（卷成：CTO 小狄 2026-12-25T03:48 +08）
