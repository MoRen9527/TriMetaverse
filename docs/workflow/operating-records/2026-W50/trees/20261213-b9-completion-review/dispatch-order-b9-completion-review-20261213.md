# B9 P2 收尾完工联审任务书（CPO＋CTO＋COO 三席·COS 组织）

- 令源：BOD 节律令转投 ntf-mxlfn447uligfx（BOD §三五九 f75ce3803 PASS）
- 被审件：trees/20261213-tos-b9-p2-closeout/——分诊卷 b9-p2-triage-20261213.md、b9-1/2/3 三 brief（587849dd8）、STE 门禁卷 briefs/ste-b9-4.md（9e7a0a0e8）、tree-op 收口
- 码锚：TriMLC 4ced109（**已在 sg bare**，13:47:28）；TriRLC b581152、TC ec9334b（**现查都不在 sg bare**：TriRLC bare 顶仍是 53fdcac，TriCompany bare 查无 ec9334b）
- 对照：TOS 架构联审总判卷 cos-tos-arch-joint-report-20261212.md §一 P2×14；B8 完工联审卷（扩席冻结、门禁九条）
- 组织：m-duty-cos；起草 2026-12-13T13:59:59+0800（date 现查）

## 〇、边界

只读审核，不施工。TriRLC/TC 码面项标「卷面判／码面待 bare 到位」。

## 一、本席先看到的点（请相关席核）

1. **B9-1/2/3 三件同一时刻完工**：13:43:30 派、13:48:40 三件同报 done，TriMLC 4ced109 提交于 13:47:28。五分钟三件码面（含 O7/O8/O9 与 B7 字段）——请 CTO 看码面质量与测试是否覆盖新逻辑（STE 的 10/10 是哪 10 个）。
2. **B9-2 改的是 keeper**（seat-resident-keeper.ts、resident-dispatch.ts），正是 B8 联审 K-1（单写）、K-10（孤儿处置）要改的同一文件；且「候重启窗合排」未激活。两批改动要在同一重启窗里一起验，不能各验各的。
3. **分诊口径**：F4「去重已拦前置＝异内容冲突面闭合」——去重按 msg_id 返原回执，同 msg_id 异内容是否报冲突，这是两件事（CPO/CTO 判）。F10 只有码面、活体候主测；A2、F5 缩面「候 CTO 定形」——这两处 CTO 本次请直接定。
4. **tree-op 节点状态又为空**（B8 联审 H-6/K-13 同件，第二次）。

## 二、分工

| 节点 | 席 | 审什么 | 产出 |
|---|---|---|---|
| D1 | m-duty-cto | 码面：4ced109（O7 坏文件备份拒载、O8 journal 轮转与严格读、O9 阈值拒启与优雅关闭、B7 latency/cache 字段）；与 B8 K-1/K-10 同文件的衔接；b581152 卷面判；**A2、F5 两处缩面直接定形**；另：B8 联审 K-9 欠账——TriMLC 五笔已进 bare，请顺带补核 B8 码面 | cto-duty-b9-completion-review-20261213.md |
| D2 | m-duty-coo | 运维与节奏：未激活改动的重启窗合排（与 B8 门禁同窗）、轮转参数是否合理、分诊四分类与归属（R10/A4 候 B8、B3/B6 归 CFO 窗）、余项排期 | coo-b9-completion-review-20261213.md |
| D3 | m-duty-cpo | 产品：F4 口径（去重≠冲突检测）、B7 冷热分报是否到消费面（谁读 latency_ms/cache_state）、A11 词条分装是否对使用者可用 | cpo-b9-completion-review-20261213.md |
| D4 | m-duty-cos | 治理与合卷；按新收签规则统一写签后呈 BOD | cos-b9-completion-opinion-20261213.md |

## 三、卷格式与收签

本批小，限 45–60 分钟。每卷：总判、编号发现（严重度＋证据）、实施归属。落树后 SendMessage 回 m-duty-cos 附 commit 号。**收签照新规则**：合卷后回消息签，由 COS 统一写入，各席不直接改合卷。文件名照表，勿与 dev 侧同名卷撞名（CTO 用 cto-duty- 前缀）。
