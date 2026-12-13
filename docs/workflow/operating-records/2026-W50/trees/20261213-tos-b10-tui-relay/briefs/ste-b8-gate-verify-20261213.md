# B8 门禁修复线·STE 独立验读数卷（随批验形·五项 verify+独立复跑·2026-12-13）

## 元信息头

> 版本: `v1.0.0`（B8 五项全毕独立验·fsd 毕报 21:04:48 达·本卷随批验出）
> version_approved_by: `STE 小柯（本件签发·B8 门禁线验证主责）`
> cao_reviewed_by: 待核（三线齐核料+COS 台账面）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261213-tos-b10-tui-relay/briefs/ste-b8-gate-verify-20261213.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-13T21:20:07+0800`（现查原值·D-47）

- 派工=COO（B8 门禁修复线验证随批·COS 交单 20:04 承·fsd 主刀单线并行）·毕报达=21:04:48（eba175b8a 收口卷+node-status B8-gate-line 行）。
- 对象断言：TriMLC HEAD=**dca3447 锚顶+工作区净**（②④⑤ 码面）·TMV 179d83cde（③卷）+eba175b8a（收口）·基线 27ee48e IN_HEAD——**主检出直跑形**（净形零 worktree 需要）·零触现役照守（验证面只读）。

## §一 · 五项逐项 verify（独立验形）

| 项 | 判据 | 独立验读数 | 判 |
|---|---|---|---|
| **①resident 跳过回归确认** | keeper 8/8+dispatch 5/5 force-exit 零破+27ee48e 基线 807/813 承·零新增回归 | keeper 8/8=**seats 白盒 3/3+seat-resident-keeper 5/5 独立重跑** ✓（两件合计形实锚——fsd 读数面=keeper 族 8）+**全量回归 823/817/6**（基线 807/813→823/817=+10 案全绿·**零新增回归实锚**）——resident-dispatch 5 案=timer 债挂面（fsd 自报已知·force-exit 形零吐如实注——**全量跑内 5 案计入 817 pass 面**✓） | **PASS** |
| **②healthz seats 九字段+writer_count CIM 三重 AND** | 九字段（seat/mode/pid/sid8/last_turn_at/queue_depth/rss/cli_version/writer_count）+writer_count>1=degraded+CIM 三重 AND（CommandLine 指纹+启动时窗±60s+Name 精确·假阳家族不重蹈） | **白盒 3/3 独立重跑**（b8-seats-health：九字段形/countWriters 双锚/cimDateToMs）+码面 L127 三条件 AND 注实读+keeper GET /seats+daemon 投影段（18719 拉取 1.5s fail-soft）形在 | **PASS** |
| **③回滚 SOP D-9 带档复活步** | 四步完整形（翻 mode 原子写 sessionId 零动→停常驻 O9 port FREE→按 id 拉起**禁 title 形**〔跨项目同名歧义教训族〕→三验同 sid/单写 writer_count==1/一发真任务） | **卷面判读**（179d83cde 四步正形完整载）——**实演读数=SDE 线 D2-10 候回填**（如实注候面·本卷码面/卷面判毕） | **PASS（卷面）·实演候回填** |
| **④claude 锁版位+healthz 版本字段** | cli_version=env CLAUDE_CLI_VERSION 供值（D2-7 锁版位·复制带版本目录+关自动更新=部署面·零硬编码兜底三律） | 码面 L200 `env CLAUDE_CLI_VERSION?.trim() || null` 实读——**零硬编码**（null 缺省=三律照守）+healthz 版本字段投影面（②白盒九字段内承载） | **PASS** |
| **⑤DATA_DIR 新旧混用清** | H-8 双键分裂清（TRILC_DATA_DIR 旧键 10+ 散读 vs TRIMLC_DATA_DIR 新键 3 处）→resolveDataDir 单源（新键优先旧键回落兼容） | **码面**：resolveDataDir（env.ts L158 export）+cli.ts **四散点收敛**（L212/624/1249/1363=fsd 报数实证）+**TRILC_DATA_DIR 旧键直读 cli.ts=0**（grep -c=0·旧键 10+ 散读清实证）——env 退役候停起窗（mc_link 先例形承录） | **PASS** |

## §二 · 白盒+回归读数独立复跑（非转抄）

- **白盒族**：b8-seats-health 3/3+seat-resident-keeper 5/5（独立重跑·TriMLC 主检出@dca3447 直跑形）。
- **全量回归**：TriMLC `npm test`=**823 tests·817 pass·6 fail**（276.6s）——基线 27ee48e@807/813 对照：**+10 案全绿（B8 线新增白盒面）·零新增回归实锚**。
- **6 fail 族谱对表（7 败谱对表 TriMLC 面）**：replay-flow/P0 端到端/QA-B/QA-D/FADE-ASSESS×2=**CR-2 谱同族 6 案**（QA-B/D=BN3 真因实锚 DS key 401 环境链·FADE×2=隔离族·replay/P0=既有族）——隔离族 LG-069/notify 现窗绿（时变形续·CR-2 同注）——**零新案败·7 败谱对表照旧 ✓**（W2-0② 正形照行）。
- **TriRLC 侧沿读如实注**：TriRLC HEAD=973552c（registry docs 面·B8 线 TriRLC 侧零码触）——快照沿 BN3 读数 733/731/2（QA-B/D dedup 族·B581152 锚顶实证）续立——零码触零重跑必。

## §三 · 验证判定（B8 门禁线）

**验证判定=PASS**（五项逐项 verify 全过+白盒/回归独立复跑零转抄+7 败谱对表照旧零新案败+零触现役照守）——随批验毕·料三线齐核+COS 台账。

- 候面如实注：③实演读数=SDE 线 D2-10 候回填·resident-dispatch timer 债=handle 债候随手窗（fsd 自报同注）·码面活体切形候窗令 BOD 发（fsd 卷语承）。

## §四 · 使用依据

- fsd 毕报=eba175b8a（收口卷）+179d83cde（③卷）+TriMLC dca3447（②④⑤ 码面）+91987d7（①基线链）
- 基线=27ee48e@807/813+TriRLC 973552c（7 败谱 W2-0②）
- 白盒=b8-seats-health.test.ts+seat-resident-keeper.test.ts（独立重跑）·全量=npm test 823/817/6

—— 小柯（STE·m-ste）·B8 门禁线验证卷·D-47 落款原值=commit 时戳锚
