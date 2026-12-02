# CHO·TC-20261201-002 第二批交付（cho-3/5/9/10 规格·四硬项回执）

- sourceOfTruth: 本卷（2026-W49/trees/dp018-cho-taskcard-20261202/cho-tc002-delivery-batch2-20261202.md）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令锚: 派工令 167ebf8c7（四锚）·第一批交付 ef1905170
- 写前现查: 2026-12-02 10:15 +0800

## §一 · 四项缺陷实锚（本地 close.json 实读·同 schema 族）

| 项 | 实测 | 判 |
|---|---|---|
| cho-3 三轴混算 | `opinion_digest`/`upgrade_consumption`/`carry_closure` **三字段全 ABSENT**；仅 `digest_rate:0.0`（扁平数）+`closure_rate:{committed:2,closed:2,rate:1.0}`（carry 面）+`refill_summary.digest_rate:null` | **实锤**：三轴挤成两个扁平数·无分母/分子各自面 |
| cho-5 seat_load | （plan.json 面·本轮未取 local 副本）卡面断言=review_seat_load 缺 CFO/混执行席 | 规格按卡面 |
| cho-9 禁 prev-borrow | `seven_seats.source="prev-borrow"`·`degraded:true`·reason=「本轮 joint 缺·借 prev 联审」 | **实锤假绿**：ok:true 但 degraded=true+source≠joint |
| cho-10 证据束 | `close_evidence_bundle` 全 null（`three_pieces_ok:false`·runid_origin/charter_ref/opinions_in/approval_chain 皆 null）；`close_acceptance.total=0`+`source=null` | **实锤**：证据束空·acceptance 零值可 pass |

## §二 · 规格（四项·落码归 FSD/CTO）

### cho-3 三轴分离（口径定义·CHO 面）
新增三块·各带 denominator/numerator/rate：
```
opinion_digest      {items:<n>, consumed:<n>, denominator:items, numerator:consumed, rate:consumed/items}
upgrade_consumption {total:<n>, consumed:<n>, pending:<n>, denominator:total, numerator:consumed, rate:consumed/total}
carry_closure       {committed:<n>, closed:<n>, denominator:committed, numerator:closed, rate:closed/committed}
```
- **铁律**：`landed_commit=="pending"` 的条目**不得计 consumed**（14/14 pending→consumed=0·卡面断言）；`owner=="unassigned"` 同理不得 consumed（承第一批假消化修正）。
- **口径标注**：`refill_summary.digest_rate` 与 `close.digest_rate` 若并存=须同源或显式标注口径（如 digest_rate:=opinion_digest.rate）；禁两数不同源并存。
- verify：`jq '.opinion_digest.items==2 and .opinion_digest.consumed==0 and .opinion_digest.rate==0.0'`；`jq '.upgrade_consumption.consumed==0'`；`jq '.carry_closure.rate==1.0'`；三块 denominator/numerator 非空。

### cho-5 review_seat_load 名册口径（CHO 面）
- **review_seat_load 只列七席 C 席**=cao/cfo/cho/coo/cos/cpo/cto（评审席编制面）；**执行席（sde/fsd/ste/rdt/pm/cmo/cso）不入**（评审负载≠执行负载）。
- `seat_overload` 条目须附 `relief_owner`+`relief_at`（超载有分流人+时点·禁裸标）。
- RACI 主责占比：单席 accountable 占比 <100%（防全 COS 形·卡面断言）。
- backfill owner 非 unassigned（15/15）。
- verify：`jq '.review_seat_load|keys|sort==["cao","cfo","cho","coo","cos","cpo","cto"]'`；overload 每条含 relief 两字段；RACI 单席占比<1.0；backfill unassigned=0。

### cho-9 七席独立落卷零借用（评审机制面）
- `seven_seats.source` **必须="joint"**；`prev-borrow`（借上轮）→ `ok` 不得为 true（**假绿阻断**：degraded=true 时 ok 必须 false 或显式 `borrowed:true` 标注且不计本轮达标）。
- 七件 opinions-<seat>.json 逐一在 disc（cos/coo/cao/cpo/cto/cho/cfo）。
- `divergence_detail.pairs_ge2` 为数组（同维 |Δ|≥2 档逐对列·禁抹平）。
- refill 守恒：`refill_summary.total`=上轮条数·`items_consumed+missing` 行数守恒。
- verify：卡面四断言（score-skill entries=7·ab_columns 双层非空·divergence pairs_ge2 数组·seven_seats.source=="joint" 且 ok 非借用）。

### cho-10 证据束三绑与 false-pass 阻断（证据面定义）
`close_evidence_bundle` 五字段必非 null：`runid_origin` / `charter_ref` / `opinions_in` / `approval_chain` / `three_pieces_ok=true`（三绑=runid_origin 与 run_id 一致 × charter_ref 指向实件 × opinions_in 与 opinions.json 件数一致）。
- `round_count` 实值非 0（卡面 24=该 run 实锚·本规格要求=实际轮数）。
- `close_acceptance.total==0` 时 `close_acceptance_check.ok` **必须 false**（零值禁 pass）。
- `d91_marker.state` 不得 "unknown"（chain-journal 面）。
- `manifest.close_contract.ok=false` → `notify.status != "sent"`（阻断面）。
- verify：卡面五断言。

## §三 · 四硬项回执（第二批）

1. **changed_files**：新增 1 件（本卷）；零代码零既有件改动。
2. **self_test**：本地 close.json 四项实测实锚齐（§一表）；规格断言均为 jq 可执行形；未跑（数据面缺 review_seat_load 本地副本·规则已按卡面断言写死）。
3. **git 状态**：本卷 commit+推 sg（见卷末锚）。
4. **impact_scope**：规格级（供料）；运行面零影响；落码归 FSD/CTO（cho-3 字段结构/cho-5 名单规则/cho-9 prev-borrow 阻断/cho-10 证据束校验）。

## 使用依据

- 任务卡 cho-3/5/9/10 卡面（title/target/verify 实读）·本地 close.json 实读（三轴 ABSENT/prev-borrow/证据束 null/acceptance 零值实锚）
- 派工令 167ebf8c7·第一批 ef1905170·D-27 v4

—— CHO 小源（m-cho）·写前现查 2026-12-02 10:15 +0800（date 现查原值·D-47 正形）
