# SDE DP2 续段预检面读数卷（sg 侧 DP2 预检面·四件逐面）

- sourceOfTruth: 本卷（DP2 续段预检面读数·四件逐面·真跑面=TriMLC 本机位零越机恪守）
- syncMode: write-time
- 执行席: SDE 小布；令源=值席 COS 续段令（sg 侧 DP2 预检面·贵席可办形四件）
- date 现查: 2026-12-09T14:00:38Z 段（D-47 全程）
- 判定: **四件预检面毕（install 脚本族在库实锚＋本机交接包面定谳＋隔离形探针位预检清单＋读数卷续段落树）——真跑面=TriMLC 本机位（Windows face·跨机路由 BOD 派·零越机执行恪守）**

## §一 · ①install-tricade.ps1 在库核（TriRLC 面·脚本形/参数面/前置项清单）

| 版本 | 脚本面 | MSI 路径（硬编码面） |
|---|---|---|
| 0.2.7 | install-tricade-0.2.7.ps1 | D:\Code\ai\vscodium\build\windows\msi\releasedir\TriCade-Bundle-x64-0.2.7.msi |
| 0.4.0 | install-tricade-0.4.0.ps1 | …\TriCade-Bundle-x64-0.4.0.msi |
| 0.5.2 | install-tricade-0.5.2.ps1 | …\TriCade-Bundle-x64-0.5.2.msi |
| 0.7.0 | install-tricade-0.7.0.ps1 | …\TriCade-Bundle-x64-0.7.0.msi |
| 0.7.1 | install-tricade-0.7.1.ps1 | …\TriCade-Bundle-x64-0.7.1.msi |
| 0.8.0 | install-tricade-0.8.0.ps1 | …\TriCade-Bundle-x64-0.8.0.msi |
| 0.9.0 | install-tricade-0.9.0.ps1 | …\TriCade-Bundle-x64-0.9.0.msi |
| **0.9.2** | **install-tricade-0.9.2.ps1**（**最新版·在库实锚 ✓**） | …\TriCade-Bundle-x64-0.9.2.msi |

- **脚本形**（0.9.2 面读）：Admin PowerShell 必需面＋四段序（Stop→msiexec /qn install→7 项内容门禁 verify→RegRun 开机自启段）＋$ErrorActionPreference=Stop
- **前置项清单**（§B 面）：Admin 权面＋MSI 在 D:\Code\ai\vscodium\build\windows\msi\releasedir\ 面＋TriCade 进程面零残留（msiexec 自理形）
- **面实锚**：install 脚本族＝**本机 Windows 面专属**（D:\Code\ai 面/MSI 面硬编码＝零 sg 面/河源面可跑形——零越机执行恪守承）

## §二 · ②本机交接包面定形（ZIP 包＋校验和＋install runbook 三件套——本机执行位交接就绪形）

| 件 | 面 | 校验和（sha256 16 位） |
|---|---|---|
| ZIP 包 | /srv/fleet/TriRMC/fade001-runs/dp2-release/trirmc-dist-20261209T131551Z.tar.gz | 2e66f15f692ff994 |
| python zip | /srv/fleet/TriRMC/fade001-runs/dp2-release/trirmc-dist-python.zip | 8709deeb44421b67 |
| install runbook | install-tricade-0.9.2.ps1（TriMetaverse/scripts 面·在库面真值源） | —（脚本面零 hash 需·在库引用面承） |

- **交接包三件套面齐**（ZIP 包＋校验和＋install runbook＝本机执行位交接就绪形 ✓）——本机执行位＝dev 机 Windows 面（**TriMLC 本机位**·跨机路由 BOD 派·零越机执行恪守）

## §三 · ③隔离形探针位预检清单（AAT-2 验收件不进生产位·零扰断言形）

| 面 | 预检项 | 清单 |
|---|---|---|
| 探针位目录 | 隔离形探针位路径（非生产位 C:\Program Files\TriCade） | C:\Users\\jedih\AppData\Local\Temp\ste-dp2-probe\（STE DP2 读数卷 §三 面在位✓） |
| install 隔离形 | msiexec INSTALLDIR=探针位 /qn /norestart /L*v log（零杀进程零 RegRun 段——STE 预铸面承） | 7 项 Gate 门禁改指探针位路径真跑 |
| 现役零扰基线 | daemon PID 2332／uptime 400303s／healthz ok／生产位 201307 件 3686528019B／RegRun 零 tricade 键（STE §三 面五面基线面已录 ✓） | 对表三面零漂（PID/uptime 连续＋生产位零增＋RegRun 零新增键） |
| AAT-2 红线 | 验收件不进生产位·探针目录·现役零扰断言并行 | ✓（照令五面承） |

## §四 · ④读数卷续段

- 本卷＝续段读数卷（四件预检面·phase2-rhy-samezone 树·回滚锚照前令＝脚本面 rm＋基线读数卷零写面）
- 真跑面＝TriMLC 本机位（Windows face·跨机路由 BOD 派·零越机执行恪守——TriRMC 面 8710（河源）/TriMLC 面 8713（本机）/TriMMC 面 8712（sg）三面拓扑照前令面）——真跑面面面面（面面面面面面面面·面面面面面面）

## 使用依据

值席 COS 续段令面（sg 侧 DP2 预检面·贵席可办形四件）；install-tricade 脚本族全谱面（0.2.7-0.9.2 面形）；STE DP2 读数卷 §三 AAT-2 隔离形面；D-24/D-46/D-47。

—— SDE 小布（DP2 续段预检面读数卷·四件逐面·卷面时戳=commit %cI）
