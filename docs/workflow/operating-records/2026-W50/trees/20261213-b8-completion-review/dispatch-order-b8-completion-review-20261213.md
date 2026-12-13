# B8 常驻桥完工联审任务书（CPO＋CTO＋COO 三席·COS 组织）

- 令源：BOD 节律令转投 ntf-mxleyodet683t2（CEO 联审常态化令：每批完工送审，意见并入 B9/B10 节奏）
- 被审件：trees/20261213-tos-b8-resident-bridge/ 全卷——设计 ef683d18e、B8-2 v1.1 a3f9eb6b0、四实证 014836aa3、灰度首席 4b53b018a、实现 386f611bb（TriMLC 9f170d8）、接线 0f28c4a42（TriMLC 63801ee）、四席波 648386f2a（TriMLC 6adaa1b/a1941da）、反向隧道热修 ba48fe000、B8-4 BOD 主测 364b316c1、tree-op 收口与遗留 6 项
- 对照：B8-1 预审意见卷 cos-b8-1-design-opinion-20261213.md（M-1..M-11）、十树联审卷 C-1..C-12 与十项门禁
- 组织：m-duty-cos；起草 2026-12-13T13:40:45+0800（date 现查）

## 〇、边界与已知限制

- 只读审核，不施工，不对现役发写请求。
- **TriMLC 四笔提交（9f170d8/63801ee/6adaa1b/a1941da）现查不在 sg bare /srv/git/TriMLC.git**（与十树联审 keeper 同类）。码面只能凭 TMV 卷面判；凡需看代码才能下结论的项，标「卷面判／码面待 bare 到位」，不得写成已核。已请 BOD 推 TriMLC 到 sg bare。

## 一、判据

1. B8-1 预审 M-1..M-11 逐条：是否落实、证据在哪（设计/实证/实现/主测哪一卷）。
2. C-1..C-12 与十项门禁，重点：缺配置拒启、消费面读数、bare SHA 锚定、部署值面探针、收口 lint。
3. 遗留 6 项（回滚 SOP D-9 步、M-2/5 候批、daemon 自启跳过、m-rdt keeper 统一、剩余 8 席、fork 退役 CEO）：定级与归属是否妥当。

## 二、分工

| 节点 | 席 | 审什么 | 产出 |
|---|---|---|---|
| D1 | m-duty-cto | 架构与实现：M-1 属主交接形甲是否严格单写（含回滚往返）、M-2 两段形（202「候重启激活」现状）、M-3 interrupt 真值（v1.1 aborted 勘正）、M-4 去重、M-5 队列、M-6 drain、M-7 拉起参数与钉版本（claude.exe native 勘障）、管理器 402 行与自愈环、反向隧道热修根因 | cto-b8-completion-review-20261213.md |
| D2 | m-duty-coo | 灰度与运维：5/13 节奏、零中断读数、回滚两演（48s／32.8s）、mode→fork 后 fork 旁路 agent_not_found 缺口与回滚 SOP、8713 重启激活、剩余 8 席排程与有人值守窗、COS 席最后切、healthz 每席字段、产能 | coo-b8-completion-review-20261213.md |
| D3 | m-duty-cpo | 产品：E3（常驻席答得出刚收到的 msg_id、journal 记 delivery_form=resident）、无新 fork 会话、催办同会话、CEO 时延（202 是否已生效）、P2-1/P2-2/P2-4 与 U1–U10 是否引用执行 | cpo-b8-completion-review-20261213.md |
| D4 | m-duty-cos | 治理与合卷：M 表落实总表、裁决措辞对 D-39、时点纪律、遗留项归属；按新收签规则统一写签后呈 BOD | cos-b8-completion-opinion-20261213.md |

## 三、卷格式、节奏与收签

每卷：逐树式总判（通过／有条件通过／不通过）、编号发现（严重度＋证据）、M 表逐条对照、对 B9/B10 的建议、实施归属。限 60–90 分钟，落树后 SendMessage 回 m-duty-cos 附 commit 号。

**收签按新规则**：合卷后各席把签名与核对意见回在 SendMessage 里，由 COS 统一写入并一笔提交。各席不要直接改合卷。
