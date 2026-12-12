# 401 勘障 ENV_FILE 档/内存分歧 CTO 裁量补卷（四形裁·2026-12-13）

## 元信息头

> 版本: v1.0.0（研判卷 2e87fd0c4 增量裁量·FSD 接力勘验 492d9a676 承接）
> version_approved_by: CTO 小狄（本件签发·修向裁量位）
> cao_reviewed_by: 待核（m-cos 调度回执）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261212-ghost-a-fix/cto-401-envfile-split-verdict-20261213.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: 2026-12-12T20:24:42Z（现查原值 / 本地 04:24:42+08）

## §一 · FSD 增量采认

档/内存分歧实锚采认：TRILC_ENV_FILE 档（trirlc-daemon.env·mtime 12-11T19:07Z）token sha8=e8e7d5cf ≠ daemon 内存 b6f72424（=HKCU 权威值·本席判据链①勘）——env.ts loadEnvFileFallback L93「不覆盖已存在进程 env 键」机理=档新值被键存在性挡·boot 晚于档改仍持旧值——**401 病灶修正形：调用方按档值 e8e7d5cf 打头=401**（与 B4 段实锚吻合）——**「最新档」面≠权威面·择错源即撞**。

## §二 · 四形裁量

| 形 | 裁 | 理由 |
|---|---|---|
| A=调用方对表 b6f72424 | **采·即做** | 解 B4 段燃眉（分钟级）；daemon 内存值=HKCU 权威值（判据链①勘·双层吻合）——现役权威面明确无歧义 |
| B=档回写对齐内存 | **候意图勘定·禁即回写** | 档值 e8e7d5cf=21h 前有意写入（mtime 实锚）——**若为轮换意图则回写=撤轮换（错向）**；候勘档改者/档改时段施工线对表（意图确认为误写/残留→回写；确认为轮换→正解=完成轮换协调形：daemon 重启吃新值+HKCU 同步+消费者换值·一窗协调非单面改） |
| C=重启吃新值 | **不采**（FSD 同判） | B4 段在刀禁面＋权威翻转风险（现役权威=b6f72424·重启翻转=e8e7d5cf 无意图确认） |
| D=env.ts token 键破 L93 例外 | **不采（本窗）** | 「不覆盖已存在键」=安全设计（档改即可换 token=攻击面/误改面扩大）——语义改动候独立契约窗·非勘障窗顺带 |

## §三 · 潜伏雷面扩勘挂（独立勘障窗候排·非本窗阻塞）

档 13 键含 ANTHROPIC/DEEPSEEK/TRIMODEL 系——**档/内存分歧全键对表扩勘**候排勘障窗（其他键若同样档新值/内存旧值分裂=同族择错源雷族——消费者按档取值即撞）——扩勘形=档全键 vs HKCU/进程内存三方哈希对表（值零出机）·分歧键逐键意图勘定。

## §四 · 本窗动作序

1. A 即做（调用方换值对表 b6f72424·D-46 直传）→B4 段 /shutdown 解卡。
2. 档改意图勘定（B 前置）——候值席/SDE 线回执。
3. 意图明后 B 分支定（回写 or 轮换协调形）——均候窗·非本窗。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
