# DP-058 回修轮 checkpoint·r7 修形四条一次改到位毕（FSD 主刀·r7 签批 governs）

- 执行: m-duty-fsd（主刀）；施工面=TriRMC dp058-adoption 在检位（回修笔 dc04b43 推 sg bare ls-remote 对表 ✓·3d6d8f8..dc04b43）
- 现查: 2026-11-29T18:5xZ 段（D-47）·读件先核全过（authorization r2 七步+tree_hash f76ae88c 全等·CAO 批门 PASS 23eb15fc·COO 02:47 联署·+72h 在期——值席面承录互证）
- 边界恪守: 只动 round_runner.ts 与两测试文件 ✓（硬边界③）/不合 dp009/不合主干/零触河源 ✓

## 一 · 四条修面读数（一次改到位）

| 条 | r7 修形 | 落位 |
| --- | --- | --- |
| ①往轮判定 | bs.action !== 'built' 可达优先/退用 last_build_round < round_count-1（自增补偿·CTO 补勘正二）——3d6d8f8 漏实现勘正闭合（候选寿命零轮缺陷=r7 勘正链承录） | digestCandidateIfReady 条件段 |
| ②释放/归零拆两件 | 无条件释放五字段置 null（**不以 streak>0 为 digest 之门**——从未致败正常路径不停工·r5 之错勘正）+仅 streak>0 归零（journal streak_cleared=true+from=streak） | digestCandidateIfReady 动作段 |
| ③④journal 形+waiting 取消 | candidate_digested{grade_absent, streak_cleared, from?}——评分缺席过渡期照清 grade_absent 面载；补① journal/build_wait_rounds retired（置 null 释放形·built 面零写入） | 补①道+五清点族+st 接口 |
| 用例面 | 例②重写（当轮 built→false·streak 仍 1·branch 仍在·无 journal——值席 3d6d8f8 假测勘正承录）+例①两变体（streak=0 往轮仍释放 streak_cleared=false/评分缺席 grade_absent=true）+①③④⑤面全形随改 | round_runner.test.ts DP-058-3 段整段 r7 重写 |

## 二 · 门禁读数

- DP-058-3 r7 形白盒 **6/6 绿**（正例+变体 a/b+②重写双形 bsAction 显式/退用+③④⑤）
- fade001 全谱 **142/141/1**——只增不减达成（+1·fail 1=DP-032 env 档 plan[0] 定谳承录）
- 回滚锚: 分支内 revert dc04b43 单笔（边界③硬守·不合 dp009/主干/零触河源）

## 三 · 载体与残面

- rollback_wiring.test.ts=CTO 探针扩例载体位（勘正 D 承面·条 3 五例=判定层级已铸 round_runner 面·runLoop 级扩例=CTO 探针面自铸候打）
- 残面: round_runner tsc 预存 18 错态（前 checkpoint 档承·非施工门）·r51 合入主干任务书=评分在位判加回（r7 承录候排）

## 四 · 使用依据

r7 签批版任务书（TC-20261129-002 r7·tree_hash f76ae88c 绑定）；回修 kickoff 令面（四条一次改到位+边界③硬+值席卷形三条照裁）；authorization r2；TriRMC dc04b43 diff；3d6d8f8 假测勘正链承录
