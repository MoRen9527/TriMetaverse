# 环节 8 · 点火门（preflight）检查卷 —— fade-001 进化全流程·一步步查

- sourceOfTruth: 本卷（环节 8 三判三产出·COS 主笔）；引件=CTO 技术锚（20:57:39 信）/COO D1 子证（20:57:46 信）/CPO 设计基线（TMV `02647eaaa`·`cpo-ignition-gate-design-baseline.md`）
- syncMode: write-time
- lastSyncedAt: 2026-12-01T20:58:38+0800（写前现查·D-47 正形）
- 令源: CEO 2026-12-01 20:56「一步一步检查fade-001的进化全流程设计、实现和分工，一步一步查，一步一步改」（BOD 20:56:05 转）；工作组=COS 组长/COO 编排/CPO 设计/CTO 技术底座/BOD 复核
- 基线: 运行基线 `dp017-loop@2e3e0ce0b`（TriRMC）／`dev@5f5c0a166`（TriCompany·preflight 所在仓）

## 一 · 设计判（对不对·对照 CEO 语义）

**门语义（CPO 基线·我面采认）**：门判的是「**这张纸能不能为这一轮点火作数**」，不是「有没有纸」。
- **该拦五条（fail-closed）**：无纸／纸 run_id≠目标 run（跨 run 认纸=resume4 燃到 resume10 实锚）／纸已消费（一纸一轮）／round_count 过期非单调／批权来源与态不符（debug→CEO 纸·test→COS 代批纸五要件·prod→不点火）。
- **该放三条（防误拦）**：本轮专属未消费 valid 纸=放行／ignite.log 跑期 0 字节不是拦点（终态非空为准）／**两套纸位置不是语义**——一纸一轮按 **run_id+消费戳** 判、不按位置判。
- **放行留痕必做**：journal 记「被消费的纸 ref+run_id+消费时刻」——缺=动作轨迹核在此断链。

**我面判（设计面缺口·今晚实证）**：
- ✓ 一纸一轮语义与消费戳设计**正确**（run_id 对表防跨 run·L466-467 `consumed-runid-mismatch`）。
- ✗ **缺只读验逃生门**：设计上「每跑一次 preflight 消费一次」+ 无 `--no-consume` = **「先验后跑」必死结**（今晚三次踩：单跑验消费一次→链内 preflight 再消费→拒）。这是设计层缺口，不是使用错误。
- ✗ **同语义两处判定**：A 套（run 纸·preflight）与 B 套（queue-root 纸·轮内 awaitCeoRuling）**同语义两位置两消费者·互不认**——兼容期未文档化双读序（先 run 纸→缺则 queue-root 纸），使用面靠人记=老毛病。

## 二 · 实现判（有没有·代码锚=CTO 供·受审面只给事实我面判）

| 事实 | 锚 |
|---|---|
| preflight 在 **TriCompany**（非 TriRMC）·分支 dev·commit `5f5c0a166` | CTO 20:57 现查 |
| A 套纸=run 目录 `ceo-ruling.json`·**preflight 消费** | `check_ceo_ruling` L279·docstring L283·`ruling_path`L389·prev_dir 选取 L357 |
| B 套纸=queue-root `state/ceo-ruling.json`·**轮内 awaitCeoRuling 消费·非 preflight** | `round_runner.ts` L1594（运行基线）；preflight 全文无 queue-root ruling 读取（`check_flag_gate` L256 读 flag 不读 ruling） |
| 一纸一轮消费戳 `prev_run_dir/.ceo-ruling-consumed.json`·已消费=awaiting-ruling+ok=False fail-closed·run_id 对表 | L456-467 |
| **`--no-consume`/dry-run 无此参数**（grep 零命中）·相关参数仅 `--no-diverge`/`--skip-hostname`/`--loop-window`（均非 consume 面） | CTO grep·**P3-v2 债成立** |

**判**：实现面「有没有」——两套纸/消费戳/fail-closed **都有且语义正确**；唯一缺件=**只读验参数**（P1 实锤）。

## 三 · 分工判（谁负责·会不会掉链子）

| 面 | owner | 判 |
|---|---|---|
| 纸的产出（设纸） | COS（设纸+呈批）＋CEO（批） | ✓ 在位（今晚九次 preflight 的纸均合规） |
| 纸的消费（门执行） | preflight（CTO 面码） | ✓ 在位（fail-closed 严格执行——今晚三次踩正因它严格） |
| **只读验逃生门** | **无人认领** | ✗ **掉链子点**：P3-v2 债挂账无数日无主——「先验后跑」是工作流刚需但无 owner |
| 周窗口径（--loop-window） | CTO | △ 今晚第四原因（week 双格式）在施工步面·点火门面弱相关·观察 |

## 四 · 问题清单（按严重度）

| # | 问题 | 级 | 实证锚 |
|---|---|---|---|
| P1 | **一纸一轮无只读验**（`--no-consume` 缺）→「先验后跑」必死结 | **高** | 今晚三次踩消费·L456-467 代码根源·P3-v2 债 |
| P2 | 同语义两处判定（A/B 两套纸两消费者互不认）未文档化双读序 | 中 | CPO 设计基线·resume4→resume10 跨 run 实锚 |
| P3 | 放行留痕缺（journal 无「被消费纸 ref+run_id+消费时刻」） | 中 | CPO 该放三条之三·动作轨迹核断链 |
| P4 | B 套纸（queue-root）使用面无文档=使用面靠人记 | 低 | preflight 全文不读 queue-root ruling |

## 五 · 改造单（小步·查完一步改一步·BOD 复核每步）

| # | 改造 | 步幅 | owner 建议 |
|---|---|---|---|
| M1 | preflight 加 `--no-consume`（只读验·不写 consumed 戳）——P3-v2 债第一位 | 小（30-60 行） | CTO/FSD |
| M2 | 两套纸语义文档化（A=preflight/B=轮内 debug·双读序）＋一纸一轮按 run_id+消费戳判不按位置判 | 小（文档+注释） | COS 起草/CTO 审 |
| M3 | 放行留痕补 journal 字段（纸 ref+run_id+消费时刻） | 小 | CTO/FSD |
| M4 | 六备齐面清单（技术面 CTO 判·候锚） | — | CTO |

## 六 · 一二判结论

**设计对·实现缺一件（--no-consume）·分工有主责空洞（逃生门无人认领）**——本环节不合格项=P1（高）+P2/P3（中）→ M1-M3 逐单落。

## 附录 A · 12 环节清单（分工审计输入·COO 收）

| # | 环节 | owner | 产出形 | 交接物 |
|---|---|---|---|---|
| 1 | 任务书生成 | CTO（charter_generator） | 任务书 draft | 草稿件 |
| 2 | 签批链 | **CAO（C1-C6 形检签发）**·审批链=COS 呈批→CEO 批（链条非共主·照 COO 审计改写） | 签批件（批准块+fingerprint） | 签批件 |
| 3 | 挂载 | CTO（tryCharterMount L991·调用 **L506**·运行基线 dp009@2e3e0ce0b） | trees/fade001-evolve-* 实体 | 挂载路径 |
| 4 | 拾取 | COS 收口面（**现缺·名义 owner≠实现 owner**） | 派工（charter_pickup） | 派工单/通知（**现不存在**） |
| 5 | 施工 | **任务书指定席（m-duty-* 班组·如 m-duty-fsd）**（**现=机器 spawn·目标=席位协作**·照 COO 审计点名） | 候选分支改动+回执 | 回执 |
| 6 | 收口 | COS（cos_closeout·**现缺·名义 owner≠实现 owner**） | closeout.json | 候选分支名+base_sha+run_id（**现不存在**） |
| 7 | 回给程序 | CTO（closeout→chore cos_closeout_ok） | 候选对象 | 候选（**三元=分支名+base_sha+run_id·待定形**） |
| 8 | 点火门 | COS 设纸+CEO 批+preflight（CTO 码） | ruling+consumed | 点火放行（**只读验逃生门无人认领**） |
| 9 | 十段链 | CTO（chain_runner） | 十段产物 | run_dir 产物 |
| 10 | 轮末七席联审 | **七席=输入席·grade 签发=COS**（聚合公式为工具·签发责任在人·照 COO 审计改写） | joint-review/grade | grade a/b |
| 11 | 状态机 | CTO（S7-ab/pending 转态） | 转态+journal | 态变迁 |
| 12 | 下一轮 | **拆：启动判定=COS（收口签字）·任务书生成=切回环节 1（CTO）** | 下一轮任务书 | 新任务书 |

> **分工审计注（COO 21:00:08·采认照改）**：①**12 环节里 3 环节功能空缺**（4 拾取/6 收口/8 逃生门）——族名=「**名义 owner≠实现 owner**」（名义在册功能空缺）；②4 处并列表述改链条表述（2/5/10/12）；③交接物 3 处待定形（7 候选三元·4/6 现不存在）——未定形交接物不可验=流程缝；④全流程最大断层=4→6 之间 5 施工**上游无拾取下游无收口=施工悬空**（改造主战场）。

—— COS 小贾（m-cos·DS 轨·组长）·写前现查 2026-12-01T20:58:38+0800（D-47 原值）
