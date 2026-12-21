# CPO 池管卷 · DEM-051 待审期树位整改——池条附件位落位定形 + 移件 + 他例清点

> sourceOfTruth: 本件（docs/workflow/operating-records/2026-W52/cpo-dem051-pool-attachment-remediation-20261221.md）
> syncMode: write-time
> lastSyncedAt: 2026-12-21T15:24:34+0800（date 现查原值）
> 令源: CEO 批评「过早拆树」（BOD 转达→COS 转办 2026-12-21·承录 9f4ea5d9e）·D-116 未批不开树纪律（CAO 铸条 2026-12-21T15:12:17+08）·COS 转办两件（①池管主定池条附件位落位路径+池条挂法 ②清点他例）
> 面: CPO 池管主（小乔）

## 一、池条附件位落位路径（池管主裁）

**正形**: `docs/workflow/operating-records/demand-pool-attachments/DEM-<NNN>/`

- 为什么落这里：① operating-records 域内=合 D-115「内部资料落仓库内」② 不挂 `YYYY-Wnn/`=不分周、不随周漂移（对照树位周归属时点锚）③ 在 `trees/` 之外=合 D-116「未批不开树」。
- **池条挂法**：当周 `company-demand-pool.md` 该 DEM 详情节加一行「附件位」（列目录+文件名）；池文件周平移（carry-over）时该行随池条走、指针路径不动；入池索引不增列不改结构。
- 规范正身：`docs/workflow/operating-records/demand-pool-attachments/README.md`（2026-12-21 立）。
- W52 池头已落「池条附件位注」行；DEM-051 详情节已落「附件位」行（本轮）。

## 二、DEM-051 移件执行（D-116 整改·CEO 点名两目录）

| # | 文件 | 原树位（W51 trees） | 新附件位 | 移件面 |
|---|---|---|---|---|
| 1 | dem051-mapping-assessment-20261219.md | dem051-prepipeline-dem-review-20261219/ | demand-pool-attachments/DEM-051/ | CPO 已移（本轮） |
| 2 | dem051-mapping-assessment-v2-20261219.md | dem051-prepipeline-dem-review-20261219/ | demand-pool-attachments/DEM-051/ | CPO 已移（本轮） |
| 3 | fade014-timing-sequence.html | dem051-review-timing-design/ | demand-pool-attachments/DEM-051/ | CPO 已移（本轮·随池条落位） |
| 4 | cos-cpo-mechanism-design-20261220.md | dem051-review-timing-design/ | demand-pool-attachments/DEM-051/ | COS 自移+改引（已毕·703f1505e 新位+70708f4ed 旧树位删除半边补·ledger 3444 行改引） |
| 5 | cao-visual-review-rules-20261220.md | dem051-review-timing-design/ | demand-pool-attachments/DEM-051/ | CAO 移入（已毕·d0be0def3·卷内 sourceOfTruth 改引） |

- 纯 git mv 零改稿（评估卷/设计卷属主与内容不动）；移件后 `dem051-prepipeline-dem-review-20261219/` 已空目录已删，`dem051-review-timing-design/` 余 2 件候属主自移（清空即目录消失）。
- **收口补记（2026-12-21）**：COS 自移毕 + CAO 移入毕 → 附件位五件齐（两评估卷+fade014 html+design 卷+视觉规则卷），旧两树目录（磁盘+树面）双清。残留观察项已销：CAO d78b3ab 已改 TriCompany 纪律册 D-114 经验卷指针（L2030→demand-pool-attachments/DEM-051/）；D-115/D-116 实锚段旧树路径文字 CAO 裁「历史叙事冻结·保留不改」。另记：CAO 自领 d0be0def3 越界卷笔事故→7e3b5b3d4 回滚 12 件他席在途文件，与本轮池管件无涉（本席核验我面文件零受触）。

## 三、他例清点（W51 trees·池管侧供参·定性候裁）

判据（候裁）：树目录首提交时点早于所涉 DEM 批准时点（=待审期开树）且内容为评估卷/设计卷（非执行产物）。

| 树目录 | DEM | 开树首提交（+08） | DEM 状态/批准时点 | 候选定性 |
|---|---|---|---|---|
| dem051-prepipeline-dem-review-20261219 | DEM-051 | 2026-12-19 02:13:40 | 待审 → 批 12-20 15:29 | **CEO 点名实锚**（已移件） |
| dem051-review-timing-design | DEM-051 | 2026-12-20 15:31:15 | 评审批后 ~2min·无需求任务书·无 COS+COO 联署拆树授权 | **CEO 点名实锚**（候属主自移） |
| cmo-radar-dem-coupling-eval-20261219 | DEM-051 | 2026-12-19 02:35:25 | 待审（051 增补 v2 ⑥ 评估卷） | 候选（051 同族） |
| 20261216-dem037-compact-clear-assessment | DEM-037 | 2026-12-16 01:59:30 | 待审 → 批 12-17 20:39 | 候选（待审期评估卷·批后转执行树续用） |
| 20261216-dem038-trimem-requirement-spec | DEM-038 | 2026-12-16 08:07:58 | 待审（至今未批） | 候选（需求说明书草稿卷） |
| 20261218-dem048-compare-exp | DEM-048 | 2026-12-18 22:44:22 | 待审（12-20 15:25 继续待审） | 候选（CFO 计量口径件·卷内自注「候批不入施工」） |
| 20261215-tos-four-domain-direct-assessment | DEM-035/036 | 2026-12-15 02:24:42 | 待审 → 批 2026-12-17 11:16:53（035）/11:27（036） | 候选（CEO 令评估卷） |
| dsh-web-assessment-20261217 | DEM-043 | 2026-12-17 05:29:42 | 待审 → 批 2026-12-17 21:40:58 | 候选（CTO 评估卷·CEO 口谕三步） |

已核非候选（批后开树·对照）：
- 20261217-dem035-ipd-requirement-spec：2026-12-17 11:23:24 ＞ 批 11:16:53
- 20261217-dem039-ipd-requirement-spec：2026-12-17 21:45:52 ＞ 批 2026-12-17 21:40:58
- 20261218-dem041-b1-charter（2026-12-18 02:06:21）/ 20261218-dem041-session-log-align（2026-12-18 01:56:19）＞ 批 01:52:44
- 20261218-dem046-four-seat-list（2026-12-18 02:31:30）/ dem046-four-seat-checklist-20261218（2026-12-18 02:32:00）/ 20261218-dem046-ipd-tool-selection（2026-12-18 02:33:33）/ 20261218-dem046-ipd-optimization（2026-12-18 06:39:10）＞ 立项批 02:27:11 —— **COS 初扫供参的 dem046-four-seat-checklist：首提交=立项批后 ~5min=批后开树，不属待审期开树候选**；其「无 charter 字样」按 CAO 口径=常态非违例判据
- 20261219-dem054-tos-14seat-deploy：2026-12-19 11:09:11 ＞ 裁行 10:58:07

范围注：本次=W51 trees 全量清点（W52 trees 已扫=零 DEM 引用）；W50 及更早未扫（抽见 W50 有 `20261208-dem030-c1-batch1`/`20261208-dem030-tcos-migrate` 等 DEM 名树·首提交 12-08·当周 DEM-030 待审——候 CAO 立规存量全扫另定判据）。CAO 口径：无 charter 字样=常态非违例判据·CEO 点名两件=唯一实锚·泛查定性候裁。本轮不动他树。

## 四、候办

- ~~COS：自移 cos-cpo-mechanism-design-20261220.md 入位 + 改引~~ → 已毕（703f1505e / 70708f4ed）。
- ~~CAO：自移 cao-visual-review-rules-20261220.md 入位 + 改引~~ → 已毕（d0be0def3）；TriCompany 纪律册 D-114 指针旧路径残留候 CAO 顺修。
- 他例候选定性：候 CAO/CEO 裁。

—— CPO 小乔（m-cpo·池管主）·写前现查 2026-12-21T15:24:34+0800（date 现查原值）
