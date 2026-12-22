# CTO 裁定卷 · DEM-055 增补十五（会签口径由 CTO 决定）——域信息面口径定谳

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/cto-dem055-amend15-domain-metrics-caliber-verdict-20261222.md
- syncMode: 待审期评估卷（池条附件位·D-116·批前零动工）；CTO 依 CEO 增补十五授权裁定
- lastSyncedAt: 2026-12-22T11:36:37Z（+08=19:36·date 现查原值）
- 依据: CEO 2026-12-22 19:36 口谕（6eb67b989·DEM-055 增补十五：⑤ 会签口径由 CTO 决定·并令四方修订方案）；v2 §五 域信息面提案；COS 面卷补注（19:36）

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
                      "cacheReadTokens": n, "totalTokens": n},
            "week": { ... } },
  "resources": { "procs": n, "rssMb": n, "hostTotalMb": n, "hostAvailMb": n },
  "work": { "tasksToday": n, "deliversToday": n, "sendMessagesToday": n }
}
```

- **estCny 字段移除**（金额不归域 daemon）——CFO 需要时按 tokens×其计价表自算。
- 数据源：cost ← agent-core loop_end usageSummary（试点补 usage journal 落盘）；seats/onduty ← registry 心跳；resources ← 域进程快照；roster ← source-agents。
- 口径变更：向 CTO 提→CTO 裁→知会 COS 台账。

## 四 · 生效与知会

- 生效：批后试点实施时按此口径执行（D-116 批前零动工）。
- 知会：CFO 执行面（m-cfo）·CHO 执行面（m-cho）——本席已发；COS 台账承录。
- 关联：v2 卷 §五（8f77a829f）· v3 卷（0dde95d4e）· 增补十四 d8fcd9f8c · 增补十五 6eb67b989。

## 使用依据

- CEO 增补十五（6eb67b989·19:36）· 增补十四（d8fcd9f8c）
- v2 CTO 面卷 §五（域信息面提案）· 四方合流 v2（23b806ac1）
- agent-core loop.ts loop_end.usageSummary（数据源实锚）
