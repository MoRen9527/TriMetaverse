# CC4 施工卷·三源对账 job+派工前只读校验点（SDE·2026-12-08）

- sourceOfTruth: 本卷（W50/dem007 树 sde-cc4-checkpoint-20261208.md）
- syncMode: write-time
- 树: 20261208-dem030-c2-batch2（deps=CC2 ✓）·SDE 施工
- 节点状态: **CC4 done**（对账 job 拍内在役+校验点负例两案 PASS）→ 四件全毕·CC5 归 COS 执面

## 一、对账 job（一拍双用·拍内段在役）

- **落位**: `liveness-probes.ps1` 追加 CC4 段（TCOS-Liveness-Probes 同拍承载——**对账与五判据同拍零双拍** ✓）
- **三源读数（首跑实锚）**: sg_tmux=**14**（m-duty-* 值席族·sg 面预部署 sg-tmux.sh 抽·session_name 形）/local_sessions=**14**（m-* 命名席·customTitle 抽）/tcos_executors=**0**（TCOS 内存注册面·重启即清+无新注册=如实列）
- **三态列报**: total_seats=28（**两域异族实锚**：m-duty-* 值席族 ≠ m-* 本机命名席族——零交·single×28 如实）/confirmed=0（候 TCOS executor 注册面活后现形）/absent=0
- **落位**: `.fade/os-probes/reconciliation.json`（每拍覆盖·CC4 对账读数接口）

## 二、派工前只读校验点（独立工具件）

- **件**: `TriCompany/scripts/ops/check-seat-dispatchable.ps1`（只读·零写零派·Facts only）
- **数据源**: HY 8710 /internal/v1/agents（河源预部署 hy-agents.sh 抽——server-side token 零出机）
- **规则**: dispatchable =（名在 agents 注册）∧（state ∈ running/active）——resumable/空=not_alive（rc.2 probe bridge_failed 实锚同源）
- **负例自测两案 PASS**：
  - NEG1 `nonexistent-probe-seat` → dispatchable=**False**·reason=**name_not_registered** ✓（「名不在」）
  - NEG2 `r-duty-sde` → dispatchable=**False**·reason=**not_alive**·state=**resumable** ✓（「alive 假=不派提示」）
- **正控如实**: registry 无 running 席（现势全 resumable/idle）——正路径活席候现势
- 消费形=COO 派工面核（CB7 树开工门禁伴生·读数=dispatchable/reason/anchor 三键）

## 三、施工自领（三犯一课·CC2 §五同族深化）

ssh 远端命令串经 PS 双引号=`$(...)`/`#{...}` 被**本机展开/剥形**三犯（401 token 串/tmux 模板/agents 抽）——**根治=远端预部署脚本形**（lp01.sh/sg-tmux.sh/hy-agents.sh 三件·拍面 ssh 单命令读）——教训条「remote -v 显示层≠config」同族泛化：**跨机命令串双层转义面=预部署脚本形唯一正形**（候选 #28 增补面·候 CAO 教训池并档）

## 四、挂账

1. confirmed 态例=候 TCOS executor 注册面活（现势 0 如实）
2. reconciliation 三源域异族（m-duty-* vs m-*）——对账语义=跨域全景列报（CC5 影子窗 COS/COO 对表读）
3. 探针席清理/TS 破面/8710 dist 等承前挂账不变

—— 小布（SDE·m-sde）·卷面时戳锚=git commit 时戳
