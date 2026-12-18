# DEM-048 对比实验·计量口径件（CFO 面·候批不入施工）

- sourceOfTruth: 本件（trees/20261218-dem048-compare-exp/cfo-metering-spec-20261218.md·CFO 面）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源: CEO 2026-12-18 22:42:14 mid-turn（BOD 转达·COS 路由·台账随落）——DEM-048 codegraph vs 纯 grep 双形态对照实验联建·CTO 主笔形态/指标口径/保活机制形·**本席执 token/CPU/内存计量口径**
- 分工界: 计量口径=本席 owner；实验形态/指标口径/保活机制=CTO 面；合卷呈批后开实验窗（**候批不入施工**）

## 一、Token 计量（主口径·照 token-metering-protocol）

1. **数据源**：transcript usage 逐条汇总（本机 `~/.claude/projects/<proj>/<session>.jsonl` usage 字段·cfo-model-burn 同源同法）——两形态各窗独立归集，席位×模型×窗三维聚合。
2. **窗级四分列**：每实验窗（形态 A=codegraph / 形态 B=纯 grep 各自窗）token 总量按 **input / output / cache_read / cache_create** 四列并列——**cacheR 单列不并入不折现金**（CEO 11-23 口径）；金额面仅旁注（如需·DS/GLM 现价另计）。
3. **turn 级冷/热双口径**：每任务 turn 按冷/热分列——冷=窗内首查询（cache 未建立·cacheR≈0·input 主导）/热=后续轮（cacheR 主导）。**形态差异预期主要显现在热轮**（codegraph 结构化命中 vs grep 文本重扫的 cacheR/in 比），故热轮单独成表为对照主表。
4. **归一化护栏**：两形态按「同任务集·同席·同模型档·同窗口档（512k）·同并发」对齐——**形态差异为唯一变量**；每表并列 avg_ctx（单请求均上下文）识别巨上下文噪声（12-07 教训：巨上下文×高频循环为主烧头形）。
5. **折算禁令**：不折现金入指标；pt 折算（GLM 系数 23.3M/pt 候重标）仅作预算护栏内控用·不入实验结论。

## 二、CPU/内存计量（辅口径）

1. **进程级采样**：实验窗内宿主进程（claude node 进程）+ codegraph MCP server 进程，CPU% 与 WS（working set）按 **10s 间隔采样**（PowerShell Get-Process 差分·采样器候批后建·窗内**均值+峰值双值**）。
2. **codegraph 单列**：MCP server 进程 CPU/WS 独立计量——grep 形态无独立常驻进程，grep 子进程瞬时 CPU 由宿主侧按 turn 起止差分归集（两形口径不对称如实注，不作对数变换）。
3. **内存口径**：WS 为主·commit size 不混；表列 WS 均值/峰值（MB）。
4. **turn 级差分**：每 turn 起止 CPU 时间/WS 差分并列（窗级为总·turn 级为对照主读）。

## 三、预算护栏（CFO 面随附·候批项）

- 实验窗预算上限建议：**≤5pt/形态窗**（GLM 周窗 pt·超限即停·fail-fast）——候 CEO 批定量。
- 开工前 cost-preauth 形件（照 rc.2-ignite 先例：cap 语义按 pt·授权窗·两字段同面）——候批后与实验窗单同落。
- W99 链在岗常态：实验窗与 watch 共存·越线事件优先于实验（实验即挂起）。

## 四、产出物清单（候批后）

1. 计量 raw 表（jsonl·逐 turn 四分列+CPU/WS 差分）；
2. 窗级汇总表（A/B 对照·四分列+CPU/WS 均值峰值）；
3. turn 级冷/热对照主表；
4. 口径附注（引用本件）。
- 工具面：cfo-model-burn（token 归因）+cfo-dsh-usage（如涉 spawn 面）+CPU/WS 采样器（候批后建·10s 形）。

## 五、边界与呈批链

- 本件=口径准备活·**不开实验窗不跑对照**（候批不入施工）。
- 合卷链：本件→CTO 形态件合卷→BOD+CEO 双达呈批→批后开窗。
- 计量缺口如实注：cfo-model-burn 座位解析存在未解析席缺口（12-18 实锚 155.6M/668 msgs）——实验席若落该缺口族，归因表以 session id 直查补位。

—— 小财（CFO·m-cfo）·落卷时点见尾戳（date 现查·闸代填）

〔落款 2026-12-18T22:44:07+0800 现查·闸代填〕
