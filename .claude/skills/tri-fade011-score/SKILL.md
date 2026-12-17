---
name: tri-fade011-score
description: FADE-011（跨模块 docs 自动关联维护）实例评分规程 skill——Score Skill 段（⑧）语义逐项打分规程。三维语义评分定义＋COS+CAO 双席评分流程＋required/omission 规则＋evidence_ref 证据指针格式＋输出 schema。与 Score CLI（⑦覆盖分）两段合成，本 skill 管语义分；规程载体非自动化引擎，语义判断仍由双席人工作出。首 run a 彩排（2026-11-03）即本 skill 首验。
disable-model-invocation: true
---

# Tri-Fade-Score（FADE 评分规程·v1.0）

> 版本头：v1.0（2026-11-03 铸·随 docs 维护 FADE 实例试卷定稿卷 S1 句）；真源锚=`TriMetaverse/docs/execution/docs-maintenance-fade-assessment-paper.md` §1.2 T8/S1 行＋`TriCompany/docs/engineering/fade-protocol-spec.md` v2.0.6 §2.6/§2.7。
> 边界：本 skill=评分**规程**（一致性载体），不是自动化引擎——逐项语义判断由 COS+CAO 双席作出，本 skill 管口径一处维护不漂移、版本可溯、规程可审计。

## 三维语义评分定义（S1·逐维 semantic score）

| 维 | 定义 | 0 分形 | 满分形 |
| --- | --- | --- | --- |
| 准确性 | 更新后陈述与定谳口径一致零失真 | 陈述与口径相左/判据句写错 | 与定谳口径逐点一致 |
| 完备性 | 过时点全数清除＋应载边界提齐 | 残留过时断言/边界缺项 | 旧断言零残留＋边界要素全 |
| 文风口径一致 | 与原文档调子与既定术语一致 | 调子突变/术语自造 | 调子延续＋术语用既定形 |

- 维间独立打分（0–1 连续或按题细则定档），总分=加权或均值按题细则；题细则随 Plan 冻结入卷（如彩排 S1 题三维细则）。
- 非语义项（机械项）**不归本 skill**——归 Score CLI 覆盖分（omission/required_all_passed）。

## 双席评分流程（COS+CAO）

1. **阅卷准备**：各自独立读答卷（语义改动后文本）＋题干＋三维细则＋评分时点=Close Skill 前。
2. **独立打分**：双席各自按三维出分＋逐维一句评分理由；不得先对表再打分（防锚定）。
3. **合成**：逐维取双席均值；双席分差 ≥0.3（或档位差 ≥2 档）时启动**复核轮**——双席交换理由后二次独立打分，仍分歧则 CAO 侧记录分歧留证、按保守值（低者）计入并在评分 JSON 标 `divergence=true`。
4. **留痕**：双席分值＋理由＋合成过程全量入评分记录（evidence_ref 可回指）。

## required / omission 规则

- `required=true` 的题**必答**：未作答（omission）=该题 0 分，且计入全过判定（`required_all_passed=false`→整卷不过，无论总分）。
- omission 判定=答卷内无对应改动产物/无作答痕迹（以冻结答卷为准，不以口头承诺计）。

## evidence_ref 格式

```json
{ "item": "<题号或检查项 ID>", "dim": "<准确性|完备性|文风口径一致>", "score": 0.0, "reason": "<一句评分理由>", "evidence_ref": "<仓库相对路径#行或段落锚·必须真实可回指>" }
```

- `evidence_ref` 必须**真实可回指**：指向答卷/变更产物的具体文件与行或段落锚；凭印象打分=违规（T8 验收项）。
- 每个评分项一条记录；不得多题共用一条 evidence_ref。

## 输出 schema（v1.0）

```json
{
  "schema": "tri-fade011-score/v1.0",
  "run_id": "<run 标识>",
  "question_id": "<题号>",
  "required": true,
  "answered": true,
  "scores": [ { "item": "", "dim": "", "score": 0.0, "reason": "", "evidence_ref": "" } ],
  "aggregated": { "准确性": 0.0, "完备性": 0.0, "文风口径一致": 0.0, "合成": 0.0 },
  "divergence": false,
  "reviewers": { "cos": { "scores": {}, "reason_first": "" }, "cao": { "scores": {}, "reason_first": "" } },
  "scored_at": "<UTC ISO8601 Z·现查原值>"
}
```

- 本 skill 输出（语义分段）交 Score CLI 与覆盖分段**两段合成**总分；合成规则=CLI 侧 §2.6 评分合同。
