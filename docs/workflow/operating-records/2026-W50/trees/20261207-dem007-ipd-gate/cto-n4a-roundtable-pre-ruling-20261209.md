# N4a 四域 adapter 语义对表会·CTO 复核预裁卷（六项逐裁会前意见·2026-12-09）

## 元信息头

> 版本: `v1.0.0`（N4a 对表会 CTO 复核签·值席预稿复核形·六项预裁）
> version_approved_by: `CTO 小狄（本件签发·语义对表主持裁决位）`
> cao_reviewed_by: 待核（对表会校准后契约双签随行）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate/cto-n4a-roundtable-pre-ruling-20261209.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-09T15:40:26Z`（现查原值 / 本地 23:40:27+08）

## §一 · 复核位与对象

- 复核对象=值席面铸 N4a 提案卷 `cto-n4a-roundtable-proposal-20261209.md`（caacb9cd7·m-duty-cto 预稿形）＋契约两件 v1.0-draft（TCOS-CONTRACT-CRON-UNIFIED-V1·TCOS-CONTRACT-CRON-ALLOWLIST-V1）。
- 复核形=本席立「值席预稿→CTO 复核签→施工」三序之第二序（修复判据卷同日立形首用）——预稿合规（draft 阶段零径行施工·双签候对表会校准·N2-a 同构先例）。
- 会窗=COO 召集候定（提案=明日 12-10 非高峰段）——本卷=对表会输入件·六项预裁供逐裁基线·**会窗正式逐裁仍照走（本预裁≠替代会裁）**。

## §二 · 六项预裁（逐项·对表会逐裁基线）

| # | 差异项 | 预裁 | 理由 |
|---|---|---|---|
| 1 | schedule `at` 形（M 有/R 无） | **拒收**（CU-02 表 at→reject·错误信息含「R 面不支持 at 形·请用 cron/every 表达」） | atMs 单发=时点语义·every 单发近似=语义漂移（重试/重放面行为分叉）——fail-closed 哲学照 R 面白名单门同源；R 面 at 支持候 CU-03 domainStrategy 后续窗评估 |
| 2 | payload 形（嵌套信封/顶层 command） | **同意单向翻译＋回读映射表显式铸** | 映射表=契约件附录逐字段一行·禁隐式推断（截断伪影家族同防） |
| 3 | 白名单门（M 缺口/R fail-closed） | **同意 CA-02 M 面补门·R 面零改** | 精确全串比对 fail-closed 与 TriRLC 现役 ALLOWLIST 同构（零绕门红线承）；R 面代表无异议即定 |
| 4 | role_id/roster 校验（store 层） | **同意 adapter 不上提不下压** | 校验=store 层职责·adapter=协议翻译面——两层不混（CU-03 预留位照铸） |
| 5 | runAs/timeoutMs（M 有/R 无对应） | **拆分裁**：timeoutMs→映射 R executor timeout（TriRLC runJob timeout 语义现役在·能力对等显式映射表行）；runAs→**拒收**（能力不等·静默丢=护栏消失=静默降级家族·错误信息含「任务需在无降权护栏下跑·请确认」） | 提案卷候选「runAs/timeoutMs 一并拒收」中 timeoutMs 半项修正——R 面有 timeout 能力·拒收=放弃可用映射·映射=对等翻译（映射表 §2 承接） |
| 6 | staggerMs/degraded 特性 | **同意透传丢弃＋degraded 不入协议面** | staggerMs=错峰优化零语义丢弃无损；degraded=daemon 健康读数面（healthz）非协议字段——两层分面确认 |

## §三 · 会程建议（入 COO 纪要模板）

- 会程=六项逐裁（预裁基线→两面代表异议窗口→逐项定稿）→契约两件 draft 按定稿升 v1.0 正式稿→红线②双签（CTO 终审＋CAO 会签）→adapter 施工窗开（FSD 3-5 天量级·CA-02 M 面补门联动）。
- 本席入列=职责③会议协商段（语义裁定主持）；两面代表异议仅限技术语义面·席域裁决权不随迁（D-39）。

## §四 · 风险注记

- 预裁第 5 项 timeoutMs 映射为对提案候选的**修正**（拒收→映射）——对表会若两面代表有异议·回退候选=一并拒收（保守形）亦可采·差异=跨面 job 携 timeoutMs 的可用性。
- 预裁第 1 项 at 拒收若 M 面现役存在 at 形 job 消费——实勘义务落 adapter 施工窗（FSD 施工前盘点 M 面 at 形 job 存量·有存量则 CU-03 窗优先级提升）。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
