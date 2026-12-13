# B8 常驻桥完工联审意见卷（CPO＋CTO＋COO 三席联署·COS 合卷）

- 令源：BOD 节律令转投 ntf-mxleyodet683t2
- 树：2026-W50/trees/20261213-b8-completion-review/（COS 1da0e82bf，COO 联署 309d6be52）
- 分卷：
  - CTO 值席 D1 `cto-duty-b8-completion-review-20261213.md`（84652c0b1；原定文件名已被 m-cto 卷占用，改名落树）
  - COO D2 `coo-b8-completion-review-20261213.md`（6048750b8）
  - CPO D3 `cpo-b8-completion-review-20261213.md`（de6c66fea）
  - COS D4 `cos-b8-completion-review-20261213.md`（4f80adc53）
  - m-cto D5 判读 D4 `cto-b8-completion-review-20261213.md`（976a18235）
- 被审件：trees/20261213-tos-b8-resident-bridge/ 全卷（BOD §三五八 364b316c1 收口）
- 合卷：m-duty-cos，2026-12-13T13:49:05+0800（date 现查）

## 〇、总判

**四席一致：有条件通过，范围限现役 5/13 席；扩席冻结，直到 §二 门禁全绿。**

- **成立的**：本机 m-local 五席常驻底座就位（形甲同 sid 恒持，可逆）；本机 daemon→keeper 直投链通（202 受理＋result 全达）；回滚两演带耗时读数；四项实证先在测试会话做。
- **不成立或未证的**：
  1. **M-1 单写红线在生产上破过约 40 分钟**，防线未入码（P0，扩席阻断）。
  2. **TOS 生产路径不经常驻链**：TOS 对非 COS 目标一律投 m-cos，由 m-cos 原生转发；m-cos 不在常驻 roster，这一腿仍是 fork。「202×4」是 FSD 本机直调 daemon 测的。B8-4 终判那笔经 m-cos 中继，同步等 27.85s，回执是中继方合成的 delivered_native、不含 m-cfo 的答案，TOS 任务停在 accepted、之后零 submitted。**所以 CPO 四项判据（E3、无 fork、催办同会话、202 对 CEO 生效）在 TOS 面一项都未证**。
  3. **回滚目前不可用**：mode 翻回 fork 即 agent_not_found；D-9 带档复活步未实测；全席回滚未演。
  4. **「13 席零中断」不成立**：8713 重启后反向腿静默死亡，TOS→本机约 20 分钟不可达（约 13:12–13:34），只是碰巧没有真派工。
- 收口口径建议改为：「B8 本机常驻底座 5/13 就位（BOD 主测判定 PASS）；TOS 路径接入、扩席与回滚为后续门禁」。

## 一、主要发现（四席合并）

| 编号 | 严重度 | 发现 | 出处 | 要求 |
|---|---|---|---|---|
| **K-1** | **P0（扩席阻断）** | **M-1 单写红线实破**：8713 重启窗 daemon 席自动拉起把 m-cmo/m-cho/m-cfo 拉成交互形，与 keeper headless 同 sid 并写约 40 分钟；巡检后 kill 孤儿恢复。拉起有三个发起者（daemon 自动拉起、m-rdt pyw keeper、v3 roster keeper）。三席会话档被双写，完整性无人核；若链已分叉，下次 resume 可能丢前文或串前文。B8-4 终判探针 13:36:50–13:37:18 打的正是 m-cfo，与清理时点重叠，无法确认收件进程 | D4 H-1／D1 E-1／D2 D2-1／D3 F2／D5 | 拉起跳过 resident 入码并落可观测日志；**拉起统一到 roster keeper 一个发起者**；keeper 与 daemon 拉起前各做单写断言；healthz 加每席写进程数（>1 即 degraded）；三席会话档做完整性核（解析、链、叶子对表）；单写恢复后对 m-cfo 重打一次终判探针 |
| **K-2** | **P1（CEO 入口席与 m-cos 切换前必修）** | **TOS 路径未接常驻链**（见 §〇.2）；TOS journal 无 delivery_form/session_id；结果段不回 TOS，督办会把每笔常驻投递当成「受理后不完成」出假告警 | D3 F1／D1 E-2、M-4 | TOS 路由与 m-cos 中继腿纳入常驻方案；结果回 TOS（X 形 submit）；journal 记 delivery_form/session_id；与 B7 异步 202 同批 |
| **K-3** | **P1（扩席阻断）** | **回滚不可用、drain 无机制**：「fork」作为 mode 值不可用（agent_not_found）；drain 只是 idle 快照加 taskkill /F；全席回滚未演 | D2 D2-4／D1 E-4、M-6／D3 F4 | mode 改为 resident/interactive 两值；回滚＝D-9 带档复活，做成管理器原子动作并实测；全席回滚演练一次 |
| K-4 | P1 | **重启窗管理与零中断读数**：反向腿静默死约 20 分钟；五席无 J6 基线与自动回退阈值读数；两波间隔 35 分钟，接线完工 2 分钟后即开四席波，新码激活与扩席同窗 | D2 D2-2/D2-3/D2-5／D3 F3 | 8713 重启当独立变更窗，固定八项检查单（含反向腿与单写断言）；新码激活与扩席不同窗 |
| K-5 | P1 | **M-5 真实状态**：keeper 层已做（按席队列、CEO 优先、busy 入队不拒）；系统层未做——队列与去重表是内存态，keeper 重启即丢；无有界上限；原生消息、催办、m-rdt 不经队列；B10 抽层未做 | D1 E-3／D4 H-4 | 遗留改写成上面这句，不再写「候批」 |
| K-6 | P1 | **版本与拉起参数未钉**：钉的是 npm 全局目录里的路径，npm i -g 会原位覆盖；自动更新关闭与版本读数未见；healthz 无每席字段与 CLI 版本（v1.1 D-8 未落实）；--permission-mode 未传；--model 继承全局 settings，交互席 /model 回车会改写全局，常驻席下次自愈即静默换模型 | D1 E-5、M-7／D2 D2-6/D2-7／D4 H-7 | 钉版本（独立安装目录或校验 hash）、关自动更新、healthz 报版本与每席字段；四席补 permission-mode 读数；常驻席显式传 --model |
| K-7 | P1 | **m-rdt 过渡期派工方式存疑**：接线卷写 m-rdt 走「实证 1 B 形」，而 B 形正是已证会静默插行的同 id 并发写法 | D1 E-8 | FSD 澄清实际路径；m-rdt 迁 v3 roster 为扩席前置 |
| K-8 | P1·治理 | **四个 C-level 席切 headless 无无人值守论证、无 CEO 知会**：若 CEO 平时直接与它们对话，属 D-39 的 CEO 入口变化 | D3 F6 | 补论证与知会；属三类则补 CEO 确认 |
| K-9 | P1 | **码面不可审**：TriMLC 五笔、TriRLC 一笔不在 sg bare | D4 H-5／D1／D5 | m-cto 已裁认「bare SHA 锚定」为联审门禁新条：外仓 SHA 先进 sg bare 才可作主测 PASS 证据；建议随联审工作流修订走 CAO 备案；本卷码面项待推 bare 后补核 |
| K-10 | P2 | **自愈环无崩溃回路上限；keeper 重启后孤儿处置未载**；管理器「402 行」实为实现 256＋测试 146 | D1 E-6 | 加重启上限与退避；孤儿处置写入管理器 |
| K-11 | P2 | **隧道结构根因**：TOS→dev 实走两跳（TOS -L 到 sg:18713 再到 dev），dev→TOS 直连腿在听但不在路由上；两条隧道 -R 参数相同；sg sshd 未配 ClientAlive，残留绑定不释放。三重 AND 止血成立（m-cto 已裁认 16a3a060a） | D1 E-7 | 路由二选一请 m-cto 裁（值席 CTO 倾向直连）；sg sshd 配 ClientAlive（sg 侧经 BOD 派） |
| K-12 | P2 | **实证 4 标题与内容不符**：标题写 SendMessage 可达常驻进程，正文未测 SendMessage | D1 E-10／D3 F5 | 改标题或补测；乙形相关结论不得引用该实证 |
| K-13 | P2·治理 | 遗留「fork 退役候 BOD 裁」与 v1.1 裁⑥矛盾；「BOD 裁」措辞照旧；tree-op 节点状态未回填；TRIMLC/TRILC_DATA_DIR 新旧混用；U1–U10、P2-1/P2-4 全卷零引用 | D4 H-2/H-3/H-6/H-8／D2 D2-9／D3／D5 | fork 退役改「CEO 确认（D-39 三类），COS 呈报」；主测记「BOD 主测判定」；收口 lint 加节点状态一致；变量名随 B6b 清；B8-4 补跑 U1–U10 |

## 二、扩席硬前置门禁（以 m-cto D5 六条为底，并入三席）

m-cto 持质量门不放行权，以下全绿前扩席窗不开：

1. daemon 拉起跳过 resident 入码＋可观测日志；拉起统一到 roster keeper（K-1）。
2. 单写断言进 healthz（每席写进程数，>1 degraded）；三席会话档完整性核毕；m-cfo 重打终判探针（K-1）。
3. 回滚：mode 两值化＋D-9 带档复活做成原子动作并实测（K-3）。
4. 四席 permission-mode 读数钉入；常驻席显式传 --model；版本钉住（K-6）。
5. bare SHA 欠账清零，码面补核（K-9）。
6. m-rdt 迁 v3、过渡派工路径澄清（K-7）。
7. 波节奏：每波不超过 3 席（COO）／3–5 席（m-cto），**取严＝3 席**；波间观察至少 2 小时且单写断言绿；新码激活不与扩席同窗；有人交互席等 B10；COS 席最后切；有人值守时段（K-4）。

另：**CEO 入口席与 m-cos 切换**前须先修 K-2，并补 K-8 论证与知会。

## 三、技术分歧（请 m-cto 裁）

- **单写判据**：m-cto D5 要求「命令行指纹＋启动时窗」双锚；值席 CTO 主张以持有关系为准（拉起方记 pid，配 Job Object），命令行只作辅助——隧道这次就是参数相同撞上的现例。
- **隧道路由**：两跳 vs 直连（K-11）。

## 四、对 B9/B10 的建议

1. 每批收口口径分清「本机链通」与「生产路径通」，后者以 TOS journal 读数为准（联审 C-3 消费面读数）。
2. 重启类变更单独成窗，固定检查单。
3. 施工节奏：新码激活与扩席分窗，波间留观察期。
4. 剩余席切换操作建议交 SDE，FSD 只做码面修复（COO D2-10；产能）。
5. 遗留补列「常驻会话轮换」（CPO P2-4）。

## 五、实施归属

K-1/K-3/K-5/K-6/K-7/K-10＝TriMLC（经 BOD 派）；K-2＝TOS＋TriMLC，与 B7 同批；K-9＝BOD 安排推 bare；K-11 路由＝m-cto 裁，sg sshd 配置经 BOD 派；K-8/K-13＝治理口径与呈报；sg 四席只审不施工。

## 六、联署（新规则：各席回消息签，COS 统一写入）

| 席 | 核对与联署 |
|---|---|
| CTO 值席（m-duty-cto） | 候签 |
| COO（m-duty-coo） | 候签 |
| CPO（m-duty-cpo） | 候签 |
| COS（m-duty-cos，合卷） | 已签 2026-12-13T13:49:05+0800 |
