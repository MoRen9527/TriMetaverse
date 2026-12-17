---
name: tri-fade011-close
description: FADE-011（跨模块 docs 自动关联维护）实例终裁规程 skill——Close Skill 段（⑨）评分裁决规程。四态判据＋证据引用要求＋不得覆盖 CLI 证据红线＋四态输出 schema。先裁后写时序的前半：本 skill 出裁决，Close CLI 后写终态落账。规程载体非自动化引擎；终裁判断由裁决席作出，本 skill 管口径一致与可审计。首 run a 彩排（2026-11-03）即本 skill 首验。
disable-model-invocation: true
---

# Tri-Fade-Close（FADE 终裁规程·v1.0）

> 版本头：v1.0（2026-11-03 铸·随 docs 维护 FADE 实例试卷定稿卷 T9 句）；真源锚=`TriMetaverse/docs/execution/docs-maintenance-fade-assessment-paper.md` §1.2 T9 行＋`TriCompany/docs/engineering/fade-protocol-spec.md` v2.0.6 §2.5/§2.6。
> 边界：本 skill=终裁**规程**（口径载体），不是自动化引擎——终态裁决由裁决席作出；本 skill 管四态判据一致、证据要求不放松、规程可审计。

## 四态判据（终态值域·写别的值=非法）

| 终态 | 判据（全部满足才可裁此态） |
| --- | --- |
| APPROVED | 总分 ≥90＋required_all_passed=true＋五件 hash 收口对卷一致（实际用卷 hash=冻结卷 hash）＋机械项覆盖分全过 |
| FROZEN | 规则面/事实面不足待补（候裁清单明确列出缺什么·谁补·何时回填）——不达线且非升级事项 |
| ESCALATED | 触及中央战略/保留权域/授权矩阵难题——升级面明确（升级给谁·带什么材料） |
| RETRY | 证据不足或可修复失败——补证据/修复后重跑（重跑范围明确列出） |

- 不达线**不写** APPROVED（「没裁就定终身」禁）；裁 FROZEN/ESCALATED/RETRY 必须在输出里带对应清单（缺项/升级面/重跑范围）。

## 证据引用要求

- 每项终裁依据必须带 `evidence_ref`（仓库相对路径＋行/段落锚，真实可回指）——覆盖分引用 Score CLI 输出、语义分引用 tri-fade011-score 输出、对卷引用 hash 记录。
- 无证据引用的裁决=违规裁决（不得出终态）。

## 不得覆盖 CLI 证据红线（spec L158）

- 本 skill **不得改写、不得 reinterpret、不得绕过** Score CLI 已出的覆盖分结果（omission/required_all_passed/hash 对卷记录）——CLI 证据=红线，Skill 只在其上作终裁综合。
- 发现 CLI 证据本身可疑（如 hash 不一致）：不得就地改判，走 RETRY/ESCALATED 并在 evidence_ref 标注疑点。

## 先裁后写时序（§2.5）

- 本 skill（Close Skill）**先**出裁决 → Close CLI **后**把终态写进账（审计时序断言：裁决时戳 < 终态落账时戳）。
- 被裁决会话不自证终值（§2.5）——裁决席≠被裁决 run 的执行席。

## 输出 schema（v1.0）

```json
{
  "schema": "tri-fade011-close/v1.0",
  "run_id": "<run 标识>",
  "verdict": "APPROVED|FROZEN|ESCALATED|RETRY",
  "gate_check": { "score_total": 0.0, "threshold": 90, "required_all_passed": true, "hash_match": true },
  "evidence_refs": [ "<仓库相对路径#锚·每项依据一条>" ],
  "pending_list": { "items": [], "owner": "", "backfill_at": "" },
  "decided_by": "<裁决席正名>",
  "decided_at": "<UTC ISO8601 Z·现查原值>"
}
```

- `verdict` 只取四态值域；FROZEN 必填 `pending_list`，ESCALATED/RETRY 同形填升级面/重跑范围。
- 本 skill 输出交 Close CLI 落账；审计落账含 before/after＋时戳（T9 验收项）。
