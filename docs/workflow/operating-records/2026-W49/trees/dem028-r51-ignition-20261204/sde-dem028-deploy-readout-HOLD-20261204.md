# SDE DEM-028 部署读数卷·HOLD（build 门禁红·预存实锚·dist 已还原零扰）

- sourceOfTruth: 本卷（DEM-028 部署读数·三分法判定＝HOLD）
- syncMode: write-time
- 执行席: SDE 小布；令源=BOD·CEO 令「DEM-028 上河源：TriRMC 现役 8710 部署 30a98aa」
- date 现查: 2026-12-04T05:20:47Z 起（D-47 全程）
- 判定: **HOLD——④build 门禁红（npm run build rc=2·7 处 TS error）＋⑤restart 权面缺（fleet 无 sudo）——目标机现态零扰（daemon active/healthz ok/jobs 7）＋dist 已还原备份（Restart=always 混合态风险消除）**

## §一 · 部署计划（令面六序逐项）

| 序 | 令面 | 结果 |
|---|---|---|
| 前置 | 现态/回滚锚/数据面 | 检出 dev@51f5778（＝回滚锚本尊）·脏面 1 行（M scripts/token-run.sh＝令面①对象）·30a98aa 可达✓·回滚锚 51f5778 可达✓·daemon MainPID/storePath=data/cron/jobs.json（DATA_DIR 零触） |
| ① | checkout -- scripts/token-run.sh | ✓（bak 先行存证 scripts/token-run.sh.bak-dem028-20261204T052104Z·checkout 后脏面 0） |
| ② | dist 备份 | ✓ dist.bak-dem028-20261204T052104Z（784K·src/index.js 在位） |
| ③ | git pull --ff-only origin dev（30a98aa） | ✓ 检出顶 30a98aa·脏面 0 |
| ④ | npm ci && npm run build | npm ci ✓（8s·lock 未变面安全）／**npm run build ✗ rc=2·7 处 TS error** |
| ⑤ | systemctl restart trirmc | **未执行**——HOLD（④红）＋权面缺（fleet 无 sudo·`sudo: a password is required`） |
| ⑥ | 验证 | 未执行（⑤未走）——现态零扰自证面在下方 |

## §二 · ④门禁红实锚＋预存性判定（决定性）

**7 处 TS error（30a98aa 检出面）**：
- `src/fade001/charter_generator.ts(369,5)/(371,5)` TS18048 `charter.cao_approval` possibly undefined ×2
- `src/fade001/round_runner.ts(125,41)` TS2820 字面量 `"S7-test-to-debug-ab"` 不在联合类型
- `round_runner.ts(1013,12)` TS2339 `charter_staging_delivered` 不在 RunnerState
- `round_runner.ts(1449,46)` TS18048 `st.last_build_round` possibly undefined
- `round_runner.ts(1497,79)` TS2304 `Cannot find name 'Path'`
- `round_runner.ts(1643,34)` TS2345 string→Buffer

**预存性判定（worktree 对照实锚·决定性）**：`git worktree add 51f5778` → `tsc -p tsconfig.json --noEmit` → **rc=2·同 7 处 TS error**（行号仅因 round_runner.ts +120 行位移：1012/1386/1434/1558）——**7 处 error 100% 预存于 51f5778（＝回滚锚）·非 30a98aa 引入**。dev 分支全量 build 长期红面实锚。

**推论（如实）**：全量 dist **无法从当前源码重建**——dist 只能靠历史成功构建产物承载。30a98aa 对编排主面（src/orchestration/ 全族＋src/config/env.ts＋src/fade001/build_assertions.ts）的改动**不会进入主 dist**。

## §三 · 已做的风险消除（部署纪律面）

1. **dist 混合态消除**：`npm run build` 虽 rc=2，但 tsc 默认 noEmitOnError=false → **dist 已被部分覆写**（混合态）。且 daemon unit＝`Restart=always RestartSec=5`（崩即拉起=会加载混合态 dist）——**实时风险**。
   **处置**：`rm -rf dist && cp -a dist.bak-dem028-* dist` → `diff -r dist dist.bak-* ` 逐字同 ✓——风险消除。
2. **DEM-028 本体增量面构建 ✓**：`npm run build:os`（tsc -p tsconfig.os.json·只含 src/os/**＋src/config/sink-consumer＋src/contracts）**rc=0 零错**——`dist/src/os/server.js`（9220B）新鲜产出＋`dist/src/config/sink-consumer.js` 新增；dist vs bak 差分面仅此两项（os 面新·主面旧）。
3. **在役面零扰自证**：daemon active·healthz ok·jobs 7（fade-001 调度面完好·周迁移 23:50 执行点未触）·DATA_DIR=data/cron/jobs.json 零触。

## §四 · 阻塞面（两条·如实报）

1. **build 红面**：全量 `npm run build` 因 7 处预存 TS error 不可用——主 daemon（ExecStart=dist/src/index.js）无法以 30a98aa 全量重建产物。
2. **restart 权面**：`systemctl restart trirmc` 需 root——本席 fleet 身份无 sudo（`sudo: a password is required`）——⑤步需 root 通道/直办链面。

## §五 · 候裁路径（CTO 把关面·三条）

- **A**：CTO 修 7 处预存 TS error（charter_generator×2＋round_runner×5）出新 commit → 全量 build 绿 → 续 ⑤⑥（推荐：一劳永逸消除 dev 长期红面）
- **B**：部署目标收窄＝os 面（`start:os` 独立 8714·不影响 8710 daemon）——build:os 已绿可直接验 os 面；但令面「现役 8710 部署」语义未覆盖
- **C**：若 CTO 确认「dist 历史产物 + 源码 ff」是本仓既有部署范式（51f5778 部署时 build 亦红）→ 则 restart 语义需 CTO 明示（restart 后主面行为＝旧 dist 语义·非 30a98aa 主面改动）

**回滚锚（未触在役面·随时可用）**：`git reset --hard 51f5778`（dist 已还原无需再动）＋（若已 restart）`cp -a dist.bak-dem028-* dist && systemctl restart trirmc`。当前处于「检出 30a98aa + dist 旧＋os 增量 + daemon 内存旧进程」安全中间态（daemon 若崩自动拉起＝旧主面行为不变·零新风险）。

## 使用依据

CEO 令面（DEM-028 上河源六序）；30a98aa commit 面（CTO 补笔令·build:os 生产形稳态实测自述）；worktree 51f5778 对照 tsc 实锚；trirmc unit（Restart=always/ExecStart=dist/src/index.js）；dist/bak 差分面；D-29/D-58/D-47/D-24。

—— SDE 小布（DEM-028 部署读数卷·HOLD·卷面时戳=commit %cI）
