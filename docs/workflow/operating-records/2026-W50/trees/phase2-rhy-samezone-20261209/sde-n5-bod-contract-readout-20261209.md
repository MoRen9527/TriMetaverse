# SDE N5 ①注册面读数卷（bod.contract.yaml v3 全过·loadContractV3 实锚）

- sourceOfTruth: 本卷（N5 ①注册面读数·bod.contract.yaml v3 schema 全过实锚）
- syncMode: write-time
- 执行席: SDE 小布；令源=值席 COS N5 开工令（COO 联署成立）
- date 现查: 2026-12-09T15:1xZ（D-47 全程）
- 判定: **bod.contract.yaml v3 schema parse ✓（loadContractV3 零错·agent_id=bod·family=Role）—— contracts/registry/ 面落位——②③面候令**

## §一 · ①注册面读数

| 面 | 读数 |
|---|---|
| bod.contract.yaml | contracts/registry/bod.contract.yaml（v3 正形·loadContractV3 零错 ✓） |
| agent_id | **bod** |
| family | **Role**（v3 enum 合法值·非「board」——COS 先例面照形） |
| identity.role | BODOrchestration（编排席） |
| paths 七件 | soul/agent_body/agent_frontmatter/memory/colleagues/social/session_body 全载 |
| io_contract | inputs(board_instruction)+outputs(dispatch_decision) 结构形全载 |
| decision_rights | approve(OS dispatch/scheduler)·freeze(cron 连败)·escalate(CEO 保留)·forbidden(生产位/DP tag) |
| model 独立配置面 | 零硬编码·env/配置文件双通道（A9-1 验收锚照用） |

## §二 · v3 schema 迭代实录（零猜实锚面）

| 迭代 | 错 | 修 |
|---|---|---|
| 1 | version 1.0.0 unsupported | → 3.0 → 3.1（COS 先例面照形） |
| 2 | family board Invalid enum | → **Role**（v3 enum 合法值·COS 先例面照） |
| 3 | paths.agent_frontmatter Required | → 补 |
| 4 | paths.memory/colleagues/social/session_body Required | → 七件全载 |
| 5 | io_contract Required for Role-family | → 结构形补（inputs+outputs） |
| 6 | io_contract.outputs 零项 | → outputs 一项补 |
| **终** | **loadContractV3 parse 零错** | ✓ |

## §三 · ②③面候令

②spawn/message 走 OS router 接线：TriRMC OS 七件面 capability-router/dispatch-proxy 在位（src/os/ 前勘）——BOD 合同注册后 router 面活体候令。③session-bridge 跨机 resume：os/index.ts 裁面「session-bridge 零导出（留 daemon——Q1 裁）」——跨机 resume 面照 §一C 双事件 AND 门承录面。

## 使用依据

值席 COS N5 开工令（COO 联署成立·TriRMC 首腿同形复制）；CTO 方案卷 v3-final；agent-core loadContractV3 面（R-HY TriRMC node_modules 面·零文件拷贝零硬凑）；COS contract.yaml v3 先例面；TriCompany source-agents 全谱；D-46/D-47。

—— SDE 小布（N5 ①注册面读数卷·卷面时戳=commit %cI）
