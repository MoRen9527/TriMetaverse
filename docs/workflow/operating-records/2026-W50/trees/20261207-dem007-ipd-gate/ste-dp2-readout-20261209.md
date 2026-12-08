# DP2 本机面读数卷 · install 真跑监督+verify 稳定性+隔离形探针位断言（STE·TriMLC 值席位·2026-12-09）

## 元信息头

> 版本: `v1.0.0`（DP2 读数卷终版·verify 短窗终读数已回填 03:16:51+0800 现查）
> version_approved_by: `STE 小柯（本件签发·本机面 DP2 主责）`
> cao_reviewed_by: 待核（DP4 聚合·段门 8→9 CTO 复核面）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate/ste-dp2-readout-20261209.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-09T02:04:15+0800`（现查原值·D-47·AAT-2 基线锚）

- 派工=COS 投递（树 20261209-007-stage8-deployment·COO 拆树 4ee98bb3f·段令 prep e403934d8·派工令=dispatch-order-007-stage8-deployment-20261209.md）。
- 本卷面=**DP2（install 真跑监督+verify 稳定性+隔离形探针位断言）**·照 stage7 QA2 形（只读+探针面）。
- 红线五条照令五：不预触发/隔离形/D-46 值面零出机/D-39 不随迁/风险四族——**AAT-2 红线：验收件不进生产位·探针目录·现役零扰断言并行**。

## §一 · install 真跑监督（隔离形·SUSPENDED 候件）

- **MSI 0.2.10 缺实锚**：`D:\Code\ai\vscodium\build\windows\msi\releasedir\` 目录**空**（TriCade-Bundle-x64-0.2.10.msi 不存在·0.2.7/0.2.8 亦缺——02:0x 现勘）——install 真跑无对象·**SUSPENDED 候件**（CI Release 产物=DP1 窗批后·不预触发红线照守·真触发件候双前置毕）。
- **install 脚本形读数（监督预备面）**：install-tricade-0.2.10.ps1 三段形——①杀进程段（`Get-Process tricade`+node `*trilc*` like 匹配——**现役 8711 daemon PID 2332 命令行含 TriRLC·like 不分大小写会命中**）②msiexec 装 `C:\Program Files\TriCade`（生产位硬编码）③7 项内容门禁+RegRun 开机自启（注册表写=生产位扰动）——**脚本直跑=零扰红线全破·隔离形改造方案预铸**：
  - `msiexec /i <MSI> INSTALLDIR=<探针目录> /qn /norestart /L*v <探针log>`（装位改探针·不杀进程·不跑 RegRun 段）
  - 7 项 Gate 门禁改指探针位路径真跑（内容面同判）
  - 候 MSI 到位即跑（DP1 窗批后 Release 产物回收面）
- **install 挂起性质**：段令设计内候窗项（真触发件候窗批同族·CI 产物缺=触发窗未开实锚）·非本段缺陷。
- **挂期延长注（DP1 衔接·02:14+0800 COS 知会）**：DP1 CI 首跑毕=**Build 红**（sibling 仓 link 面结构性缺·如实录）→artifact upload=skipped→**MSI 候 yml 迭代绿后**（迭代件已派 SDE·sibling checkout 照足→CI 绿→dist/MSI 产物到位）——install 候件挂期延长（MSI 到位时点=yml 迭代绿后·本面挂账行注随候）。verify 1h 窗+AAT-2 基线照跑不受影响。
- **挂期语义更新第二笔（02:34+0800 COS 知会）**：DP0 yml 迭代四轮毕——**CI 管线形面全绿（v5·534728e64·前置链全通）**——Build 红最后一层=**CEO fade001 自演化域在途笔**（TriRMC agent-loop 面 TS2305 族·**禁他域代劳**）——「CI 绿读数」候源面稳后一发即绿。**install 候件挂期语义再延**=源面稳+CI 绿一发后 dist/MSI 产（链形已备零再改）——本面挂账行注随候·零催办（CEO 域在途笔·禁代劳纪律照守）。

## §二 · verify 稳定性测试（短窗快验先行·真跑）

- **形**：verify-trilc-24h.ps1 官方短窗形 `-DurationHours 1 -SampleIntervalMinutes 5`（12 采样·healthz 只读轮询+Log/Report 落 $env:TEMP）——**只读监控零扰合规**（非 s0 形——s0 含卸载重装+杀 service 崩溃恢复测试=零扰红线破·不选）。
- **启动读数**：独立进程 PID 35396（Start-Process pwsh·02:03:16+0800 启动锚）·log=`%TEMP%\ste-dp2-verify1h-20261209-020316.log`。
- **终读数（03:03:21 verify 本体毕·report trilc-24h-20261209-020317.json）**：
  - testId=`w32-2-20261209-020317`·窗=02:03:17→03:03:20+0800（1.0h 整）·**samples 12/12·errors 0·verdict=PASS**
  - 采样面全绿：queue=0·tasks=0·cronFail=0·cronDegraded=false·trimc=connected·reaper=true·hb=true（12 采样零异常）
  - uptime 单调连续：400294s→401496s+（+1202s 窗内·daemon 零重启零停机四连证：389746→397209→400303→401496）
  - 注：pwsh 宿主 PID 35396 本体毕后未退（残留·verify 读数面不受影响——宿主进程面候清·零 daemon 干扰）
- **verify verdict=PASS**（短窗快验先行段毕·24h 长跑形候段令窗续派）。

## §三 · AAT-2 隔离形探针位断言（基线落定·现役零扰）

- **探针目录**：`C:\Users\jedih\AppData\Local\Temp\ste-dp2-probe\`（验收件落位·非生产位）。
- **现役零扰基线（02:04:15+0800 现录·aat2-baseline.json 在探针目录）**：

| 面 | 基线值 |
|---|---|
| daemon PID | 2332（stage6/7 同值未漂三连） |
| daemon uptime | 400303s（连续单调链：389746→397209→400303） |
| healthz ok | true |
| 生产位 C:\Program Files\TriCade | 201307 文件·3686528019 bytes |
| RegRun tricade 键 | **零键**（HKLM Run 无 tricade 值——install 隔离跑后对表零新增判据） |

- **断言形**：install 隔离真跑（候 MSI）毕后对表三面零漂（daemon PID/uptime 连续+生产位文件数/bytes 零增+RegRun 零新增键）——**现役零扰断言=基线已录·对表面备**。

## §四 · DP2 verdict 预汇总（verify 回填后终版）

| 件 | verdict |
|---|---|
| install 真跑监督（隔离形） | **SUSPENDED 候件**（MSI 缺实锚·隔离形方案预铸·CI 窗批后即跑·挂期再延=源面稳+CI 绿一发后产） |
| verify 稳定性短窗快验 | **PASS**（12/12·0 errors·1h 整窗·trimc connected 全绿·uptime 单调零重启） |
| AAT-2 隔离断言 | **基线落定 ✓**（三面基线+对表面备·断言=零漂待隔离跑） |

—— 小柯（STE·m-ste）·DP2 本机面读数卷 v1.0.0 终版·D-47 落款原值 2026-12-09T03:16:51+0800
