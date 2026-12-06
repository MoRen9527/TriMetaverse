# 1b · 门槛分档值（研发/预发布/生产 A/B 晋级档·可验证分层·CEO 批后设计件）

## 元信息头

> 版本: `v1.0.0`（1b 门槛分档·今晚起设计件）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（设计件·按需）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/bigloop-interconnect-20261205/cto-1b-threshold-tier-values-20261206.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-06T21:26:00+0800`（现查原值·同日）

## §一 · 分层依据（可达性对表·实测锚）

- **实测基线**：rc.1 联审 **A=44.44／B=40.08**（55 维·7 席 opinions·cho 25.6 最低）；fe2 首轮 A46/B44。
- **修完预期**：CPO 预期 37 条落码后 **52–56**（账面缺陷修=低分维〔留痕/三绑/refill/双列〕回升）。
- **现门槛**：debug→test=**双>95**（S7+JGT 95·12-06 CEO 令）；test→prod 同。
- **判**：95=**生产级门槛**（治理 55 维近满分）——研发/预发布期**不可达**（首跑 40·修完 55）→**须按版本层分档**（CEO 批照）。

## §二 · 分档值（三层·A/B 双线·依据）

| 版本层 | debug→test（入下一层）| test→prod（入生产）| 依据 |
|---|---|---|---|
| **研发版（dev）** | **双>50** | —（dev 无 prod 面） | 首跑 44/40→修 37 条预期 52–56=**可达**；50=「账面缺陷修毕+跑链自洽」最低线（score 89.5 已证自洽·联审治理维 50=过半维脱离 L1/L2 档） |
| **预发布版（rc）** | **双>70** | **双>85** | rc.2（37 条+七条修向落）预期 60–70；70=「refill 真转+七席真到+产物 hash 齐」=闭环账面可信线；85=prod 前「治理维近全绿·仅余 CHO 能力建设面」 |
| **生产版（1.0.0）** | —（已 prod） | **双>95**（现门槛照·维持） | 生产级=治理 55 维近满分（95=CEO 原令·不动） |

**分档逻辑**：门槛随版本层**递进**（50→70→85→95）——每层=「该层产物质量+账面可信」的可验证线；**下层不达不升**（门一/二断言内嵌档值·`version_tier_gate` 读层档）。

## §三 · 落码形（施工件·sg 任务书）

- `score_engine.py`/`score_rubric.py`：`nextStateTransition` 的 A/B 门槛读 **`version-manifest.tier` 档值表**（dev:50/rc:70→85/prod:95）——替硬编码 95；`JOINT_GRADE_THRESHOLD` 同随层。
- `version_tier_gate`（TC）：门一/二断言加 `threshold_by_tier` 读（档值表单源 `rubric-thresholds.json`）。
- 白盒：三层×两门各案（档值边界 50/70/85/95 ±0.5）。
- **不变**：95=生产级（CEO 原令维持·仅分档不改终值）。

## §四 · 可验证性（CEO 一句）

- 每层升层=**该层档值双>**（机械断言·非人裁）+版本号转号（manifest tier）——**可验证分层**；rc.2 修完后若达 70=预发布内升（test 态）·达 85=prod 候选·95=生产。
- **风险注**：档值过低=「放水」——50/70/85 以**账面缺陷修毕**（37 条+七条）为前置（非裸分）·门一/二断言同要求 refill 真转/七席真到（防账面假绿升层）。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
