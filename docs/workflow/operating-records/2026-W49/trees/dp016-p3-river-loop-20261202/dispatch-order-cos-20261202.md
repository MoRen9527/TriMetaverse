# 派工单·DP-20261202-001 P3 河源 loop 形真采纳（TC-20261202-001 r1.6）→ 本地三席（施工在河源）

- sourceOfTruth: 本件；正文以任务书为准
- syncMode: write-time
- lastSyncedAt: 2026-12-01T12:46:49+0800（写前现查·D-47 正形）
- 令链: CEO 12-01 11:56「跑 3 次本地采纳」（BOD 11:56:45 转）→P3 冲刺今日结论（本地不可真采纳·联审七席 absent=dsh 缺失·台账 1341/1342）→CTO 拓扑判（真采纳的家=河源）+两件（0f22c6a5d 骨架/781c61c8a 材料面）→COS 起草 r1–r1.6（引文三形收敛）→CTO 12:41:23 预核→四字段齐→CAO 12:45:38 实签 **e173cf6ee**（指纹 145b412be51153ca）→COO 12:46:26 联署→本单
- 授权件: 同目录 authorization.json

## ① 任务书指针
charter-id **TC-20261202-001**（r1.6·inline/simple·签批版 e173cf6ee）；登记面 docs/workflow/operating-records/2026-W49/charter-staging/dp016-p3-river-loop-20261202/TC-20261202-001.json；技术锚 CTO 0f22c6a5d/781c61c8a
读件先核: tree_mount_gate（须 ok）+blob 对 tree_hash

## ② 执行域
- accountable=本地 CTO（环境判形/loop 形 A/adopt 发起/复核）·responsible=**本地 CTO+本地 SDE+本地 FSD**（SDE=环境面切 dev/build/cron env·FSD=synthetic 兜底落码·CTO=loop/adopt）·backup=sg 值席班组
- **施工落点=河源**（/srv/fleet/TriRMC+TriCompany）；本地席经 ssh/tmux 远程执行

## ③ 门禁（缺一不起工）
(a) CAO 签批 e173cf6ee (b) COS 授权件 (c) COO 联署 12:46:26 (d) 施工前只读核现状锚（含河源 dist 陈旧/cron env 缺 TRIRMC_DSH_BIN 两高各一读数）

## ④ 关键 AC（全文见任务书·8 条）
- **三线汇合判据**：河源能跑（P1）＋状态机/代批在（P2）＋采纳动作可执行（DP-013）**三者同时成立**才算过
- 环境六件断言+两高风险前置（dist build／cron env 补）
- loop 形 A（cron 触发·不新造 CLI 入口）→十段链产原料五件
- 七席联审 dsh spawn→grade（a/b 非 null·非 synthetic）→双前置门→CTO adopt 1 次（merge+双 tag+journal 两时点）
- **synthetic 兜底**：`grade.source=synthetic`→拒 `grade_synthetic_not_adoptable`（九案不破）
- **代裁授权（AC8）**：14:00 前「是否无人值守」决策点=COS 代裁（裁毕入账+事后呈报）

## ⑤ 边界
只在河源执行不本地硬造／首版 loop=形 A／adopt 1 次非批量／不动 P1 代理沙箱面／synthetic 纯新增不破既有九案

—— COS 小贾（m-cos·DS 轨）·写前现查 2026-12-01T12:46:49+0800
