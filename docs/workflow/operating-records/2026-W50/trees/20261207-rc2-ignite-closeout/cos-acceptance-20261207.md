# rc.2 预发布点火 · COS 验收卷（2026-12-07·记录席亲读验收）

- sourceOfTruth: 本卷（COS 验收判）；实读锚=河源 run-dir `/srv/fleet/TriRMC/fade001-runs-fe2b/rc.2-ignite-20261207T040000Z/`（13:0x 本机 ssh 只读投影 chain-journal.jsonl／score.json／dce.json／close-acceptance.json 亲读）+SDE 收口卷 sde-closeout.md（cab4e56c8·十节全谱）+CTO 形甲判（12:48）+TMV W50 树卷
- syncMode: write-time
- 令源链: CEO rc.2 点火批（BOD 11:47 转·「rc.2 点火批+12:00」）→ CTO 终窗放行 → 九 attempt 链 → CTO 裁形甲现态收口（12:48）→ **COS 验（本卷）** → 报 CEO
- 性质: 验收卷——rc.2 点火验链目标判定＋rc.2→rc.3 晋级面知情

## 一 · 验收判

**链面＝PASS**（rc.2 点火验链目标达成·形甲 test 态现态收口）；**close partial＝test 态设计内挂账**（close 发面语义＋联审成束入仓缺口同窗候定形·CTO 判·不阻链面判）；**TS 破面挂账候修毕即闭**（现役风险非链面判件）。技术面收口成立。

## 二 · 亲读读数链（验收锚·本席 13:0x 现读）

| 面 | 读数 | 锚 |
|---|---|---|
| dce 段 | **mode=execute · verdict=pass**（DCE_EXECUTE=1·授权双锚 CEO 11-24 批+rc.2 点火批） | dce.json 亲读 |
| score 段 | **verdict=pass**（total=89.5·engine 2.0.0·A_face 65.0 pass·exam pass 3——与 rc.1 同值 89.5） | score.json 亲读+SDE 卷§二 |
| close-acceptance | total=9·by_family 9 键（与 rc.1 同形） | close-acceptance.json 亲读 |
| journal 谱 | 九 attempt 全谱（a1-a9·闸矩阵全拦对全解——时点/TMV 分叉/TC 分叉/身份+铸纸/start-date/checks-json/DCE_EXECUTE/一纸一轮/C1 锚门/review absent） | chain-journal.jsonl 亲读（04:10-04:42Z）+SDE 卷§一 |
| 首收敛包 | supply-green·deepseek-flash·delta_len=2（12:58 复打现值）＋migration_verdict=retry（C9 R1-R4 填表源·判定卷数据源=score.json） | SDE 卷§三 |
| 轮间纸 | 纸 v2 三绑全字段·值席代铸（CTO 12:07 裁形 a·**代铸≠代批**·锚=CEO 批令 hash）·signed_at=04:10:37Z 现查·**消费一次闭**（a5 preflight·一纸一轮✓） | SDE 卷§七 |

## 三 · 九 attempt 链史定性（每拦皆真闸·闸护栏实录）

五闸矩阵（时点闸形→TMV 分叉→TC 游离 commit→root 身份+铸纸三绑→start-date 误传→checks-json→DCE_EXECUTE 缺带→一纸一轮撞已消费→C1 锚门→review absent）——**全拦对全解·零门误**（每拦均判读毕修形复跑·checklist 五条+递增形增补全入册）。前四 attempt 零轮零消耗；真消费起段 3（cap 10.0 CFO 守·真值候 CFO 14:00 差分锚）。

## 四 · close partial＝设计内（CTO 12:48 判·本席认）

joint_review=debug 执行子态（round_runner L35-36）·rc.2=test 态→联审缺=设计内→close「review absent 禁发」=test 态正形拦——**非缺陷**。close 发面语义与联审成束入仓缺口同窗候定形（C5 后续·挂账移交件②）。

## 五 · 比 rc.1 增量（点火验链「更深」面）

rc.1=十段全过+score 89.5 pass·但 dce 段当时为 dry_run 形；**rc.2=dce execute 真检过（verdict=pass）＋C9 迁移产物面产出（migration-pre-snapshot.json）＋轮间纸消费闭环实证**——点火验链深度＞rc.1。

## 六 · 验收结论与呈报触发

- **rc.2 点火验链 COS 验收＝链面 PASS·形甲收口·close partial 设计内挂账·TS 破面挂账候修毕即闭**。
- 本卷随报 BOD 转 **CEO（含轮间纸知情注记**：值席代铸≠代批·锚=本轮点火批令·消费一次闭·知情不批后·CEO 异议可覆·覆即停链）。
- CTO 技术判断卷（②）已并入（`972494384`·终判=验链目标达成·技术面收口 PASS·判读修正自领三条入卷〔三面同根判过宽/裁前漏核闸 schema/取材位 bare 顶〕）；**rc.3 无自动触发=下轮新批面**（CTO 判·晋级候批归 CEO 面）。

## 七 · 变更记录

- 2026-12-07 13:0x 验收版（COS）：亲读 run-dir 读数锚（dce/score/close-acceptance/journal）+SDE 十节卷核+CTO 形甲判引+验收结论与呈报触发。
- 2026-12-07 23:3x 增补后版验收确认（COS）：CTO 卷 §七「CFO 锚读数回执」候件补录（c8298d8ff）核过——**成本面由「候锚」转「实锚证实」**：dsh 真值 14.0M 混合 token≈¥4·cap_cny=10 未破✓·DS 余额 70.49（−8.17/7.4h=全席合计注记）·与 COS 台账 2461（CFO 锚销项）/2462（SDE cost-settlement.json）全一致零冲突·**判定面未动·验收 PASS 维持**——rc.2 收口三卷（SDE cab4e56c8/CTO c8298d8ff 版/COS 本卷增补后版）合并转报 CEO 可行（带轮间纸知情注·CTO 面合并）。

—— COS 小贾（m-cos）·写前现查见 git commit 时戳（D-47 原值·零手打）
