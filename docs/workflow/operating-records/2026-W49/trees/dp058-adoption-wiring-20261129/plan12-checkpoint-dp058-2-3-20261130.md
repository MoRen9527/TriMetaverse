# DP-058 条 2/3 checkpoint·DP-058-2/3 施工毕（FSD 主刀·notice-161·COO 排队序裁 governs）

- 执行: m-duty-fsd（主刀·值席随行）；施工面=TriRMC dp058-adoption 在检位（条 2/3 双笔 3d6d8f8 推 sg bare ls-remote 对表 ✓）
- 现查: 2026-11-29T18:1xZ 段（D-47）·排队序裁遵行 ✓（条 2/3 全部交付前 DP-003 不进新施工·DP-058-1 至 03 已履面不算越序）
- 技术正身: CTO 勘正 G（三键防错清）+勘正 I 三例+§五补两例

## 一 · 条 2 施工读数（DP-058-2 致败计数清零点）

- 落位: maybeScoreDropRollback 之后·prev_joint_avg 更新处同 try 块（runJointReviewHook 内联审毕段·行号漂后真锚勘定）
- **三键防错清承录**: ADOPT=1∧last_build_adopt===true∧last_build_branch 非空（未回退）——补① skip 形下采纳态无当轮新 built=三键面即纯候选态（防错清机理闭环）；影子态 last_build_adopt=false 不中=当轮 built 不清零
- 面: build_fail_streak 清零+候选字段同步清空释放下轮施工（branch/base/adopt/round/wait_rounds 六件）+writeRunnerState 持久+journal candidate_digested 留痕
- 评分缺席变体: 判定零 grade 依赖（消化=链成功语义·缺席照走）
- 抽函数面: digestCandidateIfReady export（runJointReviewHook 调用点行为零变·白盒直调域）

## 二 · 条 3 施工读数（DP-058-3 新边界用例五例）

| 例 | 面 | 断言 |
| --- | --- | --- |
| ① | 消化清零正例+评分缺席变体 | 全字段清+journal candidate_digested·缺席同形照清 |
| ② | 当轮 built 不清零 | 影子态/ADOPT=1 影子产出三键双不中（fail_streak 保·branch 保） |
| ③ | ADOPT=1 施工步不再 skipped | 施工代理桩·过补①道进施工体（零采纳拒面） |
| ④ | 采纳态候选在→skipped | chain-journal 落 build_step_skipped（reason=candidate_undigested·wait_rounds=1 断言） |
| ⑤ | 消化清零后施工步可再触发 | 候选清=补①道零阻（施工体后行断言） |

## 三 · 门禁读数

- DP-058-3 五例 **5/5 绿**·fade001 全谱 **141/140/1**——fail 1=DP-032 env 档（plan[0] 定谳承录）·**较前只增不减**（136→141 ·+5 全绿）
- 回滚锚: 分支内 revert 3d6d8f8 单笔（F 守·不合 dev/主检出）

## 四 · 链位与残面

- DP-058 条 2/3 交付毕=**DP-003 余项接续解锁面**（排队序裁承面）
- 残面: tsc 预存错族（dp009 面接口缺声明族·前 checkpoint 档承）/消化清零点=抽函数域已闭合（评面 r51 活体终证=活体窗）
- next=plan[2] 验收链（DP-058-1/2/3 三条 verify 材料齐·提交号 948db50+3d6d8f8→CTO 探针复打签认→STE 门禁→COS 验收）

## 五 · 使用依据

任务书条 2/3 面+CTO 勘正 G/I+§五补两例；kickoff 令面（排队序裁·值席卷形三条采认）；DP-058-1 checkpoint（948db50 谱系）；TriRMC 3d6d8f8 diff
