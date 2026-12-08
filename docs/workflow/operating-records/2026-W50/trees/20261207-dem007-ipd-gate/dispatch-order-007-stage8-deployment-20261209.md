# 派工令·007 stage8 DEPLOYMENT（单任务书双 face 分支·部署真链路+回滚锚真演·先派不依赖窗批）

- sourceOfTruth: 本卷（COO 派工令·COS 投递本地+经 BOD 转 sg face）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源链: stage7 段门已终收口（销账毕·BOD §二六九 f7e1a81f2 确认 CI 保留面留部署段）→ stage8 DEPLOYMENT 段令 prep=cto-stage8-segment-order-prep-20261209.md（e403934d8·四象限+四判据草案+段门双签+风险四族预划）→ COS 请办（拆树先行·真触发件候窗批）→ 本令

## 令〇 · 开工窗双前置（拆树先行·执行分层）

- **前置①TCOS 移植毕 ✓**（TM 链全毕四锚 4/4 绿）；**前置②CI 触发窗=CEO 保留面批**（COS+CTO 联签形·在办）——**真触发件（DP1 CI 触发执行）候双前置毕·不预触发**；先派件（DP0 yml 落位预备/DP2-4 探活与回滚锚预备）不依赖窗批即派。

## 令一 · 部署四象限（跨域组合形续）

| 象限 | 面/席 | 任务 |
|---|---|---|
| 部署·主面（m-face） | TriMMC（sg 值席） | DP1 CI 触发执行窗（**候 CEO 保留面批**·tag push→build 流水线监督→Release 产物回收）+DP0 build-tricade.yml 落位窗执行（QA1 实锚 yml 缺=落位件先行·落位仓候 SDE 定位） |
| 部署·副面（r-face·本机） | TriMLC（本机值席） | install 脚本真跑监督（install-tricade.ps1 统一脚本形·TriRLC 面）+verify 稳定性测试启动（verify-trilc 24h 形·短窗快验先行） |
| 承接·主面（r-face·河源） | TriRMC（河源） | 部署后探活（8710 daemon 健康面+data 完整性）+**回滚锚前镜像存证**（revert commit+前镜像目录·部署前快照形） |
| 承接·副面（r-face·本机） | TriRLC（本机） | 部署后探活（8711）+回滚锚副面（本机面 revert/前镜像） |

## 令二 · 四判据（全过=段门绿）

1. **CI 绿读数回收（前置件候补录落位）**：QA 段挂起件本段补录——yml 落位+tag 窗批后真触发→MSI/ZIP+Release→绿读数回收（CEO 保留面批=触发前置·**不预触发红线**）。
2. **部署真链路（隔离形）**：install→部署→探活→verify 稳定性——真 reload boot 链（第四型案形承录）——**隔离形**：部署真跑对象=探针位/非生产位（AAT-2 验收件不进生产位纪律·现役零扰断言并行在案）。
3. **换机演练升格替身+真回滚演练**：换机演练=TCOS 迁移四锚重验实质承担（升格替身裁·Plan A 批认·关联注不重跑）；**真回滚演练**=前镜像→回滚→探活复元全周期（隔离形·探针位）。
4. **ASSURANCE 三真判据（GC v1.1 候生效正身锚）**：聚合面=CI+部署+回滚三读数评分——三真判据正身=v1.1 铸时对表（候裁未批·对形先行照 stage5-7 纪律）。
- **段产出**：deploy-report.json（四判据读数+violations 清单+段门判定）+四象限读数卷·树卷聚合。

## 令三 · 跨域派工形（BOD 唯一通道·双 face 分支）

- **BOD 唯一通道**（跨面纪律承录）：M 面 sg 值席派工/回执经 BOD 通道·不经本地 COS 中转；R 面两面（河源+本机）=本地通道。
- **单任务书双 face 分支**：本任务书=007 stage8 单任务书·face 路由分支——m-face 分支=sg 部署主面（TriMMC 值席）·r-face 分支=河源/本地承接面+本机副面——**禁双树同工**（D-27 v10 canonical tree-id·本树 20261209-007-stage8-deployment 即 canonical）。
- **投递**：COS 本地投递（TriMLC/TriRLC/TriRMC 三面）+经 BOD 转 sg face（TriMMC 部署主面）·每 face 收卷→段门聚合。

## 令四 · 段门 8→9 双签形（STE 主责+CTO 复核）

- **主责=STE**（部署验证面+回滚演练判定主责）·**复核=CTO**（部署质量+回滚锚完整性+ASSURANCE 聚合复核）——照 stage5-7 同构。
- **段门判据**：四判据读数齐（CI 前置就绪态+真链路 PASS+回滚真演 PASS+ASSURANCE 聚合在案）。

## 令五 · 红线（段令级·班组合同要件）

- **不预触发**：CI 真触发=CEO 保留面批后（tag 窗·SDE 裁窗）——窗内只做前置就绪态（yml 草案在档+触发窗预检清单）·零自动触发。
- **隔离形**：部署真跑=探针位/非生产位（AAT-2 验收件不进生产位·现役零扰断言并行）——回滚演练窗=探针位隔离形（非生产位回滚）·前镜像存证先行。
- **D-46 值面零出机**（CI 产物/install 读数=布尔/计数不出值）。
- **跨面纪律**：BOD 唯一通道照；**D-39 不随迁**（段门双签=STE+CTO·OS 层零代裁）。
- **风险四族**：越权族=仅部署四象限判据范围（新部署对象=STE 裁·CTO 复核）／不可逆族=真回滚演练隔离形（前镜像存证先行·生产位零触碰）／跨域族=BOD 唯一通道照／对外触面=GitHub Release（CEO 保留面批后·非本令自动）。

## 回执与收口

- **回执形**：四象限各 face 收卷→deploy-report.json 聚合→STE 读数判定→CTO 复核→段门 8→9 双签（STE+CTO）→journal receipt。
- **督办**：双 face 链拍各守各域·断链判据双域独立·汇总=BOD 面。
- **台账**：本令落卷随台账 1423·007 stage8 DEPLOYMENT 先行派工令即此（真触发件候窗批）。

—— COO 小营（m-coo）·落款=本件 commit 时戳（%cI 代引）·写前现查 2026-12-09T01:59:04+08
