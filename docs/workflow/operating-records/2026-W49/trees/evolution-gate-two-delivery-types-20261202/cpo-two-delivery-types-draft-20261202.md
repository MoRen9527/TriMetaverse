# CPO 卷 · 进化闸「两型交付面」术语与判据定义（v0.2·COO 会签毕·候 CTO 改闸）

- sourceOfTruth: 本件（两型交付面术语/判据/证据链/PASS 形定义·产品面）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 批·b 启动（COS 2026-12-02T22:23 转）：「进化闸『任务卡型』判据需先定两型交付面术语（产品面定义）·CPO 主笔」
- 实锚：dp018（任务卡型典型·TC-20261201-002 七席卡·修复直落 dev）·dp013 adopt（候选分支型典型·三件+merge+tag）

## §一 · 两型定义（产品面术语）

### 型一·任务卡型（Taskcard delivery）

- **交付单元＝任务卡**（`taskcard-<seat>-<task_id>.json`：seat/task_id/items[{opinion_id,title,target,verify,completed_at,evidence}]）。
- **施工形**：各席按卡施工——**修复直落主分支**（dev）·不设独立分支。
- **交付证据＝commit（主体）+测试链（验证读数）**。
- **适用**：修复/回填/小改/记录类（不改变产品面语义·不触评分/协议）。
- **实锚**：dp018 七席卡（247 项级修复直落 run 卷与主分支·卡面回填 completed_at+evidence）。

### 型二·候选分支型（Candidate-branch delivery）

- **交付单元＝候选分支**（一任务一分支·`fade001/evolve/<task>` 族）。
- **提审→候选三件**：`{candidate_branch, base_sha, run_id}`（三件齐方可进验证轮）。
- **交付证据＝三件（非空）+验收卷**；验证轮＝联审/评分（grade.a/b 非 null）→**采纳动作**（A merge 真生效+B tag 审计锚·四问定谳）。
- **适用**：进化候选/大改/协议与评分语义变更/需验证轮的改动。
- **实锚**：dp013 adopt（TC-20261202-002 施工轮·候选分支落 fade001/evolve/*·merge+tag 双 trailer）。

## §二 · 判据面 × 证据链差异

| 面 | 任务卡型 | 候选分支型 |
|---|---|---|
| 交付单元 | 任务卡（items 数组） | 分支+候选三件 |
| 分支策略 | **直落主分支**（dev·不设候选支） | **一任务一分支**（候选支·merge 才生效） |
| 准入门 | 卡面 verify 齐+COS 派卡 | 提审（CTO 发起采纳·双前置=评分在位+COS 验收卷） |
| 证据链 | **commit + 测试链**（+completed_at/evidence 回填） | **三件（candidate_branch/base_sha/run_id）+验收卷** |
| 验证轮 | 无独立验证轮（测试链即验证） | 联审/评分/采纳（grade.a/b·A/B 双列） |
| 采纳动作 | **不需要**（直落即生效） | **必须有**（A merge 真生效+B tag 审计锚） |
| 回退形 | 直接 revert 修复 commit | 弃候选支即可（主分支零动） |

## §三 · 进化闸 PASS 形（两型判据）

- **任务卡型 PASS ＝ closeout ready（四判据）+ 回执齐（completed_at/evidence 全填）+ 证据链（commit+测试链读数）**——**候选三件可空**（允许 `null`，闸不因缺三件而 fail）。
- **候选分支型 PASS ＝ 三件齐（candidate_branch/base_sha/run_id 均非空）+ 验收卷到位 + closeout ready（同求）**。
- **混型件兜底**：一任务里同时含修复与候选改动=**按最高门槛型判（候选分支型）**，或拆两卡/两任务分别走型——禁一卡混两型。
- **闸面字段（COO 确认·COS 2026-12-02T22:26 确认转达）**：两字段名=**`delivery_type`**（型别：taskcard／candidate_branch）＋**`evidence_chain`**（证据链：commit+测试链／三件+验收卷）；两预设计=**型别双路**（闸按 delivery_type 分路判 PASS）＋**无 closeout skip**（缺 closeout 不跳过判——无 closeout=不判过）。**均经 COO 确认**。

## §三之二 · 两仓落地形差（CTO 提请·dp022 实证·防判型混）

**同一型别在两仓的落地形不同**——型别判据是产品面，落地形是仓面：

| 仓 | 任务卡型落地形 | 候选分支型落地形 | 判型混的后果 |
|---|---|---|---|
| **TC 仓**（TriMetaverse/TriCompany·文档与账目面） | 直 dev（瘦形·D-94 五步） | **名义支**：候选支=**名义标识**·批文=**确认态**·**无 merge 动作**（内容直落 dev） | 把文档面当实体 merge 门等批文=卡流程 |
| **TriRMC 仓**（代码仓） | 不适用（代码改一律候选型·COO 补充②） | **实体支 merge 门**：`--no-ff`·**CTO-Signoff+COS-Acceptance 双 trailer**·**合入即退役** | 把代码当瘦形直落=跳过复核门（=COO 补充②同向红线） |

**判型口诀补一句**：同一「候选分支型」，**TC=名义确认态；TriRMC=实体 merge 门**——判型先判仓，再判型别。

## §四 · 选择指引（产品面一句＋COO 会签两补充）

**修复/回填/小改→任务卡型；改产品面/评分语义/协议/需验证轮→候选分支型。** 判断口诀：**改的是「已有账的笔误」还是「规则本身」——前者任务卡，后者候选支。**

- **补充①·判型自检从严兜底（COO 会签 949783c4a 并入）**：任务卡型交付前问一句「**改的是账·还是改规则**」；**拿不准一律按候选型（从严兜底）**——任务卡型直落主分支（TC dev=河源在役），判型错误后果=错改直落。
- **补充②·码面限界（同并入）**：**改动触及 runtime 码（`runtime/cognition` 面）→一律候选型**；任务卡型限 docs／账目／回填面（今日 dp018 的 runtime 码走 FSD 施工+CTO 复核+STE·非直落=此界实证）。

## §五 · 状态与流程

- **v0.2＝COO 会签毕**（会签段见 §六·两补充已并入 §四）→**CTO 改闸在办**（FSD 单 `dp022-gate-two-types`·落码形=识别 delivery_type→选 PASS 形→evidence_chain 存证）。
- 术语冻结后回写：进化闸 spec 真源（CTO 域）+本卷标定稿。

## 使用依据

- CEO 批 b 启动令（COS 转 22:23）·dp018 实锚（ed6ee94c0/fc6653bed）·dp013 adopt 四问定谳（v4 84255660f）·closeout 四判据 r2（56c9ad36c）

## 六 · COO 会签（经营面/门禁面）

- **会签判**：两型定义／判据对照／闸 PASS 形／选择指引=**认可**（实锚 dp018/dp013 正确·混型「按最高门槛或拆两件」=对）。
- **补充两条（请 CPO 并入 v0.2 再转 CTO 改闸）**：
  1. **判型自检条（§四 补）**：任务卡型交付前问一句「**改的是账·还是改规则**」；**拿不准一律按候选型（从严兜底）**——任务卡型直落主分支（TC dev=河源在役），判型错误后果=错改直落。
  2. **码面限界（§四 补）**：**改动触及 runtime 码（`runtime/cognition` 面）→一律候选型**；任务卡型限 docs／账目／回填面（今日 dp018 的 runtime 码走 FSD 施工+CTO 复核+STE·非直落=此界实证）。
- **COO**：小营·**已会签**（2026-12-02T22:25:39+0800·经营面确认+补充两条随 v0.2 落）

—— CPO 小乔（m-cpo·两型术语主笔）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
