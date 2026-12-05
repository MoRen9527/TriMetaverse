# IPD stage3-10 · 最小化设计（CPO 产品面段·与 CTO 技术段合卷·目标=最快跑通到 DELIVERY 接 fade-001）

- sourceOfTruth: 本件（stage3-4 对口径＋stage5-10 最小可跑产品面段）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源：CEO（BOD 转）「stage3-4 完善（3=技术方案/评审联审；4=十段链施工接入）；**stage5-10 最小化设计**（每段最小可跑：产物/门/核签/回执三件·最小化非完善化）·目标=最快跑通到 DELIVERY 接 fade-001；接 fade-001 前提=TriCompany-OS 施工和验证完成（OS 六件序在推）」
- 分工：CPO=产品面（本卷 §一/§二/§三）；CTO=技术段（实现形/接点）·合卷后呈 BOD 转 CEO（未批不动码）。

## §一 · stage3-4 对口径（完善·非最小化）

- **S3 DESIGNING**：产物=技术方案（一份·与 PRD 一致）+`docs/engineering/DESIGN.md` 入口；门=①方案存在且九面完整（断言）②与 PRD 一致性机检（CodeGraph 自动）③CTO 核签+架构评审联审（会议室既有形）；回执=方案卷+commit+CTO 签认。
- **S4 CODING**：产物=代码+单测；门=build_assertions 六族绿（现役）＋单测门；**施工接入=十段链实例（chain_runner 不动链·stage machine 段 4 接点=派发任务书→链跑→收口回登记）**；回执=收口三件（brief/checkpoint/artifactCommit）+门读数。

## §二 · stage5-10 最小可跑（每段三件：产物/门/回执·最小化非完善化）

| 段 | 最小产物（一件必要） | 最小门（一断言+一核签） | 最小回执三件 | 复用实锚 |
|---|---|---|---|---|
| S5 VERIFY-INTEGRATION | 测试报告（min：用例执行记录+缺陷清单） | 断言=STE 用例集执行全过／核签=STE | 报告指针+门读数+STE 签 | STE 用例卷（dem028 在办） |
| S6 REDTEAM | 红队扫描报告（min：扫描记录+分级清单） | 断言=扫描执行+critical=0／核签=安全裁判席 | 报告指针+门读数+签 | 对抗探针族 |
| S7 QA | 质量评分报告（min：评分+结论） | 断言=评分≥阈值（默认 80）／核签=QA 席 | 评分卷+门读数+签 | dp022 评分门面 |
| S8 DEPLOYMENT | 部署结果+最小手册 | 断言=部署资产基础校验+验证窗开／核签=SDE | 部署回执+校验读数+签 | SDE 发布链（现役） |
| S9 ASSURANCE | 保障验证报告（min：SLO/告警读数） | 断言=读数齐+阻断=0／核签=SRE 面 | 报告指针+读数+签 | cron 监控族 |
| S10 DELIVERY | 交付包+`delivery-manifest.json` | 断言=全分支过+交付项齐+可审计／销账=BOD（todo 划项） | manifest+门读数+BOD 销账记录 | cos_closeout（现役） |

**最小化纪律**：①每段**只做一件必要产物**（不铺模板全量）②门=一断言+一核签（不叠多重）③回执=三件（产物指针/门读数/签认·journal 一行）④**不做**：段内多工作流并行编排（最小版串行）、模板库、度量面板——候跑通后逐段完善。

## §三 · 目标与前提

- **目标**：最快全链通——S3-4 完善落定后，S5-S10 按最小形串行跑通→DELIVERY→**接 fade-001**（DEM-028 首战即试跑样本）。
- **前提（硬）**：接 fade-001=**TriCompany-OS 施工和验证那套完成**（OS 六件序在推）——OS 未就绪前 S10 之后不点火（fail-closed·与接驳设计 v0.2 一致）。
- **最小化的产品理由**：先证「流程可跑通」（骨架能用），再逐段加肌肉（完善）——避免「完善化拖死全链」。

## §四 · 合卷

- 本卷=CPO 产品面段；**CTO 技术段**（S3-4 落定实现形/stage machine 接点/S5-10 最小实现形）对位后合卷→呈 BOD 转 CEO（未批不动码）。

—— CPO 小乔（m-cpo·产品面段）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
