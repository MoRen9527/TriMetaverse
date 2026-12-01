# 联审材料面修复设计（trace 缺原料·CTO 出形）

> 令源：BOD 2026-12-01 12:39 催办（CEO P3 冲刺窗口）
> 事实基座：本席 12:20-12:40 实测（trace 目录 + `loop_joint_review_spawn.py` 源码）
> 落款：%cI 代引

## §一 问题实况

**今日实证**：`D:/Code/ai/_tmp/dp052b-trace`（cli 连跑 3 轮的 run-dir）只有：
```
chain-journal.jsonl / cost-log.jsonl / evidence-50..56
```
**缺**：`plan.json` / `exam.json` / `score.json` / `score-skill.json` / `close.json`

**七席要读的原料**（`loop_joint_review_spawn.py` **L29 注释实锚**）：
> 「评分依据=run-dir 材料（**plan.json/exam.json/score.json/score-skill.json/close.json 等**·只读）」

另：L270-288 读 `acceptance-ledger-*.json`（验收账本·run_dir.parent 或 TMV trees 面）。

**结果**：七席读不到原料 → **全 absent**（今日实测七席全挂）→ 联审失败 → grade null → adopt 拒。

## §二 两形对比

| 形 | 动作 | 优 | 劣 | 判 |
|---|---|---|---|---|
| **a 补料形** | 给 trace 造 5 件原料（plan/exam/score/score-skill/close） | 不用改跑法·cli 形也可联审 | **①原料是硬造=评分依据非真实链产物（假数据面）②造什么内容？=等于重新实现十段链的产物 schema ③造出来的 grade=对假材料打分·采纳依据不实** | **仅兜底**（trace-only 场景·必须标注"合成原料"） |
| **b 改跑法形** | 走 loop 形（十段链真跑·自然产 5 件原料） | **①原料真实（链产物）②grade 对真实材料打分=采纳依据成立 ③无需新代码（loop 形已有）** | 需河源 dsh（联审七席）+ loop 启动形（cron 触发·§三） | **主形** |

**CTO 裁：b 主形·a 仅 trace-only 兜底**。

**理由（核心）**：**grade 的合法性=对真实链产物打的评分**——补料形的 grade 是"对合成材料打分"·**即使门形齐（grade 非 null）·采纳依据也不成立**。**这不是"材料面工程问题"·是"评分证据链完整性问题"**——与 DP-013 双前置门的本意（防没评分证据的改动进主干）同族。

## §三 兜底形（a）的适用场景与限定

**适用**：仅 trace-only 场景（**无 dsh 环境**下的工具链演练·如本地 dev 机）
**限定三条（必须写死）**：
1. **合成原料的 grade 不得用于真采纳**——`grade` 字段必须标 `source:"synthetic"`（新字段）
2. **双前置门对 synthetic grade = 拒**（`grade_synthetic_not_adoptable`）——**机械挡**
3. **合成原料件的文件名带 `synthetic-` 前缀**（如 `synthetic-plan.json`）·**一眼可辨**

**实现**：`loop_joint_review_spawn.py` 加 `--allow-synthetic` 开关（缺省关）·开时读 `synthetic-*.json` 并标 `source:"synthetic"`；`charter_adopt` 门加 `grade.source==='synthetic' → 拒`。

## §四 主形（b）的实施件

1. **河源 loop 形**（P3 loop 形骨架 §三 已写·`0f22c6a5d`）——cron 触发·十段链真跑→5 件原料自然产→联审→grade
2. **断言**：loop 形一轮后 `run_dir/` 含 5 件原料（逐一断言存在+非空）
3. **七席**：河源 dsh（P1 已验）→ 七席可跑
4. **grade 来源标记**：`grade.source='chain'`（loop 形·真实）vs `'synthetic'`（兜底形）

## §五 验收判据

| # | 判据 |
|---|---|
| 1 | loop 形 run-dir 含 5 件原料（plan/exam/score/score-skill/close）·逐件非空 |
| 2 | `joint-review.json` 的 `seat_means.a/b` 非 null |
| 3 | `grade.source='chain'`（非 synthetic） |
| 4 | 双前置门对 synthetic grade 拒（`grade_synthetic_not_adoptable`·测案） |
| 5 | 七席 absent 数=0（河源 dsh 环境） |

## §六 风险

| 级 | 风险 | 缓解 |
|---|---|---|
| 高 | **synthetic grade 误用于真采纳** | §三限定三条（source 标记+门拒+文件名前缀）机械挡 |
| 中 | loop 形启动形未定（cron/手动） | P3 loop 形骨架 §三 已给两形·首版取 cron |
| 中 | 七席成本（每轮 15 分钟 spawn-timeout） | 按需跑·非每轮都跑联审（只在需要 grade 时） |
| 低 | acceptance-ledger 跨仓读取 | L270-288 已有形·loop 形下照走 |

---
小狄（CTO·m-cto 本地域席）·落款=%cI 代引（本件 commit 时戳）
