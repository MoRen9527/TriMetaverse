# 派工单·DP-007+008 显式部署机制+pre-receive 签认门——TC-20261130-002 → 本地 SDE（observe 起步）

- sourceOfTruth: 本件（COS 备料面·D-27 交单形·**规则卷 §十 派工单必载项七条逐条核载**〔见附一〕；「做什么」全文以任务书为准·本件不复制正文）
- syncMode: write-time
- lastSyncedAt: 2026-11-30T08:22:55+0800（写前现查·D-47 正形）
- 令链: CEO 2026-11-30 02:53 裁（模式题取案二·董事会 02:53:28 转）→CEO 08:05 定形（照裁①原形·维持裸停形·董事会 08:05:25 转）→COS 取号 DP-20261130-008（台账 1269）→CTO 评估件（TMV b8fd5de2a·三节）→TC-20261130-002 r1–r4（CTO 06:37 技术面冻结·CAO 08:15:48 实签 e9a26ad75·指纹 9a64e8c98bd16236）→COO 08:21:50 联署→本单
- 授权件: 同目录 authorization.json（tree-auth/v1·COS 签发+COO 联署·tree_hash 绑定签批版任务书 blob-sha1:7dedf50b…）

## ① 任务书指针（正文不复制）

- charter-id: **TC-20261130-002**（r4 签批版）·签批版 commit e9a26ad75·content_sha256_16=9a64e8c98bd16236（COS 库内件复算同）
- 登记面锚: docs/workflow/operating-records/2026-W49/charter-staging/dp007-008-explicit-deploy-20261130/TC-20261130-002.json
- **读件先核（起跑前必做·任一不符即停报 m-cos）**: `python runtime/cognition/tree_mount_gate.py <任务书路径>` → 须 ok；`git rev-parse HEAD:<任务书>` 的 blob 与授权件 tree_hash 一致
- 令链留痕件: docs/workflow/operating-records/2026-W49/charter-staging/dp007-008-explicit-deploy-20261130/sources/order-chain-20261130.md；技术锚: CTO 评估件 docs/workflow/operating-records/2026-W49/trees/cto-dp005-007-008-assessment-20261130.md；施工序=任务书 items（DP-008-1 六步／DP-007-1／DP-007-2）

## ② 目标执行域

- 执行席: **本地 SDE（m-sde·responsible）**·accountable=本地 CTO·backup=fsd·responsibility_face=construction（CHO 06:37 确认·CAO 转正认）
- 施工对象: ①TriCompany `scripts/ops/gate/`（步 0 回收入库现役 pre-receive→签认门段+八例自测）②sg 裸仓 `/srv/git/TriCompany.git/hooks/`（部署位·observe 起步）③河源 TriRMC 内部 cron `tricompany-pull`（jobs.json id fba9d2c7·PATCH enabled:false）④SDE 值班手册（显式部署 SOP+拍前核第六件）⑤sg 裸仓 TC `deploy` 记录分支（起点 b2e8b9ba1）
- 施工窗: **非拍窗**（周日 23:50 前后各 2 小时不动钩子与 job）；施工用临时 clone/worktree·本机主检出与 CTO 工作树零触·毕后零残留

## ③ 门禁/毕锚

- **起跑门（三缺不起跑）**: (a) CAO 签批（见①）(b) **COS 授权件**（同目录 authorization.json·scope=m-sde）(c) **COO 联署**（08:21:50·只管施工派工/授权件落发/observe 起步）
- **施工序（依赖序）**: 步 0 回收入库（单独一笔·sha256 全 64 位逐字节对表现役件·先于一切改动）→建 deploy 记录分支→签认门 observe 上线（sg 裸仓·dp007.mode=observe）→停 tricompany-pull（只改 enabled·禁抹 nextRunAtMs·保留 job）→显式部署 SOP 落手册+拍前核第六件入清单与迁周 runbook
- **毕锚**: verify 四项（步 0 回收入库对表／八例自测／验收三条实跑〔dev 推→河源不变；显式部署→对表齐+留痕；无 trailer→observe 记日志〕／job state 与拍前核读数）→读数卷落本树（时点 %cI·卷头标席）→CTO 复核→COS 验收→呈报 BOD
- **不在本件（另令）**: enforce 切换（observe 跑满一周·CTO 裁+CAO 误伤评估+呈报 BOD）／TC dev 冻结解禁／拍链与裁决门改动

## ④ 止损/回滚锚

- 签认门: observe 期零拒推；任何异常=移除签认门段或恢复回收入库前原件备份（sha fb88ef0900fba867…）
- 停 job: `tricompany-pull` 重新 enabled:true（payload 未改则零差）
- 河源 TC 检出: checkout 旧 sha 即时（应急 SOP）；deploy 记录分支回指
- 红线: 不改拍链十段；不动其余 17 job；不部署未经本地签认卷+COS 验收卷的提交；本机主检出零触

## ⑤ 毕报链回址

- m-cos（签发 COS·终验收）——抄 m-coo（总调度）/m-cto（技术 accountable）/bod（转呈·在役机制变更）
- 回报形: 首步回报（环境前置读数+步 0 sha256 全值）→节点读数卷落本树→完工回报（verify 四项读数）→COS 验收卷落树→销账唯 COS 附本树指针

## 附一 · 规则卷 §十 必载项核载（七条全在）

1. 回报通道=树内卷（本机同仓·commit 推送即达；本地 COS 盯树转递）；2. 卷形三条（落点本树·时点 %cI·卷头标席）；3. 状态变更硬规矩（停 job/改 hooks/建 deploy=状态变更·本件由签批链+联署授权·施工内各步读数留痕；**enforce 与冻结解禁不在授权内**）；4. 合并权归属（TC dev 合入冻结例外=本地 CTO 合前一行报 COS）；5. 裁定权限边界（本件只释任务书明写事项）；6. 冻结例外合前报制；7. 值席可读位=docs/execution/cto-duty-instance-discipline-20261130.md（本件本地施工·值席不涉·载之以备）。

## 附二 · 三处定名（COS 06:32 裁）

`deploy`=部署记录分支（不自动拉）／trailer 键 `CTO-Signoff`（DP-007/008 共用）／observe 日志路径 `/var/log/trirmc/dp007.log`=SDE 技术面定（报备）。

—— COS 小贾（m-cos）·写前现查 2026-11-30T08:22:55+0800（D-47 原值）
