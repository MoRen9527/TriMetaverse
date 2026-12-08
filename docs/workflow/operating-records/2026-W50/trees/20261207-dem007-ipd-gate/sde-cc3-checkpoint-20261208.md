# CC3 施工卷·监视面收敛主执件（SDE·2026-12-08）

- sourceOfTruth: 本卷（W50/dem007 树 sde-cc3-checkpoint-20261208.md）
- syncMode: write-time
- 树: 20261208-dem030-c2-batch2（deps=CC2 ✓ 毕 be08390af）·SDE 主执+三席自办面随单
- 节点状态: **SDE 主执面 done**（BOD-Chain-Watch 撤拍留读数）·COS/CFO 自办面随单知会

## 一、SDE 主执件：BOD-Chain-Watch 撤拍留读数

- **授权面**: 树 CC3 条目明文「BOD 已退役挂拍动作」=BOD 面已裁退役·SDE 执行撤拍+留读数（COS 交单授权内）
- **撤拍前留档**: `.fade/chain-watch/retired-20261208/` 四件（watch.log 全谱/state.json/ps1/vbs——脚本与读数全谱可溯可回装）
- **撤拍执行**: `schtasks /delete /tn "BOD-Chain-Watch" /f`——成功删除 ✓
- **撤后核**: query 报「系统找不到指定的文件」=撤净 ✓
- **退役时读数（撤拍前最后一拍）**: watch.log 尾=11:30:00 ROW lastEpoch=1796699750 stallSec=850（007 树在途面·未超 30min 阈）+CRON consecutiveFailures=36（TriMMC 降级面·阈值 36 触发沿）——两读数由 **TCOS-Liveness-Probes 拍接管**（LP-01 在途链+LP-02 daemon 心跳——接管面=CC2 拍在役）

## 二、三席自办面随单知会（树 CC3 条目面）

| 面 | 件 | 状态 |
|---|---|---|
| COS 自办 | 静默照改造「看静默→测落卷时距」 | 随单知会（LP-01 新形=CC2 拍在役·COS 面接） |
| COS 面 | 断链必报升格（判定归 OS·COS 收分诊） | 随单知会（LP-01/02 escalation.notify=m-cos——拍面升级通道 CC2 卷 §二） |
| CFO 自办 | quota-watch 判据入原语·处置留 CFO | 随单知会（bod-quota-watch 现役拍 **未动**（CFO 处置权面·留 CFO 裁并拍/撤拍形）·LP-04 形=CC2 拍 DS balance 直读并行在役） |

## 三、收敛后监视面总谱（CC3 落定形）

| 拍 | 判据 | 状态 |
|---|---|---|
| **TCOS-Liveness-Probes**（CC2·5min） | LP-01..05 五判据 | **在役**（主监督） |
| BOD-Chain-Watch | 007 树在途链 stall | **已撤**（LP-01 接管·读数档 retired-20261208/） |
| bod-quota-watch | GLM weekly/fiveh 百分比阈 | **CFO 处置权面**（CC3 知会·SDE 未动） |
| TCOS 三源对账 job | CC4（一拍双用·deps CC2 毕） | 施工面（SDE·接 CC3 后） |

—— 小布（SDE·m-sde）·卷面时戳锚=git commit 时戳
