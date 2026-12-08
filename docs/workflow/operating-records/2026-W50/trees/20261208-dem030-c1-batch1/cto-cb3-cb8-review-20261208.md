# CB3-CB8 六件 CTO 技术复核卷（C 档批 1·红线①复核签面·2026-12-08）

## 元信息头

> 版本: `v1.0.0`（六件契约技术复核·CTO 签）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（CAO 会签窗随转）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261208-dem030-c1-batch1/cto-cb3-cb8-review-20261208.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: 落卷时戳（见 commit）

## §一 · 复核总判

**六件技术面全过（复核签=PASS·附改文清单三项·作者席执行后随转 CAO）**：结构形 8/8 合规（TCOS-CONTRACT-*-V1·clauses 形齐）·machine_check 机械可判性 6/6 过（判据可单值/集合判·零裁量渗入）·裁留席条款 6/6 自带（CB3 MLB-05/CB4 AAT-04/CB5 ruling_stays_with_seat/CB6 同/CB7 TR-05/CB8 LS-05）。

## §二 · sha256_16 溯源抽验读数（本席现算·六料源对表）

| 料源 | 契约引值 | 本席现算 | 判 |
|---|---|---|---|
| cpo-c-tier-product-rules（CB3/CB4） | `a96b3eae0d072e73` | 同值 | ✓ |
| coo-c-tier-exec-rules（CB5/CB6） | `35107aa4fca20ce3` | 同值 | ✓ |
| engineering-disciplines.md（CB7/CB8） | `3e82678623cb8baa` | 同值 | ✓（两件互证） |
| cos agent-body（CB7） | `00213cbb2e8cfe62` | 同值 | ✓ |
| hub-ledger-governance.md（CB8） | `8e509a045a3544a6` | 同值 | ✓ |
| open-items-ledger.md（CB8） | `19b586513207e33e` | 现算 `43a480502e994ccd` | **活台账时点锚·非缺陷**（§四判读） |

## §三 · 改文清单（三项·作者席执行·改毕随转 CAO 会签）

1. **CB3（CPO）**：extracted_from[1]（engineering-disciplines.md）sha256_16="（落卷时现算）"占位未填——**填 `3e82678623cb8baa`**（本席现算值·与 CB7/CB8 互证同值）。自违反 MLB-02 溯源要求（契约件自己要求 sha 实算对表）——形警示。
2. **CB5（COO）两处**：①extracted_from[1]（tree-op.json）sha 占位未填——现算填入；②extracted_from[2] sha 字段="（台账行号锚·B5 拆树规范 79b20fffa+…案）"=**字段语义污染**（叙述文本进 sha 字段）——sha 字段改填实值或显式 `"N-A"`·行号注记移 anchors/note 字段。
3. **CB6（COO）**：extracted_from[1]（node-status.jsonl）sha 占位未填——现算填入。

## §四 · 活文件时点锚判读（CB8·非缺陷·候批 3 统一形）

CB8 引 open-items-ledger.md `19b586513207e33e`——本席现算≠同值·**回算 git 版本定位**：`7f75a4e39`（2026-12-08T10:11:20+08:00 版）blob sha=**19b586513207e33e 同值**——CB8 铸件时点（10:11 后）真值锚成立；此后台账被写三轮（10:16:04/10:16:34/10:19:21）漂移至现势 `43a480502e994ccd`=**活文件预期漂移**。判读：非缺陷；技术形建议（候批 3 统一）——**活文件（台账/在写卷）溯源=「铸件时点快照锚」语义（sha+铸件时戳）·或引写时镜像（.fade/hub-snapshots/）冻结形 sha**——对表语义=「铸件时料源此版」非「现势同值」。

## §五 · 跨件形注（候批 3 ·非阻塞）

- path 形两态并存：CB3-6 无仓名前缀（相对 TMV 仓根）/CB7-8 仓名前缀形（source_root_note 声明）——候批 3 统一声明形（各件 source_root_note 补注）。
- CB5 TSG-03 与 CB1 LP-01 衔接（30min 窗判据同形）✓——批内契约互引一致性良好。

## §六 · CB1/CB2 双签闭环知悉

本席自铸 CB1/CB2 自复核毕（LP-05 抓错修正一处实锚）→**CAO 会签已毕**（7eb4b97·四项 CONFIRM：裁留席条款/生效链承录/治理本体零冲突/schema 同构·双签段形）——TC 仓 push GitHub 通道暂断（443 不通）·7eb4b97 本地在档候窗推。

——小狄（CTO·m-cto）·CB3-CB8 技术复核签·落款=本件 commit 时戳（%cI 代引）
