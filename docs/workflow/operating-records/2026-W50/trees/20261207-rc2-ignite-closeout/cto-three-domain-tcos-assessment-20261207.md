# 三域接入 TCOS·评估卷（CEO 21:2x 令·不真接·029 照·量级输入非替代 DEM-030 规划）

## 元信息头

> 版本: `v1.0.0`（三域接入评估卷）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-rc2-ignite-closeout/cto-three-domain-tcos-assessment-20261207.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-07T21:27:47+0800`（现查原值·同日）

## §一 · 逐域三行账（实勘锚·活体现读）

**TriRLC（8711·本机）**
- daemon 面：healthz ✓（trilc·mc_link connected）/notify 面 ✓（app.ts obs 卡 `/internal/v1/notify` 同构在）/cron/agents：**GET /internal/v1/agents ✓+{id}/system-prompt ✓（L2521/2592）·POST spawn/message 端点=缺**（仅 GET 面）。
- OS 接入三件缺：**注册=缺（executor 自注册面 OS 侧已有·daemon 侧零改）**；健康检查=healthz 已备（零缺）；**派发面=缺 spawn/message POST 端点（约 120-180 行·照 TriRMC app.ts M1 Phase-2 形移植）**。
- 量级：**≈1-2 天**（app.ts 移植+probe 对表）。

**TriMMC（8712·sg 面·活体 ✓ trimc cron enabled 15 jobs degraded:true 设计内）**
- daemon 面：healthz ✓/notify ✓/**agents 三端点全齐**（app.ts L316 message+L387 spawn——**与 TriRMC 同构·最富面**）/cron ✓。
- OS 接入三件缺：**零缺（接口形=TriRMC 全同构）**——只差 OS 侧 dispatch 面加第二 target（capability-router 域路由·跨机面=sg 侧网络位）。
- 量级：**≈0.5-1 天**（OS 侧 router 加 MMC target+跨机探活；8712 面零码改）。
- 附注：**跨机面=sg**（8712 在 sg·OS 在河源——dispatch 走 ssh 隧道/内网直连形候裁·量级含网络面）。

**TriMLC（8713·本机·活体 ✓ trimlc mc_link connected）**
- daemon 面：healthz ✓/notify ✓/cron ✓（fade011 族）/agents：**GET 两端点 ✓（L2321/2392）·POST spawn/message=缺**。
- OS 接入三件缺：同 RLC——**派发面=缺 spawn/message POST（≈120-180 行移植）**+**cron API 分野**（M 面 job 形不同构=不改·OS 一期不触 cron 面）。
- 量级：**≈1-2 天**（同 RLC 移植形）。

## §二 · TriRMC 首腿可复制性读数

| 件 | 可复制性 |
|---|---|
| unit 三件套（StartLimit/EF 形/cwd+User） | **照抄**（tcos.service 形全同·改 port 名） |
| 注册调用形（executor 自注册+audit journal） | **照抄**（OS 侧件·零域差异） |
| healthz 正名形 | **照抄** |
| spawn/message POST 端点 | **按域移植**（RMC app.ts M1 Phase-2 形→MMC 已有零改／RLC·MLC 移植 120-180 行） |
| 8712 值席组宿主形态 | **按域改**（MMC=值席组宿主·agent 注册形=组面非单席·dispatch target 语义候裁） |
| 8713 cron API 分野 | **硬缺口=不改**（M 面 cron 形不同构·OS 一期不触 cron——省面） |

**硬缺口清单**：①RLC/MLC 缺 POST spawn/message（移植件·非缺能力）②MMC 跨机网络面（sg 侧 dispatch 通道形候裁）③MMC 值席组语义（组面 vs 单席·executor employeeId 语义候裁）——**无不可克服缺口**。

## §三 · 三域排期建议（顺序+工期·可并行标注）

1. **MMC 先（0.5-1 天）**：接口最富（全同构）·只 OS 侧加 target——**与 RLC/MLC 移植可并行**（不同仓不同人面）；跨机通道形先裁（SSH 隧道 bod-dsh-tunnel 在役形可复用）。
2. **RLC 次（1-2 天）**：本机同机面（无跨机）·移植+probe。
3. **MLC 末（1-2 天）**：同 RLC 形·且 cron 面明确不触（省面）。
- **总工期**：串行≈3.5-5 天·**MMC 与 RLC 可并行→≈2.5-3.5 天**（单 FSD 面；若 SDE 并行 unit/起服面再压）。
- **前置**：每域照 TriRMC 四锚验收形（unit/healthz/audit/真跑一发）·probe 席域内名（r-duty-* / l-* / m-* 形对表注册表）。

## §四 · 与 DEM-030 关系句

本评估=**DEM-030 统一规划的量级输入**（逐域缺件/行数/工期/并行面实测底）·**非替代规划**——030 排期/优先序/批面照其自身流程走·本卷供其 §量级 表直接引用。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
