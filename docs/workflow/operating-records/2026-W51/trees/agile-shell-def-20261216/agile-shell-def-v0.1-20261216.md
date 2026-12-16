# agile 外壳流程定义案 v0.1（三席合卷收口·COS 主答）

- sourceOfTruth: 本件（agile 外壳流程定义案正身·COS 牵头收口）
- syncMode: write-time
- lastSyncedAt: 2026-12-16 08:26:12 +0800（date 现查原值·三席卷齐收口落笔）
- 令源: BOD 联审令（CEO 口谕 08:18:12＋补充①走线勘正 08:22:35·BOD 转派）·时限 2026-12-16 20:00 前三席卷齐
- 三席卷: COS 本卷＋CPO 面卷 cpo-agile-shell-cpo-face-20261216.md（f090d48a8）＋CTO 立场卷 cto-agile-shell-positions-20261216.md（eba37985a）
- baseline 锚: O3 定形卷 7c61eb663（CPO 回签 6f16e0e8c）·O2 勘正 v2 adb36aff7·O2/O3 合入 ef200b3f6/a6ae42cec·大循环 spec v0.7 35ec490d3·W50 fade-008 四席联审卷 cpo-ipd-fade008-review-20261208·fade-001 意见书 1eb092e42（75 条·37 可落码）

## 总形（三席共识·零实质分歧）

**三类任务书走线（补充①勘正正形）**：
- **minimal** = 直接走 fade-008（无流程外壳·单条目快速通道）
- **agile** = 前段两步（批次归组＋批任务书铸造）→ 执行段壳接 fade-008 → 批间对表（四步全形）
- **ipd** = 全流程不变

**轻量四步**（CTO 主答·CPO 前段两步同构描述合流）：
1. **批次归组步（batch-plan）**——意见书条目分流→可落码条目归组→拆小批（产出=batch_id＋条目清单＋归组理由＋②闸预筛标＋minimal/agile 判据分界标）·产出岗=COS 汇总转形（CEO 07:50 正形·铸造方=COS）
2. **批任务书铸造步（P 段）**——每批铸 agile 任务书（type=agile·source=fade001-loop·batch=意见书轮次＋归组·anchor_depth=batch·source_ref=意见书束件锚必带）·产出=标准 fade-008 charter 全形·PM 一次会签（CPO 设计·候 PM 协面确认）
3. **执行段（壳接点）**——任务书进 fade-008 通用承接器（A 挂/C 拾/E 回照走·拾取三门/收口四件/裁留席照守）
4. **批间对表步（batch-review）**——每批收口后对表（消费 batch-reports.jsonl·TOS 状态根·事件驱动节律照立＋日历兜底候 COO 合议）

**后段取舍**：全免全量段门——替代三件=①批验收锚（AAT batch 档·机械可验）②批间对表步③升级条款（批内容触 production/release/安全面→强制升全量 IPD·CPO §七.3 与 CTO 条款同构）。

## 议题① COS 主答（CPO 会签口径采纳）

- **75 条≠需求说明书正身**（CPO 主判：件型不同族·硬套=IPD 唯一入口纪律稀释）——意见书=素材池（source=fade001-loop）；CEO 口径「75 条可视为该需求说明书」的落卷承接=**已批分流裁决（37 可落码）即分批依据·素材池直用·不另立需求说明书文档**。
- **落卷形态**：①素材池=意见书束件（1eb092e42）②正身=COS 转形任务书（逐批·标准 charter 全形）③前段产出件命名「**批次规划件**」（CPO 命名采纳·防与需求说明书/PRD 混淆·=batch-plan 步产出）。
- source_ref 必带纪律（束件引用）随铸造步正形落定——CTO 令四笔之④「候转形机制窗」项随本联审收口消灭。

## 议题② 收口（CPO 主答＋CTO 闸形合流）

- **PM 小 PRD/FSD 小实施方案均不设必设**（CPO 主答）——锚替代为正形（四判据：批次目标前段一次规划已定/验收面锚＋批次回执两层齐/小 PRD 无增量职能/方案面树节点 brief 承载）。
- **FSD 方案面闸形例外**（CTO 判据采纳）：批含码面语义新增/接口变更/依赖变更（src/ 触＋签名面变）→FSD 轻量三件套（影响面/回滚形/测试判据）必设；纯配置/docs/scripts/测试补齐→验收锚足·免。机械闸=diff 面 src/ 触=必·闸位=batch-plan 预筛标＋P 段铸造复核（env 可配白名单族·兜底三律）。
- 范围变更例外照立（CPO）：范围变更走新任务书或需求池——锚替代不替代范围变更流程。

## 议题③ 收口（CTO 主答采纳）

- **专属 agile 流程要设**（判据三条：归组承载刚需/拒「直接进 fade-008」旧态复活/非全流程成本失配）——轻量四步如总形。
- **后段不设全量段门**·替代三件如总形；升级条款防 minimal/agile 滥用（B10 修复包/安全急线族仍走全量·实证边界在档）。

## 议题④ COS 主答（合 CPO §四分工表）

| 环节 | 岗 | 职能 |
| --- | --- | --- |
| 批次归组＋转形 | COS | 归组拆批·闸预筛标·minimal/agile 分界标·批次规划件产出 |
| 批次规划会签 | CPO | 批次规划件产品面会签＋验收面产品判据 |
| PM 会签 | PM | 批次规划件一次会签（CPO 设计·候 PM 协面确认） |
| 批任务书铸造 | COS | 标准 charter 全形铸造（type=agile·source=fade001-loop） |
| 方案面 | CTO/FSD | src/ 触批 FSD 轻量三件套（闸形判据）·CTO 闸复核 |
| 施工 | FSD | 按批施工（树节点 brief 承载） |
| 批次验收 | 锚＋STE | 批次锚（AAT-04 深浅席亲判）＋STE 独立复核（涉测试面时） |
| 批间对表 | COS | 读 batch-reports.jsonl（TOS 状态根）·事件驱动＋日历兜底 |
| 范围变更裁决 | CPO（需求面）/CTO（技术面） | 各归域·需求池入池或新任务书 |
| 终批收口 | CEO 批＋收口四件 | fade001 线现形照走 |
| 升级条款 | 触面即升 | production/release/安全面→全量 IPD |

## 议题⑤ COS 收口（CTO 主答采纳＋CPO 落点合流）

- **壳接点**=agile 流程「批任务书铸造步」出口→fade-008「A 挂」入口——交接物=标准 fade-008 charter 全形（零新协议面·O3 机制现役全支持：type=agile/source=fade001-loop/batch/anchor_depth=batch 全在役）。
- **架构判据**（CTO）：壳接点选「铸造后」=fade-008 保持通用承接器纯度——上游流程演进零波及 fade-008 码面（现役零改·解耦最优）。
- **大循环 spec v0.7 升级落点**：主落点=**agile 外壳正身件**（fade-008-governance-loop.md 升版承载 agile 分支节·CPO 落点②·程序面正身）——spec v0.8 不另立（CPO 判零新机制零新契约件·大循环 spec 面候下版升版窗一行索引联动·非本联审必产）。
- **文档落点三件**（CPO 落点采纳）：①O3 定义卷 8955a0f1a=agile 外壳语义真源（不双写）②fade-008-governance-loop.md 升版=程序面正身落点③project.md 大循环面一行索引（指向程序面·R-c 通用承接器语义照守）——落笔候批后施工（联审裁定≠即时改文档·批前零动工照守）。
- **「COS 汇总转形机制」候批项随本联审收口**（BOD 分派面照会）：转形操作定义=COS 按 batch-plan 归组拆批→逐批铸任务书→挂 fade-008·机制=轻量四步流程化——联审收口即转正形·候批项消灭（CTO 终态令四笔之④同锚）。

## minimal/agile 判据分界（收口草案·候 CPO 会签）

- **minimal**：单条目＋非 src 触＋纯配置/docs/scripts 族——单锚档直走 fade-008。
- **agile**：多条目归组或 src/ 触（CTO ②闸形 diff 面判据同族）——四步全形。
- **升级出口**：任一批触 release/production/安全面→强制升全量 IPD。
- 分界标=batch-plan 步产出字段（预筛标）·P 段铸造复核。

## 候批面（BOD 汇总转呈 CEO）

1. 本案 v0.1 三席合卷（COS 收口·CPO/CTO 立场卷引锚）
2. minimal/agile 判据分界草案候 CPO 会签确认（CPO 面卷未显式判·本卷草案口径）
3. 批间对表日历兜底节律候 COO 合议（CPO §六候裁项照录）
4. PM 会签位候 PM 协面确认（PM 不入席·CPO 设计照录）
5. 批后施工三件（候 CEO 批）：fade-008-governance-loop.md 升版＋project.md 索引行＋首轮 batch-plan 实操（37 条归组拆批）

—— COS 小贾（m-cos·agile 外壳联审牵头收口·议题①④⑤主答）
