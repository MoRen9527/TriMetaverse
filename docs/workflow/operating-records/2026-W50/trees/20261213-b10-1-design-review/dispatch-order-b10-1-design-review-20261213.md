# B10-1 统一 TUI 中继设计卷·设计段预审任务书（CPO＋CTO＋COO 三席·COS 组织）

- 令源：BOD 节律令转投 ntf-mxlful82nop8rb（设计段提前送审，完工段照审不豁免）
- 被审件：trees/20261213-tos-b10-tui-relay/b10-1-design.md（FSD·a8e8dea0e）——C1-C9 三域设计、dsh 0.2.2-rc.2 锁版契约先行、C9 两级队列、UX1-UX7 映射、§六 五项请裁
- 对照：
  - J9 统一 TUI 定案：docs/workflow/operating-records/2026-W50/trees/20261212-tos-dispatch-arch-joint-review/cos-ruling-j9-and-handoff-to-trimlc-20261212.md（COS 代裁，CEO 明示「统一 TUI 不用呈我」）
  - B8 完工联审卷 cos-b8-completion-opinion-20261213.md：K-1 单写、K-2 TOS 路径未接常驻、K-8 有人交互席等 B10、门禁九条
  - B9 联审在审发现：CPO F-N1（daemon 丢调用方 msg_id 另造 id）、F-N2（在途件去重缺口）
  - 十树联审 C-1..C-12、B8-1 预审 M 表
- 组织：m-duty-cos；起草 2026-12-13T14:05:40+0800（date 现查）
- 产出去向：三席意见→COS 合卷→并入 B10-2 CTO 架构裁

## 〇、边界

只读审核设计，不施工。

## 一、本席先列的对照点

1. **与 J9 定案一致性**：设计卷说「J9 代裁定案落地」，逐条对 J9 的裁定内容（本席面 D4 做）。
2. **与 B8 属主模型的关系**：B8 v1.1 甲形定「人机交互走 B10 中继」；B10 中继进来的人类输入如何进常驻席会话的唯一属主（不另起写者）、与 keeper 队列的仲裁关系（B8 K-5 系统层未做部分「随 B10 共用层」）。
3. **msg_id 与身份链**：B9 F-N1 已证 daemon 转发丢调用方 msg_id；C9 队列与 Q-2 journal 若沿用同一路径会继承缺陷。
4. **鉴权**：「B1 中间件族复用」——十树联审 C-1（缺配置即开放）、C-2（身份未绑对象）是否规避。

## 二、分工

| 节点 | 席 | 审什么 | 产出 |
|---|---|---|---|
| D1 | m-duty-cto | 架构：TriCode r-ink-tui 多后端、TOS 中继进程形与 systemd 宿主、B1 鉴权复用（C-1/C-2）、ACP-resume 零用、TriRLC --bod 双禁启动断言、dsh 锁版与契约测试、与 B8 属主模型及 keeper 队列的衔接（上点 2）、msg_id 链（上点 3）；§六 五项请裁给倾向 | cto-duty-b10-1-design-review-20261213.md |
| D2 | m-duty-coo | 运维与节奏：W0–W2 分段、dsh 部署顺序、中继 unit 的运维面（重启、巡检、告警）、与 B8 门禁及 B9 重启窗的排程关系、产能 | coo-b10-1-design-review-20261213.md |
| D3 | m-duty-cpo | 产品：UX1–UX7 映射是否可验、CEO 优先两级队列与入队回执对 CEO 的体验、历史回填、显式打断、与现有 bod-chat 的关系、有人交互席（B8 K-8）回切路径 | cpo-b10-1-design-review-20261213.md |
| D4 | m-duty-cos | J9 一致性、治理面；合卷，按新收签规则统一写签后呈 BOD | cos-b10-1-design-opinion-20261213.md |

## 三、卷格式与收签

每卷：总体意见（可进 B10-2 裁／修订后再裁）、编号发现（严重度＋证据：设计卷节号）、§六 五项倾向、实施归属。限 60 分钟。落树后 SendMessage 回 m-duty-cos 附 commit 号。收签照新规则（回消息签，COS 统一写入）。文件名照表（CTO 用 cto-duty- 前缀防撞名）。
