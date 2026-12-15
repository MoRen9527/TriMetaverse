# O5 河源 git 结构·勘定面读数卷（BOD O5 批令·SDE 归口·压缩前收口落卷面）

- sourceOfTruth: 本卷（BOD O5 批令 22:10+08·河源照 sg 仓库复刻结构·SDE 勘定面读数正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 勘定窗: 2026-12-15T14:12Z 后至 15:13:14Z 前（date 现查双锚·令面 22:10+08 ACK 链·压缩前收口纪律落卷面）
- 令源: BOD O5（CEO 2026-12-15 22:10 批·口径「河源照着 sg 的仓库复刻结构就行」）——三面=①TriCompany 结构补齐 ②TriRMC/TriMetaverse bare 齐全性核 ③sg↔河源 git 流转+恢复演练

## §河源面勘定读数（R-HY 8.155.54.79·root 只读面·零写面）

| 面 | 读数 |
|---|---|
| /srv/git/ bare 谱 | **仅 TriMetaverse.git 一个**（TriCompany.git=零·TriRMC.git=零） |
| /srv/fleet/TriCompany | **部署目录 NO-GIT**（node_modules/packages/runtime 三目录·零 .git·现役 tcos 面） |
| /srv/fleet/TriCompany-rc | **git 检出在**（.git 面·origin=**/tmp/tcompany-b8.bundle 临时 bundle**——/tmp 面=撤后零源面·rc 面=零上游面） |
| /srv/fleet/TriRMC | git 检出·origin=**ssh://fleet@47.245.122.61/srv/git/TriRMC.git**（sg 面 bare） |
| /srv/fleet/TriMetaverse | git 检出·origin=**github.com/MoRen9527/TriMetaverse.git**（github 面——河源 /srv/git/TriMetaverse.git bare 面用途=候勘面） |

## §sg 面勘定读数（47.245.122.61）

| 面 | 读数 |
|---|---|
| /srv/git/ bare 谱 | **22 bare 全谱**（TriAvatar/Chain/Code/**Company**/Deployment/Gateway/MEM/Metaverse/MLC/MMC/Mobile/Model/OrchKit/Pilot/**RLC**/**RMC**/Skill/Staciss/Test/Training/Web4/vscodium） |
| TriRMC.git bare validity | `git rev-parse --is-bare-repository`=**true** ✅ |
| TriCompany.git bare validity | **true** ✅（sg 面 TriCompany bare 在——河源面复刻源形=此面） |

## §三面判读（勘定→施工面预排）

1. **件① TriCompany 结构补齐**：河源 /srv/git/TriCompany.git=**零**——安全序=河源面 bare 先建（sudo -u fleet git init --bare）→side 检出验证（/srv/fleet/TriCompany-aside 候选位·零触现役）→验证毕切部署目录形态（禁裸写现役目录照守）——**上游面**=sg /srv/git/TriCompany.git（bare validity true 面·河源 bare 可从 sg bare fetch 建=流转形正路）
2. **件② bare 齐全性核**：TriRMC=河源检出←sg bare（validity true·双机流转面 ✓ 面）；TriCompany=sg bare 在（河源面候建）；TriMetaverse=河源 bare 在+检出 origin=github 面（**TriMetaverse bare 与检出 origin 面异源面**——用途面候勘·不动面）
3. **件③ 流转+恢复演练**：河源 bare/检出恢复验证（灾备完整性验收·R4 隧道腿在役面）——**候件①②毕后段**

## §TD-024 窗前预备面并录（SDE 线·只读勘定面）

- scripts 旧域键命中清单（grep trirmc/trirlc/trimlc/INTERNAL_TOKEN 面）：**12 文件命中**（fix-notify-tests.py/dp007-signoff-gate.sh+test 面/launch-seat.windows.ps1/seat-model-tier.ps1/liveness-probes.ps1/triladder.ps1/r51-adopt 三件/tcos-probe.mjs 等——**liveness-probes.ps1 name 族面=文件在谱但 grep trirlc/trimlc/trirmc 零行命中**（grep 零行=name 族面=另键形面（候窗面细勘））
- 命中 12 文件面=窗① scripts 标准键改面标的谱（9 件令面 vs 12 命中面=差面窗前细勘面·候窗令面）

## §使用依据

- BOD O5 批令（22:10+08）+CTO TD-024 放行令（STE 门①②③ PASS·947a6c5cf）
- R-HY/sg 面实勘读数（本卷·ssh 只读面·零写面零现役触面）
