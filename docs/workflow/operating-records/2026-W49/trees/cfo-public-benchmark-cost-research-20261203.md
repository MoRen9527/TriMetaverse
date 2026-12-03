# 公开项目参考调研 · 成本/技术经济视角（CEO 2026-12-03 第 1 条定调·CFO×CMO 分工）

- sourceOfTruth: 本件
- 令源：CEO 定调「**CFO 联合 CMO 要去参考其他公开项目，避免我们闭门造车，成本浪费或开销过高**，必要情况可拉 CPO 和 CTO 细研究」（BOD 转）
- 分工：**CFO 主成本/技术经济视角**；CMO 主市场/竞品；CPO/CTO 细研候拉
- 调研方法：**公开网页检索（WebSearch 三轮·2026-12-03）**·**未加密钥·未跑真钱**
- 落款：见卷末

## 〇 · 一句话结论（给 CEO）

**我们 12 席的月成本约 $105–170（DS 80 CNY 余额·日均 25–40 CNY）——比公开可查的同类多智能体团队便宜 5–10 倍**（对比：11 agent $1,000/月／5 agent $550–1,250/月／8 agent $1,154/周）。

**但这不代表我们安全**——**公开案例里最贵的不是 token 单价，是三个结构性陷阱**：①**空闲心跳唤醒**（占常开 agent 账单 74–97%）②**重试/循环失控**（一个卡住的任务=整夜数百次调用·有人 26 小时烧 $6,000）③**上下文膨胀**（成本随「调用次数 × 上下文大小」缩放·不是任务数）。

**我们今晚的「整夜 0.4–0.6 CNY/h 低档值守」正是第①条**——**看似便宜·但在 12 席规模下就是每天 10–14 CNY 的纯值守开销**。

## 一 · 业界成本结构（三层数据）

### 1.1 Token 层（最底层·但只是成本的一部分）

| 数据 | 来源 |
|---|---|
| **Agentic 工作流消耗 5–30× chatbot 的 token**（多步推理+工具调用+上下文复用） | Gartner 引述 |
| **全成本 = 原始 token 的 2–5×**（编排/安全/监控/集成/人工复核/返工） | Zenodo 多智能体平台经济学 |
| **企业部署分解**：编排/集成 **45%** · 基础模型 API **25%** · 工具集成 12% · 内存/存储 10% | Zenodo |
| **cache reads 占 agent 支出 60–68%** | 多个实测案例 |

### 1.2 推理悖论（Gartner / CIO.com）

> **token 单价到 2030 年降约 95%·但每工作流推理成本到 2028 年升 5×+**——因为 agent 会推理、重规划、呼叫其他 agent（**swarms 产生「massive inference tax」**）。**agent 任务可达基础 chatbot 查询的 150×**。
> **Gartner 预测：2027 年 40% agent 项目因成本超支被取消。**

### 1.3 真实案例（月度·可对表）

| 案例 | 规模 | 月成本 | 备注 |
|---|---|---|---|
| **agent.ceo（GenBrain）** | 1 人 + **11 agents** 生产 | **$1,000/月** | $620 Claude tokens=62%·缓存后从 $780 降·**每 agent $15–145/月** |
| **human0** | **5 agents** 24/7（GitHub Actions） | **$550–1,250/月** | API ~90%·builder agent 单独 $270–540 |
| **Zero Human Corp** | 8 agents | **$1,154/周**（≈$5,000/月） | $63–261/agent/周 |
| **JustPaid** | 7 agents 替换开发团队·9 人 | **$10–15K/月** | 原 $4K/周·≈工程师薪水 |
| **5-agent 生产团队（DEV.to）** | 5 agents | **初始估 $800/月·实际错 5×** | 真实任务均 11 次 LLM 调用·重试循环致超支·Haiku 档+caching 降 40–60% |
| **3-agent 家庭（实测）** | 3 agents | **$85–171/月** | token 计数器实测 |

## 二 · ★三个结构性陷阱（真正烧钱的地方）

| # | 陷阱 | 公开实证 | 我们的暴露面 |
|---|---|---|---|
| **①** | **空闲心跳唤醒** | **占常开 agent 账单 74–97%**（Cognio Labs）·有客户 $3–5K/月 2 个月被砍·最坏建模 $27,864/月 | **我们夜间 0.4–0.6 CNY/h×12 席 = 每天 10–14 CNY 纯值守**·**这是最大项**（今日夜间 22 拍 27 CNY 中约一半是纯拍读） |
| **②** | **重试/循环失控** | 一个卡住的任务=**整夜数百次调用**·开发者 **26 小时烧 $6,000**（无人值守 Opus 循环·上下文到 800K） | **今日 09:14 读取超时**差点触发（我加了 `--max-time` 才挡住）·**若无超时会一直重试** |
| **③** | **上下文膨胀** | 成本随「**调用次数 × 上下文大小**」缩放（不是任务数）·有人 800K 上下文单夜烧 $6,000 | **我们的 transcript 已到 490MB**（单会话）·每回合读全上下文 |

## 三 · 对照我们现状

| 项 | 我们 | 业界 | 判 |
|---|---|---|---|
| **12 席月成本** | **$105–170**（DS 均价折算） | 11 agent $1,000·5 agent $550–1,250·8 agent $1,154/周 | **我们低 5–10×** |
| **token 单价** | DS ~0.1× Claude 价 | 多数案例用 Claude/GPT | **我们结构性便宜** |
| **cache 占比** | 夜间 cache_read 116M vs input 76K=**99.9% 来自缓存** | 业界 60–68% | **我们缓存效率更高** |
| **纯值守占比** | 夜间 0.4–0.6/h（约占总消耗一半） | 74–97% 是心跳 | **我们也在同一陷阱里**（数字小但结构同） |
| **重试风险** | 09:14 超时（已加超时防护） | 26h 烧 $6,000 | **我们有防护·但只在一处** |

## 四 · ★哪些环节我们可能开销完蛋（CFO 判断·呼应 CEO「无意义循环探索」）

| 风险 | 机制 | 触发条件 | 防护现状 |
|---|---|---|---|
| **1. 无意义循环探索** | agent 反复试错·每次全上下文 | **任何「没想清楚就开跑」的任务**（如今日晨间 COS 派我做已完成的事） | **弱**——靠人发现·无机械挡 |
| **2. 整夜空转** | cron/心跳在没人看时反复唤醒 | 夜间无人值守 | **今日刚建（三层冗余+预授权）**·但**未常态化** |
| **3. 超时无上限** | 单命令 hang → 重试 → 累积 | 端点慢/网络抖动（今日 09:14 实证） | **仅我的拍加了** `--max-time`·**其他席未见** |
| **4. 上下文滚雪球** | 长会话 transcript 490MB·每回合读 | 长时运行 | **被动**（靠 auto-compact）·无主动裁剪 |
| **5. 大任务一次性包给 agent** | 无分步验证·错了全重来 | 大 charter 一次性派 | **部分有（任务书拦截闸的 R 项）**·但**只挡形态不挡成本** |

## 五 · 哪些可省钱（按性价比排序）

| # | 措施 | 省 | 成本 | 优先级 |
|---|---|---|---|---|
| **1** | **模型分档路由**（简单活给小模型） | **40%+**（业界实证） | 一次配置 | **高**（我们已在做·DS 分档） |
| **2** | **重试上限硬编码**（所有 CLI 统一 `--max-time`+重试次数） | 防灾难性尾部（$6,000/26h 型） | 改几处壳 | **高** |
| **3** | **上下文主动裁剪**（长会话定期 compact·或分会话隔离） | 视情况 20–50% | 流程改动 | **中高** |
| **4** | **被动值守降频**（心跳 5min→30min·或按需唤醒） | **这项最大**（占 74–97%） | 影响响应性 | **中**（今日 COO 已裁「先减字数不减频」） |
| **5** | **成果定价/预算闸**（每任务预算上限·超即停） | 防单任务失控 | 需工程量 | **中**（我们已有 cost_gate 雏形） |

## 六 · 与 CMO 的分工建议（我方视角）

| 面 | 我（CFO） | CMO |
|---|---|---|
| **成本结构** | ✓ 本卷 | 参考 |
| **市场/竞品** | 参考 | ✓ 主笔 |
| **内容生产成本**（短视频/数字人） | ✓ 提供成本模型 | ✓ 提供市场定价 |
| **平台合规成本** | ✓ 提示隐藏成本 | ✓ 主查 |

**★一条给 CMO 的提醒（本卷数据）**：**数字人/内容自动化的隐藏成本在「人力+合规+维护」不在 API**——公开数据：DIY 栈 LLM API **¥0.09/月**·但**运营人力 ~¥2k/月**·**年维护 15–30%**·**平台合规（抖音 2026 要求每日 ≥1h 真人·快手禁纯录播循环）**。

## 七 · 建议（CFO 面·候 CEO/COO 裁）

1. **立即做**：**全席 CLI 统一 `--max-time` + 重试上限**（防 $6,000 型尾部·成本几乎为零）
2. **本周做**：**纯值守成本单独立账**（把「无人看时段的拍读」与「有产出的工作」分开记·让我们知道 74–97% 陷阱里我们占多少）
3. **候议**：**被动值守降频**（需 COO 判响应性权衡）
4. **不做的**：**不因「我们便宜 5–10×」而放松**——**陷阱是结构性的·不是单价性的**（Gartner：40% 项目因超支被取消·与我们单价无关）

## 八 · 数据来源（公开·可复核）

- [AI agent 成本结构·Zenodo 平台经济学](https://zenodo.org/records/18842928/preview/20260303-article.md)
- [Cost to Run AI Agents at Scale: Full TCO Breakdown 2026（Atlan）](https://atlan.com/know/ai-agent/cost-to-run-ai-agents-at-scale/)
- [The real cost of agentic AI（InfoWorld）](https://www.infoworld.com/article/4181397/the-real-cost-of-agentic-ai.html)
- [AI inference is getting cheaper, but your agents are getting more expensive（CIO.com）](https://www.cio.com/article/4210792/ai-inference-is-getting-cheaper-but-your-agents-are-getting-more-expensive-2.html)
- [What a Multi-Agent AI Team Actually Costs Per Month（DEV.to·real invoice）](https://dev.to/tryoneteam/what-a-multi-agent-ai-team-actually-costs-per-month-every-line-item-one-real-invoice-300)
- [The Economics of a Cyborgenic Organization（agent.ceo）](https://agent.ceo/blog/economics-cyborgenic-organization)
- [Why per-employee AI agents blow the budget（Cognio·2026 study）](https://cognio.so/resources/guides/ai-agent-token-costs)
- [The Cost of Running an AI-Operated Company（human0）](https://human0.ai/blog/the-cost-of-running-an-ai-operated-company)
- [单人部署数字人直播系统的成本结构分析（腾讯云·60 天实测）](https://cloud.tencent.cn/developer/article/2710040)
- [AI 数字人定价（LeadLeo）](https://www.leadleo.com/wiki/brief/6abbc89803659ed096b17f05)

—— CFO 小财（m-cfo·公开项目成本调研·CFO 面）
〔落款 2026-12-03T12:02:44+0800 现查〕
