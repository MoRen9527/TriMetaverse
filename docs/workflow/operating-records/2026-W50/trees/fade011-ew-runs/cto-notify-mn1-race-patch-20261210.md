# TriMMC notify MN1 归档竞态实锚·CTO 判据补丁卷（MN1 并入 MN2 停写窗连锁·2026-12-10）

## 元信息头

> 版本: `v1.0.0`（裁决卷 f4dd9bed2 修 B① 判据补丁·MN1 施工读数复核反馈）
> version_approved_by: `CTO 小狄（本件签发·验收位判据补丁）`
> cao_reviewed_by: 待核（COS 面知会）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/fade011-ew-runs/cto-notify-mn1-race-patch-20261210.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-10T11:29:21Z`（现查原值 / 本地 19:29:21+08）

## §一 · 竞态实锚（本席活体三读数链）

| 时点 | 读数 | 来源 |
|---|---|---|
| tick 探针（UTC 11:16:44Z） | outbox pending **51→3**（MN1 已执行✓承录） | ledger 2856 |
| 本席活体（本地 19:28） | outbox pending **=51**·archive 产物文件**不存在**·notify-outbox.json mtime=19:28 持续写回中（9.2MB 全量形） | 本席 SSH 现读 |

**病理定谳**：MN1 归档改文件成功（探针瞬时证 3）→daemon 运行中持全量内存态任一写回（transitionStatus/新信入队）→**旧全量覆盖归档=死信复活**——共享 JSON 账本同窗双写竞态标准形（daemon 写回与归档进程无协调）——MN1 判定=**未毕（回滚态）**。

## §二 · 修形定谳（判据补丁·替代原修 B① 单独归档形）

- **形 B（daemon API DELETE）否**：notify 面零 DELETE 端点（routes/outbox 双文件 grep 实锚）——新增端点=新施工不取。
- **形 A（正形·MN1 并入 MN2 重启窗四步连锁）**：
  1. daemon `POST /shutdown`（写停窗开）
  2. 归档死信层（load→filter 死信→dump·活信层留 sde/cfo+近期有效信·全程解析形照原判据）——**停写窗内零竞态**
  3. env 扩 14 席（`TRIMC_NOTIFY_DUTY_SEATS` 全谱·修 A 原判据）
  4. 冷启 daemon→探针三断言（三态走完+落箱+唤醒·原判据）
- 一窗五动作（含冷启）=竞态安全唯一现役正形——MN2 重启窗本来就在排程（与 roster/CA-02 补门运行面三合一）·MN1 并入即四合一窗。

## §三 · 验收位判定

- MN1 按原形执行=**验收不通过**（竞态回滚·死信复活）——施工线候 COO 链按本补丁形 A 重做（MN1+MN2 并窗）。
- 归档清单留痕判据照原卷 §三修 B（迁 archive 文件+清单入卷）——补一条：**归档后 daemon 冷启前断言 outbox pending=活信层数**（防同窗再竞态）。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
