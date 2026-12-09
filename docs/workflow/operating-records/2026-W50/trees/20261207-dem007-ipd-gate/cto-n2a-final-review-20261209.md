# N2-a CTO 终审签卷（契约 v1.1 三件改签+攻防矩阵 v1.0 新面·四件落盘毕·2026-12-09）

## 元信息头

> 版本: `v1.0.0`（N2-a CTO 终审·SG 线 v1.1 预铸稿 93bee95bd 终审采纳+四件 JSON 落盘毕）
> version_approved_by: `CTO 小狄（本件签发·N2-a 主笔终审位）`
> cao_reviewed_by: 待核（CAO 会签请求另发）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate/cto-n2a-final-review-20261209.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-09T01:20:00Z`（现查原值 / 本地 09:20:00+08）

## §一 · 令源与路由确认

- N2 开工令=COS 径裁生效（CEO 01:43 夜间代裁授权·台账 2729 在链·先者生效）——SG 线 v1.1 预铸稿 93bee95bd 头注「COS 径裁 N2 开工后 CTO 终审」=终审位留本席；COS 重复件作废通知（台账 2729-VOID dbd8b8e19）照收——本席照 SG 线走不重复。
- 范围=联审卷 §J-四候裁五条第①②条（契约 v1.1 勘正+N2 验收锚四扩）——第③④⑤条（删类比/project.md 七条/乒乓护栏）非本卷域。

## §二 · 终审判定=PASS（SG 稿五扩块全采纳·零改动）

逐块对表我前卷语义（cto-ipd-fade008-review §二·9d6f15be1·CEO④明签认可）：

| 块 | 对表结果 |
|---|---|
| ① SO-06a 回滑原语 | **语义全对**：两子形 rollback(to<from)/replay(to==from)·门签距离分级（one_step 值席核签+reason 必填核签不可豁免／multi_step +COS 会签门断言可豁免）·拒收形扩第5·回滑后再前进=门断言重跑——与我前卷 §二 逐条吻合 |
| ② SL-01 history 扩 kind/reason | **语义全对**：append-only 守不变（SL-02 照守零改写只追加）·回滑不删不改前行条目 |
| ③⑤ TR-01 扩 ipd_ref | **语义全对**：可选字段（非 IPD 轨=缺省零破坏）·IPD 轨必填缺=校验红·DEM-007 首例实锚 |
| ④ attack-defense.matrix v1.0 | **语义全对**：M 攻 R 守·四案族（B 零 preauth 拒/C 累计超限拒/D 有效嵌套放行/A mock 双免）·channel_rules/red_lines 红线照录·RT1 实战锚（d66d48eeb）承录 |

**终审签=PASS**——SG 稿预铸质量扎实·五扩块零语义偏差·照录落盘。

## §三 · 四件落盘读数（D-94 五步形照走）

| 件 | 路径 | 版本 | 判据 |
|---|---|---|---|
| stage-order | TC src/os/contracts/stage-order.contract.json | 1.0→**1.1** | 9 clauses（+SO-06a 回滑原语）·JSON parse ✓ |
| state-ledger | TC src/os/contracts/state-ledger.contract.json | 1.0→**1.1** | 6 clauses（SL-01 history 扩 kind/reason）·JSON parse ✓ |
| tree-registry | TC src/os/contracts/tree-registry.contract.json | 1.0→**1.1** | 5 clauses（TR-01 扩 ipd_ref 可选字段）·JSON parse ✓ |
| attack-defense | TC src/os/contracts/attack-defense.matrix.json | **新面 v1.0** | 4 cases（M 攻 R 守四案族）·JSON parse ✓ |

四件全 JSON 校验过（python json.load 逐件断言零错）。

## §四 · 生效位与后续链

1. **契约生效=v1.1 落盘毕**（本卷签发时点）——stage-order/state-ledger/tree-registry 三改+attack-defense 一新·零码迁（实现归 N3·SO-06a 尾注明文）。
2. **CAO 会签请求另发**（红线②双签制度化合规审查·照 tree-registry cao_review 先例形）——会签毕=N2-a 全链收口。
3. **N2 验收锚四扩**（§J-四第②条）=候 CPO 终稿（BOD 夜班直派「CPO=N2 验收锚终稿」在途）——本席技术面对接候件。
4. **回滚锚**=四件 v1.0 文本（SG 稿 §六 反向即为 v1.0 还原形·git 谱系零删改只前向）——git revert 可达。

——小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
