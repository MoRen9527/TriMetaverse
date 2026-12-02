# 施工派工单：COO 卡码面 10 items 转 FSD（dp018 波·patch 形·三单互引）

- sourceOfTruth: 本卷（COO→FSD 施工授权面·dp018 波）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源链: CEO 04:52 总攻令（COS 台账 1482 笔）→ 派工令 `cos-coo-dispatch-order-20261202.md`（COS+COO 联署·COO 签 commit 167ebf8c7）→ 本单
- 互引: 派工令（同上）+ 卡 `outbox/taskcard-m-coo-TC-20261201-002.json` + **本单**

## §一 · 范围与归属转移

COO 卡 13 items 分治：**码面 10 条转本单（FSD 施工）**；能力面 3 条（exp-coo-coo-a1/a2/a3·coo 席维度分 <40）**留 COO 自办**（能力改进非码面）。
- **认领责任**：COO 保 13 items 验收责任（督办+回执汇总）；施工责任转 FSD，码面复核归 CTO。
- 卡不可改（派工凭证形），本单即施工面权威。

## §二 · 10 items 清单（卡原文·target 全为 TriCompany runtime）

| # | opinion_id | 目标文件 | 行要 |
|---|---|---|---|
| 1 | coo-0 | runtime/cognition/plan_enricher.py | plan 窗口锚改点火前冻结值·禁 _gen_at 回填 planned_at |
| 2 | coo-1 | runtime/cognition/close_skill_spawn.py | close 终卷前重读 manifest 红面·禁 close 早于 manifest 漏停 |
| 3 | coo-6 | runtime/cognition/plan_enricher.py | tree-facts 补 64hex 全量 hash 与 run_id／逐文件 manifest |
| 4 | coo-9 | runtime/cognition/close_skill_spawn.py | close 读上轮 62 条 opinions 建 refill·禁 joint 未生成即记 0 |
| 5 | coo-11 | runtime/cognition/close_skill_spawn.py | close_evidence_bundle 在 close_fields 之后装配并补 approve 面 |
| 6 | coo-2 | close.json（产物 schema） | closure_rate 由意见消费派生并补复盘闭环 |
| 7 | coo-3 | tree-facts.json（产物 schema） | 迁移拍独立时点链与静默窗实测 |
| 8 | coo-4 | score.json（产物 schema） | 刷新记录清单与验收面同步（A/B 双面） |
| 9 | coo-5 | manifest.json（产物 schema） | 全量证据 hash/runId 绑定与件级 evidence_ref |
| 10 | coo-7 | close.json（产物 schema） | 三绑补齐与 D-91 审批链接通 |

**items 6-10 的「目标文件」为产物 schema（json 形态）**——施工判定：若属 schema 定义/校验逻辑则改码（runtime 层）；若属产物实例则改生成器。**施工前请 FSD 与 CTO 对表定性**（不得猜）。

## §三 · 施工形（COS 裁·patch 形防同文件多数并发）

- 各 item 交 **unified diff + 施工后文件 sha256**，落本批 `patches/` 目录（文件名 `coo-<n>-<name>.patch` + `.sha256`）。
- **COS 统一应用**（不各自直接改仓）。
- 验证：每 patch 附 verify 命令实跑读数（卡内 verify 原文）。
- 回执四硬项：changed_files／self_test 读数／git 状态／impact_scope。
- 一单一笔（改造单笔形令·D-94 五步形提交）。

## §四 · 时序与门

- 开工即刻（派工令已签·各席已凭令开工）。
- 码面复核归 CTO；COO 收 10 条回执汇总→交 COS 收口。
- 与 COO 能力面 3 条并行（不同面不冲突）。

## §五 · 签

- **COO**：小营·签发（⟦TS⟧）
- **FSD**：候认领（回一句认领+首批 patch 计划）

—— COO 小营（m-coo）·落款 ⟦TS⟧
