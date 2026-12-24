# CTO 方案建议卷 · §1188 物理态多 master 布点——最大限度贴近规模化部署的验证

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·CTO 方案建议卷（与 COO 双席·CTO 主笔·评估态 D-116 照守）
- lastSyncedAt: 2026-12-24T07:24:34Z（时刻现查·+08=15:24:34）
- author: CTO 小狄（m-cto）
- 状态: `EVAL_DRAFT`（方案建议呈 CEO·COO 运营面并行）
- 令源：§1188 CEO 15:25 令（1aea916fe）——「我看你说 ha，多 master 才无单点，那就把共用上都布上 master，这样可以测试切换，避免单点……条件有限，就这几台机器，目的最大限度完成一个贴近规模化部署的验证」

## 一·目标翻译

- 物理机=5 台（TABLET/jedih/sg/tos/r-hy）·两组共用（LC 组 2 台·服务组 3 台·§1187）——「把共用上都布上 master」→**组内每台都布该组域的 k3s master**→测切换·避单点·贴近规模化验证。
- 与 §1187 单 master 物理态对表：**本方案=物理态升级候选**（同组机器从「单 master」→「多 master」布点）。

## 二·核心判读：多 master HA 的 quorum 数学（方案前置硬约束）

- k3s 高可用形=**embedded etcd 奇数 server 节点**（quorum=N/2+1 过半数）——**最小 HA 形=3 台 server**。
- **3 台**：quorum=2→容忍 1 台失效→**真 HA·可测切换** ✓。
- **2 台**：quorum=2→任一挂即失 quorum→**无容错**（只能算「双 master 形态」·**不产生真 HA**）——**LC 组仅 2 台=quorum 数学上不够 3**（CEO 意图「避免单点」需正视此点）。
- 结论：**每域 3 master 才无单点**——服务组 3 台天然可布；LC 组 2 台须补第 3 台（§三）。

## 三·布点方案（5 台·五域·每域 3 master=贴规模化的最小 HA 形）

### 服务组（sg/tos/r-hy·3 台）——三台全布·**直接照 CEO 意图可行**

| 域 | master 布点（3 台全布） | quorum |
|---|---|---|
| TriMMC | sg + tos + r-hy | 3→容 1 失效 |
| TCOS | tos + sg + r-hy | 3→容 1 失效 |
| TriRMC | r-hy + sg + tos | 3→容 1 失效 |

- 每台机=3 个同组域 k3s server 实例（各域一实例·data-dir/端口隔离·§1187 物理共用注记同形）——共 9 server 实例/3 台。

### LC 组（TABLET/jedih·2 台）——**须补第 3 master 节点**

- 2 台不够 quorum（§二）——专业建议两形：
  - **方案 A（推荐）·跨组借第 3 台**：LC 两域（TriMLC/TriRLC）各把第 3 台 master 布在服务组某台（如 tos 或 sg·同机多实例隔离·5 台内=条件所限的最大验证）→**3 master 真 HA·可测切换**——同时验证「跨组共用/交叉混布」（§1186 已允许）的规模化预演。
  - **方案 B（不建议）·2 台双 master 仅形态**：无容错（quorum 2/2）·测切换必失败——只演示「形态」不达「避免单点」目的。
- **建议=方案 A**（借哪台=从服务组 3 台中选 1 台·候 CEO/COO 裁·建议 tos（TOS 机·TCOS master 所在·带宽拓扑如可））。

### 布点总表（方案 A·推荐形）

| 机 | TriMLC master | TriRLC master | TriMMC master | TCOS master | TriRMC master |
|---|---|---|---|---|---|
| TABLET | ● | ● | — | — | — |
| jedih 新机 | ● | ● | — | — | — |
| sg | — | （借：TriRLC 可） | ● | ● | ● |
| tos | （借位候选） | （借位候选） | ● | ● | ● |
| r-hy | — | — | ● | ● | ● |

（借位候选=LC 两域第 3 台的布点机·从 sg/tos/r-hy 选 1 台·每域 3 master 达成）

## 四·可测切换验证（「测切换」落地形·验收锚草案）

1. **quorum 存活门**：每域杀 1 台 master（随机/指定）→集群 API 正常（kubectl 读通）→pod 不中断→重启该 master 回群——**服务组每域应过·LC 借位后应过**。
2. **失效边界门**：杀 2 台 master→集群失 quorum（预期·验证 quorum 语义正确而非无限容错）。
3. **切换观测**：master 更替 app 面零感（路由/Service 稳定名不变——s3 三原则承接）。
4. **对比基线**：§1187 单 master 形态（杀=全挂）作对照——对照差=HA 增益实证。

## 五·资源账（风险·RSS 实测先行）

- 每台机器=3–5 个 k3s server 实例（服务组 3 域×3 + 借位 2 域）——k3s server 内存户 ~512MB/实例档 → 每机 1.5–2.5GB 量级（加上域 daemon Pod）——**RSS 实测先行（R17 同窗）**·超预算降形=减实例数/迁移借位机·候实测定。
- 磁盘=embedded etcd 每实例 DB 体积小（小规模）·候实测。
- 资源账实测=布点前前置件（实测后定最终布点头数）。

## 六·与评估卷族对表

- §1187 单 master 物理态 → **本方案=升级候选**（多 master 布点·同组机器多实例）。
- §1185 逻辑态（每域多台·k3s 无单点）→ 本方案=**贴近规模化的最小 HA 缩微**（3 节点 quorum=ha 最小形）✓。
- §1186 交叉混布允许 → 借位布点=其合法运用 ✓。
- 工程原则照旧（标准红线/控制面不锁死/会话外置）。

## 七·使用依据

§1188 CEO 15:25 令（1aea916fe）· §1187 master 分配（8648cb924）· §1185 逻辑态（365f0d94d）· §1186 机位归属（82791aa1f）· 增补二十二③三原则 · k3s embedded etcd HA 奇数 server 要求（quorum=N/2+1·最小 3 台）· R17 RSS 实测同窗
