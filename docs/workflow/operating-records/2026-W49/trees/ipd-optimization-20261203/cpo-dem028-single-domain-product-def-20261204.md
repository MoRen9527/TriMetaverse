# 小型 DEM-028（TriRMC 单域版 OS）·产品面定义（CPO·候 CTO 技术面施工量合评）

- sourceOfTruth: 本件（单域版范围/验收/与全量 OS 关系·产品面）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 2026-12-04 10:4x（BOD 转）：解冻·TriRMC 先按 DEM-028 三 step 单域实现·TriMMC 施工·本地不参与

## §一 · 范围（单域版=三 step 收窄到 TriRMC 一域）

| 件 | 内容 | 单域版形 |
|---|---|---|
| OS 抽离 | `TriRMC/src/orchestration/` 七件（1550 行）抽为**独立 OS 服务**（可独立进程/独立端口） | 单机内双进程（OS:新端口·daemon:8710 保留）——先不跨机 |
| daemon 降本地域 | TriRMC daemon 降级为「**本地域执行端**」：接受 OS 下发配置（注册/心跳/任务接发/快照校验） | 配置下沉三件套（版本/快照/校验和·不齐拒用+告警） |
| 驱动 dsh | executor=**dsh 供应商单选**（本域 dsh·驱动 trilc-executor 现役语义） | 矩阵单格：R-本地域×dsh（其余格候后续） |

**不在范围（单域版）**：跨机部署/k8s 弹性/多供应商（claude code·codex cli）/其他三域改造/外部用户入口。

## §二 · 验收（产品面六件）

1. **OS 抽离成立**：OS 服务独立起停（daemon 停→OS 仍在；OS 停→daemon 本域自治照跑=「断网照动」）。
2. **配置下沉闭环**：OS 改配置→版本/快照/校验和下沉→daemon 校验和过→按新配置运行（重连对账）。
3. **dsh 驱动通**：OS 派任务→daemon 接→dsh 执行→回执到 OS（executor 单格全链通）。
4. **审计链**：node-status/段账在 OS 侧可读（执行明细不丢）。
5. **回归不破**：TriRMC 现役职能（十段链/fade-001/树协议）全绿（基线对比门）。
6. **跨域施工实证**：全程 TriMMC 席组远程施工（本地不参与）——施工过程本身即「脑手分离」活证。

## §三 · 与未来全量 OS 的关系（产品面）

- **单域版=OS 的一域试点（Step2 的单机预演）**——接口/协议按全量形设计（HTTP API/注册/快照三件套），只是部署面收窄到单机双进程；**未来全量＝同一 OS 横向加域**（协议不变·部署变宽）——防单域版做成本地特化（返工源）。
- 演进位：单域版验完 → TriMMC/TriMLC/TriRLC 逐域接入（每域=注册新执行端）→ k8s 双层弹性（Step3）。

## §四 · IPD 首战映射（练手验证）

- **本单走 IPD 全程**：DISCOVERY（本件+CEO 令=上游输入）→INTELLIGENCE（PRD：本件升 PRD-F008 族·单域版）→DESIGNING（CTO 技术方案+施工量）→CODING（TriMMC 施工·fade-008 十段实例）→VERIFY（STE）→REDTEAM/QA→DEPLOYMENT（TriRMC 域）→ASSURANCE→DELIVERY——**每段门=IPD 联合卷定形门**（练手即验证流程）。

—— CPO 小乔（m-cpo·单域版产品面定义）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
