# dp021 七席包（任务块）·**非任务树**——台账一页（§8 节点账配套·BOD 每拍读）

> **定性（CEO 2026-12-02T23:47 指正·BOD 转达 2026-12-02）**：dp021 七棵=**席包（任务块）·按人打包非按任务流编排**——**非任务树**（协议树=公司经营事项/项目动作/跨项目交付目标·COS 持树·创建节点·路由·收口检查·中间节点由各员工执行）。**本轮 119 条在途不推倒**（按席包跑完·CEO 批的本地口子）；**树正形（COS 铸单→专业/执行节点→COS 收口）候 CEO 批后另行立规**。此后引用本七棵一律称「席包」不称「树」。

- sourceOfTruth: 本卷（树总账·七树一行·条数守恒核对）；done 数以各树 verification-ledger/closeout 为源
- syncMode: write-time
- lastSyncedAt: 2026-12-02T23:47:20+0800（写前现查·D-47 正形）
- 令源: BOD 令（CEO 23:37 亲点树台账缺口）·协议 §8 既有设计（不改协议）；**CEO 23:47 树形指正（席包定性）**：见上注
- **修正来源（BOD 核账回退 2026-12-02T23:44 + BOD 验收销账 23:45）**：①m-cto done 0→14（verification-ledger §五 verified 14/pending 33）②m-coo done 0→5（coo-0+coo-1/6/9/11 已交付·coo-6 patch 待应用 note）③补时序/依赖列 ④附欠件清单

| tree_id | 席 | 条目 | 状态 | done | partial/待 | 时序/依赖 | 收口票 |
|---|---|---|---|---|---|---|---|
| 20261202-dp021-charter-m-cao | m-cao | 8 | 收口中（8 done·cao-5 遗留 PENDING） | 8 | 0 | 无声明依赖（并行） | **已签 BOD cf72cda08（带遗留标注）** |
| 20261202-dp021-charter-m-cfo | m-cfo | 9 | 收口中 | 7 | 2 | 无声明依赖（并行） | BOD 待签 |
| 20261202-dp021-charter-m-cho | m-cho | 16 | 满收口（16/16·终版 583f04fe8·carve-out「2 trees md」候卡面） | 16 | 0 | sg 侧已落（2589f541c） | **候签（第 5 棵）** |
| 20261202-dp021-charter-m-coo | m-coo | 13 | 满收口 | 13 | 0 | C 组依赖 FSD patch（树内串行） | **已签 BOD cf72cda08** |
| 20261202-dp021-charter-m-cos | m-cos | 11 | 满收口 | 11 | 0 | 无声明依赖（已收口） | **已签 BOD 9530f5c2d** |
| 20261202-dp021-charter-m-cpo | m-cpo | 15 | 满收口 | 15 | 0 | 无声明依赖（已满收口） | **已签 BOD 9530f5c2d** |
| 20261202-dp021-charter-m-cto | m-cto | 47 | 进行（cto-6 verified·febd70cd4） | 15 | 32 | 32 追踪面=工具面供各树（软依赖）·S4 断言供验证 | BOD 待签 |
**合计 items=119（应 119）**

## 欠件清单（partial/待项·BOD 签字逐项核）

| 树 | 条目 | 欠件 | 候 |
|---|---|---|---|
| m-cao | cao-5 | **面板 3/4 PASS·第 4 项 joint-review.anchor_dimensions 对表 PENDING（数据源缺·遗留挂欠件·非全清）** | 数据源补后 |
| m-cfo | exp-cfo×2 | 候 CEO 批维度表（900ad8032） | CEO 批 |
| m-cho | cho-0 | 已闭（OP 6b664bc9d+sg 2589f541c 落毕）；**carve-out：2 trees md 补主责**候卡面补明（非本树可闭项） | 卡面补明后 |
| m-coo | coo-2/3/4/5/7 | C 组五条（FSD patch 形在办） | FSD 施工 |
| m-cto | pending 33 | 追踪面推进+cap 月度复读 | CTO 在办 |

## 收口节奏

树满 → 承接席报 COS → COS 汇录 node-status.jsonl（每树）→ **BOD 验收销账**（BOD 签·cpo-0-c 那棵补走）。

—— COS 小贾（m-cos·DS 轨·组长）·写前现查 2026-12-02T23:45:30+0800（D-47 原值）
