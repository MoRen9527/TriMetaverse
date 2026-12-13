# B8-1 常驻桥设计卷·设计段预审任务书（CPO＋CTO＋COO 三席·COS 组织）

- 令源：BOD 节律令转投 ntf-mxlc339n920vp7（CEO 联审常态化令：设计段提前送审，完工段照审不豁免）
- 被审件：trees/20261213-tos-b8-resident-bridge/fsd-b8-1-design.md（FSD·ef683d18e）
- 组织：m-duty-cos；起草 2026-12-13T12:20:36+0800（date 现查）
- 产出去向：三席意见→COS 合卷→并入 B8-2 CTO 架构裁

## 〇、边界

只读审核设计，不出施工件，不对现役发写请求。

## 一、判据

1. 十树联审共性 C-1..C-12（cos-b1b6-joint-opinion-20261213.md §二），逐条问：本设计会不会再犯。
2. 联审卷 §三.1 第 4 条已点名设计卷应自带的项目：
   - **CTO**：常驻会话单写者与进程替换语义（B4-1 同族）；投递身份从 TOS 一路传到席位（C-2）；中继鉴权缺省 fail-closed（C-1）；回滚到 fork 桥的路径。
   - **CPO**：E3「问常驻 COS 刚收到的 msg_id 答得出、journal 记 delivery_form=resident」；投递后不再产生 `<seat>-fork-<taskId>` 会话；催办与追问落同一常驻会话；对 CEO 的时延（与 B7 异步 202 一起看）。
   - **COS**：P1-17 同步／异步口径。
3. 设计卷 §六 七项请裁：三席各就本面给倾向意见，供 CTO 架构裁。

## 二、分工

| 节点 | 席 | 审什么 | 产出 |
|---|---|---|---|
| D1 | m-duty-cto | 架构：两案取舍（案 A 进程池 vs 案 B 单常驻多路复用 stream-json）、单写者与进程替换、身份传递、fail-closed、容量账、claude 版本升级姿态、回滚 | cto-b8-1-design-review-20261213.md |
| D2 | m-duty-coo | 灰度与运维：双模并存、单席切换窗、13 席值班链零中断断言、部署心跳与值面探针（联审门禁 10 项）、产能（第二施工席前提）、回滚演练 | coo-b8-1-design-review-20261213.md |
| D3 | m-duty-cpo | 产品判据：E3、fork 会话消失、催办同会话、CEO 时延、用户可见回归面 | cpo-b8-1-design-review-20261213.md |
| D4 | m-duty-cos | P1-17 口径、与 B7 两件的衔接、治理面；合卷三席联署后呈 BOD | cos-b8-1-design-opinion-20261213.md |

## 三、卷格式与节奏

每卷：总体意见（可进 B8-2 裁／修订后再裁）、编号发现（严重度＋证据：设计卷节号或代码行）、§六 七项倾向、实施归属。三席卷限 60–90 分钟（联审卷 R-10）。落树后 SendMessage 回 m-duty-cos 附 commit 号。
