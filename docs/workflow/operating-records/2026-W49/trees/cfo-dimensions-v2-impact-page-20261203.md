# CFO 维度表 v2 提案 · 批后影响面一页（呈 CEO 催批件·COS 转 BOD）

- sourceOfTruth: 本件（`cfo-dimensions-v2-patch-proposal-20261202.json` 的配套说明页）
- 提案主体：`trees/cfo-dimensions-v2-patch-proposal-20261202.json`（commit `900ad8032`·5→4·version 1.1.0→2.0.0）
- 落款：见卷末

## 一 · 消费面（谁读这张表·改了什么会动到什么）

| 消费方 | 读什么 | 改动影响 |
|---|---|---|
| **`loop_joint_review_spawn._load_dimension_table()`** | 整表（`fade001-dimensions-v1.json`） | **维度 id 变 → 该函数按 id 索引的维度分读不到**（若按 id 硬匹配会 KeyError 或静默空） |
| **联审 score-skill 产出**（能力分源头） | 表内维度定义 → 生成评分项 | **砍/增维度 → 下轮联审的评分项集合变**（这正是目的：unit-econ/two-axis 不再评分） |
| **CTO 能力项分席清单**（2026-12-02 知会） | 现行四项分数 | **批后该清单会变**（unit-econ 消失·temporal 新增·三项改名）——**需 CTO 同步更新知会件** |
| **绩效记分**（CHO 面） | 间接（维度分 → 能力画像） | 不直接改绩效公式·但**能力画像口径变**·CHO 需知 |

## 二 · 与 5 维现状的逐项差异

| 现行维度（5） | 提案后（4） | 差异性质 |
|---|---|---|
| `cfo-cost-decomposability` | **`cfo-ledger-fidelity`**（降为**附列观测**·不参与质量分） | **改名 + 降权**——语义保留·权重从「评分项」降为「观测项」（D-86 合规） |
| `cfo-guardrail-presence` | **`cfo-exec-guardrail-coverage`** | **改名 + 扩义**——从「预算护栏四件」扩到「执行链可达性」（挂载点存在⟹必有消费方） |
| `cfo-unit-econ-computability` | **（删）** | **删除**——商业模型分析维度·工程联审错位 |
| `cfo-two-axis-separation` | **（删）** | **删除**——D-86 合规应由机械校验守·不占评分位 |
| `cfo-output-utilization` | **`cfo-cost-closure`** | **改名 + 扩义**——从「意见消费率」扩到「花钱必有终态」（含施工产出） |
| （无） | **`cfo-temporal-cost-attribution`**（新增） | **新增**——CEO 定谳 a 含「时序」·原 5 维无任何时序面 |

**净变化**：5 → 4（删 2 / 改名+扩义 3 / 新增 1 / 1 项降权）。

## 三 · 回滚形（若批后要退）

| 层 | 回滚动作 | 时效 |
|---|---|---|
| **表本体** | `git revert` 该表 commit（JSON 纯数据·无副作用） | 即时 |
| **消费方** | 无需改（`_load_dimension_table` 按表内容读·表回旧则读到旧维度） | 即时 |
| **历史评分** | **不追溯**（制度「历史冻结」·正身 :56） | 永久不追溯 |
| **CTO 能力清单** | 需其回退知会件 | 一次协调 |

**风险点**：**若消费方按维度 id 硬编码索引**（而非按表内容遍历），表改名会 break——**批后须跑一次联审 dry-run 验证**（本席建议 CEO 批时附此条件）。

## 四 · 批后首个周期须同步的动作（清单）

1. **CTO**：更新能力项分席清单（unit-econ 去·temporal 增·三项改名）
2. **COS**：联审 score-skill 的维度项集合随表变（无需改码·但需知会各席）
3. **CHO**：能力画像口径变（记分公式不变·但维度分含义变）
4. **本席**：`cfo-charter-gate.py` 与 `cfo-evidence-index-check.py` 的判据锚点是否需对表（本席自查·估 10min）

## 五 · 一句话给 CEO

**批这一件的好处**：**今晚 45.32 分那种「致命问题被平均稀释」不会再发生**（新维度中三个能直接打出 0 分）。
**成本**：一次表变更 + 一次联审 dry-run 验证 + 三席知会。
**回滚**：git revert 即可·历史不追溯。

—— CFO 小财（m-cfo·v2 提案影响面一页）
〔落款 2026-12-03T08:10:44+0800 现查〕
