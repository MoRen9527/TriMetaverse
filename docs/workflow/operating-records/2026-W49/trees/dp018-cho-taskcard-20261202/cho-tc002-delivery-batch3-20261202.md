# CHO·TC-20261201-002 第三批交付（C 组 cho-2/4/6/7/8 规格·四硬项回执）

- sourceOfTruth: 本卷（2026-W49/trees/dp018-cho-taskcard-20261202/cho-tc002-delivery-batch3-20261202.md）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令锚: 派工令 167ebf8c7（四锚）·批1 ef1905170·批2 c4841ef34
- 写前现查: 2026-12-02 10:24 +0800

## §一 · C 组规格（落码归 FSD/CTO·CHO 出规格+验收锚）

### cho-2 close 先于链后联审→digest 结构性 0（close_skill_spawn.py）
- **根因形**：close 发生在链后联审之前（本轮 joint 缺→prev-borrow），digest 结构性无源。
- **规格**：①**final close 必须在联审毕后生成**——interim close（链末自动）与 final close（联审毕）分两卷/两时点留痕（interim-close.json / close.json·时点各载）；②final close 断言：`opinions_in=7`·`refill.total=上轮 N`·`refill.missing` 与逐条 disposition 对表·`fuse_trace.cur != "unknown"`·`digest_rate=items_consumed/opinions_in` 可复算；③interim 卷不参与 digest 计算（防结构性 0）。
- **verify（卡面）**：opinions_in=7；refill.total=上轮 N；refill.missing 与 disposition 对表；fuse_trace.cur≠unknown；digest_rate 可复算；两卷两时点留痕。

### cho-4 form_review 与 plan 生成同刻同席自证（plan 面）
- **根因形**：form_review（形式审查）与 plan 生成同刻同席=自己审自己（自证）。
- **规格**：①`form_review.at != plan.check_time`（时分离）且 `form_review.by != plan.generator`（席分离）——两不同即证非自证；②`five_elements` 含回呈项≥1·`round_count != null`·`signed_at != null`·`charter_ref` 指任务书；③`approval_chain` 节点≥3 且各带席+时点（三签形）。
- **verify（卡面）**：同上逐条 jq。

### cho-6 close 自哈希与 composite 不可复算（close.json 面）
- **根因形**：close.json 内自哈希与 composite 值不可复算（自指或算法漂移）。
- **规格**：①`sha256_16(close.json)`==`evidence_hashes.close.json`（**或**显式注 self-reference 豁免——两选一·禁静默不一致）；②`composite` 按 recipe 复算==`086dbf7d54d3ad25`（卡面给定基准·recipe 须随卷落）；③`evidence_hashes` 覆盖 run-dir 全件；④14/14 件 `run_id` 同串。
- **verify（卡面）**：sha256 对表/豁免注；composite 复算；覆盖全件；run_id 14/14。

### cho-7 prev-borrow 假绿（close.json 面）
- **根因形**：借上轮联审（prev-borrow）却置 `seven_seats.ok=true`。
- **规格**：①`source != "joint"` **或** `degraded == true` 时 → `seven_seats.ok` **必须 false**（借用不称达标）；②`present=7 且 missing=[]` 仅在本轮 7 席独立卷齐时成立；③`ab_columns` 每席 a/b 非 null；④`divergence` 对 |Δ|≥2 逐条列席不抹平；⑤`refill.total`=上轮 N。
- **verify（卡面）**：同上逐条。

### cho-8 tree-facts 全量 sha256/逐文件 manifest/树锚/run_id（tree-facts.json 面）
- **规格**：①每树 `sha256` 长度=64（全量 sha256·非 sha16）；②逐树 `manifest` 条数==`file_count`；③`plan.agent_readings[].evidence_ref[]` 中 `tree-facts.json#/trees/` 前缀锚=19/19；④`tree-facts.json`/`plan-freeze.json` 皆带 `run_id`（grep -L 为空）；⑤close 自哈希==实算。
- **verify（卡面）**：五项 jq/grep 断言。

## §二 · 四硬项回执（第三批）

1. **changed_files**：新增 1 件（本卷）；零代码零既有件改动。
2. **self_test**：规格断言全部 jq/grep 可执行形·基准值（composite 086dbf7d54d3ad25/19/9/14 等）照卡面引用；未跑（数据在 R-HY run 面·本机不可达）。
3. **git 状态**：本卷 commit+推 sg（卷末锚）。
4. **impact_scope**：规格级供料·运行面零影响·落码归 FSD/CTO。

## §三 · 交付总览（16 items 全覆盖）

| 组 | 项 | 状态 |
|---|---|---|
| A | exp-cho-1..5 | 已完成（锚 144f70970） |
| B | cho-1 / cho-3 / cho-5 / cho-9 / cho-10 | 已交付（批1 ef1905170 / 批2 c4841ef34） |
| **C** | **cho-2 / cho-4 / cho-6 / cho-7 / cho-8** | **本卷交付（规格+验收锚）** |
| 另 | cho-0 | COS/COO 主笔·我复核 owner_seat 段（候数据面） |

**CHO 面 16 items 面全交**（A 5+B 5+C 5+cho-0 复核候面）——余项落码归 FSD/CTO·我面验收。

## 使用依据

- 卡面 cho-2/4/6/7/8（title/target/verify 实读·基准值照录）
- 派工令 167ebf8c7·批1/批2 先卷·D-27 v4·正身 :29（零新增考核流程）

—— CHO 小源（m-cho）·写前现查 2026-12-02 10:24 +0800（date 现查原值·D-47 正形）
