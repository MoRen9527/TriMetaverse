# FSD 分件毕报 · DEM-055 批 1 P2.4 thc 执行计划面（执行链接线）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T17:14:00Z（时刻现查·+08=2026-12-24 01:14）
- author: FSD 小全（m-fsd）
- 状态: `READY_FOR_REVIEW`（P2.3 已 APPROVED · P2.4 毕 · P3 读面段接续）

## 一、落码（TriRLC `d81f096`·2 files +139）

- **新 `src/cli/thc-execute.ts`**（执行计划面·纯 plan 函数可测+cli-thc 薄执行层分工）：
  - `planNamedSession`：engine=thc 时——无 -p=foreground-spawn（chat-headless 独立进程·roster seat→agent 映射·spawnSeat 同形）；-p=daemon-deliver（懒拉起经域 daemon 通道·POST /internal/v1/agents/<seat>/message）；席位档无此席=not-wired exit2；**外引擎三值=not-wired exit2**（CTO 裁：实现体候窗·接口位留）
  - `planDomainLaunch`：**trirlc 试点域=daemon-start**（本机域 daemon·thc-resident 14 席档）；其他四域=not-wired exit2（试点期现役 dsh 保持·v3 §三 阶段①零施工显式可测）
- IPD minimal 剪裁如实注：域模式执行体本窗接 trirlc 本机试点形——15 进程全量常驻拉起面（域 daemon 侧席档 ignite 循环）随 B2/SDE 部署批接（工单分工形·资源账 RSS 实测先行 R17）

## 二、自测读数

- 执行计划新测 **6/6**（命名三形+外引擎三值拒+席位档缺拒+域两形）
- check RC=0 · dist 重建毕

## 三、技术债务标记

- cli-thc.ts 薄执行层 spawn/fetch 直跑接线（plan→exec 消费面）随 P3 同窗补（plan 面已定形·执行层是薄壳）。
- 15 进程 RSS 实测（R17 硬约束）随 B2 部署批。

## 四、使用依据

v3 卷 §2.2/§2.4/§三（阶段①零施工）· CTO 外引擎裁（实现体候窗）· 批 1 工单 P2.4 · 现役 spawnSeat argv 形实勘
