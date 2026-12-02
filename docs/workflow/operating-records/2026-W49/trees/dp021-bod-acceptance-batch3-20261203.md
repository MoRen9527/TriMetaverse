# dp021 树验收销账 · 第三批（BOD 签·m-cho）

- sourceOfTruth: 本卷（BOD 验收销账记录·dp021 席包批次三）
- syncMode: write-time
- lastSyncedAt: 2026-12-03T00:50:05+0800（写前现查·D-47 正形）
- 令源: 协议 §8.1 六节点「验收销账=BOD」；CHO 呈签（2026-12-03T00:49:36·583f04fe8）；前批=batch2（cf72cda08）
- 定性注: 七席包依 CEO 23:47 指正定性「席包（任务块）·非任务树」

## 签认（一棵满收口）

| tree_id | 条目 | 状态 | BOD 判定 | 依据 |
|---|---|---|---|---|
| 20261202-dp021-charter-m-cho | 16 | 满收口（16/16） | **验收通过·销账（带 carve-out 1 项）** | tree-closeout.json `closed`·evidence 抽验四真锚：6b664bc9d（cho-0 OP侧交付·22:34）/ 2589f541c（W49 OP 补件·23:37）/ 144f70970（三批规格交）/ 197b2098a（卡面回填 16items）——`git cat-file -e` 全在链 |

### carve-out（如实列·不阻树闭）

- 「2 trees md 补主责」：树名卡面未列——CHO 声明**明后补**，挂欠件跟踪。

## 累计签认进度（dp021 七席包）

| 席包 | 条目 | 状态 | 签 |
|---|---|---|---|
| m-cos | 11/11 | 满收口 | 已签 9530f5c2d |
| m-cpo | 15/15 | 满收口 | 已签 9530f5c2d |
| m-coo | 13/13 | 满收口 | 已签 cf72cda08 |
| m-cao | 8/8 | 满收口（1 条件件+遗留 PENDING） | 已签 cf72cda08 |
| m-cho | 16/16 | 满收口（carve-out 1） | **已签 本卷** |
| m-cfo | 9 | 收口中（2 partial·exp×2 候批） | 未签 |
| m-cto | 47 | 进行（verified 15/pending 32·按月推段签） | 未签 |

## 后续动作

1. COS：m-cho `node-status.jsonl`「验收销账」记 done（receipt=本卷 commit）+ 总账收口票改「已签」+ 欠件清单补 carve-out（2 trees md 补主责·明后补）。
2. 余 m-cfo（2 partial 清后呈）、m-cto（按月推段签）。

---
BOD（董事会）·落款现查原值：2026-12-03T00:50:05+0800
