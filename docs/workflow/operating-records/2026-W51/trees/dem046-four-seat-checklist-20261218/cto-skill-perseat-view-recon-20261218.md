# CTO 勘形卷·skill per-seat 视图过滤（CEO 09:25:53 质询触发·DEM-034 族扩展候勘）

- 触发: CEO 质询「转发的中枢装什么 skill」·T2a astryx 宿主级落位副作用（BOD 被动可见零使用）——真缺口=DEM-034 工具视图过滤已批·skill 面未跟上
- 勘形: CTO 小狄·2026-12-18 09:28:58 +0800（date 现查 2026-12-18T01:28:58Z）
- 活性定性: **立制候勘·批前零动工**（本卷=勘形材料·无任何落位变更动作）
- 实锚: 本拍三面直勘（宿主级/用户级/plugins 面/席位 agent 面·读数在卷）

## 零·落位现势实锚（本拍直勘）

- **宿主级**（TriMetaverse/.claude/skills/）=TriSkill 25 族（tri-ask/tri-code-review/tri-d-lookup 等）——cwd 在宿主仓的全席会话可见
- **用户级**（~/.claude/skills/）=**astryx（T2a 装位）**+test——跨项目跨席全会话可见（**BOD 被动可见根因=用户级落位**）
- plugins 基建在（~/.claude/plugins: config/store/repos/marketplaces）·astryx command=npm 全局位（/c/nvm4w/nodejs/astryx）
- 席位 agent 面=.claude/agents/*.md（tools 字段=DEM-034 工具过滤位）

## 一·问①技术形勘（发现机制+过滤位三候选）

**CC skill 发现机制实锚**: 双层扫（用户级 ~/.claude/skills+项目级 <cwd>/.claude/skills）·会话 boot 全量注入 available-skills 清单·**无原生 per-seat 过滤字段**（tools 有·skills 无）。

**过滤位三候选**：

- **形 A·落位分层（推荐骨架·零代码）**: skill 按可见域落位——席级 skill→席位会话 cwd 的 .claude/skills（TriCompany source-agents 发布管线随席发布·目录即硬边界）；共通横切 skill→宿主级保留；全局工具（astryx 族）→用户级评估降级（宿主级或席级·按消费面裁量）。落位=硬过滤（cwd 外即不可见）。
- **形 B·disable-model-invocation 缺省（配套形）**: frontmatter 形禁自动触发（tri-d-lookup 先例 7821943 已用）——发现面仍可见（软约束·不解 BOD 被动可见）——作配套不独立。
- **形 C·plugin per-seat install（候评形）**: marketplace 按席装（基建已在）——安装面复杂度高·每席独立 install 状态管理成本——中窗评估不首推。

## 二·问②DEM-034 同构度勘

**不同构**——工具过滤=agent 定义层 tools 字段（CC 原生声明位·静态声明过滤）；skill 无对等字段——skill 过滤=落位层解（目录即边界）。

**可复用面=发布管线非过滤机制**: DEM-034 工具矩阵的 source-agents 发布链可扩 skill 落位列（同一管线双列：工具矩阵+skill 落位矩阵·随席发布）——机制不同构·管线同构。

## 三·问③边界案例

1. **BOD 零可见**: BOD cwd=宿主仓根→宿主级+用户级双层全可见。零可见正形=两候选：a) BOD 会话位迁独立目录（无 .claude/skills·cwd 唯一硬控位——CEO/BOD 面裁量·不在本卷）b) 用户级 astryx 降级+宿主级收敛席级（波及 25 族发布形·成本高）。**候 a 形**（落位不动·位迁）。
2. **席间共通 skill（tri-ask/tri-d-lookup/tri-weekly-shift 横切族）**: 目录分域=复制漂移代价——**豁免形推荐**：横切族宿主级保留+全员可见=设计内豁免（横切性质·全员可见即正确态）。
3. **registry 席（非人格席）**: Read/Glob/Edit 限工具席·skill 可见零执行面——低风险豁免注。
4. **BOD 被动可见零使用实态**: 使用面零（质询实锚）——风险=误触发（形 B 禁自动触发兜底）+信息面噪声（形 A 落位根治）。

## 四·推荐组合（候批形）

**形 A 落位分层为骨架+形 B 配套**：①席级 skill 发布管线扩列（source-agents 同链·DEM-034 管线复用）②横切族宿主级豁免注③astryx 用户级降级评估（消费面=设计/前端段席·候裁）④BOD 零可见=候位迁形（CEO 面）⑤批前零动工——批后施工面另走排工。

## 使用依据

- 本拍三面直勘（宿主级/用户级/plugins/agents 读数在卷）
- DEM-034 工具视图过滤（已批先例·管线复用参照）
- tri-d-lookup disable-model-invocation 先例（TriSkill 7821943）
