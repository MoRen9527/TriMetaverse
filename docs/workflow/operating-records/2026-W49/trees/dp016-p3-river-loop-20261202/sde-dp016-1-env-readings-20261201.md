# SDE 读数卷·DP-016-1 环境面（六件断言+两高风险处置+flag 定位+Cron env 补·全毕）

- sourceOfTruth: 本卷（trees/dp016-p3-river-loop-20261202/sde-dp016-1-env-readings-20261201.md）
- syncMode: write-time
- lastSyncedAt: 卷面时点锚=git commit 时戳（零手打·D-47 增补款正形）
- 执行席: SDE 小布（m-sde）·令源=CEO 12-01 11:56 令→CAO 实签 e173cf6ee（指纹 145b412be51153ca）→COO 12:46:26 联署→COS 13:36 派工（DP-20261202-001）
- 读件先核: tree_mount_gate=CAO 批门通过·任务书 blob=7687c99be078=授权件 tree_hash ✓·scope 含 m-sde ✓

## ① TC 检出切 dev（执行毕）

- 切前=deploy@d8643f8ec（deploy 指向=fixed·零动断言 ✓）
- `git checkout dev`→`merge --ff-only origin/dev`（ff 32 commits）→**TC 现=dev@a94bdbb**

## ② TriRMC 切 dp016-loop@5f84d1b90+build（执行毕·CTO 裁 a 接受）

- `fetch origin dp013-adopt`→`checkout -B dp016-loop 5f84d1b90` ✓（M scripts/token-run.sh 跟随·原态保全）
- `npm run build`：**rc=2·6 个 error TS**（判据取 rc+全量行·照 CTO 教训）——错族：charter_generator.ts L369/371 TS18048 cao_approval possibly undefined／round_runner.ts L834 TS2339 charter_staging_delivered 不在 RunnerState／L1113 TS18048 last_build_round／L1161 TS2304 'Path' not found
- **产物已 emit**：`dist/src/fade001/charter_adopt_cli.js` 2003B·`charter_adopt` 命中=**5**（派工判据 >0 ✓）
- **入账表述（CTO 13:40 裁·如实）：「build 未绿·产物可用（部分 emit）」**——6 TS 错=既有类型债入「dp009 全量 tsc 归零」批。另（COS 13:41 注）：5f84d1b90 不含 4cb8d1f（synthetic 新件）→河源 dist 无 synthetic 三限定·今日 loop 用真 grade 不依赖·未额外 build

## ③ cron env 补 orchestrate-tick（执行毕·三断言全绿）

- 目标=`rmc-orchestrate-tick`（id 381a1886-f270-45dd-a216-c3002c873134）·形=PATCH payload.command 前缀 `export TRIRMC_DSH_BIN=/srv/fleet/dsh/node_modules/.bin/dsh; `（**export 形非裸前缀**——command 首段=cd bash 内建·裸 `VAR= cd` 不导出子进程·export 才使 tick 内 spawn 全链继承；CTO/COS 给的「前缀」形按此等价实现·卷注理由）
- 通道: `PATCH /internal/v1/cron/jobs/<id>`（X-Internal-Token·值零回显）·payload 整体替换语义（applyJobPatch 源码 L164-183 实读·payload 无深 merge→传完整 payload{command,cwd}+原 timeoutMs/runAs 保留）
- **三断言**: a) PATCH ok=True·command 头=`export TRIRMC_DSH_BIN=...; cd /srv/fleet/TriRMC && python3 scripts/...` ✓ b) **nextRunAtMs 前后同=1796104320000**（禁抹达成 ✓）c) 读回全表=**rmc-orchestrate-tick DSH_BIN=True·其余 6 job 全 False（零动）** ✓

## ④ 六件断言汇总（现状锚·05:37Z）

| # | 件 | 读数 |
|---|---|---|
| ① | TC 检出 dev | ✓ dev@a94bdbb（deploy 零动） |
| ② | dsh 可用 | ✓ 0.2.0-rc.2·`TRIRMC_DSH_BIN` 绝对路径在 |
| ③ | allowlist 代理 | ✓ 127.0.0.1:8899 listening |
| ④ | 凭据 fleet | ✓ .credentials.yaml 600·291B（fleet 用户解析足够·零 env 依赖——CTO 22:56 实证） |
| ⑤ | 联审脚本 | ✓（CTO 面断言核过） |
| ⑥ | flag | **现役=round-queue-r12**（双证：state mtime 11-24 03:45 最新+switched_at 11-23T19:45:36Z+同刻 premf 备份）·CTO 13:40 已执行 debug→test 转换+journal（其错写件回 debug 留痕） |

## ⑤ flag 定位勘正（结构性证据）

- 真源=round_runner.ts L246 `path.join(io.queueRoot,'state','flag.json')`·L233 注释「产线=TriRMC 仓根 round-queue/」——**注释与实际部署不符**（无后缀 round-queue/ 仅 11-21 ignite 残面·现役=带后缀 r12）
- CTO 依注释误写 round-queue/（已纠正·其自领「先有结论再找证据」族）；本席按 mtime+switched_at+bak 三证定位 r12

## ⑥ 使用依据

- 派工单 dp016-p3-river-loop-20261202/dispatch-order-cos-20261202.md·授权件 authorization.json（expiry 12-04T12:46:49+0800）
- CTO 13:37/13:40 两裁（build 接受 a·env 目标=orchestrate-tick·flag 认错）
- 源码实读：applyJobPatch（job-store.js L164-183）·round_runner flag 路径（L233/246）
- D-46（token 值零回显·PATCH 全程变量持有）
