# CTO 方案卷 · 本机 BOD ↔ TOS board 同步面设计（令 B·候 CEO 批）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/
- syncMode: 落卷即正身·经 COS 呈 CEO 候批
- lastSyncedAt: 2026-12-19T10:01:39Z（date 现查原值整串粘贴）

## 问题定谳（CEO 令原文实勘对表）

CEO 令「实勘下 TOS 上 bod 如果启用，你这有些跟他是不同步的」——BOD 初探已锚：本机 BOD（Claude Code 会话·transcript 本机·台账 TriMetaverse 仓）与 TOS acp-board 席（cordis 载形·连续性载体 TOS 本地 session.v4 档）两会话**零共享**——上下文/会话历史/台账状态各自独立无同步机制。

**技术定性**：两会话引擎不同构（Claude Code vs dsh/cordis·载体面 session.v4≠Claude transcript）——「同步」真义=**状态面共享**而非会话面合并（会话合并=不可行·引擎/载体异构硬约束）。

## 方案：三层状态镜像形（git 仓=同步总线）

| 层 | 载体 | 同步机制 | 成本 |
|---|---|---|---|
| L1 台账/head-state | TriMetaverse+TriCompany 双仓（bod-duty-ledger.md/tree 卷/registry） | git push/pull 即时——**已有机制零新建**（TOS 侧 /srv/fleet 双仓检出已实锚·fleet 属主 pull 纪律照役） | 零增量 |
| L2 会话上下文摘要 | BOD 关键裁决/状态摘要定期落树卷（operating-records 树目录形态·git 承载） | BOD 侧落卷→push→TOS board 侧 fleet pull 读——boot 注入=读 head-state+近期裁决卷指针 | 低（落卷纪律·无 cron） |
| L3 transcript 全量镜像 | 本机 BOD transcript → TOS | **缓行不建**——全量镜像高成本低收益（board 侧消费面=摘要级足够·全量=隐私面+存储面+带宽面三输） | 缓行 |

## 接线形（两侧各自薄改）

- **TOS board 侧（消费端）**：board 席 boot/context 注入段=读 git 同步位（/srv/fleet/TriMetaverse docs/workflow/ 树卷+bod-duty-ledger 尾段）——注入面=摘要级（head-state 三行+近期裁决卷路径指针·非全文喂入——context 预算纪律）。实现面=FSD 主执（board patch/profile 注入段·薄件族）·候 CEO 批后排工。
- **本机 BOD 侧（生产端）**：落卷纪律已有（树卷+台账·D-94 五步形照走）——增量=「TOS board 候读位」注记习惯（落卷时标 board 面消费意图·可选零硬性）。
- **回流面**：TOS board 会话产出（probe 记录/会话要点）→树卷落 TMV（SDE/FSD 施工链已有回流先例·T-B/T-C 毕报即回流形）——零新建。

## 同步语义与边界

- **节奏**=git push/pull 自然节律（无 cron 依赖·无长连通道）——推拉时点差=可接受延迟（状态面非实时面·CEO 令语境=「不同步」指状态断层非实时性）。
- **降级态**=同步断（网络/git 故障）→两会话各自独立运转（=现状形态·零耦合风险·不因同步面引入单点故障）。
- **一致性**=git 仓单真源（双侧读同仓=无分叉·写侧唯一=BOD 落卷/TOS 施工链回流·board 侧只读注入零写面——**写权限单侧化**防双写冲突）。
- **明确不做**：会话面合并/transcript 全量镜像/实时通道（SSE 长连）——三不做=成本收益否决+异构硬约束。

## 与 T4b 窗关系

本方案=L1/L2 状态面（零新通道）——与令 A 投递/寻址 bridge（T4b·令文面已裁 FSD 主执）**分线并行不混**：bridge=指令投递通道（实时单向·令 A）；本方案=状态镜像总线（异步双向·git 承载）。两线汇合点=board 席 boot 注入段（候令 A 施工毕后接线形统一勘）。

## 施工预算（候批后）

- TOS board 注入段=薄件族（FSD·半日级·含 probe 验证）·BOD 侧=零改（落卷纪律已有）·L3 缓行零预算。
- 总预算=半日级内·回滚=注入段摘除即净（board profile patch rollback 形照薄层①）。

## 使用依据

- CEO 17:59:32 两令（COS 路由 18:00:56）
- BOD 初探零共享实锚（§面 COS 转达）
- T-B/T-C 毕报回流先例+薄层①patch 正形（80ad57e）+v3 机理勘正（bb97ba2）
