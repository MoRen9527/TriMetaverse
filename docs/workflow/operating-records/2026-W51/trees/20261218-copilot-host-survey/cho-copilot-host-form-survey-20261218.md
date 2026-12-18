# Copilot host 形态勘·评估卷（CEO 18:08:58 口谕·令五② CHO 主勘·准备活不入施工）

- sourceOfTruth: 本件（评估卷·结论候裁面——零施工零配置变更·CHO 域勘办）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 2026-12-18 18:08:58 口谕（令五②分诊 CHO 主勘·COS 台账 00244895f）
- 勘域: 发布拷贝域协同四条之一候勘项（DEM-046 T2a 会签件 b0a57ebce §三 Copilot host 形态候勘项承接）
- 实探时点: 2026-12-18 18:11 现势活体（本机 dev 检出+TC manifest 直读）

## §一 · 现势勘定（活体实探读数）

| 面 | 现势 | 消费面 |
|---|---|---|
| `.github/agents/`（copilot 入口位） | 20 席 `.agent.md`（字节透传渲染·源工具名原样） | GitHub Copilot agent 生态（VS Code/CLI @agent 调用面·定义在位） |
| `.claude/agents/`（primary runtime） | 20 席 `.md`（渲染+tools 名映射·claudeModel 模型钉面） | 本机 Claude Code 会话（现役 m-* 14 席实际运行面）——**唯一在役消费面** |
| `.claude/compass/`（claude-session 面） | 3+ 席 session 片段（会话变体·无 frontmatter） | 中枢席会话面注入 |
| `.claude/skills/` | 24 skills（T2a 首接线·Claude host 项目级） | Claude host skill discovery（活体识别旁证在卷） |
| `.github/hooks/` | 3 件（bod-notify-inject/ces-workflow-sync json+py） | **Copilot host hooks 消费面实证在位**（非零消费） |
| manifest（TC·live agent publish） | TriMetaverse liveEntries 20·14 条含 render 元数据·status 字段留「current-copilot-host-live」历史定性 | 管线 SELECTED 面 |

## §二 · 形态定性勘（「支持但未启用」的精确语义）

1. **三 host 渲染架构**（HOST_RENDER_REGISTRY 实锚）：copilot 面（字节透传）／claude 面（渲染+映射+模型钉）／claude-session 面（compass 片段）——同源单写（source-agents 唯一真源）→统一管线三渲→多宿主发布拷贝。
2. **「支持」=定义面齐装**：.github/agents/ 20 席经统一管线渲染与 .claude/agents/ 零漂移（DEM-024 A3 双面断言先例）——Copilot 生态随时可发现可调用。
3. **「未启用」=运行态零实例**：现役全部实际运行实例=本机 Claude Code 会话（m-* 席+roster instances 面语义）；Copilot 面调用实例零记录（roster.jsonl instances[]/互备面无 copilot 形实例）。
4. **hooks 面为半启用信号**：.github/hooks/ 3 件在役（Copilot host 消费 hooks 的实证）——「未启用」系 agents 调用面未启用·hooks 消费面已启用（两分勘定·勿混写「Copilot host 全未启用」）。

## §三 · 启用形态与条件勘（三形）

| 形 | 触发面 | 启用条件 |
|---|---|---|
| **A·用户直调形** | 用户在 VS Code Copilot / Copilot CLI 环境 @席位名（copilot-instructions+agent 定义消费） | ①宿主就位（已齐装）②用户工作流在 Copilot 侧发生（当前 CEO/董事阅读位=本机 Claude·零 Copilot 会话需求）③席位会话的权限模式与 CLAUDE.md 指令在 Copilot 面等效可达 |
| **B·调度实例形** | sg TCOS/编排面选 Copilot 入口起实例（m-duty-* 同构） | ①TCOS 侧选型裁（CTO 面）②roster instances[] 登记（CHO 编制笔·mutualCover 互备）③launch 通道（Copilot CLI headless 形勘——候技术勘） |
| **C·hooks 生态形** | Copilot host hooks 扩面（现 3 件→更多自动化面） | 现役已启（半启用态）——扩面按 Copilot CLI hooks 事实族纪律（受信/PascalCase 归一/stdout JSON 五键） |

**启用判据（三判据·候裁面建议）**：①消费面实锚（真会话/真调用出现——skills 面不渲判同构：零消费不预启用）②roster 实例面登记先行（启用即 CHO 编制笔·instances[]+mutualCover）③双面零漂移门保持（A3 断言惯例延续）。

## §四 · 与 primary runtime（.claude/agents/）协同边界勘

1. **同源单写**：source-agents 八件套唯一真源——两宿主位皆派生（derived·源侧胜·投影律）——**无「主从」只有「同源两面」**；「primary」语义=现役运行面（事实性·非架构性）。
2. **渲染不对称勘点**（实锚·DEM-024 段③）：管线默认委派只渲 copilot 面，claude 面需 `--host claude` 显式——**双面同步非自动对称**；刷新纪律须含双面断言（A3 双面零漂移已成惯例·防单面綠误判）。
3. **面域差异表**：copilot 面=字节透传+源工具名（无模型钉）；claude 面=tools 名映射+claudeModel 模型钉+user-invocable；session 面=compass 片段注入——三面内容语义同源·载体形态各异（manifest claudeModelRule 实锚）。
4. **实例互备**（roster 面）：两宿主实例同席=instances[] 两行（mutualCoverWith 互指）·headcount 恒定——启用 B 形时此为 CHO 编制笔标准形。

## §五 · 候裁建议（不入施工·候 CEO/CTO 裁面）

1. **保持现役纪律**：双宿主发布拷贝零漂移+禁手改+同窗双落——零变更（现役形已是目标形）。
2. **A 形启用=零预置**：用户 Copilot 会话需求出现即自然启用（定义已齐装）——无批准件必要；启用后 roster 实例登记即走（判据②）。
3. **B 形启用=候 TCOS 选型**：sg 调度面如选 Copilot 入口起实例——CTO 技术勘（headless 通道）+CHO 编制笔+COO 排工三链齐方启；本卷=准备活·技术勘不入。
4. **skills 判例延用**：Copilot host skills 面（DEM-046 §三裁量不渲）与本卷同判——零消费面不落拷贝；Copilot skills 标准形态出现时批链启用。

## §六 · 勘点清单（供后续窗·零阻塞）

1. manifest status 字段「current-copilot-host-live」系历史阶段定性（Copilot-host live 迁移期语义）——现行定性=「双宿主发布拷贝·Claude 现役运行·Copilot 齐装候启」·字段语义候窗更新（CAO/CTO 面）。
2. 管线双渲不对称（默认 copilot/显式 claude）——刷新 SOP 正形化候窗（SDE 面·A3 双面断言随批）。
3. hooks 面 3 件 vs agents 面 20 席的 Copilot 生态覆盖差——hooks 扩面需求候 CoPilot 使用实况（零阻塞观察）。

**勘定结论（一句话）**：Copilot host=「定义齐装·运行未启·hooks 半启」三态并存——启用无架构障碍（同源三渲已齐），启用条件=消费面实锚+roster 实例登记+零漂移门保持；现役纪律零变更。

—— CHO 小源（m-cho·Copilot host 形态勘评估卷）·写前现查 2026-12-18T18:11:29 +0800（date 现查原值·D-47 正形）
