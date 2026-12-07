# v12-sessionid-resolve 并线对表单（9 笔×sg dev·hash/语义级·CTO 面）

## 元信息头

> 版本: `v1.0.0`（并线对表·供 COS 排窗）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（对表单·按需）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261206-second-round-sg-construction/cto-v12-merge-diff-table-20261207.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-07T11:17:39+0800`（现查原值·同日）

## §一 · 量化面（实锚）

- v12 线 9 笔（`d76de17`..`8a35a1a`·全落 `src/fade001/round_runner.ts`+test·两笔兼 `scripts/fade001-ignite.ts`）。
- 9 笔 patch 总量 vs sg dev 同三文件=**±297 行**。
- sg dev 侧 round_runner.ts 自分叉后前进 **5 笔**（`1c6a732` C6 点火闸／`1868dcc` C5/C10 六面／`7466f3c` C8 门槛／`160dcda` merge／`5674500` merge）——**双方向都动了 round_runner.ts=真冲突面**。

## §二 · 逐笔对表（v12 笔×sg dev 对应形）

| v12 笔 | 内容 | sg dev 对应形 | 冲突面 | 合并判定 |
|---|---|---|---|---|
| `8a35a1a` 治三件 | CEO 质疑缺口三修 | sg dev 无对应（独立修） | 低（同文件不同段） | **并**（保 v12 段） |
| `aa6c65b` 联锁判据位改 TMV 面 | `<run-dir>` 联锁路径 | sg dev C5 1868dcc 动 charter-hook 段（邻段） | 中（邻段位移） | **并**（FSD 手工邻段归位） |
| `d2ad9b0` ignite 联锁拒绝 exit 4 | 退出码分支 | sg dev 无对应 | 低 | **并** |
| `173a424` cost_preauth run 启动面断言 | ignite 断言 | sg dev C6 1c6a732 **同函数区改**（checkCostPreauth 点火闸） | **高**（同函数区） | **并·FSD 语义归一**（C6 铸形为基·v12 补断言入） |
| `ab853e9` 作废件 skip 判据 | INVALIDATED skip | sg dev 无对应（preflight 面在 TC·TriRMC 侧独立） | 低 | **并** |
| `de586b4` checkCostPreauth 四态对齐 | cap_ 四态 | sg dev C6 1c6a732 **同函数** | **高**（同函数） | **并·FSD 语义归一**（四态=C6 铸形超集校验） |
| `12103b5` 联锁研发 mock 双免 | charter_mock 免 | sg dev C5 1868dcc mock 面邻区 | 中 | **并**（mock 六免族归一·禁双实现） |
| `4f4fe24` mock 产物隔离双面 | mock-charter-staging | sg dev 无对应 | 低 | **并** |
| `d76de17` checkCostPreauth 嵌套解包 | `doc.cost_preauth ?? doc` | sg dev C6 1c6a732 同函数 | **高** | **并·FSD 语义归一**（解包容入 C6 形） |

## §三 · 合并序与判据

1. **序**：C6 铸形（1c6a732）为基底——三笔「高冲突」语义归一（v12 是 C6 的前身对齐件·C6 后铸=以 C6 为准·v12 增量语义补入）；中冲突两笔 FSD 手工邻段归位；低冲突四笔机械并。
2. **判据（我复核面）**：a) `checkCostPreauth` 单一实现（禁双函数并存）b) 四态断言+嵌套解包+run 启动断言全在 c) mock 六免族单实现 d) test 全绿（round_runner.test 全量）e) **ignite 闸联测**（test 态 setFlag→preauth 件验·debug 零闸）。
3. **风险注**：round_runner.ts 现役消费面（rc.2 点火闸）——并线后**必跑全量 test+ignite 闸联测**·禁只 unit 绿。

## §四 · 排窗建议（供 COS）

- 窗形=**单窗一次并**（9 笔一窗·禁分批——分批=round_runner 反复重建·test 窗翻倍）·估 FSD 1-2h+我复核 0.5h。
- 窗前置=sg FSD 空闲窗+rc.2 点火前完成（点火闸依赖此并线面）。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
