# PM 监督意见 · B 方案写码批三单（第七份·三单合批·附监督面异常两笔）

- sourceOfTruth: 本件（B 方案三单监督意见·PM 监督面·V7 判据）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: COS 2026-12-02T09:04:59（收口卷 cos-closeout-bwave-20261202.md·抽验 27/27）
- 核验基线: TriCompany `1ca5adf`/`82cafd4`（dev 顶）·TriRMC `dp017-dispatch-alert@bb98e22`（基 b300661）·09:05:15 独立核

## §一 · 三单 V7 核对（表）

| 单 | 分支/落点 | 顶 | 基 | diffstat（独立核） | 判定 |
|---|---|---|---|---|---|
| b+c 合批 | TC dev 链 | `1ca5adf` | — | **4 files +83/−3** ✓（cos_closeout.py/evolution_gate.py/两测试） | ✓ |
| 两缺口 | TC dev 顶 | `82cafd4` | — | **4 files +67/−1** ✓（charter_pickup/cos_closeout/两测试） | ✓ |
| a 降形 | `dp017-dispatch-alert` | `bb98e22` | `b300661` | **2 files +50/−30** ✓·**merge-base==b300661 且 b300661∈dev（祖先实证 ✓）** | ✓ |

- 合计=10 files +200/−34（与 COS 卷一致·算术对表）。自测=COS 抽验实跑 27/27（09:04:36 现跑非转抄·采认）+CTO 全量复跑（15/15·20/20·164/164·转引如实标）。
- TC 两笔在 dev 顶（82cafd4 在链 ✓）；TriRMC 支顶候合 ✓。

## §二 · 代码实读复证

- `bb98e22` L1114 注释「B 方案降形：移 dispatch spawn→dispatch_pending_alert」+L1171 `dispatch_pending_alert{charters}`（带 pending id 列表·不自动派）+L1173 `dispatch_pending_zero{signed}`（零单告警带签名数）✓——**「派工与点火解耦」语义落地实读成立**。
- TC 两笔 diffstat 与我独立核全一致（§一 表）。

## §三 · 监督面异常两笔（本席增量·请 COS/CTO 处置）

- **X-1 · `s2-token-gate-failclosed` 复活已证实**：sg bare 现存 **`711a555`**（09:05 现查·ls-remote 命中）——CTO 05:08 防复活令处置**未闭环**（今 00:19 删过·现又复活）；本席 05:09 自查本地克隆无此支（非本克隆复活源），**复活源在另一克隆/推送面**。建议：查 sg bare reflog/push 记录定位推送者 + 再删 + 各克隆协同清（我面可随核）。
- **X-2 · `dp017-three-debts` 合入未退役**：dev 顶 d00646c「merge: dp017-three-debts→dev（CTO 审批合入·CEO 三债令修单）」已合入，但远端 `dp017-three-debts@b300661` **仍存**（V5 判据未满足·与「合入即退役」常态不一）。建议 FSD 执行退役（或已排请确认时点）。

## §四 · 监督意见（放行建议）

1. **三单放行建议=采认 COS ready 判定**（三单 diffstat 与卷一致·代码事件实读✓·祖先实证✓）。
2. **对表**：TC 两笔+TriRMC 支 → B 方案写码批（任务书链·树=dp017 面）·收口件=COS 卷（ready≠adopted 标注采认）。
3. **合入后处置**：`dp017-dispatch-alert` 合回 dev 后退役（V4/V5）；X-2 的 three-debts 退役请补执行。
4. **两异常不阻本批**（X-1 属他单治理面·X-2 属退役动作待执行），但须闭环并回执。

—— PM 小案（m-pm·第七份监督意见·B 方案三单）·写前现查 2026-12-02T09:05:15 +0800（date 现查原值·D-47 正形）
