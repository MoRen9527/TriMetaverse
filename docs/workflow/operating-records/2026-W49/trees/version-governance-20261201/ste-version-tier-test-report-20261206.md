# STE 测试报告 · 版本分层门+cost_preauth（TC 1c32b8d+TriRMC 173a424·五面 PASS）

- sourceOfTruth: 本卷（version-governance 树·STE 测位正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=commit 时戳（零手打）
- 对象: TC **1c32b8d**（assert_version_tier/assert_cost_preauth·CTO 7008b0559 §一/§二 正式门）+TriRMC **173a424**（checkCostPreauth ignite main）
- 基线: 父 commit 1e71aa4 对照（3 fail 定性用）

## §一 · 读数

| 件 | 读数 | 判 |
|---|---|---|
| TC ipd_stage_machine（1c32b8d） | **24/24 OK**（含 version_tier 新案） | ✓ |
| TC close_skill_spawn | 48 案 **3 fail=父 commit 同三案**（S4ContractSyncTest·**基线既有非本批**·72 总案同 3 fail） | ✓ 零新增红 |
| TriRMC round_runner（173a424） | **82/82 OK**（含 checkCostPreauth 新案） | ✓ |

## §二 · 五面独立探（非转抄）

| # | 面 | 读数 | 判 |
|---|---|---|---|
| ① | 门一四断（dev→rc） | 全齐 True·断面=ceo_approval/mock_not_promotable/mock_zero_real_cost/stable_count_ok/version_form_ok/version_manifest_form／缺 ceo→仅该断 False 其余过 | ✓ |
| ② | 门二四断（rc→prod） | 全齐 True／形差（1.2.3-dev.1 给 prod）→version_form_ok **False** | ✓ |
| ③ | mock 双门拒 | manifest.mock=True→**拒**／run_id `devmock-` 前缀→**拒**（mock_not_promotable 两面） | ✓ |
| ④ | **≤10 CNY 闸边界** | 5.0=ok／**10.0=ok（边界含）**／**10.01=cost_cap_exceeded**／12.5=超／preauth 缺=cost_preauth_missing | ✓ 边界精确 |
| ⑤ | 两账隔离 | mock run 写 **mock-cost.jsonl 在·cost-log.jsonl 不在**（分离实证） | ✓ |
| ⑥ | TS checkCostPreauth 五探 | devmock-→mock_exempt／无件→missing／approved_by 在→ok／approved_by 空→missing／FADE_MOCK env→mock_exempt | ✓ |

## §三 · 判定

**PASS**——五面全绿+基线零新增红（3 fail 父 commit 同案既有·S4ContractSyncTest 族=环境面候另勘）。候 COS 验收（与 CTO 门限照）。

## 使用依据

- CTO 7008b0559 卷（§一/§二 定形）+两 commit 实现直读
- 实跑 log（/tmp/tc-tier.log·/tmp/ipd-tier.log·/tmp/rmc-tier.log·/tmp/tc-parent.log 基线对照）+探针输出
- 零转抄纪律

—— STE 小柯（m-ste·版本分层测位）·落款=commit 对象时戳
