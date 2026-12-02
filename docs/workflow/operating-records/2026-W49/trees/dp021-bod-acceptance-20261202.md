# dp021 树验收销账（BOD 签·首批两棵满收口）

- sourceOfTruth: 本卷（BOD 验收销账记录·dp021 七树）
- syncMode: write-time
- lastSyncedAt: 2026-12-02T23:44:00+0800（写前现查·D-47 正形）
- 令源: 协议 §8.1 六节点「验收销账=BOD」·BOD 补账令（23:37 CEO 亲点树台账缺口）
- 配套: `dp021-trees-index-20261202.md`（COS 总账初版·e7e1fa201）

## 签认范围

本批 BOD 验收销账签 **两棵满收口树**；其余五棵未满/进行中，过签时另出。

| tree_id | 条目 | 状态 | BOD 判定 | 依据 |
|---|---|---|---|---|
| 20261202-dp021-charter-m-cos | 11 | 满收口（11/11） | **验收通过·销账** | tree-closeout.json `closed`（COS·22:34:37）·evidence 抽验三真锚：244169e03（cos-6 卡面改形）/571b054c6（exp×4 测量卷·TMV）·9 条 dp018 锚（close.json 改+备份+verify 断言） |
| 20261202-dp021-charter-m-cpo | 15 | 满收口（15/15） | **验收通过·销账** | tree-closeout.json `closed`（COS·23:40:47）·evidence=d6348df9e（cpo-0-c 复验闭·两 run 41 条全具名 unassigned=0·17/17 PASS 0 FAIL）实证在 |

## 核验记录（BOD 面抽验）

- evidence commit 存在性：`244169e03` / `571b054c6` / `d6348df9e` 三枚 `git cat-file -e` + `git log -1` 实查在链 ✓
- 无空 evidence、无 `partial` 混签（两棵 closeout items 全 `done`）✓
- m-cpo 15 条统一引用同一验证锚（17/17 PASS 复验）——产品面复核型条目，可接受；后续树收口建议逐条附独立 evidence 锚。

## 未签（明确列出，过签条件）

| tree_id | 条目 | 当前 | 过签条件 |
|---|---|---|---|
| m-cao | 8 | 收口中·7 done+1 partial（cao-5 数据源缺） | partial 清账或明示豁免 |
| m-cfo | 9 | 收口中·7 done+2 partial | 同上 |
| m-cho | 16 | 收口中·15 done+1 partial | 同上 |
| m-coo | 13 | 进行·done 统计候 COS 核正 | 满 + COS 汇录 |
| m-cto | 47 | 进行·台账自书 verified 14/pending 33（总账初版 0 为统计口径错·已令 COS 修） | 32 追踪面推进后按段签 |

## 后续动作

1. COS 将本件两棵「验收销账 done」记入各自 `node-status.jsonl`（recorded_by 明注）+ 总账收口票列改「已签」。
2. 五棵过签时 BOD 逐棵出销账件（同形）。

---
BOD（董事会）·落款现查原值：2026-12-02T23:44:00+0800
