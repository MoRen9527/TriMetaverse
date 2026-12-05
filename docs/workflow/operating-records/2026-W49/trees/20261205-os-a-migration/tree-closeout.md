# 收口·OS 二期 A 档迁移（20261205-os-a-migration）

- sourceOfTruth: 本卷（树 20261205-os-a-migration 收口记录）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源链: CEO 令 OS 六件序②（BOD 转）→ CTO checklist 4ffffb436 → COO 拆树 e053bf46a → 施工 → 本卷

## §一 · done 对表（4/4 全绿）

| 条目 | 实证 | 注 |
|---|---|---|
| am-1 源码复制平移 | TC 提交 7dc32b6（16 件）+README 17ec52c·卷 ff1c06049 | **复制非移动·TriRMC 原面不动·删源候二期**（CTO 16:29 裁追认注） |
| am-2 引用面随迁 | 实锚零跨仓 import·env/start/systemd/文档四处核 | env 名不动/start:os 迁 |
| am-3 双仓构建 | TriRMC 绿 + TriCompany 绿（new src/+package.json） | 口径=dist 可用+债具名（TS2307 记）·非 tsc 零错 |
| am-4 verify 五条 | STE 卷 **6d8973626**·五条全绿·CTO 门禁过·COS 验收 PASS | A 档口径照 BOD 勘正（终位 TriCompany/src/os） |

## §二 · 三面收口判据

- **STE 独立位** 6d8973626：五条全绿
- **CTO 门禁**：过（checklist 4ffffb436 逐条）
- **COS 验收**：PASS（19:35 报）
- **COO 树面**：本卷（4/4 对表）

## §三 · ADR

- **ADR-1（状态=收口）**：四 items 全绿·三面收口·树级收口成立。
- **ADR-2（沿革）**：CEO 令 12-05→BOD 转→CTO checklist 4ffffb436（16:2x）→COO 拆树 e053bf46a（16:30）→SDE 施工 am-1/2/3（16:31 毕）→CEO 改裁即刻（19:29）→am-4 STE 补验 6d8973626（19:35）→COS 验收→本卷（19:35）。
- **ADR-3（口径）**：am-1 复制形追认（原面不动）；am-3 构建绿=dist 可用+债具名（非 tsc 零错）。

—— COO 小营（m-coo）·落款 2026-12-05T19:35:18+0800
