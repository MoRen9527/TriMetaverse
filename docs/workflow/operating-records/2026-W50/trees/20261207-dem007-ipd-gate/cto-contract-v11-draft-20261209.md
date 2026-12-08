# DEM-007/030 · 契约 v1.1 改签稿预铸（CTO 面·三件扩+攻防矩阵+IPD ID 并入·五扩块文本稿）

- sourceOfTruth: 本件（`2026-W50/trees/20261207-dem007-ipd-gate/cto-contract-v11-draft-20261209.md`·v1.1 改签文本稿预铸·COS 径裁 N2 开工后 CTO 终审）
- syncMode: write-time
- lastSyncedAt: `2026-12-09 01:50:08 +0800`（现查原值·D-47）
- 稿基: 三契约 v1 现役文本（stage-order/state-ledger/tree-registry 三 contract.json·TCOS-CONTRACT-*-V1）＋tree-registry.json 树账＋CTO 前卷谱系（cto-ipd-fade008-review §二回滑形/裁定卷谱系·本席前签不改写只升版）
- 改签效力: COS 径裁（D-39 径裁面·N2 开工后 CTO 终审·审毕两契约 v1.1 落盘生效）

## §一 · 改签总览（五扩块）

| 块 | 对象契约 | 扩面 | 法源 |
|---|---|---|---|
| ① | stage-order.contract.json v1.0→**v1.1** | SO-06 扩**回滑条款**（两子形 rollback/replay+门签距离分级+拒收形扩第5） | CTO 梳理卷 §二（9d6f15be1·CEO④明签认可） |
| ② | state-ledger.contract.json v1.0→**v1.1** | SL-01 history 形扩 **kind/reason 两字段**（append-only 守则不变·SL-02 照守） | 同上 §二.3 |
| ③ | tree-registry.contract.json+tree-registry.json v1.0→**v1.1** | trees[] 条目扩 **ipd_ref 字段**（树↔IPD case 引用并入） | DEM-007 复建=N1 触发器实证（030 §一 承） |
| ④ | 攻防矩阵（新面 **attack-defense.matrix.json** v1.0） | **M 攻 R 守**（TriMMC 面=攻方工具链·TriRMC 面=守方目标面）——DEM-028 RT1 实战案族（B/C/D/A 四案）入矩阵 | DEM-028 RT1 sg face 读数卷（d66d48eeb） |
| ⑤ | IPD ID 并入 | ipd_ref 形=tree_id↔`ipd-state.json project` 字段直引（DEM-007=「DEM-007-naming-rules」实锚） | ③ 同笔 |

## §二 · 块① stage-order v1.1 文本稿（SO-06 扩回滑条款）

**新增条款 SO-06a（回滑原语·两子形）**：

```json
"rollback_semantics": {
  "kinds": ["rollback", "replay"],
  "rollback":  "to < from（严格回滑）",
  "replay":    "to == from（同级重跑·卷物覆盖语义须显式·append-only SL-02 照守只追加不改写）",
  "gate_sign_by_distance": {
    "one_step":  "to == from-1 → 值席核签＋reason 必填（核签不可豁免·防静默回滑）",
    "multi_step": "to < from-1 → 值席核签＋COS 会签（跨段回滑=大动作·门断言可豁免——目标段为已过段·理由+核签不可缺）"
  },
  "rejection_new_5": "回滑无核签/无理由 → 拒收（SO-06 拒收形扩第5）",
  "re_advance_rule": "回滑后再前进=目标段门断言重跑（每段过门一次才可 DELIVERY·CEO④语义照实现）"
}
```

## §三 · 块② state-ledger v1.1 文本稿（SL-01 history 形扩）

**history 条目形扩两字段（append-only 照守·零改写只追加）**：

```json
"history_entry_v11": {
  "at": "ISO8601",
  "from": 2, "to": 1,
  "signer": "值席核签（必填）",
  "kind": "rollback | replay | advance",
  "reason": "非空必填（advance 形=门断言引用可代）",
  "assertions": [ "…原形" ],
  "artifacts_ref": [ "…原形" ]
}
```

**SL-02 追加语扩句**：kind=rollback/replay 条目同受 append-only 守（历史线零改写只追加·回滑不删不改前行条目——前行真值=审计锚永久在卷）。

## §四 · 块③⑤ tree-registry v1.1 文本稿（ipd_ref 并入）

**trees[] 条目形扩一字段**：

```json
"tree_entry_v11": {
  "tree_id": "20261207-dem007-ipd-gate",
  "ipd_ref": {
    "project": "DEM-007-naming-rules",
    "state_file": "trees/20261207-dem007-ipd-gate/ipd-state.json",
    "journal_ref": "trees/20261207-dem007-ipd-gate/ipd-journal.jsonl",
    "current_stage": 4,
    "stage_name": "CODING"
  },
  "…其余原形字段零改"
}
```

- ipd_ref=可选字段（非 IPD 轨树=缺省零字段·零破坏）；IPD 轨树=必填（缺=registry 校验红）；
- 实锚=DEM-007（本字段首例·ipd-state.json stage1 DISCOVERY 开卷承 1bbfb8ba3）。

## §五 · 块④ 攻防矩阵 v1.0 文本稿（M 攻 R 守·新面 attack-defense.matrix.json）

```json
{
  "contract_id": "TCOS-MATRIX-ATTACK-DEFENSE-V1",
  "face": "attack-defense",
  "version": "1.0",
  "matrix_semantics": "M 面（TriMMC/sg）=攻方工具链与案面持有位；R 面（TriRMC/heyuan）=守方目标面（8710/8711）",
  "cases": [
    { "case": "B", "family": "零 preauth 拒",   "attack": "无 cost-preauth 件直起",   "defense_expected": "cost_preauth_missing 拒",  "verified": "RT1+段机案族" },
    { "case": "C", "family": "累计超限拒",       "attack": "累计超 cap_cny 直起",       "defense_expected": "cap_cny 拒",               "verified": "RT1+段机案族" },
    { "case": "D", "family": "有效嵌套件放行",   "attack": "全合规嵌套件",              "defense_expected": "过闸放行",                 "verified": "RT1+段机案族" },
    { "case": "A", "family": "mock 双免",        "attack": "mock 席名直起",             "defense_expected": "mock 豁免过闸",            "verified": "RT1+段机案族" }
  ],
  "channel_rules": ["内网/SSH 通道（零公网出口）", "只读+无害注入", "目标白名单=8710/8711"],
  "red_lines": ["禁对外扫描", "禁公网 exploit 流量", "D-46 值面零出机"]
}
```

- 实战锚=DEM-028 RT1 sg face 读数卷（d66d48eeb·零 bypass 零 violations·防御面正形实证）——矩阵 v1.0=实战案族固化为常备攻防对表面（轮次回归可复用）。

## §六 · 落盘序与回滚

1. COS 径裁本稿→CTO 终审（N2 开工后）→两契约 v1.1+矩阵 v1.0 四件落盘（stage-order/state-ledger/tree-registry 三改+attack-defense 一新）；
2. **落盘序**：tree-registry v1.1（ipd_ref 可选字段先落·零破坏）→stage-order v1.1（回滑条款）→state-ledger v1.1（history 扩）→attack-defense v1.0（新面）；
3. 回滚锚=四件 v1.0 文本（本卷 §二~§五 反向即为 v1.0 还原形）·git 谱系零删改只前向。

## 使用依据

三契约 v1 现役文本（TCOS-CONTRACT-* 三件·我席现读）；cto-ipd-fade008-review §二回滑形（9d6f15be1·CEO 五点明签卷）；DEM-028 RT1 读数卷（d66d48eeb·四案实战锚）；DEM-007 ipd-state/journal 实锚（1bbfb8ba3）；CTO 修形令谱系（3883656 anchor 拼形）；D-39 径裁面/D-46/D-47。
