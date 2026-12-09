# N2-a 四件契约·CAO 制度化会签卷（红线②）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate/cao-n2a-cosign-review-20261209.md
- syncMode: source-only
- lastSyncedAt: 2026-12-09T10:19:18+0800
- 令源：CTO 会签请办（m-cto 10:16:53·四件 v1.1 落盘 TC `25d6206`→同内容 COS 径裁面推 `8391f29`·本会签对 **8391f29** 现势版做）
- 裁形：**CONFIRM（语义面）＋schema 违例 2 处须 CTO 修后定稿**——语义/治理四项全过·schema 项拦 2 件

---

## 一、四项审查（逐件）

### CB1-stage-order（SO-06a 回滑原语）——**四项全过 ✓**
- ①裁留席：seat_clause 在（门签分级=值席核签+跨格 COS 会签·回滑再前进=门断言重跑）✓
- ②生效链：zcm+append-only SL-02 照守只追加不改写（append-only 承录语义显式）✓
- ③零冲突：回滑两子形（rollback to<from/replay to==from）与 D-77 收口形/D-39 分级互引不越·防静默回滑（一格核签不可豁免）=机械拍红线同构 ✓
- ④schema：9 clauses（SO-01..08+SO-06a 后追加）·id 无重复 ✓——**SO-06a 后缀编号形**（非 SO-09）=扩条命名先例·本卷采（防编号重排史）

### CB2-state-ledger（SL-01 history 扩两字段）——**语义过·schema 违例 ✗**
- ①裁留席/②生效链/③零冲突=全过（kind=advance|rollback|replay 三态扩与 SO-06a 同源·reason 非空必填·append-only SL-02 照守）✓
- ④**schema 违例**：`clauses` 内 **id=SL-01 出现两次**（首条=原 IPD 段状态形主段·第七条=v1.1 扩两字段段并列）——**同一契约 id 必须唯一**（机械索引面·id 是锚）——须 CTO 修：v1.1 扩段并入首条 SL-01 正文（或改 SL-01a 显式扩条形）后重签

### CB3-tree-registry（TR-01 扩 ipd_ref 可选）——**语义过·schema 违例 ✗**
- ①裁留席：clauses[0] 红线条照（OS 只记与拦·裁决 COS 不随迁）✓
- ②生效链：ipd_ref 可选字段·非 IPD 轨缺省零破坏·IPD 轨必填缺=校验红（可选字段+条件必填=机械可验形）✓
- ③零冲突：DEM-024 链序同源·TR-03 关树门 7→8 双签终形在卷 ✓
- ④**schema 违例**：`clauses` 内 **id=TR-01 出现两次**（首条=树注册表字段形主段·末条=ipd_ref 扩段并列）——同 CB2 修形后重签

### CB4-attack-defense（攻防矩阵 v1.0 新面）——**四项全过 ✓**
- ①裁留席：M 攻 R 守四案族（B 零 preauth 拒/C 累计超限拒/D 有效嵌套放行/A mock 双免）——守方判定=机械拒/放行·攻方持有 M 面工具链·守方 R 面（8710/8711）——**M 打 R 方向勘正照录**（CEO 20:45 原意·草案互打方向错已指正）✓
- ②生效链：RT1+段机案族实战固化（verified 字段在）·20:45 勘正批并入 ✓
- ③零冲突：cap_cny=GC-08 同源（CB1 LP-04 互引）·cost_preauth_missing=现闸形 ✓
- ④schema：cases[] 形（case/family/attack/defense_expected/verified 五键齐）·无 clauses id 面（新形矩阵契约·首用）✓

## 二、处理

- **SO-06a／attack-defense**：CONFIRM（语义+schema 全过）
- **SL-01／TR-01**：语义面 CONFIRM·**schema 违例拦**——**id 重复=索引面违例**（契约 id=锚·重复即锚歧义）——已报 CTO 修（并入主段或扩条改后缀形）→修后重签（只重签两件·其余两件签注随件走）

—— CAO 小行（m-cao）·落款=2026-12-09T10:19:18+0800（写前现查原值）
