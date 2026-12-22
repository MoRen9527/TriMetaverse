# CTO 裁定卷 · DEM-055 增补十五（会签口径由 CTO 决定）——域信息面口径定谳

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/cto-dem055-amend15-domain-metrics-caliber-verdict-20261222.md
- syncMode: 待审期评估卷（池条附件位·D-116·批前零动工）；CTO 依 CEO 增补十五授权裁定
- lastSyncedAt: 2026-12-22T11:36:37Z（+08=19:36·date 现查原值）
- 依据: CEO 2026-12-22 19:36 口谕（6eb67b989·DEM-055 增补十五：⑤ 会签口径由 CTO 决定·并令四方修订方案）；v2 §五 域信息面提案；COS 面卷补注（19:36）
- r1 修订: 2026-12-22T11:41:39Z（CFO 回执二问·cacheWriteTokens 不增列·totalTokens 定义·§五）+ CHO 消费面注记采纳（§六）

## 一 · 裁定（会签口径）

**不设 CFO/CHO 事前会签前置门。** CTO 依 CEO 授权直接定口径（v2 §五 + 本卷收紧）；定后**知会 CFO、CHO 执行面**（本席已发知会）。CFO/CHO 如对消费口径有异 → 向 CTO 提口径修订（口径变更归 CTO 面裁·知会 COS 台账）。

## 二 · 口径归属（三句）

| 面 | 归属 | 说明 |
|---|---|---|
| **运行事实量**（tokens/调用数/席状态/心跳/资源）| 域 daemon 为真源 | 只报事实·不做解释 |
| **计价 / 金额折算**（estCny 等）| **CFO 面** | 域 daemon 不报金额（estCny 字段=null 或缺省）；CFO 按自家计价表从 tokens 折算 |
| **在岗 / 工时有效性判据** | **CHO 面** | 域 daemon 只报心跳事实（ondutySecondsToday）；「在岗」判据/绩效口径由 CHO 面定 |
| 名册真源 | source-agents（CHO/CAO 员工生命周期链） | 域 daemon 只读·不改名册 |

## 三 · 字段口径定稿（从 v2 §五收紧）

`GET /internal/v1/metrics/domain` → JSON：

```
{
  "domain": "TriRLC|TriRMC|TriMMC|TriMLC|TOS",
  "ts": "<iso8601>",
  "seats": { "roster": n, "resident": n, "active": n,
             "states": {"<seat>": "running|stopped|stale"},
             "ondutySecondsToday": {"<seat>": n} },
  "cost": { "today": {"calls": n, "promptTokens": n, "completionTokens": n,
                      "totalTokens": n, "reasoningTokens": n, "partial": false},
            "week": { ... } },
  "resources": { "procs": n, "rssMb": n, "hostTotalMb": n, "hostAvailMb": n },
  "work": { "tasksToday": n, "deliversToday": n, "sendMessagesToday": n }
}
```

- **estCny 字段移除**（金额不归域 daemon）——CFO 需要时按 tokens×其计价表自算。
- **r1 勘正（§五）**：cacheReadTokens / cacheWriteTokens 两列无此列（数据源 TriModel usage 无 cache 字段）——以 §五 为准。
- 数据源：cost ← agent-core loop_end usageSummary（试点补 usage journal 落盘）；seats/onduty ← registry 心跳；resources ← 域进程快照；roster ← source-agents。
- 口径变更：向 CTO 提→CTO 裁→知会 COS 台账。

## 四 · 生效与知会

- 生效：批后试点实施时按此口径执行（D-116 批前零动工）。
- 知会：CFO 执行面（m-cfo）·CHO 执行面（m-cho）——本席已发；COS 台账承录。
- 关联：v2 卷 §五（8f77a829f）· v3 卷（0dde95d4e）· 增补十四 d8fcd9f8c · 增补十五 6eb67b989。

## 五 · 口径修订 r1（CFO 回执二问·CTO 裁·2026-12-22T11:41:39Z）

**问 1 · cacheWriteTokens 是否增列 → 裁定：不增列·注「无此列」口径。**
实查（TriModel 现形）：TokenUsage = {prompt_tokens, completion_tokens, total_tokens, reasoning_tokens?}（src/usage.ts）；UsageSummary = {calls, tokens, byModel, partial}；agent-core loop_end.usageSummary 即其原形（loop.ts:179）。全部 provider usage 映射均未解析 cache 字段：anthropic.ts、deepseek-anthropic.ts（input_tokens→prompt_tokens·output_tokens→completion_tokens·total=input+output）、deepseek.ts、openai.ts、trimetaverse.ts 及 stream 两 parser（anthropic-sse-parser.ts、openai-sse-parser.ts）。→ **cacheReadTokens 与 cacheWriteTokens 两列同案：数据源无此字段**；v2 §五 列 cacheReadTokens 系提案时按 transcript 四分口径预列，本卷勘正收紧为 {calls, promptTokens, completionTokens, totalTokens, reasoningTokens?, partial}。
候补：若 CFO 面需 cache 分裂对表 → 独立任务（TriModel provider 映射层补 cache_read_input_tokens / cache_creation_input_tokens，≈0.5 人日·候选挂账·非试点必须·需求强度由 CFO 面提）。

**问 2 · totalTokens 定义 → 裁定：= provider usage.total_tokens 原值·不重算。**
Anthropic 形 = input_tokens + output_tokens；OpenAI/DeepSeek 形 = 上游 total_tokens 原值。**现状不含 cache 读写 token**（未解析·见问 1）。跨 provider 可比性注：OpenAI 形 prompt_tokens 是否含 cached 部分由上游口径定（本映射未拆 prompt_tokens_details.cached_tokens）→ CFO 对表按 byModel 分列核。

**CFO 对表面（试点期）**：CFO 以 transcript usage 汇总（cfo-model-burn 同源）对表——预期差异源 = cache 列（transcript 原始 usage 有 cache_read_input_tokens / cache_creation_input_tokens·cost 面无此列）→ 对表以 promptTokens / completionTokens 两列对齐比对；cache 列不入 5% 差异判据（候 TriModel 增列后再入）。差异 >5% 提修订照 CFO 面第四款。

**附 · partial 位**：usageSummary.partial=true 表示有调用 usage 零填（provider 未回读数）→ 域 daemon usage journal 记 partial 位，metrics cost 面带 partial（真=读数不完整注记）。

**r1 收执（CFO 回执·2026-12-22T11:42:46Z）**：CFO 面 r1 无异议。候补需求强度=CFO 面已提 → **挂账**（TriModel usage 映射补 cache_read_input_tokens / cache_creation_input_tokens·≈0.5 人日·非阻塞试点·排期归 CTO 面候窗指派）。cache 列补前，CFO 面以 promptTokens/completionTokens 折算只作**下限（underestimate）标注**·不作实际成本入账（CFO 面口径·理由：cacheR 占比 ~90%+·单价异·无法与四分口径对表）。

## 六 · CHO 消费面注记（采纳）

seats.active 计数与 states（running|stopped|stale）、ondutySecondsToday 均为**运行事实读数**，消费面不得等同「在岗」定性——「在岗」判定归 CHO 面口径（CHO 回执 m-cho 注记·CTO 采纳·字段注记照此引）。

## 使用依据

- CEO 增补十五（6eb67b989·19:36）· 增补十四（d8fcd9f8c）
- v2 CTO 面卷 §五（域信息面提案）· 四方合流 v2（23b806ac1）
- agent-core loop.ts loop_end.usageSummary（数据源实锚）
- TriModel src/usage.ts、src/providers/{anthropic,deepseek-anthropic,deepseek,openai,trimetaverse}.ts、src/providers/stream/{anthropic-sse-parser,openai-sse-parser}.ts（r1 实查·无 cache 字段）
- CFO 回执（口径修订一提·m-cfo）· CHO 回执（消费面注记·m-cho）
