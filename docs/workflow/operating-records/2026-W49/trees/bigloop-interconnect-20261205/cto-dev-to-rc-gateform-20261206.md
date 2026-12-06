# 研发→预发布（dev→rc）判据+时点（CTO 定形·CEO 授权「时点由你定」）

## 元信息头

> 版本: `v1.0.0`（门一判据定形·宣布权 CTO）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（定形件·按需）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/bigloop-interconnect-20261205/cto-dev-to-rc-gateform-20261206.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-06T16:36:00+0800`（现查原值·同日）

## §一 · 门一四件判据（到预发布版）

| 件 | 判据 | 验面 |
|---|---|---|
| ①**修复冻结** | 研发版基础设施修件集**冻结**（自本件签发后不再落修件）·mock 面连续 **3 run 全过**（三免齐：charter/cost/preflight） | journal mock 面 + 修件 commit 计数 |
| ②**mock 达线** | mock 联审 2/7 席数据面过关（schema 齐+分数产出·`FADE_MOCK=1`+`devmock-` 面） | mock run journal |
| ③**CFO 预授权** | cost-preauth 件形齐（`3f386717e` 面：cap_cny≤10/expires_at/run_id/version_tier 四态）+首 rc run 预授权签 | 件面+四态断言 |
| ④**CTO 技术门** | 版本分层落码全绿（门一/二断言 1c32b8d+三免+联锁+exit4 全件核过） | 测试读数+我核 |

## §二 · 时点与宣布

- **宣布权=CTO**（四件齐后由我宣布「预发布闸开」·宣布落卷=TMV operating-records 面）。
- **宣布前置**：四件齐+**mock 连续 3 run 全过**（稳定性样本）——现势评估：三免刚齐（预跑面待验）·**预计宣布窗=今晚 mock 面验过后**（具体时点=四件齐时我落卷宣布）。

## §三 · 版本号落点与升级动作序

1. **版本号**：`0.<m>.<p>-dev.<n>` → **`0.<m>.<p>-rc.1`**（version-manifest 面 `tier: prerelease`+`mock:false`）。
2. **动作序**：a 研发版冻结（修件停落）→ b 版本号转 `-rc.1`+manifest 面 → c CFO 预授权件签（首 rc run·`cost-preauth.json` 面）→ d **首个 rc 真跑**（真出分+进化意见书产出=rc 合格 run）→ e COS 验收+报 CEO。
3. **研发阶段 mock 照**：其间评审走 mock 形（不产真意见书·`mock:true` 全链水印照）。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
