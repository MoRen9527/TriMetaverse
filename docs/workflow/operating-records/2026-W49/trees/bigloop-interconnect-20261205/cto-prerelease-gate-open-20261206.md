# 预发布闸开宣布卷（门一·CTO 落卷）

## 元信息头

> 版本: `v1.0.0`（宣布卷·门一闸开）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（宣布件·按需）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/bigloop-interconnect-20261205/cto-prerelease-gate-open-20261206.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-06T17:30:00+0800`（现查原值·同日）

## §一 · 宣布（预发布闸开）

**fade-001 研发版（dev）→预发布版（rc）受控推进=闸开宣布**——依据门一四件面：

| 件 | 状态 | 证据 |
|---|---|---|
| ①修复冻结 | **达** | mock 面**连续 4 run 全过**（085954Z/090709Z/091359Z/092137Z·chain_end ok×4） |
| ②mock 达线 | **达** | mock 联审面 4 连过含（judge 面照） |
| ③CFO 预授权 | **候**（件形齐·首 rc 授权签候 rc.1 run 建） | cost-preauth 件形 3f386717e |
| ④CTO 技术门 | **达** | 版本分层落码+治件+隔离+三/四/五/六免全绿核过 |

## §二 · 序（死锁解·宣布先行）

1. **宣布卷=闸开预备**（本卷·③注「签候 rc.1 run 建后」）。
2. **rc.1 run 建**（run_id 形=`rc.1-ignite-<TS>`·转号 `0.<m>.<p>-rc.1`+version-manifest `tier: prerelease`）。
3. **CFO 签**（cost-preauth.json 对 rc.1 run_id 面）。
4. **首 rc 真跑**（真出分+进化意见书=rc 合格 run）→ COS 验收 → 报 CEO。

## §三 · 边界照

- 研发 mock 面全免照（六免齐·不产待批件·mock-charter-staging 隔离）。
- plain/真跑面照（cost_preauth+联锁 机械拦·exit4）。
- 本宣布=CTO 面（CEO 授权「时点由你定」照·落卷即时呈 BOD 转 CEO 知情）。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
