# TriMLC chat 清除＋TriRLC chat 改名 CTO 技术评估卷（可删清单·波及面·施工步骤·2026-12-13）

## 元信息头

> 版本: v1.0.0（BOD 双段施工令 CEO 09:39 直令·清除前置评估·与 CPO 产品面联署形·只读勘验）
> version_approved_by: CTO 小狄（本件签发·技术评估位·CPO 产品面联署候签）
> cao_reviewed_by: 待核（m-cos 调度回执）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261213-trimlc-chat-clear-rename/cto-chat-clear-rename-assessment-20261213.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: 2026-12-13T01:42:16Z（现查原值 / 本地 09:42:16+08）

## §一 · 勘域与重大差异如实注

- 勘域=TriMLC 仓 chat 命令面清除评估＋TriRLC chat CLI 改名波及面（第二段·参数语义全不变照令）——本卷=技术勘定面·CPO 产品面联署（清除=产品功能下线决策）随卷走。
- **重大差异如实注（请托设想 vs 实情）**：请托「依赖 TriCode r-ink-tui 共享包不动」——实勘 **TriMLC src/ 全域零 r-ink-tui import**（grep 实锚零命中）——TriMLC chat TUI=**本地 src/tui/ 独立实现树（35 文件 ts/tsx）**·非共享包消费形——r-ink-tui 约束自动满足（无涉·TriCode 仓共享包面不动照令）——**清除主体面=src/tui/ 全目录·显著大于「注册/入口」设想**。

## §二 · TriMLC 清除范围清单（第一段）

### 可删面（代码主体）

| # | 面 | 勘定 |
|---|---|---|
| 1 | src/tui/ 全目录（35 文件） | chat TUI 本体实现树（app/components/design-system/fork/hooks/ink/render/termio/utils·含 tech-design.md/test-report 历史档）——主体清除面 |
| 2 | cli.ts cmdChat 函数体（L455-约540） | chat 入口实现（healthz 检查/自动起 daemon/stale kill/TUI 调用链） |
| 3 | cli.ts case 'chat' 分发（L1379-1381） | 命令分发分支 |
| 4 | cli.ts 帮助行（L40 chat 行·L58 --agent 行） | 帮助文本 |

### 衔接边清面（清边不删文件）

| # | 面 | 处置形 |
|---|---|---|
| 5 | cli.ts init 衔接文本（L542-563·L740） | init 流程本体**保留**——chat fallback 出口/提示行改形（删行或改指向文案）——init-*.ts 五文件的 chat 字样=衔接文本非实现·**文件不删**·行级清边 |
| 6 | package.json tui 专属 deps 候勘 | ink 系依赖（@alcalzone/ansi-tokenize/bidi-js/cli-boxes/chalk/auto-bind 等）——施工时逐键勘消费面（daemon 侧共用者保留·tui 专属者随清） |

### 候细勘面（施工时定·非本卷死判）

| # | 面 | 候勘点 |
|---|---|---|
| 7 | config/key-cache.ts | L71-72 TTL 24h chat 降级逻辑——key-cache 若 chat 专属=随清·若 daemon 通用=保留（施工时按 import 谱细勘） |

## §三 · 不可删面（候选 BOD 裁·技术面意见）

1. **company-state.json entry=trilc-chat（数据面）**：公司状态数据文件——entry 值=历史数据——**不随代码清除**（数据面·重建流程兼容性候 CPO 面判：entry 值若被重建流程引用=改值随第二段勘定·本卷技术面=不触数据）。
2. **docs/registry/code-state.md chat 历史记载**：历史叙事冻结（truth-record-amendment-policy）——只加清除注记不删史。
3. **r-ink-tui 共享包（TriCode 仓）**：TriMLC 零消费实锚下本就无涉——照令不动。

## §四 · TriRLC chat 改名波及面（第二段·trilc→trirlc CLI 注册名对齐·参数语义全不变）

| # | 面 | 勘定 |
|---|---|---|
| 1 | cli.ts 帮助行（L40 trilc chat→trirlc chat·L57-58 参数行） | 帮助文本改 |
| 2 | **M4.5 常驻接线面（L129 注释+接线代码）** | **现役面实锚**（M4.5 CEO 令 2026-12-12 02:33·R 本地域接线面 trirlc chat 常驻）——改名不触接线语义·注释/文档 trilc 字样随改 |
| 3 | cli/chat-headless.ts | 文件名不动·import 路径不动（cmdChat 接线 L504/282 形照旧）·仅 CLI 注册名变 |
| 4 | docs 三文件（code-state/company-state/product-state） | 文档面 trilc chat 字样→trirlc chat（历史记载照 §三.2 冻结形·只改现役指引面） |
| 5 | init 衔接文本（L639-674 族） | 同 TriMLC §二.5 形——行级清改 |
| 6 | scripts/引用面 | 扫描零命中候施工复核（bin 注册形/package.json bin 键——CLI 名注册位改形主面） |

## §五 · 施工步骤拟＋门禁形

**第一段（TriMLC 清除）**：
1. 分支作业（清前基线 tag/commit 锚）→ src/tui/ 删→cli.ts 四处清+衔接边清→deps 逐键勘清→build（tsc 零错）+**快照回归**（daemon healthz/cron status/company init 流程冒烟=chat 移除后 init 独立可达实证）→TriMLC dev commit。
2. 门禁形=**构建绿+快照回归全绿+chat 面零残留 grep 断言**（src 全域 chat 命令面零命中·衔接文本有意保留者豁免清单随卷）。

**第二段（TriRLC 改名）**：
1. cli.ts 注册名/帮助改+M4.5 注释随改+docs 现役指引面改（历史档冻结形）→build+快照回归（trirlc chat --help 呈新名+M4.5 常驻链冒烟=接线面零波及实证+参数语义回归案）→TriRLC dev commit。
2. 门禁形=**构建绿+trirlc chat 帮助呈新名+M4.5 接线冒烟绿+参数用法回归案全绿**。

**联署与生效形**：本卷=CPO 产品面联署候签（清除=产品功能下线）→BOD 候裁面（不可删面 §三.1 数据面处置）→批后第一段施工→第二段另令。

## §六 · 风险注

- src/tui/ 35 文件清除=大删除面——分支作业+基线锚+快照回归三保险（回滚=分支 revert 单步）。
- init 流程 chat fallback 出口清除后·init 失败路径文案须有替代指引（施工时文案面定形）。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
