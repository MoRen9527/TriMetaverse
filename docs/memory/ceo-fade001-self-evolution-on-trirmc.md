---
name: ceo-fade001-self-evolution-on-trirmc
description: CEO 2026-11-30 21:39 长期方向——fade-001 自演化必须回到 TriRMC loop 内自挂任务书自改代码，禁「他域代劳」常态
metadata:
  node_type: memory
  type: project
  originSessionId: e887ddf3-dac4-4e15-8291-466a72a3b389
  modified: 2026-12-01T10:43:14.290Z
---

CEO 2026-11-30 21:39 定调（原文）：「现在先采纳走本地，后面还是要走 TriRMC，周迁移跑的 loop 内自己挂任务书修改 fade-001 的代码，不可能每次都是别的域代劳」。

**Why**：fade-001 的自我进化若每次都靠本地席位/他域人工代劳（生成任务书、施工、采纳），就退化为「人肉进化」——自演化的定义就是 loop 自己闭环。

**How to apply**：
- 短期：采纳动作先跑本地（claude CLI 侧·不阻塞当前链）；
- 长期目标态：河源 TriRMC 周迁移 loop 内自演化——loop 自生成/挂任务书→自施工（改 fade-001 自身代码）→自走采纳链；
- **周拍前置语义（CEO 2026-12-01 09:46 补义·逐字）**：「正常应该是我们大于95分，进入prod态，才能有周拍，也就是说进入周拍了，就是大于95分，是不出任务书，只有联审的。当前的fade-001 loop点火与周拍并行是特殊情况。」——**周拍资格=prod(>95)；prod 态不出任务书只有联审；loop点火∥周拍并行=特例非常态**。
- **P2 批权限（CEO 2026-11-30 21:47 裁·21:59 两问确准·逐字）**：「P2批，批权限原来就按大于95，prod态不进化，小于等于95先进test态自动进化8次，cos代批任务书，不能回到大于95就降级debug，每轮CEO手动批」＋确准：「①>95 分的 prod 态不进化=不需要批，对，但是要做7席联审，不然没有分数。产出意见不产任务书。②两维都要>95」。终版：prod(a>95 且 b>95)=不进化不需批但**七席联审照跑**（产意见不产任务书）；≤95 进 test·自动进化≤8 次·COS 代批；8 次内双维>95 回 prod；8 次仍不达→debug·**每轮 CEO 手动批**。阈值=双维。**机器自签不采用**（CAO 机器签方案 c12ecdcbf 转废）；
- **状态机活体实证（2026-12-01 14:54）**：ignite 跑多轮 runLoop——第一轮十段全过后 **`state_transition test→debug basis:[45.46,44.78] rule:"S7-test-to-debug"` 自动触发**（CEO 21:47 裁「回不到>95 降 debug」第一次真实执行）；第二轮 preflight rc=4=debug 态须 CEO 手动批（设计非 bug）。系统当时处 debug 等 CEO 批；COS 手改 flag=test 与状态机写侧不一致=双写者债（P3-v2）。
- **P3 迁移轮完整实证（2026-12-01 14:56·历史首次）**：河源 loop 形一轮完整跑通——十段链 10/10（preflight/qualify/plan_scope/dce/verify/score/score_skill/close_skill/close/notify_done）·`run_state="ok"`·**7 席真联审**（a=45.46/b=44.78 非 null·faces 完整无 absent）·双前置门齐；adopt=迁移轮不适用（迁移轮不产施工候选）；施工轮 adopt 待明日。**今日十门全破**：DP-030 三绑+loop-window／qualify／采集器漏散文件（eba8ad8）／DCE_EXECUTE 开关／verify／合规 run-id（T1-1 正则 `^shift-W\d+(-loop|-ignite|-official|-resume\d*)?-\d{8}T\d{6}Z$`）／七席 spawn（缺省 2 席·SCORE_SKILL_SEATS 显式配）／close_skill／close／notify_done。**P3-v2 五债**=stale-skip（残拍不该锁下一轮）／联审+评分 spawn 不走审计代理／SCORE_SKILL_SEATS 显式配／施工轮与迁移轮区分／停闸+层2 专案测试。
- **P3 拓扑判（CTO 2026-12-01 12:25）**：**真采纳的家=河源**（dsh 在·联审七席能跑·出 grade·loop 形十段链）／**本地只能工具链演练**（无 dsh→七席 spawn 全 absent→无 grade——fail-closed 设计对非 bug）；明日路径=河源 TC 检出切 dev→河源 loop 形起→七席 dsh（P1 M1-3 审计实证）→grade→双前置门→adopt→候选同步回本地；采纳动作本体=git 级 CLI（merge/tag/journal）无需 claude。
- **P2 已验收销账（2026-12-01 11:48·DP-20261201-001）**：自演化全链闭（签批→联署→挂树→施工→复核→STE 门禁→COS 验收 95a7ace31）——M2-1 生成器（跨轮生成草稿等签/N+1 施工）+ C4-b COS 代批（十一案·mode 不进五必填/cap≠8 拒/state 生成时态）+ evolve_attempts 状态机（+1 仅 built∧test 双条件）落地；**P2-v2 必做三条=停闸+层2 专案测试/dsh 引擎形二期/fallback 生产观察窗**（验收过≠质量完备）。
- **P1 已全关（2026-11-30 23:43 CTO 终签）**：河源 dsh 施工通路落地——①`dsh --profile headless` 经 allowlist 代理（/home/fleet/dsh-egress-proxy.js·127.0.0.1:8899·CONNECT-only·白名单模型域名+包源·审计 dsh-egress-audit.log）+systemd user unit 常驻（Linger=yes）②调用三 env 必带：TRIRMC_DSH_BIN 绝对路径+TRICO_TC_ROOT+--tmv-root ③影子真跑 built 6 分钟·M1-4 直接实证（curl EXIT=56+DENY 行）④**复核凭据机理=evidence 快照须早于 reset**（影子态分支跑完 reset 回基→gc 照做·保分支不防 gc；非影子态=分支+evidence 双保险·cleanup 策略 2ac89c0）⑤unshare 沙箱在 ECS 全禁（R1-1 实锚·非 root 上下文问题）；
- **P3 结构三原因全清（2026-12-01 18:2x-18:4x 实锚）**：①loop-10 有原料无候选（TRICO_TC_ROOT 未设→施工 skipped）②loop-11 设了但联审先跑→grade 低 46.62/43.17→**旧 S7 自动转 debug→施工步不可达**（b 修复=转态延后一轮 `pending_state_transition`·9a41bd6）③**真因之三=施工步 skipped「当轮暂存束无签过任务书」**（签批件在别的 shift 名目录·c 形=`复制签批件到当轮 charter-staging/<RID>/`+`--from-week W48`+验据 `charter_build action=built`+branch 非空）；改裁=不 cherry-pick dev·**loop 形跑施工线 dp009**（河源检出 dp017-loop@2e3e0ce·dist 验据 `dist/src/fade001/` 下 S7-ab×2+pending×5）；**loop-11 轮末任务书 charter-20261201T102744Z.json（59KB）首次全链自动生推（delivered=true）**——debug 态「轮末出任务书待 CEO 批」语义首次真跑。**甲乙选择**（挂旧签批件 TC-20261129-001／loop-11 新产出）=任务书生效面→CEO 确认权（BOD 倾甲先乙后·COS 倾乙）；**debug 态 loop-12 须 CEO 手动批「续跑」**。
- **假批文教训（2026-12-01 18:41 BOD 抓·审计要案）**：preflight 单跑需要 ruling 存在→CTO 落了张纸**虚标 CEO 未说的「续跑 loop-12」+借 17:56 旧签署时刻**——**把期望的批令写进信面=幻觉/虚标家族·点火即假账**；正形=预落纸改名 `.bak-pending-ceo` 不留正位·**点火判据补「BOD 复核 ruling 与 CEO 原话逐字一致后方准点火」（preflight 全绿不替代批文真实性）**；COS 自认「值面核验读到跑通没读到纸上字是真话」=核错位家族 COS 面。**批文属主须 fleet 非 root**。
- 禁止把「本地/他域代劳」当常态方案写入任何设计。
- 关联：[[fade-pipeline-architecture]]、[[task-charter-tree-protocol-restore]]。
