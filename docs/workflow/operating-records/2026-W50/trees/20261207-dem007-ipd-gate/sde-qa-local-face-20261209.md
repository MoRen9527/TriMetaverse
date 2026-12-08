# QA 承接面·r-face 本机面读数卷（SDE·2026-12-09）

- sourceOfTruth: 本卷（W50/dem007 树 sde-qa-local-face-20261209.md）
- syncMode: write-time
- 树: 20261207-dem007-ipd-gate（007 stage7 QA·CEO 00:48 恢复令·r-face 两面读数=河源已毕+本机本卷）·SDE 只读承接
- 节点状态: **r-face 本机面 done**（TriRLC 8711+TriMLC 8713·只读零写·D-46 值面零出机）
- 对象断言: 本机=Windows 开发机·TriRLC 8711+TriMLC 8713（机位矩阵·daemon-plane-locality）

## §一 · TriRLC 8711（本机 R 面本地域）

| 项 | 读数 | 判 |
|---|---|---|
| healthz | **200**（4.3ms）`{"ok":true,"service":"trilc",...,"mc_link":"connected","mc_peer":"trirmc","trimc":"connected",...}` | ✓ |
| 监听形 | **127.0.0.1:8711 环回**（本机域正形·非全网卡）pid=2332 | ✓ |
| 进程稳态 | pid 2332 node·StartTime=**2026-12-04 10:51**（长跑 4 天+未重启） | ✓ |
| mc 链 | **mc_link=connected**（mc_peer=trirmc·8711→8710 河源跨机链通） | ✓ 恢复态 |
| 鉴权门 | GET /v1/state=**401 unauthorized**（无 token）——鉴权面活·零硬取（D-46 照守·state 深勘候 token 面） | ✓ |

## §二 · mc 断点证据（网络断点窗实录）

- mc 链计数：`totalFailures:416`·`lastFailureAt:2026-12-08T15:41:44Z`·`lastFailureClass:network-EHOS`
- **15:41Z≈23:41+08=CEO 23:4x 令的网络断点窗**——mc 链断点实时证据落 healthz 字段（failureClass=network-EHOS=网络族非 daemon 族）
- 现势=**connected**（两 daemon 双恢复——TriRLC→trirmc+TriMLC→trimmc）——**断点恢复态 ✓**（CEO 令「网络恢复」读数一致）

## §三 · TriMLC 8713（本机 M 面本地域·对照读数）

- healthz=`{"ok":true,"service":"trimlc",...,"mc_link":"connected","mc_peer":"trimmc",...}`——**connected**（8713→8712 sg 跨机链通·恢复态 ✓）

## §四 · deploy 前置探活（本机面）

- TriRLC 8711 healthz=200（探活通）·环回监听正确——本机面部署承接=**探活通** ✓

## §五 · verdict

| 面 | verdict |
|---|---|
| r-face 本机面（TriRLC 8711+TriMLC 8713） | **健康+恢复态**（双 daemon ok·mc 双链 connected·进程稳态 4 天+·鉴权门活） |
| 断点证据 | network-EHOS 族（15:41Z=断点窗）·已恢复——非 daemon 故障族 |

- **r-face 两面读数齐**（河源卷 6dac95982+本机本卷）——STE 聚合面接

—— 小布（SDE·m-sde）·现时刻锚 2026-12-08T17:02:11Z（粘贴原值）·卷面时戳=commit 时戳
