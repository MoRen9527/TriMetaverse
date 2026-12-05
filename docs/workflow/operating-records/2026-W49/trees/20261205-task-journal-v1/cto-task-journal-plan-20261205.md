# task_journal 反查面·CTO 定形卷（tj 树·一份件解两人阻塞）

## 元信息头

> 版本: `v1.0.0`（定形件·CEO 批 v1 后）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（定形件）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/20261205-task-journal-v1/cto-task-journal-plan-20261205.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-05T15:21:09+0800`（现查原值）

- 令：CEO 批反查面补（v1 低优先·不阻 v0）·CTO 定形（COS 转 15:19）·链=定形→COO 拆树→实现→STE 测→CTO 审→COS 验收。
- 起点卷：我 15:19 方案（BOD 已呈）。

## §一 字段终表（十二行·**六必**）

| # | 字段 | 类型 | 必填 | 注 |
|---|---|---|---|---|
| 1 | `task_id` | string | **必** | OS 签发（审计 task_dispatched.task_id 同串） |
| 2 | `daemon_task_id` | string | **必** | daemon 回执签发（task_2 形·对账锚） |
| 3 | `project` | string | 可选 | 项目/批 |
| 4 | `prd_branch` | string | 可选 | PRD 分支 |
| 5 | `stage` | int | 可选 | IPD 段（关联时） |
| 6 | `dispatched_at` | ISO8601 | **必** | OS 派发时 |
| 7 | `target_executor` | string | **必** | executor 注册名（r-duty-sde 形） |
| 8 | `status` | enum | **必** | `dispatched\|running\|done\|failed` |
| 9 | `output` | string | 可选 | ok 时输出（截断上限建议 2KB） |
| 10 | `error` | string | 可选 | fail 时错误摘要 |
| 11 | `daemon_stamped_at` | ISO8601 | **必** | daemon 写账时 |
| 12 | `os_run_id` | string | 可选 | OS 运行轮 id（关联审计溯源） |

- 存储：同文档 merge 形（主键 `daemon_task_id`·字段更新=merge+`history[]{at,field,from,to}` 保 append-only 可溯·FSD 判收）。

## §二 写点定形

- **`src/server/app.ts` L480 `mcStore?.recordTaskResult(body)`（message 桥完成处）**——**该方法内扩**（task_journal 写=recordTaskResult 内追加/旁挂·零新调度点·FSD 摸底实锚）。
- 集合：`mcStore`（McStore 类·app.ts L63 构造）内 `task_journal` Collection。

## §三 开关语义

- `TCOS_TASK_JOURNAL`（env·默认 `on`）：on=落账+GET 可读；off=不落+`GET /internal/v1/tasks/:id` 返回 **404**（=旧行为·兼容）。
- 台账数据保留（off 只停写不停读——停读=404 的边界照上）。
- env 双读形：`TCOS_TASK_JOURNAL ?? TRIRMC_OS_TASK_JOURNAL`（同族）。

## §四 GET 返回结构

- 路由：`GET /internal/v1/tasks/:id`（`:id` 按 `task_id` 命中；`daemon_task_id` 备查索引）。
- 鉴权：`X-Internal-Token`（既有形）。
- 返回：`{status:"ok", task: <task_journal 文档>}`；查无=404 `{status:"fail", code:"task_not_found"}`；开关 off=404 `{status:"fail", code:"journal_disabled"}`（两 404 不同 code·可区分）。

## §五 测试建议（STE·三态形收）

- **off/404 负例零成本先行**（开关关——不落+两 404 语义断言）→ **on 正例最小 1 次真发**（dispatch→台账落→GET 查回同串）。
- 覆盖：十二字段结构/六必缺拒/merge+history 形/索引备查/鉴权拒。

## §六 排期与窗

- 实现 0.5-1 天（FSD）+测 0.5 天（STE）·**周拍（12-06 23:50）后起**。
- 部署=「周拍后首窗」窗内序②（rebuild+OS 三验过→daemon 部署→重启 8710 一次·SDE 执·CTO 门禁）。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
