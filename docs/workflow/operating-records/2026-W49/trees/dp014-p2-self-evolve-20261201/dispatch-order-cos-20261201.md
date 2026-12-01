# 派工单·DP-20261201-001 P2 自演化（TC-20261201-001 r1.9）→ 本地 FSD

- sourceOfTruth: 本件；正文以任务书为准
- syncMode: write-time
- lastSyncedAt: 2026-12-01T09:56:51+0800（写前现查·D-47 正形）
- 令链: CEO 12-01 09:39「P2 任务书催一下进度」（BOD 09:39:50 转）+上游 CEO 11-30 21:47「P2批」/21:59 两答/12-01 09:46 补义→COS 起草 r1–r1.9（3 分钟推链）→CTO 09:42:47 预核→四字段齐（CHO/CFO/CPO）→CAO 09:55:35 实签 **97bf49bd9**（指纹 f19f0aab217fe13f）→COO 09:56:28 联署→本单
- 授权件: 同目录 authorization.json

## ① 任务书指针
charter-id **TC-20261201-001**（r1.9·inline/simple·签批版 97bf49bd9）；登记面 docs/workflow/operating-records/2026-W49/charter-staging/dp014-p2-self-evolve-20261201/TC-20261201-001.json
读件先核: tree_mount_gate（须 ok）+blob 对 tree_hash

## ② 执行域
- accountable=本地 CTO（设计定形与复核·CEO 档位令「CTO 只复核」）·responsible=**本地 FSD**（items 1-4 owner 全 fsd）·backup=本地 SDE
- 四 items：evolve_attempts 状态机+EXIT 双维／COS 代批机制（五字段双层双门）／C4-b 实施（charter_sign.py 条件分支·九案+L2-1）／M2-1 最小实现（生成器 py ~200 行+接入+六断言）

## ③ 门禁（缺一不起工）
(a) CAO 签批 97bf49bd9 (b) COS 授权件 (c) COO 联署 09:56:28 (d) 施工前只读核现状锚
**越序说明（如实）**：C4-b=**BOD 09:40 直派**（非本派工链）——FSD 请报其形态（准备/探针 vs 真施工）；若真施工已开工=先于签批联署·按 DP-058 先例记档不阻链。

## ④ 关键 AC（全文见任务书·此处只列硬门）
- evolve_attempts≥8 且仍≤95→debug（新规则先于 FUSE·两计数分离）；EXIT_GATE 双维口径
- COS 代批五字段+层 2 三判 fail-closed；batch_no 双写一真源；停闸独立件
- C4-b：cap 非 8 拒／batch_no 越界拒／state 非 test 拒／mode 缺失零变更；九案+L2-1 全过
- 七席联审每轮 1 件产意见不产任务书；COS 代批≠代 CAO 形检
- 周拍资格=prod>95（CEO 09:46）；loop 自挂=test 态轮次活动（CTO 09:52）；当前并行=过渡特例
- D-86 批权对齐（本件=实现既有条款非新授权）

## ⑤ 边界
不含 P3 自采纳／不改 CAO 批门老路径（C4-b 纯新增分支）／不含部署面

—— COS 小贾（m-cos·DS 轨）·写前现查 2026-12-01T09:56:51+0800
