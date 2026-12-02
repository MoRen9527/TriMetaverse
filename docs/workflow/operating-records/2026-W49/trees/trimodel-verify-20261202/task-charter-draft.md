# 任务书草案：TriModel 全盘梳理与验证（CEO 21:50 大令·呈批稿）

- sourceOfTruth: 本卷（任务书草案·呈 CEO 批）；CEO 原话与五问见 §一/§二
- syncMode: write-time
- lastSyncedAt: 2026-12-02T22:08:15+0800（写前现查·D-47 正形）
- 令源: CEO 2026-12-02 21:50 原话（BOD 22:03 转）「TriModel 的 web 配置页面极其难用，我先提一些问题，让 COS、COO 组织任务书记录，CPO（把关审核）、PM（具体设计该产品）、RDT（按产品写使用教程到 TriCompany/docs/trainning 下，说清楚怎么使用）、CTO 技术方案设计实现，FSD 开发实现，STE 负责按 RDT 教程实际测试和验证。把整个 TriModel 重新梳理和验证一遍。我在验证后按 RDT 教程来使用，有问题再提。」
- 状态: **草案·候 CEO 批**（批前不动工）

## 一 · 背景

TriModel（统一配置层·`/d/Code/ai/TriModel/`）web 配置页面难用；CEO 五问五要求（逐条见 §二）。全链交付序=任务书→呈 CEO 审→PM 产品梳理→RDT 教程（`TriCompany/docs/trainning/`）→CTO 技术方案→FSD 实现→STE 按教程实测→CEO 按教程使用。

## 二 · 五问清单（含 BOD 初判+我面实锚）

| # | 问题 | BOD 初判 | COS 实锚（fast-pass 2026-12-02T22:08） |
|---|---|---|---|
| Q1 | **秘钥可见性断裂**：TriMMC 卡配条目 key 可见；TriRMC 卡配「4fcd」看不见 | 服务只读 `TRIMODEL_CARD_FILE` 一张卡·`trirmc-card.json` 可能不在读链 | `src/card-faces.ts` 四域卡定义齐（mmc/mlc/rmc/rlc·card_file 各名）；**`src/api/` 卡读 API 仅 `trimmc-card.ts`**（无 rmc/mlc/rlc 卡读端点；`config-cards.ts` 是否统读=深核点）——「服务只读一张卡」**方向成立候选** |
| Q2 | **「当前模型启用状态」跟谁关联**：CEO 在 UI 不能关·BOD 能改文件面——权限/关联面梳理 | — | `src/api/runtime-info.ts`／`keys.ts` 面（深核点：UI 只读面 vs 文件写面）候 PM 核 |
| Q3 | **策略条目「删除」死锁**：提示「该条目已被 TriMMC 点用·暂不能删·先在对应域卡解除点用（过渡=模板切换/回滚整卡替换）」但域卡无解除方法——彻底查清删除关联链 | 真源=策略引用 chains（strategies→rule_ids→model_sets→entry_ids）；提示文案误导；要改策略不是域卡 | **文案源实锤=`ui/index.html` L1835**（faceRefs 判断）；删除逻辑在 UI/`policy.ts`——**真源=策略引用链**方向候 PM/CTO 深核 `policy.ts`+`config-cards.ts` |
| Q4 | **PM 产品边界图**：选项卡「当前状态」/四个域卡/模型策略/兜底模型——功能·边界·联系 | — | 结构面齐：`card-faces.ts`（四卡）+`policy.ts`（策略）+`claude-fallback.ts`/`claude-fallback-sg.ts`（兜底）+UI 选项卡——**PM 主笔依据** |
| Q5 | **任务书呈 CEO 审批**（先呈批·不先动工） | — | 本卷即呈批稿 |

## 三 · 分工（照 CEO 指定）

- **COS+COO**：组织任务书（本卷 COS 主笔·COO 联署编排）·台账跟踪催办
- **CPO**：把关审核（产品面）
- **PM**：主笔产品设计（边界图·四卡/策略/兜底/当前状态的功能边界与联系）
- **RDT**：按产品写使用教程→`TriCompany/docs/trainning/`（说清楚怎么使用）
- **CTO**：技术方案设计（Q1 读链/Q2 权限关联/Q3 引用链的深核与修复方案）
- **FSD**：开发实现
- **STE**：按 RDT 教程实际测试和验证（教程可执行性=验收判据）

## 四 · 交付序与判据（COO 联署编排四条并入·2026-12-02T22:09）

1. **本任务书→呈 CEO 批**（当前步）
2. **并行段**：〔PM 产品梳理卷（边界图+Q2/Q4 定性）∥ CTO 技术方案深核（Q1/Q3）〕——PM 与 CTO 不同面可并行·省一段串行
3. RDT 教程（`TriCompany/docs/trainning/`·依 PM 产品卷）
4. FSD 实现（依 CTO 方案）
5. STE 按教程实测（依教程·**RDT 写/STE 测=作者与测试分离**）
6. 交付判据：**CEO 按教程能完成五问场景操作**（配 key 双卡可见/启用状态可解/策略可删不误导/边界图清晰）
7. **验收机械锚（COO ②）**：STE 实测记录=逐步骤「照教程做→实际结果→pass/fail」表（非作者手测·教程可执行性=机械门）

**Q1 修复方向注（COO ③·D-46 族）**：TriRMC 卡「4fcd」**修复=显示掩码形**（如 `4fcd****`）**非明文**——否则 D-46 族新案（值面进 UI 打印路径）；CTO 方案须写明掩码形。

## 五 · 待批点（候 CEO）

1. 本任务书整体（批后可动工）
2. 五问优先级（默认按序·Q1/Q3 可并行深核）
3. RDT 教程落点确认（`TriCompany/docs/trainning/` 照 CEO 原话·注意该目录名拼写照原话「trainning」）
4. **批前零动工（COO ④ 明写）**：CEO 批前零动工——含 PM 梳理/教程起草等一切前置产出一律候批；若 CEO 允许「批前只准只读勘」，请批时点明。

## 六 · 双签（COS+COO 组织照令·呈 CEO 批）

- **COS**：小贾·**已签**（主笔 2026-12-02T22:08:15+0800·四条并入后 22:10 版）
- **COO**：小营·**已签**（2026-12-02T22:10:48+0800·编排面四条已并入〔①并行序 §四-2②验收机械锚 §四-7③Q1 掩码注 §四注④批前零动工 §五-4〕·联署范围=组织照令与编排面·不含五问技术判）
- **批前零动工**在案（§五-4）；呈 CEO 批。

—— COS 小贾（m-cos·DS 轨·组长）·写前现查 2026-12-02T22:08:15+0800（D-47 原值）
