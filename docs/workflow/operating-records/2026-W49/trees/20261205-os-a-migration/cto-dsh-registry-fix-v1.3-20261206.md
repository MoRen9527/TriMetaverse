# dsh 14 席注册面修法 · 方案 v1.3（b 面第三层·cwd/workspace 归属）

## 元信息头

> 版本: `v1.3.0`（b 面三层递进·第三层修点）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（方案件·按需）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/20261205-os-a-migration/cto-dsh-registry-fix-v1.3-20261206.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-06T10:37:00+0800`（现查原值·同日）

- **b 面三层递进实锚**（STE 复验·手工复现零成本全路径）：①席名当 session-id（**v1.2 已修**·body 现显真 UUID ✓）→②UUID 面 ✓→**③现行红=`dsh: session "session-06c0b91e-…" was recorded in "/home/fleet/.dsh-workspaces/r-duty-ste", not "/tmp"`**——**dsh session 绑定 workspace 目录**·bridge 调 dsh 的 cwd 不匹配→拒。
- 定性：非回归·是下一层（v1.2 解析生效实证=body 真 UUID）。

## §一 · v1.3 修点（cwd/workspace 归属面）

1. **主修**：session-bridge send/spawnSession 调 dsh 时 **cwd 切到该席 workspace**（child_process spawn/exec 的 `options.cwd`）。
2. **workspace 派生**：`resolveSeatWorkspace(seat)`——**以 dsh 报错原文形 `/home/fleet/.dsh-workspaces/<seat>` 为真位基准**（注意：与 v1.1 backfill 扫的 `.dsh/workspaces`、SDE a 裁 mkdir 位存在两形差——**SDE/STE 现探真位后落值**·禁推定）。
3. **参数面深探**（并行）：`dsh --help`/headless app 参数面查是否有 cwd/resume 专属参数——**有则优先用参数形**（不改 cwd 亦可）；无则 options.cwd（本条默认）。
4. **形**：`--session-id=<扁平件 UUID>` + `cwd=<席 workspace>` 同席配对（跨席串用=断言拒）。

## §二 · 验（b 面复验）

- `POST /internal/v1/agents/{r-duty-ste,r-duty-cso}/message`→**200**（body 无 bridge_failed）
- 若 200 后 LLM 面凭据类=另一层（da-2 面已绿·fleet 面探）

## §三 · 边界/回滚

- 不改 dsh 本体；bridge 面改=TriRMC（拍后部署窗连办·与 TS18046 小修同窗）。
- 回滚=revert cwd 注入 commit。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
