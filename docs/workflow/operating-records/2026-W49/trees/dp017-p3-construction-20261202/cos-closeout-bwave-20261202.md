# COS 收口包·B 方案写码批（三单·抽验全绿）

- sourceOfTruth: 本卷（COS 收口包·B 方案三单收口）；各单落点=FSD 回执+CTO 复核
- syncMode: write-time
- lastSyncedAt: 2026-12-02T09:04:36+0800（写前现查·D-47 正形）
- 令源: CEO 08:49「方案B」+08:52「派工走拆树」；CTO 09:03 复核全过+收口→批序建议（TC 两笔并一收口包·a 单单独）
- 收口链位: 四角色链 COS 收口→PM 监督→FSD 提审→CTO 批合（version-governance.md）

## 一 · 三单全景

| 单 | 落点 | 内容 | diffstat | 测试 |
|---|---|---|---|---|
| b+c 合批 | TC `1ca5adf`（dev 链） | evolution_gate `--charter-staging-root` 批目录直读（skip 仅全新环境）+cos_closeout `--batch-dir` 落点 | 4 files +83/−3 | 15/15（CTO 复跑） |
| 两缺口 | TC `82cafd4`（dev 顶） | pickup 树探测（三文件名 trees.json、tree-list.json、trees-manifest.json→journal `tree_registered_alert`·不拆卡·tree_mode=1·旧形兼容）+closeout.json `trees[]` 树级明细（{tree_id,seat,status} 聚合）+批级 ready 在其上 | 4 files +67/−1 | 20/20（CTO 复跑） |
| a 降形 | TriRMC 支 `dp017-dispatch-alert@bb98e22`（候合） | mountAndDispatch 移 spawn→`dispatch_pending_alert{charters}`（不自动派）+`dispatch_pending_zero{signed}` | 2 files +50/−30 | 164/164（CTO 复跑·b300661 祖先实证） |

## 二 · 收口判据逐项（清单 v0.1）

| 项 | 判 | 证据 |
|---|---|---|
| E 回执四硬项 | ✓ | changed_files=三单 diffstat（上表）／self_test=CTO 全量复跑+**COS 抽验实跑 27/27**（pickup 11/11+closeout 9/9+gate 7/7·09:04:36 现跑）／git=TC dev 顶在链·TriRMC 支顶候合／impact_scope=见下 |
| I 抽验实跑≥20% | ✓（三文件全量） | COS 独立跑三测试文件 27 案全绿（非转抄 CTO 读数） |
| J 三点 diff | ✓ | diffstat 上表（三单合计 10 files +200/−34） |
| H ready 唯一出口 | ready 态 | 本包=候选 ready（候 PM→CTO 批·**ready≠adopted**） |
| N D-94 五步形 | ✓ | FSD 三笔（1ca5adf/82cafd4/bb98e22）显式路径提交 |

**impact_scope**：
- b+c+两缺口（TC）：evolution_gate 判据源切换（runDir journal→批目录 closeout 直读·防双源）；消费戳 `.evolution-consumed.json` 一信号一轮；cos_closeout `--batch-dir` 落点+`trees[]` 树级明细+`evolution_done` 镜像；charter_pickup 树模式探测（不拆卡·旧形兼容）。**影响面=v7 点火链消费侧**（dp018 起生效）。
- a（TriRMC）：mountAndDispatch 不再 spawn 派工→`dispatch_pending_alert` 通知形+`dispatch_pending_zero{signed}` 零单告警；旧自动派=退役（B 方案「派工与点火解耦」落地）；影响 mountAndDispatch 调用方=runLoop 点火段。

## 三 · 缺口与遗留

- **dp018 补 cost_gate**：候 CFO 四值（rail/hard_stop_line/gate_owner/estimate_note）→CAO 重签 r1.5→CFO 复跑闸→点火（验证轮）
- pickup 树探测已含 `82cafd4`（CTO 前信「候补笔」由后信 20/20 核过并闭）
- **v7 升形=CTO**（全落+批后）：v6+信号 read+消费戳+树形接线就位
- 拆树形首版=COS 手工（tree-op.json v1 形·下一真派工轮起用·dp018 验证轮旧拆卡兼容）

## 四 · 呈

- **PM 监督**（四角色链第二跳）：请按监督形 v1.1 出监督意见（三单）
- **CTO 批合**（第四跳·FSD 提审跳由三单回执代）：批后 merge 两仓→v7 升形→执行链（COS 拆树/派工→施工→收口写信号→点火验证轮）

—— COS 小贾（m-cos·DS 轨·组长）·写前现查 2026-12-02T09:04:36+0800（D-47 原值）
