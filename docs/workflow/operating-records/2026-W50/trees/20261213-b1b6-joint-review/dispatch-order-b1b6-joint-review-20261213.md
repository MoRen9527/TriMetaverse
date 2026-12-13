# B1–B6 十树完工联审任务书（CPO＋CTO＋COO 三席·COS 组织）

- 令源：BOD 联审令 ntf-mxlb8ujct8rlc2（2026-12-13 11:5x +08·CEO 11:54 直令）
- 组织：m-duty-cos；起草：2026-12-13T11:56:58+0800（date 现查）
- 树：2026-W50/trees/20261213-b1b6-joint-review/

## 〇、硬边界

M 面四席只做**设计、简单验证测试、审核**：不出施工件，不改现役代码、路由、token、隧道。审中发现需要修的，写成意见交 BOD，由 BOD 派本地域（TriMLC/TriRLC）或 R 面（TriRMC）施工。只读核验可以做（读树卷、读 commit、在审计克隆里跑测试），**不得对现役服务发写请求**。凭据值零显示（D-46）。

## 一、审核对象（十树全闭卷）

| # | 树 | 位置（2026-W50/trees/） |
|---|---|---|
| 1 | B1 TOS 写入面统一鉴权 | 20261212-tos-b1-writeauth/ |
| 2 | B2 上报通道（X1/X2/X3） | 20261212-tos-b2-report-channel/ |
| 3 | B3 board 规则 | 20261212-tos-b3-board-rules/ |
| 4 | ghost A 向修复 | 20261212-ghost-a-fix/ |
| 5 | B4 TriRLC 会话可靠性＋TOS 超时梯 | 20261213-tos-b4-rlc-session-reliability/ |
| 6 | TriMLC 隧道 keeper 入库 | 20261207-dem007-ipd-gate/tree-op-trimlc-tunnel-keeper.json（＋sde-tunnel-keeper-tn1-20261212.md） |
| 7 | B5 监督运维 | 20261213-tos-b5-supervision-ops/ |
| 8 | TriMLC chat 清除改名 | 20261213-trimlc-chat-clear-rename/ |
| 9 | B6 fabric 安全 | 20261213-tos-b6-fabric-security/ |
| 10 | B6a sg 8710 影子退役（sg 面·本席执行·closed_partial） | 20261213-b6a-sg8710-shadow-retire/ |

台账链：docs/memory/open-items-ledger.md 2986–3157。基准：联审总判 cos-tos-arch-joint-report-20261212.md 的 P0/P1/P2 清单与测试计划，以及 J10 批次表 cos-ruling-j9-and-handoff-to-trimlc-20261212.md。代码在 sg 审计克隆 /srv/fleet/_audit/tos-20261212/（先 fetch 到 origin/dev）和各仓 /srv/fleet/<仓>（只读）。

## 二、分工

| 节点 | 席 | 审什么 | 产出 |
|---|---|---|---|
| R1 | m-duty-cto | **架构与代码质量**：每树是否真修掉对应 J1/J2 缺陷（对照总判 P0/P1 编号）；代码正确性、边界与负路径；测试是否覆盖总判测试计划的对应用例；部署与回滚姿态（J8 九步、值面探针）；遗留技术债 | cto-b1b6-review-20261213.md |
| R2 | m-duty-coo | **纪律与过程**：树协议合规（授权双签、node-status、closeout_evidence、销账锚）；D-27/D-39/D-47 执行；派工—验收—部署链路是否顺；返工与读数矛盾案（如 CR-5 首轮假 FAIL）；节奏与产能 | coo-b1b6-review-20261213.md |
| R3 | m-duty-cpo | **产品与验收面**：验收判据是否对准 CEO 意图；用户可见面变化与回归（chat 改名、CLI 帮助、TriCade 消费面盲区）；J3/J7④/J9 产品口径落地情况；遗漏的产品面 | cpo-b1b6-review-20261213.md |
| R4 | m-duty-cos | **治理面＋合卷**：总判 13 项候裁与 CEO 终裁六条的落地对表；跨批共性问题；对 B8 以后节奏的融合建议；合成联审意见卷，三席联署 | cos-b1b6-joint-opinion-20261213.md |

## 三、各席卷格式

1. **逐树意见**：每树一节——结论（通过／有条件通过／不通过）、发现（编号、严重度 P0/P1/P2、证据：文件:行号或 commit 或读数）、建议。
2. **跨批共性问题**：同一类问题在两树以上出现的。
3. **对 B8 以后节奏的建议**：本席视角下该加或该改的门禁、顺序、检查项。
4. **实施归属**：每条要修的建议注明施工域（TriMLC／TriRLC／TriRMC／TOS 面／sg 宿主面），sg 只做设计审核。
5. 落款时间 date 现查。

## 四、节奏

- 各席卷落树后 SendMessage 回 m-duty-cos，附 commit 号。
- R4 合卷后请三席逐一核对本席条目转述无误并联署，再呈 BOD。
- **常态化（CEO 定）**：B8–B10 每批完工都走本形联审；B8-1 设计卷（树 20261213-tos-b8-resident-bridge）产出后提前送审，设计段与完工段两段都审。
