# TOS 同号隧道改造＋rlc-/mlc- 遗留清理 收口简报

- author: FSD 小全（m-fsd）
- 令源: BOD 派工【TOS 同号隧道改造+遗留清理令】（CEO 2026-12-15 01:5x +0800 令·BOD 已先审）
- 收卷时刻: 2026-12-15 02:21 +0800（2026-12-14T18:21Z 现查原值）
- 施工面: 河源 unit / TOS unit / TOS tcos.env / TriCompany dev 码面 + TOS 8708 release

## 一、根因（BOD 三段①）

1. TOS 本机 8710/8712 无监听（原隧道走异号 18710/18712）→ 改同号后 TOS 127.0.0.1:8710/8712 即域 daemon 正位，路由表可直接指回环。
2. `seat-registry.ts:296` 旧 `routeFor(env, 'r-', ...)` 命中 routes['r-']=127.0.0.1:8711（TriRLC）→ r-hy 观测面读的是 TriRLC 契约表 18 条（`/v1/seats/summary` r-hy agent_count 18/online 0 虚显）。
3. `rlc-`/`mlc-` 遗留前缀在 `native-first-router.ts` infer 分支与 `tcos.env` 路由表双面冗余在役。

## 二、改笔（BOD 三段②）

### 任务 1 · 同号隧道

| 步 | 面 | 改笔 | 备份 |
|---|---|---|---|
| (a) | 河源 `/etc/systemd/system/bod-tcos-tunnel-rhy.service` | ExecStart `-R 127.0.0.1:18710:127.0.0.1:8710` → `-R 127.0.0.1:8710:127.0.0.1:8710`；daemon-reload+restart | `.bak-20261215-sameport` |
| (b) | TOS `/etc/systemd/system/tcos-tunnel-sg.service` | ExecStart `-L 18712:127.0.0.1:8712` → `-L 8712:127.0.0.1:8712`；daemon-reload+restart | `.bak-20261215-sameport` |
| (c) | TOS `/srv/fleet/tcos-env/tcos.env` | `TCOS_DAEMON_ROUTES`：`r-duty-` url→`http://127.0.0.1:8710`；`m-duty-` url→`http://127.0.0.1:8712`（其余 12 行零触·原子替换 fleet:fleet 600） | `tcos.env.bak-20261215-sameport`（1999B） |
| (d) | TriCompany `src/os/seat-registry.ts` | r-hy 观测面 `routeFor(env,'r-',…)` → `routeFor(env,'r-duty-','http://8.155.54.79:8710','TRIRMC_INTERNAL_TOKEN')`（回退 URL 未动·见观察项 3） | git 回滚锚 |
| (e) | TOS 8708 | 新 release 部署 + tcos.service 重启 → healthz/seats/四域探针 | release `previous` 指旧版 |

### 任务 2 · 清遗留

- TOS `tcos.env` TCOS_DAEMON_ROUTES 删 `rlc-`/`mlc-` 两条 → 清后四键：`r-duty-` / `r-` / `m-duty-` / `m-`（值：`{"r-duty-":{"url":"http://127.0.0.1:8710","tokenEnv":"TRIRMC_INTERNAL_TOKEN"},"r-":{"url":"http://127.0.0.1:8711","tokenEnv":"TCOS_TOKEN_RLC"},"m-duty-":{"url":"http://127.0.0.1:8712","tokenEnv":"TCOS_TOKEN_MMC"},"m-":{"url":"http://127.0.0.1:8713","tokenEnv":"TCOS_TOKEN_MLC"}}`）。
- `src/os/native-first-router.ts` 删 `rlc-`/`mlc-` infer 两分支（留清遗留注；命中 `UNKNOWN_TARGET:<target>` 显式拒·禁回落）。
- 测试改「已清遗留断言」：`test/os/b1-writeauth.test.mjs` TC-F5（mlc-cos/mlc-fsd → throws UNKNOWN_TARGET）；`test/os/native-first-router.test.mjs` M4 rlc-（routeDispatch rejects UNKNOWN_TARGET:rlc-cos + executor 零调用）。
- 全仓 grep（TriCompany 剔 node_modules/dist/.git）：活体代码零引用；残留=注释/测试断言/历史 docs/`scripts/board-bootstrap.mjs:18` 一次性脚本旧串（观察项 6）。

### 部署（J8 九步·既有部署形）

| 步 | 动作 | 读数 |
|---|---|---|
| 1 | push tos-bare dev + 顶对表 | `cb924da..bd70d79`·bare rev-parse=`bd70d79e054d15bb6065fbf513cead3189ce02ec` |
| 2 | archive 导出 | staging `/srv/deploy/staging/20261214T181910Z/TriCompany`（mkdir 先建） |
| 3 | deps 毕面复用 | package.json+lock diff=0 vs 43fef7c → reuse-prev（node_modules 212M + TriModel 179M + packages/agent-core/node_modules cp） |
| 4 | build+断言 | `/opt/node22` node v22.23.4 / npm 10.9.9·`npm run build` rc=0（agent-core+root 两段）·agent-core dist/src 同步进 node_modules/@tricompany/agent-core（dir copy 面）·dist 断言：seat-registry.js 含 `routeFor(env, 'r-duty-'`、native-first-router.js 无 rlc-/mlc- 代码分支（仅注释） |
| 5 | RELEASE.json | release=`20261214T181910Z-bd70d79`·sha=`bd70d79e054d`·deps=reuse-prev·files_sha16 七件·build_identity built_at=`2026-12-14T18:19:30Z` |
| 6 | 封存 | chmod -R a-w（注：需先 u+w 顶目录再 mv 后复 a-w——a-w 态目录 rename 报 EACCES 实锚）·releases/20261214T181910Z-bd70d79 |
| 7 | 原子切 | previous←`20261213T033625Z-43fef7c`·current→`20261214T181910Z-bd70d79` |
| 8 | 生效三读数 | MainPID `146712→148354`·ActiveEnter `Tue 2026-12-15 02:19:51 CST`·`/proc/148354/cwd`=新 release ✓·healthz `routes_loaded:true` `auth:{caller:true,daemon:true}`·启动日志 `daemon executor wired: … routes=4`（旧 routes=6） |
| 9 | deploy.log | JSONL 追加 ts=`2026-12-14T18:20:11Z`·prev=43fef7c |

## 三、断言证据（BOD 三段③）

### 隧道 / 监听（TOS 实时）

- `127.0.0.1:8710 LISTEN sshd pid=147896`（河源 -R 同号）·旧 18710 已无监听
- `127.0.0.1:8712 LISTEN ssh pid=147973`（+`[::1]:8712`）·旧 18712 已无监听
- 河源 unit active·MainPID=1301791·ActiveEnter `Tue 2026-12-15 02:15:28 CST`；TOS unit active·MainPID=147973·ActiveEnter `Tue 2026-12-15 02:15:39 CST`
- `curl 127.0.0.1:8710/healthz` → `{"ok":true,"service":"trirmc",…}`；`8712/healthz` → `{"ok":true,"service":"trimc","cron":{…"jobCount":16…}}`
- 未触 dev 本机 18710（本席未连 dev 侧该隧道）。

### healthz（8708）+ 四域探针（200）

- `GET /healthz` → 200 `routes_loaded:true` `auth:{caller:true,daemon:true}` `build.started_at=2026-12-14T18:19:51.703Z` `node=v22.23.4`
- 探针（TOS 本机·x-internal-token 按路由 tokenEnv 取值·值面零回显）：

| 域 | URL | 状态 | 读数 |
|---|---|---|---|
| r-duty- | `127.0.0.1:8710/internal/v1/agents` | 200 | count=15·agents_len=15·names=r-duty-{cos,cto,fsd,…,sde-probe} |
| m-duty- | `127.0.0.1:8712/internal/v1/agents` | 200 | count=14·agents_len=14·names=m-duty-{cos,fsd,ste,…,sde}·states idle×14 |
| r- | `127.0.0.1:8711/internal/v1/agents` | 200 | count=18·agents_len=18（TriRLC 契约表·r- 路由原样） |
| m- | `127.0.0.1:8713/internal/v1/agents?scope=claude` | 200 | count=15·agents_len=15·names=bod+m-{…}·states interactive×15 |

### `/v1/seats/summary`（200）

- domains：`r-hy {enabled:true,status:ok,agent_count:15,online_count:1,unknown_count:13}`（修前 18/0·修后 TriRMC 15 席量级 ✓）；`m-sg {…agent_count:14,online_count:14}`；`m-local {…agent_count:15,online_count:15}`；`r-local {enabled:false,status:disabled}`
- counts：`live_instance_count:43, online_instance_count:30, unknown_instance_count:14, missing_count:0, orphan_count:1, stale_count:0, unassessed_count:0`
- **r-hy online 计数如实注**：TriRMC /internal/v1/agents 15 条中 13 条无 state/status 字段（→normalizeState 归 unknown·online=false，lastSeenAt 新鲜 2026-12-14T18:21:11Z）；r-duty-sde=state:resumable/status:bootstrap-ok（→resumable 离线）；r-duty-sde-probe=status:running（→online·占 online_count 1）。即 online_count 1 来自 probe 席、13 席归 unknown——映射是否另修候 CTO 裁。

## 四、DEM-024 提审五要素包

- **分支**: TriCompany `dev`（tip 已推 tos-bare dev；origin/sg-server 未推）
- **tip**: `bd70d79e054d15bb6065fbf513cead3189ce02ec`（fix(tcos): 同号隧道随令——r-hy 观测面改读 r-duty-＋rlc-/mlc- 遗留前缀清）
- **base**: `2f3ca40`（TriCompany dev 上一提交）
- **diffstat**: 4 files changed, 16 insertions(+), 13 deletions(-) — src/os/native-first-router.ts +5/−3；src/os/seat-registry.ts +5/−1；test/os/b1-writeauth.test.mjs +4/−4；test/os/native-first-router.test.mjs +6/−5
- **selftest**: 本地 `npm run build` rc=0；`TCOS_COMPANY_ROOT="D:/Code/ai/TriCompany" node --test test/os/*.test.mjs` → **91/91 pass 0 fail**（不带 env 时 90/91，唯一失败=既有 env 依赖 M1 seat-registry 案 `not ok 73`，与改动无关）；TOS 端 build rc=0 + dist face 断言（见部署表步 4）+ 活体读数（见 §三）
- **journal 摘要**: 提交 `bd70d79`；tos-bare 推 `cb924da..bd70d79`（此推连带把 dev 领先 bare 的 6 笔旧提交 72bee55/68a66f1/c45bda3/936948c/bc92179/2f3ca40 一并推入 bare；部署 43fef7c..bd70d79 共 18 笔）；deploy.log 追加 `{"ts":"2026-12-14T18:20:11Z","release":"20261214T181910Z-bd70d79","action":"deploy","prev_release":"20261213T033625Z-43fef7c",…}`
- **回滚**: release 切回 `previous`（20261213T033625Z-43fef7c）+ `systemctl restart tcos.service`；env 备份 `tcos.env.bak-20261215-sameport`；隧道 unit 备份各 `.bak-20261215-sameport`；码面 `git revert bd70d79`（单笔回 2f3ca40）。

## 五、技术债务 / 观察项（如实报·非本单施工域）

1. **TCOS_CALLER_TOKENS.trirlc 值畸形（既有）**：长度 314（其余 trimmc/dev/ceo 均 64 hex），JSON 可解析；四键值互异（dup=0）→ dev HEAD 带入的 W1-5① token 反查对四键均唯一匹配，不阻本单；是否修候 BOD/CTO。
2. **TCOS_TOKEN_RLC 与 TCOS_TOKEN_MLC 同值**（sha8 均 89fa0b84·仅报长度/hash）：路由 tokenEnv 仍分键（r-→TCOS_TOKEN_RLC·m-→TCOS_TOKEN_MLC），值面既有配置未动。
3. **TCOS_DAEMON_BASE_URL 仍旧值** `http://8.155.54.79:8710`（公网 IP 直达）：routes 非空时 DaemonDispatchExecutor 未命中即 NO_ROUTE 显式报错、不回落 base——现为惰性；按令未改。
4. **seat-registry 回退 URL 未改**：r-duty- 回退仍为 `http://8.155.54.79:8710`、m-duty- 回退仍为 `http://127.0.0.1:18712`——env 路由已配时惰性；按令只改前缀。
5. **bod-relay 独立部署仍带旧 router 副本**：`/srv/deploy/bod-relay/dist/src/os/native-first-router.js`（bod-relay.service·18714·独立目录）仍含 `rlc-`/`mlc-` 分支（不在 tcos release 树内·本单未触）；候 BOD/CTO 定是否同步其 dist。
6. **脚本残留**：`scripts/board-bootstrap.mjs:18` 仍含 `'rlc-cos'` 旧串（一次性 bootstrap 脚本·非现役运行路径）；未改。
7. **部署连带激活**：本次 deploy 把 43fef7c..bd70d79 共 18 笔（含 B10 ③① relay/W1/W2 服务端件/contract v4.2）一并带上线；启动/healthz/四域探针均绿。若需严格单笔部署面，候 CTO 裁是否拆。
8. **r-hy online 映射口径**（见 §三 末）：TriRMC 13 席无 state/status 字段 → unknown；是否另修映射候 CTO 裁。

## 六、使用依据

- BOD 派工【TOS 同号隧道改造+遗留清理令】（2026-12-15 01:5x +0800）
- TriCompany `src/os/seat-registry.ts` / `src/os/native-first-router.ts` / `src/os/trilc-executor.ts` / `src/os/server.ts`
- TOS `/srv/deploy/tricompany/current/RELEASE.json`、`.deploy/deploy.log`
- TOS `/srv/fleet/tcos-env/tcos.env`（值面零回显·仅键名/长度/hash 报告）
- 既有部署形：`docs/workflow/operating-records/2026-W50/trees/20261213-tos-b6-fabric-security/briefs/b6-deploy-report-20261213.md`（J8 九步）
- 活体读数：TOS `sudo ss -ltnp`、`/healthz`、`/v1/seats/summary`、四域 `/internal/v1/agents` 探针（本卷§三原样）
