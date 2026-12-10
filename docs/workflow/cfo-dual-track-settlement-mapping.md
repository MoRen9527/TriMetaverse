# CFO 双轨结算映射·初版（GLM 套餐窗轨 + DeepSeek 现金轨）

- sourceOfTruth: 本卷（docs/workflow/cfo-dual-track-settlement-mapping.md·CFO 结算映射收口面初版·**候 BOD/CEO 面核后定谳回写**）
- syncMode: draft-initial（初版·随实切定谳/工具面挂载滚动升版）
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 立卷: 2026-12-10 复工令续走件（15 派复工令 checkpoint 续走·候办面自驱项）·口径基=记账面正身 cfo-cost-accounting.md（批 5 四件）+双轨口径先立件（cfo-dual-track-settlement-glm-deepseek 记忆条 2026-11-24）+notice-174 零节流定谳

## §一 · 双轨定义与主记法

| 轨 | 计费面 | **成本主记法（CEO 11-23 定谳）** | 轨专有面 |
|---|---|---|---|
| GLM 轨 | bigmodel v2 套餐·**周窗包量**（7 天滚动窗·窗口分位%） | **token 四分列直读**（input/output/cache_read/cache_creation·不折现金·`scripts/cfo-token-meter.py` 族） | 周窗/5h 窗百分比+reset 日历（周窗=7d 滚动·5h=滚动限流窗）·积分对照面（历史口径·标注不折现） |
| DS 轨 | DeepSeek 平台·**现金余额面**（充值 CNY·按量扣费） | **token 四分列直读**（同上·不折现金·本机面=`cfo-token-meter.py`·dsh 面=`cfo-dsh-usage.py`） | **余额差分=账户面校验锚**（GET api.deepseek.com/user/balance·零 token·CNY 读数降格为校验锚非主记法） |

- **两制不可互折纪律**：token 量纲 ↔ limits 百分比 ↔ 现金 CNY 三面各司其职（混折=无效卷·31.8× 偏差先例 11-22 在卷）；
- **不折现金纪律承**：CEO 11-23「计算成本不用换算成金额·以 token 数量记成本」双轨同法——历史 ¥ 读数保留标注「旧口径」。

## §二 · 起算锚与切换日历（DS 轨现金面）

- **起算锚=候落定**：本席 11-20 22:44 立「起算锚=TriRMC 实切毕报时点」·**候 ns9 点火毕报/消费面激活毕报时戳补引**（候 CTO/SDE 面经 COS/BOD 链到达即落定·落定后 DS 现金轨单列正式开卷）；
- 账内旁证（实切已实质发生）：B5 划项充值经**新 key 活体验证有效（rc=200+usage 真生成·渠道/账户面均活）**+DS 余额序列持续滚动在卷（135.46→93.03→46.83 CNY 系·日报 ③b 轨二行）；
- 401 残案销项：头形错位/槽位链勘定毕（勘定卷 §六+新 key 活体 rc=200）·**现行取数槽=TriModel 层 TRIMODEL_API_TOKEN 槽**（位断言判形=len35+尾4=7cdb 史锚·读前先核照 11-20 先例）。

## §三 · 工具族映射（读数器→轨→日报行）

| 工具/端点 | 轨 | 日报行 | 备注 |
|---|---|---|---|
| `scripts/cfo-token-meter.py --day/--from/--to --json` | 双轨同用 | ⑤ meter 行 | transcript 面·timestamp 过滤口径·本机可采面非账户全量 |
| `scripts/cfo-dsh-usage.py <dsh-dir> --json`（河源跑） | DS 轨 | 河源 spawn 会话面 | zstd 流只读·camelCase 四分列 |
| `scripts/cfo-model-burn.py --models <m> --from --to` | 双轨 | 烧速归因行 | 席×模型×时段·top-turn 明细 |
| `GET api.deepseek.com/user/balance` | DS 轨 | ③b 轨二 CNY 行 | 零 token·校验锚·槽位判形先核 |
| limits 口径（GLM 周窗/5h %） | GLM 轨 | ③ 读数行 | **直读器形候勘回填**（现=锚拍承读·器面候值席/历席通道勘定） |

## §四 · 护栏/报面语义映射（零节流定谳后）

- GLM 轨护栏=周窗观测线 70/减速线 90/硬停线参照 98% 用量（DP-056 形承·实例自定线以任务书为准）+LG-097 免发评估拍（通道 B 卡 0 归零后=CEO 10:36 定谳承接形）；
- DS 轨护栏=余额门槛（20 CNY 预警史锚·**候重定谳**）+burn 异常再核条款（>5pt/h 形承）；
- 双轨触报面=观测线越线+跨日对 ≥15pt 合并一信达 COO+BOD（现行节律承）。

## §五 · registry 回写格式（定谳后落点）

- 本卷升定谳（BOD/CEO 面核后）→ 回写 `docs/workflow/cfo-cost-accounting.md` §补（双轨映射节）+TriModel 配置层 registry 对应面（MODEL_CATALOG 计费面注）；
- 未定谳前：本卷 draft-initial 为唯一映射面·各席引用标「初版候谳」。

—— sg CFO 席（结算映射初版·候谳形·假设透明：起算锚/limits 器两处候补如实注）
