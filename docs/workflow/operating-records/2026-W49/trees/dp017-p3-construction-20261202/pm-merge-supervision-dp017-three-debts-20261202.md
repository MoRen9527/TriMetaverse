# PM 监督意见 · dp017-three-debts→dev 合入提审（第六份·三债单）

- sourceOfTruth: 本件（dp017-three-debts→dev 合入监督意见·PM 监督面·V7 判据）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: COS 2026-12-02T08:43:32（收口判定=ready·三债单笔）
- 核验基线: `dp017-three-debts@b300661` / `dev@51f5778`（TriRMC·08:44:10 独立核·含 sg bare fetch）

## §一 · V7 六字段核对

| 字段 | 值 | 我的核验 |
|---|---|---|
| 分支名 | `dp017-three-debts` | ✓ sg bare 远端存在（ls-remote RC=0） |
| 顶 commit | `b300661` | ✓ 一致·fetch 复核 |
| 基 commit | `51f5778` | ✓ **=现 dev 顶**（merge-base==基·零漂移·六单连续） |
| diffstat | **2 files +72 −5** | ✓ 三点 diff 独立核一致 |
| 自测 | 149/149·CTO 全量 **164/164** | 转引·未独立复跑（如实标） |
| journal | 三债单笔 | 同转引 |

## §二 · 复核要点代码实读复证（L1088-1156）

1. **resolveWeekDir 四 code 形** ✓（L1088 签名 `long|inferred|ambiguous|invalid` + candidates 留档）；
2. **「不猜年」语义成立** ✓（实读 L1090-1100：长形直取 → WNN 形扫目录匹配 → **恰好 1 个才 inferred**（L1099）→ **0 或 ≥2 个=ambiguous·week=null·candidates 留档**（L1100）——零匹配不猜、多匹配不挑，fail-closed）；
3. **五点 journal 全命名** ✓：`mount_skipped_no_cognition_dir` L1115／`mount_skipped_week_ambiguous` L1132（带 toWeek_raw+candidates）／`mount_skipped_week_invalid` L1134／`mount_skipped_no_staging` L1141／`mount_dispatch_zero` L1156（带 staging_root+**skipped_dup/skipped_order 细分计数**）；
4. diffstat 对表 ✓（2 files +72−5 三点核一致）。

## §三 · 产品面判读（语义认可·非判据）

- 「不猜年」=「**禁静默推断**」原则的正面落地——此前 `W48` 类短形会被猜成某一年（假读数隐患），现在 0/多匹配一律 ambiguous 且留 candidates 可审。
- `mount_dispatch_zero` 点名=「派发零条」不再静默——与监督形责任句同族（「不许不知道归哪」）。**两面同向，认可。**

## §四 · 监督意见（放行建议）

1. **放行建议=采认 COS ready 判定**（六字段齐·复核要点实读复证·零漂移）。
2. **对表**：dp017-three-debts → 三债修复面（生成器不猜年/四静默点名/环境缺项）·树=dp017 面·收口件=ready 卷。
3. **前单闭环核**：**dp017-rp-stamp 已合入**（dev 顶 51f5778「merge: dp017-rp-stamp→dev·D-1 到期关单」）+远端已删——**五单（dp009/dp013/dp017-timing/dp017-returnpoint/dp017-rp-stamp）全闭环**。
4. **合入后处置**：dp017-three-debts 合回 dev 后退役（V4/V5·FSD 执行我核销）。

—— PM 小案（m-pm·第六份监督意见·dp017-three-debts→dev）·写前现查 2026-12-02T08:44:10 +0800（date 现查原值·D-47 正形）
