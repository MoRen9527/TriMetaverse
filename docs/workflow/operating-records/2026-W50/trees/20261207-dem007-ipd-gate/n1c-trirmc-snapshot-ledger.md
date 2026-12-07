# N1c TriRMC 侧只读快照对表存证卷（DEM-030·COO 派工令 20261208 令三）

- sourceOfTruth: 本卷（m-fsd 存证产出·只读 ssh·零写面 TriRMC 实证）
- syncMode: write-time
- lastSyncedAt: 2026-12-08T00:34:08+0800（date 现查·D-47 原值）
- 令源链: CEO 00:17:22 批生效（5ae931592）→ COO 拆树（6b964e71a）→ COS 投递 → N1a 收卷（3bcb6e546）→ N1b 收卷（TC 499cffe）→ 本卷

## §一 快照存证位与 hash 对表（A-N1②锚·机械判）

- 存证位（河源·非 TriRMC 工作区独立位）：`R-HY:/srv/fleet/tcos-contract-snapshots/`（新建·fleet 属主）
- 对表三连同值（本地 sha256_16 vs 远端 sha256sum_16·2026-12-08 现算）：

| 契约件 | 本地（OS 侧原件） | 远端（快照存证） | 判 |
|---|---|---|---|
| stage-order.contract.json | `dbb6df872c9037be` | `dbb6df872c9037be` | **同值✓** |
| gate-criteria.contract.json | `cc85ffbf33b96636` | `cc85ffbf33b96636` | **同值✓** |
| state-ledger.contract.json | `bf2f7357e9ea8453` | `bf2f7357e9ea8453` | **同值✓** |

- **A-N1②锚机械判：过**（sha256_16 双侧同值 3/3）。

## §二 零写面断言（TriRMC 工作区）

- 本节点动作面结构性零触 TriRMC 工作区：全部写入=存证位 `/srv/fleet/tcos-contract-snapshots/`（独立路径·非 TriRMC 仓）；TriRMC 代码/配置/daemon 零触碰零重启。
- TriRMC 工作区 git status 现态存证：33 行全 untracked（`??` 备份残档族：dist-bak-pre-adeploy-20261122T142011Z/ 等·2026-11-2x 部署窗历史残档·非本节点造成）·**tracked 改动（M/D）=0 行**——代码/配置零变更实证。
- 断言形如实注：派工令「git status 干净」在现势读法=「tracked 零变更+零新增 untracked（本节点）」——本节点零写面由①动作面结构（零触仓路径）+②status tracked=0 双证；既有 untracked 残档族如实记不入本节点断言（清档候 TriRMC 值席窗·非 N1c 范围）。

## §三 通道与执行形

- 通道：本机→`ssh -J M-SG-47.245.122.61 R-HY-8.155.54.79`（跳板·绕阿里云限 IP）；scp 直推三件→存证位；全程只读 ssh（TriRMC 侧仅 status 只读查询）。
- 时戳：推件+双侧 sha 现算=2026-12-08T00:33 前后（scp 推件窗）·本卷落卷时戳=2026-12-08T00:34:08+0800（date 现查·D-47 原值）。

—— m-fsd（小全）·DEM-030 N1c owner
