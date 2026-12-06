# dsh 14 席注册面修法 · 方案 v1.2（生成件形·修正 v1.1 扫描形）

## 元信息头

> 版本: `v1.2.0`（注册面修法·修正版）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（方案件·按需）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/20261205-os-a-migration/cto-dsh-registry-fix-v1.2-20261206.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-06T10:26:00+0800`（现查原值·同日）

- **v1.1 推翻依据（SDE 两实锚）**：①count=1 根因=`find -maxdepth 2 -type f` 只见 1 浅层 JSON（`r-duty-sde.json`）②**session-<uuid>/ 内无 .json**（=session.lock+session.v4.jsonl.zstd）→**扫深提不到 JSON·backfill 形不可行**。
- **v1.2 正形=每席注册 JSON 生成件**（`<seat>.json`——name/sessionId/cwd/status/updated_at·sessionId 源=workspace `r-duty-{seat}` 下最新 session-<uuid> 目录名·与 COS 巡检 id 文件同族形）——**不需从 session 目录提取 JSON**（目录名即 uuid 源）。

## §一 · 写面（谁写/何时写）

| 写点 | 谁 | 何时 | 形 |
|---|---|---|---|
| **主写** | 各席 launcher（r-duty-{seat} 启动器·同族 COS 巡检 id 文件形） | 启动时（session uuid 已知后） | `<seat>.json` 覆盖写（name/sessionId/cwd/status/updated_at） |
| **兜底写** | daemon（TriRMC app.ts spawn 成功处） | spawn 后 | 同上（缺即写） |
| **缺席补写** | 补写脚本（SDE 一次性） | 部署后一次 | 扫 `r-duty-{seat}` workspace（最新 session-<uuid> 目录名）→生成 13 席 `<seat>.json` |

## §二 · 三验（不变）

1. `dsh listAgents`=**14 席**（真命令读数）。
2. 按席名投递=**200**（抽 2 席）。
3. spawn 带席名能起（抽 1 席）。

## §三 · 边界/回滚

- 不改 dsh 本体（写其 sessions 目录约定文件）；daemon 码变=TriRMC 面（拍后部署窗照）。
- 回滚=删 `<seat>.json` 生成件（原深扫面不变）。
- 实装=FSD/SDE；验证=STE 独立读数；门禁=CTO。

## §四 · 修点定形（STE 三验 b 红根因·2026-12-06 增补）

- **b 红实锚**（STE 0610770b）：POST /internal/v1/agents/{seat}/message→502 `bridge_failed`·body=`dsh ... --session-id r-duty-ste ...`——**bridge 把席名当 session-id 传 dsh**；而扁平件 `r-duty-rdt.json` session_id=真 UUID（…6c8c44f1）——**读/用两面不一致**（listAgents 读扁平层·sendMessage 用席名）。
- **修点**：session-bridge 的 **sessionId 解析三阶**（`resolveSessionId(seat)` 纯函数·可测）：
  1. registrySnapshot.sessionId（daemon 读扁平件时带出）
  2. 直读 `<seat>.json` 的 session_id（UUID）
  3. 回退席名（旧形·兼容）
- 改动面=一取面（send/spawnSession 的 `--session-id` 参数值来源）·纯函数+单测；c 绿（spawn 直起健康）不动。
- 落点=TriRMC 面（排拍后部署窗·同 v1.2 码面三写点连办）。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
