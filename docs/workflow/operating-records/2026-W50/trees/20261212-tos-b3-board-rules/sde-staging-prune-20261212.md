# SDE 卷·staging prune 现势清单与执行（窗一轻窗②）

- **tree**: 20261212-tos-b3-board-rules（窗一两轻窗派工·COS 令·COO 窗一裁 commit 2ed3917e9 确认）
- **executed_at**: 2026-12-12T13:36Z→13:40Z（现查原值）
- **operator**: SDE（小布）
- **判据（COS 补充 (b)）**: prune 前现势清单落卷·对象逐条具名·防并行席同位落件·零误删现役面

## 一·prune 对象具名清单（TOS 侧）

### A. staging 历批中转面（/srv/deploy/staging/·与 release 异位·零触现役）

| # | 对象 | 体量 | 定性 |
|---|---|---|---|
| A1 | /srv/deploy/staging/20261212dT113909Z | 157M | B1 批构建中转（TriCode+TriModel 依赖面）·release 已封存独立 |
| A2 | /srv/deploy/staging/20261212dT125911Z | 116M | B2 批构建中转·同上 |
| A3 | /srv/deploy/staging/20261212dT132607Z | 179M | B3 批构建中转·同上（现役 release 独立在 releases/ 封存位） |

合计 452M。staging=中转面非消费面：release 原子切换后 staging 无读方；deploy.log 3 档止+releases 3 档止=无第四批在途信号（并行席同位落件风险勘毕）。

### B. /tmp/tcos-* 构建期残留族（17 件·~72K）

| # | 对象 | 属主 | 定性 |
|---|---|---|---|
| B1 | /tmp/tcos-build-pre-m1.log | fleet | TM1 前置构建 log |
| B2 | /tmp/tcos-clone-chain.sh | fleet | TM1 克隆链脚本 |
| B3 | /tmp/tcos-clone.log | fleet | 同上 log |
| B4-B6 | /tmp/tcos-m1-build{,2,3}.log | fleet | M1 构建三发 log |
| B7 | /tmp/tcos-m1-final.json | **root** | M1 收口读数（sudo 段产物·已入卷） |
| B8 | /tmp/tcos-m2-build.log | fleet | M2 构建 log |
| B9-B11 | /tmp/tcos-m3-build{,2,4}.log | fleet | M3 构建三发 log |
| B12 | /tmp/tcos-m4-build.log | fleet | M4 构建 log |
| B13 | /tmp/tcos-seats-summary.json | **root** | 席位探针读数（已入卷） |
| B14 | /tmp/tcos-seats-summary2.json | **root** | 同上 |
| B15-B18 | /tmp/tcos-m2-{0vul9X,JzpL2v,TplCUQ,YKP0Qt}/ | fleet | dispatch journal 探针临时目录×4（内含 dispatch.jsonl 1.3-2K·TM2 探针产物·读数已入 TM2 卷·现役 journal 在 /var/lib/tri/tricompany/dispatch-journal.jsonl） |

## 二·保留面（零触）

- releases 三件：20261212T113909Z-e0e703d（64M·B1 回滚锚）/20261212T125911Z-67e43f3（52M·B2=previous）/20261212T132607Z-56fb030（226M·B3=current 现役）
- .deploy/deploy.log（3 档 JSONL 审计链）
- current/previous 符号链接对
- /var/lib/tri/tricompany/ 运行态全家（board 六成员/audit/journal）

## 三·执行

- fleet 件+目录：rm -rf（fleet 身份）
- root 件 3（B7/B13/B14）：sudo rm
- 复验：staging 空+/tmp/tcos-* 零残留+现役 release 三件与符号链接对原样

执行于 2026-12-12T13:41Z 落（staging 清后 ls mtime 读数旁证·非推算）。
