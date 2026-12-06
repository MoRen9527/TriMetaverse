# 测试用例集 · fe2-5（fe2-4 施工验收面·STE 出品·fe2-3 铸单门引用件）

- sourceOfTruth: 本卷（STE 出品·fe2-3 §三 测试集引用位）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=commit 时戳（零手打）
- 引用源: fe2-1 PRD（8c0a65507）+fe2-2 技术方案（cdd204d47）+fe2-3 任务书（4ae4599fe·§四 验收判据四条）
- 对象: TriRMC 支 **fe2-4-ipd-construction** 顶 8519ab5（984ae8d 施工+本席独立件）

## §一 · 覆盖矩阵（行=fe2-3 §四 验收判据 × 列=CTO 九面适用）

| 行\列 | A2 契约 | A3 数据 | A7 失败回滚 | A8 验数形 | A9 实现序 |
|---|---|---|---|---|---|
| V1 接驳闭环五链 | A2B1-01..02 | | A7B4-01 | A8B8-01 | |
| V2 施工五条落点 | A2B5-01 | A3B8-01 | | | A9B9-01 |
| V3 点火门两态 | A2B6-01 | | A7B5-01..02 | | |
| V4 回归 43/43+182/182 | | | | A8B8-02 | A9B6-01 |

## §二 · 用例清单

| id(=test_id) | source | level | 内容 | gate | evidence |
|---|---|---|---|---|---|
| TC-fe2-A2B1-01 | 方案 R4 | W | bridgeFiveChain 五齐=ok | ①新案族 | FSD 5 案+STE S-fe2-1（7/7 独立件） |
| TC-fe2-A2B1-02 | 方案 R4 | W | 五链逐环缺→missing 具名（5 案）+全缺 5 名 | ①新案族 | STE S-fe2-2/3 |
| TC-fe2-A7B4-01 | 方案 R4 | G | chain_runner 集成：bridgeSig2 组装（advance2_out=proj.ok∧apSeen2）·approval_chain_seen 落 journal（984ae8d 面） | ①新案族 | 部署窗功能探针（候 SDE） |
| TC-fe2-A2B6-01 | 方案 R3 | W | ignitionGate 全证据=放行（base≠head+closeout+CEO 批） | ①新案族 | FSD 案 3+STE S-fe2-4 |
| TC-fe2-A7B5-01 | 方案 R3 | W | 点火门四缺逐案拒（base 空/head 空/base==head/closeout 未 ready/CEO 未批）**同码 ignition_refused_no_change_evidence** | ①新案族 | STE S-fe2-5（5 案逐） |
| TC-fe2-A7B5-02 | 方案 R6 | W | assertSingleJournalSource 双齐 ok／IPD 缺／fade 缺（两向） | ①新案族 | FSD 案 5+STE S-fe2-6/7 |
| TC-fe2-A3B8-01 | 任务书 §一 五条 | G | 五条落点逐条核（cto-11 段序/cos-3 写序/cto-1 双链归一/cto-3 approval/cto-14 三态）——实现面 diff 对表 | ①新案族 | 施工 diff 三件（ipd_bridge 66+chain_runner 12+test 39） |
| TC-fe2-A9B9-01 | 任务书 §二.1 | G | 禁改十段链正身（stage machine 只接不改——diff 零涉 stage machine 件） | ①新案族 | name-status 实证（3 件全 A/M·stage machine 零触） |
| TC-fe2-A8B8-01 | 判据① | E | 接驳真链路端到端（部署窗·stage→fade 五链真信号） | ②既有锚 | 候 SDE 部署窗探针 |
| TC-fe2-A8B8-02 | 判据④ | R | 回归 43/43（IPD 两件）+182/182（fade001 全量） | ③全树基线 | 本席实跑（Ran 43 OK／182/182） |
| TC-fe2-A9B6-01 | fe2-3 §五 | G | 回滚形=git revert（施工支单笔可 revert·候选分支型） | ②既有锚 | 支形实证 |

## §三 · 缺口声明

1. TC-fe2-A7B4-01/A8B8-01（集成/端到端）=**候 SDE 部署窗**（fe2-5 部署面·rebuild+8711/8713? 或 daemon 侧适用面）——assurance 卷届时补读数；
2. 任务书 §一 五条中 cto-11 段序/cos-3 写序/cto-1 双链归一/cto-14 三态=部分由 dp020-B 既有面承载（e524c60 merge 已含 B 组四修）——fe2-4 增量=cto-3 approval_chain_seen 补落+chain_end 信号——**落点归属如实注**（非全五条新施工）；
3. 不覆盖：性能（纯函数零负载）/UI 面（无）。

## §四 · 变更记录

| 日期 | 版本 | 变更 |
|---|---|---|
| 2026-12-06 | v0.1 | 初版（fe2-3 铸单门引用件·fe2-5 面） |

—— STE 小柯（m-ste）·fe2-5 出品
