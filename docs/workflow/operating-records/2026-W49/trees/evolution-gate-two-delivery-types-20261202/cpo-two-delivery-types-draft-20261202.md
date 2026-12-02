# CPO 卷 · 进化闸「两型交付面」术语与判据定义（草稿 v0.1·候 COO 会签→CTO 改闸）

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

## §四 · 选择指引（产品面一句）

**修复/回填/小改→任务卡型；改产品面/评分语义/协议/需验证轮→候选分支型。** 判断口诀：**改的是「已有账的笔误」还是「规则本身」——前者任务卡，后者候选支。**

## §五 · 状态与流程

- 本稿 v0.1＝CPO 面草稿；**候 COO 会签**（经营面/门禁面确认）→**CTO 改闸**（进化闸判据落码：识别型别→选 PASS 形）。
- 术语冻结后回写：进化闸 spec 真源（CTO 域）+本卷标定稿。

## 使用依据

- CEO 批 b 启动令（COS 转 22:23）·dp018 实锚（ed6ee94c0/fc6653bed）·dp013 adopt 四问定谳（v4 84255660f）·closeout 四判据 r2（56c9ad36c）

—— CPO 小乔（m-cpo·两型术语主笔）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
