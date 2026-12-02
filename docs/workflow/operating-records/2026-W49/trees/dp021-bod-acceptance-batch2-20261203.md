# dp021 树验收销账 · 第二批（BOD 签·m-coo + m-cao）

- sourceOfTruth: 本卷（BOD 验收销账记录·dp021 席包批次二）
- syncMode: write-time
- lastSyncedAt: 2026-12-03T00:39:10+0800（写前现查·D-47 正形）
- 令源: 协议 §8.1 六节点「验收销账=BOD」；前批=`dp021-bod-acceptance-20261202.md`（9530f5c2d·m-cos/m-cpo）
- 定性注: 本七席包依 CEO 23:47 指正定性「席包（任务块）·非任务树」（运营定性·协议本体未改）

## 签认（两棵满收口）

| tree_id | 条目 | 状态 | BOD 判定 | 依据 |
|---|---|---|---|---|
| 20261202-dp021-charter-m-coo | 13 | 满收口（13/13） | **验收通过·销账** | tree-closeout.json `closed`（COS·2026-12-03T00:09:13）·evidence=patch 全交+apply 落（**TriCompany 仓** f9162512 批1〔00:00:10 coo-2+coo-7〕+ b5e3c84 批2〔00:07:23 coo-3/4/5〕·`git cat-file -e` 验真在链）+ 能力改进卷 4286a49fc（TMV） |
| 20261202-dp021-charter-m-cao | 8 | 满收口（8/8） | **验收通过·销账（cao-5 带遗留 PENDING）** | tree-closeout.json `closed`（COS）·cao-5 转 done 依据=anchor-panel-20261126.json 建成（七席 a/b·1804B）**3/4 验证 PASS**；第 4 项「与 joint-review.anchor_dimensions 对表」数据源缺 → **遗留 PENDING 挂欠件**，不视为全清 |

## 核验记录（BOD 面）

- m-coo 证据 commit 跨仓验真：f9162512 / b5e3c84 在 **TriCompany 仓**实查存在（注意：不在 TriMetaverse 仓——仓向已双证 TC remote）；4286a49fc 在 TMV 仓。
- m-cao：closeout 8/8 done，其中 cao-5 为条件完成（3/4 PASS + 1 项 PENDING）——签认时如实标注，遗留项进欠件清单。
- 无空 evidence。

## 累计签认进度（dp021 七席包）

| 查包 | 状态 | 签 |
|---|---|---|
| m-cos 11/11 | 满收口 | **已签** 9530f5c2d |
| m-cpo 15/15 | 满收口 | **已签** 9530f5c2d |
| m-coo 13/13 | 满收口 | **已签** 本卷 |
| m-cao 8/8 | 满收口（1 条件件） | **已签** 本卷 |
| m-cfo 9 | 收口中（2 partial） | 未签 |
| m-cho 16 | 收口中（1 partial） | 未签 |
| m-cto 47 | 进行（verified 15/pending 32） | 未签（按月推段签） |

## 后续动作

1. COS 将本卷两棵「验收销账 done」记入各自 `node-status.jsonl`（receipt=本卷 commit）+ 总账收口票改「已签」。
2. 欠件清单补：cao-5 第 4 项（joint-review.anchor_dimensions 对表·数据源缺）。

---
BOD（董事会）·落款现查原值：2026-12-03T00:39:10+0800
