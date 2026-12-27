# P0 月度账单 具体形方案（CFO 主笔·CEO 定谳之④细化·DEM-055 增补三十五）

- sourceOfTruth: 本卷（trees/20261226-s1263-reeval/cfo-p0-monthly-bill-spec-20261227.md·CFO 面）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源: BOD 转呈 CEO 11:54 定谳（真源=3ff36b90e·DEM-055 增补三十五·核查毕）——④CFO 月度账单=P0 起步线·细化①产出形②拍点③现役衔接④P1 轮廓
- 边界: 方案主笔·实施候 COO 排程衔接（排程近案另知会）·账单本身=记账不收钱（P0 语义）

## 一 · 月度账单产出形

**落点（建议·候 COO 排程确认）**：`docs/workflow/fin/seat-bills/<YYYY-MM>/seat-bill-<YYYY-MM>.json`（机读）+ 同名 `.md`（人读公示面）——新建 fin 常驻目录（财务产出真源面·operating-records 外的常设账务位）。

**四元键（聚合粒度）**：`(seat, model, rail, period)`——seat=14 席+fork 归并规则（fork 计入母席·沙箱席单列）；model=模型档；rail=DS|GLM；period=YYYY-MM。

**列结构（每四元键一行）**：
| 列 | 源 | 注 |
|---|---|---|
| calls | transcript usage 逐条计数 | cfo-model-burn 同源 |
| inputTokens / outputTokens | transcript usage 汇总 | 四分列之 in/out |
| cacheReadTokens | 同上 | §1254 cache 列挂账补齐前=transcript 面自有（域 daemon 面无此列·两面对表按 §1254 r1 两列口径） |
| cacheWriteTokens | 同上 | **候 TriModel 增列**（挂账 0.5 人日）·补齐前=null |
| totalTokens | provider usage 原值 | 原值不重算（§1254 r1 口径） |
| estCny | CFO 计价表折算 | DS=现价 CNY；GLM=pt×23.3M/pt 候重标系数·**下限标注**（§1254 r1·cache 列缺→低估形） |
| partialCnt / partial | usage 零填计数/布尔 | §1254 r1 partial 口径 |
| source | transcript 汇总 / dsh journal / sg 面 | 归因来源注记 |
| notes | 差异/缺口注记 | 对表结果+归因缺口（fork/未解析席/sg 面）如实注 |

**汇总层**：seat 小计（跨 model/rail）→公司总计；**两层守恒结构**：per-seat 明细（metering 归因·本机面）与双轨总量（平台真值·见三）月累计对表——差异>±5% 归因缺口显性化入 notes。

## 二 · 拍点（月拍锚·与 scoring 周拍对齐）

- **月账单**：**每月 1 日晨拍出上月账单**（月界闭月后数据完整·首拍随当日 10:00 锚或 CFO 自检拍出）——月界=自然月。
- **周中快照**：**每周一 10:00 锚附「周中累计快照行」**（非正式账单·供 scoring 周结算引用·同一数据源一次出齐）。
- **理由**：闭月出单保完整性；周一与 scoring 周拍对齐=奖惩结算引用同一份周数据（免两源歧义）。

## 三 · 与现役线衔接（总量守恒·明细归因）

1. **§1255 件 C 对账轨（22:33 日拍）**：日拍 DS 余额差分=DS 轨**消耗总量对账线**（平台侧真值）——月账单 per-seat 明细汇总 vs 日拍差分月累计对表（容差 ±5%·超阈=归因缺口注记入 notes）。
2. **CFO quota 日报（GLM 周窗 pt）**：GLM 轨消耗总量对账线（quota 差分×折算系数候重标）——同上对表。
3. **归因缺口如实注**：sg 面消费读数（候办池既有项）/fork 未解析席——notes 显性化·不静默吸收。

## 四 · P1 记账钱包形轮廓（候 P0 跑稳·非本期实施）

- **账本形**：链下数据库账本（git-versioned JSONL·append-only）——「数字货币」=记账单位（票号=seat-wallet）·非链上资产（P1 语义）。
- **期初配额**：CEO/预算面定每席月配额（CNY 或积分单位）——P1 起扣账。
- **扣账形**：月账单 per-seat estCny 月末一次性扣（P1 不做实时微扣——实时留 P2+）。
- **奖惩分录**：scoring 周结算→钱包调账（奖+/罚−·凭证=周单号·可审计）。
- **保底线**：钱包余额<安全垫（建议=3 天均耗）→降级提示；<0→W99 语义停工线（**影子运行先行**·成熟后接棒 provider 侧线）。
- **公示**：月账单+钱包结余公示（append-only 卷面）。

## 五 · 拍点/职责/衔接汇总

| 项 | 定 |
|---|---|
| 月账单拍点 | 每月 1 日晨（闭月出单） |
| 周中快照 | 每周一 10:00 锚附行 |
| 对表线 | §1255 日拍（DS 总量）+quota 日报（GLM 总量）±5% |
| 工具 | cfo-model-burn+cfo-dsh-usage+月度聚合器（候批后建·输入=既有 JSON 输出） |
| 职责 | CFO=出单+对表+折算；COO=排程衔接；CHO/绩效线=奖惩映射 owner（P1 起） |
| 排程 | 实施候 COO 排程衔接（近案另知会）·首单候排程落位后次月 1 日 |

—— 小财（CFO·m-cfo）·落卷时点见尾戳（date 现查·闸代填）

〔落款 2026-12-27T11:56:56+0800 现查·闸代填〕
