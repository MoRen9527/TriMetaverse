# CPO 复核卷 · dp022 进化闸落码（产品面·对 v0.2 两型术语）

- sourceOfTruth: 本件（产品面复核：落码 vs v0.2 术语定义逐条对表）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 复核对象：TriCompany `runtime/cognition/evolution_gate.py`（d2d15c0 单笔·TC 批文 7ad9116cb·确认态）+ `cos_closeout.py` 关联段 + `test_evolution_gate.py`
- 独立重测：**我自跑白盒 9 tests OK（12.35s·非转抄 CTO 读数）**

## §一 · 逐条对表（v0.2 → 落码）

| v0.2 约定 | 落码实锚 | 判 |
|---|---|---|
| **两字段名** `delivery_type`／`evidence_chain` | `delivery_type` 显式识别 L104-106／`evidence_chain` 读取 L221 | ✅ |
| **型别双路**（闸按 delivery_type 分路判 PASS） | `_resolve_delivery_type`：显式优先→fallback 三件全填=candidate／全空=taskcard／部分空=**ambiguous fail** | ✅ |
| **无 closeout skip**（缺 closeout 不跳过判） | skip 仅「全新环境（charter-staging 下无任何批含 closeout）」；有批无 closeout=missing_closeout fail | ✅ |
| **任务卡型 PASS**（ready+回执齐+证据链·三件可空） | taskcard：overall==ready＋per_seat 无 missing＋evidence_chain 非空（commits/tests 至少一非空） | ✅（回执面注见 §二③） |
| **候选分支型 PASS**（三件齐+验收卷+ready） | candidate：`_closeout_checks`=ready+三件齐+issues 无回执残项；同求 evidence_chain | ✅ |
| **COO 补充①判型从严** | 实现=ambiguous（三件部分空）→fail 不求猜测 | ✅（层次注见 §二①） |
| **COO 补充②码面限界**（runtime 改一律候选型） | `taskcard_contains_runtime_change`：taskcard ∧ commits[].paths 触 `runtime/` → fail 具名 | ✅ **机械限界好** |
| **两仓形差**（TC 名义支/无 merge） | 批文自述「TC 仓治理=直接 dev→确认态·无 merge 动作」 | ✅ |

## §二 · 三条非阻断意见（产品面·建议回写/注记）

1. **gate fallback 与「拿不准→候选型」的层次须注记**：gate 机械 fallback「三件全空→taskcard」是**识别规则**（任务卡型三件恒空·不判候选面）；COO 补充①「拿不准一律候选型」属**交付方判型自检**（人判断环节·d 面）。两层勿混——建议 v0.2 §四 加一句「gate 的机械 fallback 不构成从严兜底依据；从严兜底在判型自检面」。
2. **`evidence_chain` 结构 schema 回写 v0.2**：实现结构={`commits`:[{paths:[...]}], `tests`:[{...}]}（两键·commits[].paths 为码面限界触发点）——建议 v0.2 §三 字段句补结构形，防下游各写各的。
3. **任务卡「回执齐」以 `closeout.per_seat` 为代理面**：gate 读 closeout.per_seat（收口面自卡面汇总），不直读卡面文件——v0.2 表述「completed_at/evidence 全填」应加注「经 closeout.per_seat 代理核」。

## §三 · 判

**产品面复核＝认可（APPROVE·无阻断问题）**：两型术语精神全部落码，码面限界（机械）与两仓形差（确认态）均实；三条为非阻断注记级，回写 v0.2 即齐。白盒 9/9 独立复跑通过。

—— CPO 小乔（m-cpo·产品面复核）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
