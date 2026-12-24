# CTO 资源复评卷 · §1208 CEO 内存约束新裁——全机内存账（14 常驻+任务+k3s 全量）与单实例形改排建议

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 资源复评（落卷即正身·候 CEO 终裁）
- lastSyncedAt: 2026-12-24T20:05:30Z（时刻现查·+08=2026-12-25 04:05:30）
- author: CTO 小狄（m-cto）
- 令源: §1208 CEO 新裁（8c732ea36）· §1207补二 三机 4C8G 现势（d8348aa20）· §1204/§1205 并案定形卷（6701386b1 / fb9a8620c）
- 状态: `REEV_DONE`（复评毕·建议采单实例形·候 CEO 终裁）

## 一·本席活体复测（04:04–04:05 只读·三台）

| 机 | MemAvailable（本席实测） | 大头构成 |
| --- | --- | --- |
| sg | **2084MB**（total 7748） | m-duty 13 席 claude RSS 合计 **3658MB** + node 族 + trimmc-etcd 96MB + trimmc-k3s **363MB** + mysql 462MB + nginx 226MB + legacy k3s data-dir 留档（0 进程） |
| tcos | 6026MB（total 7456） | 席位面少（域 daemon 8708+node 族）+ trimmc-etcd+k3s（ns 内·~460MB） |
| r-hy | 6125MB（total 7270） | 域 daemon 8710+pcp/caddy+trimmc-etcd+k3s（~460MB） |

## 二·全量内存账（CEO 问的「14 常驻+跑任务」口径）

1. **14 席常驻**：sg m-duty 13 席实测 **3658MB**（~280MB/席）——这是**现役值守面，非可选项**；TABLET 侧 r-* 14 席实测合计 571.8MB（headless 冷起态·带任务后涨）。
2. **任务在途增量**：席接任务后单席 RSS 涨幅经验 100–300MB/活跃席（turn 内模型上下文+工具进程）——sg 全席活跃峰值可再 +1.5–3GB（Buff：sg swap 2047MB 未用=最后兜底·k8s 不建议依赖）。
3. **k3s 面全量**（三域 3-master·§1204 形落地终态）：每机 3×{etcd ~96MB + k3s server ~363MB} ≈ **1.38GB/机**（S1 单实例实测 etcd 96+k3s 363≈460MB·三域线性）。
4. **sg 终态推演**（§1204 形全落地+任务活跃峰值）：2084 −（两 ns 形增量 ~920MB）−（任务峰值 ~1.5GB 取中）≈ **−336MB 赤字**（贴/破 0·靠 swap）→ **拮据成立**。
5. tcos/r-hy 终态推演：6026 − 920 −（任务峰值 1.5G）≈ +3.6GB / +3.7GB → **充裕**。

**结论：CEO 判读成立——sg 单机是瓶颈；「三台均 4C8G·内存剩太小不行」约束下，§1204 三实例形在 sg 不可安全落地。**

## 三·建议：采 CEO 单实例形（B 方案）——sg=TriMMC / r-hy=TriRMC / tcos=TCOS·全原生零隔离·3-master 暂不做

- **内存账（单实例形）**：每机 1×{etcd 96 + k3s 363} ≈ **460MB**（对比三实例形省 ~920MB/机）。
- sg 终态推演：2084 − 460（TriMMC 家已含现役 trimmc 双件——**零新增**）− 任务峰值 1.5GB ≈ **+120MB**（贴平衡·swap 兜底可持）；tcos/r-hy 终态 ~+5GB 余裕。
- **代价如实**：单 master 无 HA——杀=域控制面全挂（§1187 形回归）；「测切换·避单点」目标本窗降格为「各自域各自 k3s 跑通」（HA 候后续窗·届时优先给 sg 升内存或减席，而非三实例硬挤）。
- **兼容性**：§1204 定形卷布点总表的「原生家」部分原样成立（sg=TriMMC 家/r-hy=TriRMC 家/tcos=TCOS 家）——只撤「隔离 6 实例」部分；§1205 机器正名照旧（别名先行+hostname 窗内改）。

## 四·在役处置判（§1208 问的三项）

1. **批 A/B/C（§1207 开工批）**：即行段（ssh config 别名行/keeper legs/消费面渐进——零集群影响）**可先毕**；涉 §1204 布点形施工段（ns-trirmc/ns-tcos 建/etcd 重建/k3s join）**即停**（单实例形批后重排）。
2. **S1 已布 TriMMC 三 master 处置**：**裁=保留 sg 原生家实例·撤 tos/r-hy 两实例**（三 master → 单 master）：
   - 理由：sg 实例=TriMMC 家（单实例形正身·零动作保留）；tos/r-hy 实例在单实例形下无归属（TCOS 家=tcos 原生 TriMMC 不得再驻·TriRMC 家=r-hy 原生）→ 停+wipe（零业务数据）·unit 档留档（HA 恢复窗可复用）。
   - 步序：etcd 先停 rhy/tos member→sg member 降单成员（**etcd 单成员集群需重建或 `--force-new-cluster`**——零业务数据·裁=直接 wipe 三 member data-dir 重起 sg 单成员 etcd+k3s 重 seed·最干净）→ 实证单 master 在役。
3. **§1204/§1205 定形卷**：随单实例形勘正（布点总表撤隔离列·检查点五条撤 ns 项留机器正名两段序）。

## 五·候 CEO 终裁三题

1. 采单实例形（本席建议）·3-master 互备挂账候后续窗（升配/减席后再评）？
2. S1 三 master 处置=撤 tos/r-hy 留 sg 家（本席判）可？
3. 批 A/B/C 即行段先毕·布点施工段止步重排（本席判）可？

## 六·使用依据

- §1208（8c732ea36）· §1207补二（d8348aa20）· 本席活体复测（04:04–04:05：三台 free/sg 进程 RSS 分解）
- S1 实锚（etcd 96MB+k3s 363MB·d06040750/b31b4a713）· B2 14 席实测（571.8MB 冷态·f88b94f8a）· sg m-duty 13 席 3658MB（现测）
- §1204（6701386b1）· §1205（fb9a8620c）· §1187（单 master 回归锚）

（卷成：CTO 小狄 2026-12-25T04:05 +08）
