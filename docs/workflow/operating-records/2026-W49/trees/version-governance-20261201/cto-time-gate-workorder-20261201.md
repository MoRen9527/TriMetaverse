# 写时刻机械闸 enforce 施工单（CEO 23:44「直接上」·CAO 3e8a265 三层形·CTO 三误伤面裁定并入）

## 元信息头

> 版本: `v1.0.0`（新件·major.minor.patch）
> version_approved_by: `pending`（新件首发·版本号批归 CEO/COS 面定）
> cao_reviewed_by: —（未审）
> cao_review_at: —（未审）
> cao_review_ref: —（未审）
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/version-governance-20261201/cto-time-gate-workorder-20261201.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: 2026-12-01T23:49:30+0800（date 现查原值·写前跑）

> 令源：CEO 2026-12-01 23:44「直接上」（经 COS 逐字转·不走 observe）+ CAO 出形 `3e8a265`（三层形）+ **CTO 23:41 三误伤面裁定**（本单 §二 已并入）
> 落款：%cI 代引

## §一 交付件

**新件**：`TriMetaverse/.claude/hooks/time-gate-hook.mjs`（node ESM·结构仿现役 `d47-gate-hook.mjs`）

**触发面（挂载行=CEO 直接确认后由挂载面添加·FSD 不改 settings.json）**：
```json
{ "matcher": "Write|Edit|SendMessage", "hooks": [{ "type": "command", "command": "node \"$CLAUDE_PROJECT_DIR/.claude/hooks/time-gate-hook.mjs\"", "timeout": 15 }] }
```

## §二 规则（CTO 裁定·三误伤面钉死后生效）

1. **代码域豁免（最关键·否则首日瘫）**：Write/Edit 目标路径命中 `src/**`、`**/scripts/**`、`*.ts`、`*.py`、`*.sh` → **直接放行**（不受本闸任何规则约束）。
2. **三可疑形态**（仅对 SendMessage 内容 + `*.md` 写盘）：
   - 模糊段：正则 `\d{1,2}:\d{2}:xx`（区分大小写·xx 字面）
   - 未来时点：内容中 `HH:MM:SS` 或 ISO 时刻 **晚于当前系统时钟**（复用 D-47 v1.2 判定逻辑·容差照 v1.2=5s）
   - 命令串时点：内容含 `$(` 或反引号包裹 `date` 命令（`\$\((?:[^)]*)date[^)]*\)` / `` `[^`]*date[^`]*` ``）
3. **⟦TS⟧ 代填（正向面）**：内容含 `⟦TS⟧` → hook 以 updatedInput 改写为**当前时刻现查原值**（ISO8601+时区形 `YYYY-MM-DDTHH:MM:SS+0800`）——与 DP-052 占位符机制同构（非语义记号·防模型自填）。
4. **拒写条件（精确形·防误伤二）**：**含可疑形态 ∧ 无 ⟦TS⟧** → 拒（exit 2+原因）。**仅含已过合法时刻的旧文重写不拦**（旧时刻不属可疑形态）。
5. **白名单配置形**：代码域后缀表+豁免路径前缀表=常量数组（可配置）；引用块/历史原文误伤**归第三层纪律抽检**（本脚本不实现引用识别）。

## §三 探针六用例（FSD 自测必跑·我复核复跑）

| # | 用例 | 期望 |
|---|---|---|
| 1 | 手写未来时点（当前+10min）进 SendMessage | **拦**（拒因=未来时点） |
| 2 | 模糊段 `23:27:xx` 进 md 写 | **拦**（拒因=模糊段） |
| 3 | 反引号包 date 命令串进 md 写 | **拦**（拒因=命令串） |
| 4 | 内容含 ⟦TS⟧ | **代填成功**（输出=现查原值·放行） |
| 5 | 写 `xxx.ts` 含 `$(` | **放行**（代码域豁免） |
| 6 | 旧文重写（含已过合法时刻） | **放行**（非可疑形态） |

## §四 上线编排（A/B 两段）

- **A 段（FSD+CTO·本单）**：脚本+自测六用例→FSD 交→**我复核（探针复跑+代码读）**→交「改装件+探针读数」。
- **B 段（CEO 直接确认·不可由 peer 转达替代）**：`settings.json` 挂载 enforce 条目（§一 JSON 行）——**配置面变更须 CEO 直接确认**（本席纪律正身：权限/配置变更须用户直接确认·peer 转达不作数）→件齐后经 BOD 呈 CEO 请直接令（或 CEO 于董事会窗口直接挂载）。
- **落卷**：上线时刻 journal+commit 留痕（B 段完成后我落）。
- **CAO 误伤判据**（误伤率≤5%/三族/真阳性≥1）**转 enforce 后读数面**照用。

## §五 全席知会 + 误伤上报通道（CAO 23:47 缺口补·enforce 无 observe 缓冲故必带）

**知会形**（B 段上线同刻·COS 面全席通知）：写明「写时刻闸 HH:XX 起 enforce·被拒形态三类·⟦TS⟧ 用法·误伤如何上报」。

**误伤上报通道**：
- **上报面**=**COS 收口台账**（journal 一条：`time_gate_false_positive {seat, tool, snippet_sha16, reason_code, at}`——**值面只投片段指纹不贴原文**（D-46 同族）+TMV 当周 operating-records 落一条）。
- **上报 SLA**：被误拦席**不得绕道**（换形/重试=违纪律）——**停+报**：立即报 COS（台账挂）+通知 CTO（我面判定：白名单扩 or 规则修）；**我面回执 SLA=当拍 2 小时内**定白名单/规则处置；规则修改走「CTO 裁+呈报 BOD 转 CEO」同前。
- **三族登记**（CAO 判据读数面）：未来时点/模糊段/命令串三族逐族计数+**逐条读件定性**（D-101 形·不只报数）；误伤率>5% 或出现作业阻断=触发规则修。

---
小狄（CTO）·落款=%cI 代引（本件 commit 时戳）
