# TriMEM 两件技术形：库文件移出仓 + 登记 J8 模块（CTO 定形）

- 令源：值席 COS 原生 SendMessage 转办（来源=star_city A 卷 SDE c75478cef 第二节偏离 2 与预检 P4/P11/P12；COO 验收 2395f2749 候件转办末条）
- 执行席：m-duty-cto（小狄）；定形时点 2026-12-13T11:30:06+0800（date 现查原值）
- 性质：技术形裁定（CTO 域内专业裁决）。sg 只做设计与只读勘验，零施工：本卷不改 TriMEM 仓、不碰 TOS、不动 bare。
- 只读勘验对象：sg 检出 `/srv/fleet/TriMEM`（dev，b8ac094，origin=`/srv/git/TriMEM.git`）；J8 合卷 `coo-sde-deploy-location-plan-20261212.md`；`tri-deploy-final-20261213.md`；`/home/fleet/worktree-guarded-ff.sh` 遍历清单。

## 〇、结论先行

| 件 | 裁定 |
|---|---|
| ① data/trimem.db | **移出跟踪**（`git rm --cached`），**不改写历史**；`.gitignore` 加 `data/*`（留 `data/.gitkeep`），`.gitattributes` 加 `data export-ignore`。**同一笔提交必须把迁移入口的库路径改成只认 `DB_PATH`**，否则部署后应用和迁移会各用一个库（见 1.2，这是比「库被跟踪」更要紧的问题）。生产库不迁移，在 `/var/lib/tri/trimem/trimem.db` 用迁移脚本新建。 |
| ② J8 登记 | 模块键 `trimem`，仓 `TriMEM`，部署位 `/srv/deploy/trimem/`（**照 SDE 提议命名，确认**）。登记字段见第二节表，作为 `tri-deploy.sh` 模块清单的一项；脚本须从当前「写死 tricompany」形泛化为按模块键查清单。首个宿主只登 TOS。 |

## 一、件① · data/trimem.db 移出仓

### 1.1 勘验读数（sg 检出，只读）

- `git ls-files data` → `data/trimem.db`（36864 字节；唯一引入提交 b8ac094「存量遗留快照」，2026-08-25）。
- 库内容（只取计数）：`users`=0 行、`wallet_bindings`=0 行、`knex_migrations`=2 行。即**只有表结构的空库**，不含任何用户数据或凭据。
- `.gitignore` 现无 `data/` 或 `*.db` 规则。
- `src/config.ts`：`dbPath = DB_PATH || <dist 上一级>/data/trimem.db`；`src/db/knex.ts` 用 `config.dbPath`（测试环境用 `:memory:`）。
- `knexfile.ts`：`development.connection.filename = path.join(__dirname, "data", "trimem.db")`，**写死，不读 DB_PATH**；`package.json` 的 `migrate:latest`/`migrate:rollback` 走这个 knexfile，未设 NODE_ENV 时 knex 取 `development`。
- `src/index.ts`：`app.listen(config.port)` 不传 host，即绑 `0.0.0.0`；健康路由是 `GET /api/health`（回 `{status:"ok", module:"TriMem", version}`）。
- `tsconfig.json`：`rootDir=src`、`outDir=dist`，所以迁移文件会编译到 `dist/db/migrations/*.js`。
- `/srv/fleet/TriMEM` 在 fleet crontab 每小时一次的 `worktree-guarded-ff.sh` 遍历清单内。

### 1.2 比「库被跟踪」更要紧的：迁移和应用各用一个库

按 A 卷步 4 的写法（加载 env 后 `npx knex migrate:latest --knexfile knexfile.ts`）会出现：

- 迁移按 knexfile 写死的路径，往 `release/data/trimem.db` 建表（release 已 a-w 时直接失败；未封存时则建在部署位里）；
- 应用按 `DB_PATH` 打开 `/var/lib/tri/trimem/trimem.db`，这里没有表，首个注册请求就报错。

这就是 A 卷 P11 的答案：**knexfile 不读 DB_PATH，必须改**。所以件①不能只做 `git rm`，必须和「库路径单一来源」放在同一笔提交里。

### 1.3 裁定：是否移、怎么移

1. **移**。理由：J8 禁止事项第 3 条「不把数据写进 release」；该文件一旦随 `git archive` 进 release，缺省路径生效时「换版即换库、回滚回到旧库」（SDE 偏离 2 的判断成立）。
2. **不改写历史**（不 filter-repo、不强推 bare）。理由：内容是 0 行空库，没有隐私或凭据泄漏面；改写历史要强推 sg/TOS 两处 bare 并让所有检出重建，代价远大于收益。只做 `git rm --cached`。
3. **生产不做数据迁移**。D 卷记 TriMem 现役实例 = 0，没有要搬的数据；生产库由迁移脚本在 `/var/lib/tri/trimem/` 新建。

### 1.4 FSD 提交内容（一笔，TriMEM dev）

| # | 改动 | 判据 |
|---|---|---|
| a | `git rm --cached data/trimem.db`；新增空文件 `data/.gitkeep` | `git ls-files data` 只剩 `.gitkeep` |
| b | `.gitignore` 追加：`data/*`、`!data/.gitkeep`（同时盖住 `-wal`/`-shm`/`-journal` 副文件） | 本地跑一次 dev 生成库后 `git status` 干净 |
| c | 新增 `.gitattributes`：`data export-ignore` | `git archive <sha> \| tar -t` 里没有 `data/`。这样 J8 第 8 步的「release 内 data/ 不存在」断言能直接成立，不会被 `.gitkeep` 打破 |
| d | **库路径单一来源**：新增 `src/db/migrate.ts`（复用 `config.dbPath`，`db.migrate.latest/rollback` 指向 `path.join(__dirname, "migrations")`），编译后为 `dist/db/migrate.js`；`package.json` 加 `migrate:prod`/`migrate:prod:rollback` = `node dist/db/migrate.js [latest\|rollback]` | 生产迁移只走编译产物，不需要 ts-node，也不读 knexfile |
| e | `knexfile.ts` 的 development 改为 `process.env.DB_PATH ?? path.join(__dirname, "data", "trimem.db")`（开发便利保留） | 两条迁移入口在设了 DB_PATH 时指向同一个文件 |
| f | **生产拒绝缺省值**：`NODE_ENV=production` 时，`DB_PATH` 未设或不是绝对路径 → 启动失败；`JWT_SECRET` 未设或等于 `dev-secret-change-me` → 启动失败 | 用缺省值启动不了，A 卷 smoke「伪造 JWT 应被拒」变成第二道防线 |
| g | **监听只绑回环**：新增 `HOST`（缺省 `127.0.0.1`），`app.listen(config.port, config.host)` | A 卷 P8/步 5 的 `ss` 读数是 `127.0.0.1:<PORT>`（P12 同源，代码里原来没有 host 参数） |
| h | 测试：保留 `NODE_ENV=test` 用 `:memory:` 的现有形；新增两条——production 缺 DB_PATH 启动失败；production 用缺省 JWT_SECRET 启动失败 | `npm test` 全绿 |
| i | 模块 `docs/registry/code-state.md` 的 `data/` 行改为「开发期本地库目录，不入版本控制、不进 release；生产库在 DB_PATH（J8：/var/lib/tri/trimem/）」 | 登记与代码一致 |

### 1.5 各检出的副作用（施工时必须知道）

- 其他检出拉到这笔提交时，git 会**从工作区删除** `data/trimem.db`（被跟踪文件转为未跟踪时的标准行为）。
  - sg `/srv/fleet/TriMEM`：在 `worktree-guarded-ff.sh` 清单内，推上 bare 后最多一小时内会被自动 ff，文件随之消失。内容是空库，无损；**不需要拦**，但这是预期行为，不是故障。
  - dev `D:\Code\ai\TriMEM`、TOS `/srv/fleet/TriMEM`（b8ac094）：拉之前若有人在本地库里放过测试数据，先 `cp data/trimem.db data/trimem.db.bak-pre-untrack`。
- 回退：`git revert` 这笔提交即恢复跟踪（空库内容可从 b8ac094 取回）；不涉及数据。

## 二、件② · trimem 登记为 J8 模块

### 2.1 部署位命名（确认 SDE 提议）

```
/srv/deploy/trimem/
├── releases/<UTC>-<sha7>/   ← git archive（含 export-ignore 生效）+ npm ci + build；a-w 封存
├── current  -> releases/…
├── previous -> releases/…
└── .deploy/deploy.log       ← JSONL 只追加
运行态数据   /var/lib/tri/trimem/trimem.db
配置与凭据   ~/.config/tri/trimem.env（0600）
```

模块键小写 `trimem`，仓名保留现有大小写 `TriMEM`（J8 已有先例：键 `trimmc` ↔ 仓 `TriMMC`；仓名与键名不强改齐）。

### 2.2 登记字段（tri-deploy.sh 模块清单的一项）

| 字段 | trimem 取值 | 说明 |
|---|---|---|
| `key` | `trimem` | J8 模块键，部署位/数据位/env 文件名都由它派生 |
| `repo` | `TriMEM` | bare = `/srv/git/TriMEM.git`（目标宿主上的 bare，见 2.4 候件 K-T1） |
| `ref` | `dev` | 只用于解析出 sha；记录只写 sha（J8 步 1） |
| `hosts` | `[tos]` | 首个宿主只登 TOS；sg 不部署 TriMem（A 卷第七步：sg 保持 Claude Code，不起 TriMem） |
| `kind` | `node-daemon` | 区别于 tricompany 的「闸件纯文件 + daemon」混合形 |
| `node` | `/opt/node22/bin/node` | 绝对解释器路径；构建与运行同一个 node，保证 better-sqlite3 ABI 一致 |
| `deps` | `npm ci`（**按 lockfile**） | TriMEM 有 package-lock.json 且没有 `file:` 邻仓依赖，所以**不套** tricompany 的「弃 lock / 毕面复用 / --install-links」三招；首个 release 在 staging 里正常 `npm ci`，之后 package.json+lock 无变化时可复用上一 release 的 node_modules（同 tri-deploy-final 第 3 步零变判定） |
| `build` | `npm run build`，再 `npm prune --omit=dev` | 生产迁移改走 `dist/db/migrate.js` 后不再需要 ts-node，可以裁掉 devDependencies；件①未落前**不得**部署（见 2.3） |
| `faces` | `dist/index.js`、`dist/config.js`、`dist/db/knex.js`、`dist/db/migrate.js`、`dist/db/migrations/` | RELEASE.json 逐件 sha256，构建后逐件断言存在 |
| `data_dir` | `/var/lib/tri/trimem` | J8 §一.1 |
| `env_file` | `~/.config/tri/trimem.env`（0600） | |
| `env_required` | `NODE_ENV=production`、`HOST=127.0.0.1`、`PORT`、`DB_PATH=/var/lib/tri/trimem/trimem.db`、`JWT_SECRET` | 部署后逐键 grep=1 断言，只报计数；`JWT_SECRET` 只报长度与「≠缺省」布尔（D-46） |
| `pre_activate` | ①`cp -a $DB_PATH $DB_PATH.bak-<release>`（库已存在时）②`node dist/db/migrate.js latest`（在新 release 内执行，env 来自 env_file） | 迁移在切换前跑；只做向前兼容的迁移（加表/加列），破坏性迁移须单独立项 |
| `service` | systemd 系统单元 `trimem.service`：`User=fleet`、`WorkingDirectory=/srv/deploy/trimem/current`、`EnvironmentFile=/home/fleet/.config/tri/trimem.env`、`ExecStart=/opt/node22/bin/node dist/index.js`、`Restart=on-failure` | 单元首次安装和 restart 走 BOD root 链（同 tcos 现行形） |
| `health` | `GET http://127.0.0.1:$PORT/api/health` 期望 `status=ok` 且 `module=TriMem` | 三读数照 J8 第 8 步：MainPID 换新、`/proc/<pid>/cwd` = 新 release、health 通过；外加 `ss` 读数监听地址是 127.0.0.1 |
| `landing_scan` | release 内不得有 `data/`，不得有任何 `*.db` 文件 | J8 第 8 步「缺省落点扫描」的 trimem 形 |
| `retain` | 5 | J8 §2.3 |
| `rollback_db` | **不自动** | 应用回滚只切 `current`；库结构回退须人工执行 `migrate.js rollback` 或用 `pre_activate` 留的备份还原（A 卷第六节数据层） |

### 2.3 tri-deploy.sh 需要的泛化（交 TriMLC 定稿脚本时一并做）

现定稿签名 `tri-deploy.sh <repo> <sha> [--faces …]`，deploy.log 路径写死 `/srv/deploy/tricompany/.deploy/deploy.log`，第 3 步的 deps 处理也是 tricompany 专用。登记 trimem 需要：

1. 入口改回 J8 §2.2 的 `tri-deploy.sh <module> deploy|rollback|status|prune [<sha>]`，按 `key` 查模块清单（清单与脚本同仓：TriMetaverse `scripts/ops/deploy-modules.json`，每个模块一项，字段同 2.2 表）；tricompany 作为第一项迁入清单，行为不变。
2. 所有路径由 `key` 派生：`/srv/deploy/<key>/`、`/var/lib/tri/<key>/`、`~/.config/tri/<key>.env`、`/srv/deploy/<key>/.deploy/deploy.log`。
3. deps 处理按 `deps` 字段分派（`npm-ci-lock` / tricompany 的 `reuse-or-install-nolock`），不再在主流程里写死。
4. `pre_activate`、`health`、`landing_scan` 按清单执行；任一失败 → current 不动（切换前失败）或自动回切 previous（切换后失败），并记 deploy.log。
5. 脚本拒绝部署清单里没有的模块键，也拒绝在不属于该模块 `hosts` 的机器上部署（hostname 断言，D-24）。

**部署前置顺序**（硬序）：件① FSD 提交推上 bare → 脚本泛化与清单项入库 → TOS 一次性前置（`/srv/deploy/trimem`、`/var/lib/tri/trimem`，root 链）→ A 卷 P0「未审净禁直接接产」书面放行 → 首次部署。**b8ac094 不得作为部署对象**（它带着被跟踪的库和写死路径的 knexfile）。

### 2.4 候件（sg 不可见，不推断补值）

- K-T1：TOS 上是否有 `/srv/git/TriMEM.git` bare，及其与 sg bare 的同步方式（tricompany 的先例是显式 `git push ssh://tos/srv/git/<Repo>.git dev:dev`）。
- K-T2：PORT 取值。须 BOD 现查 TOS 监听表后定（已知占用 8708/8709/8711/8713/18711–18713；8709 归属仍是 A 卷 P7 候件）；不用缺省 3000。
- K-T3：TOS 上 better-sqlite3 能否取到 node 22 对应的预编译包，或机上有无编译工具链（A 卷 P6，原样转）。

## 三、对 A 卷的回填（供 SDE 修卷时用，本席不改他人卷）

| A 卷位置 | 本卷给出的答案 |
|---|---|
| 偏离 2 / 候件 7 | 件①裁定：移出跟踪、不改历史、export-ignore、库路径单一来源 |
| P4 / 候件 3 | 件②登记字段与脚本泛化要求 |
| P11 | knexfile 写死路径，已确认，改法见 1.4 d/e |
| P12 | 健康路由 `GET /api/health`；代码原无 host 参数，改法见 1.4 g |
| 步 4 迁移命令 | 改为 `node dist/db/migrate.js latest`（件①落后），不再用 `npx knex … knexfile.ts` |
| 步 3「首次部署对象 b8ac094」 | 不得用 b8ac094，用件①提交之后的 sha |

## 四、实施归属

| 项 | 施工域 | 通道 |
|---|---|---|
| 件① TriMEM 代码与 .gitignore/.gitattributes/测试/code-state 提交（1.4 a–i） | **TriMLC**（dev 施工席 FSD 面） | BOD 派；推 sg bare，TOS bare 同步见 K-T1 |
| 各检出副作用处置（1.5 备份提示） | dev 检出 = TriMLC；TOS 检出 = TOS 面 | BOD 派；sg 检出由自动 ff 处理，不需动作 |
| tri-deploy.sh 泛化 + `deploy-modules.json`（含 tricompany、trimem 两项）入库 TriMetaverse `scripts/ops/` | **TriMLC**（J8 §五 已定的脚本定稿席） | BOD 派 |
| TOS 一次性前置 `/srv/deploy/trimem`、`/var/lib/tri/trimem`；`trimem.service` 安装；首次部署 | **TOS 面** | BOD 派，root 链 |
| P0 放行 | CTO 或 BOD 书面 | 本卷不放行：P0 涉云账号凭据轮换读数，候 BOD 经 COS 给 |
| 候件 K-T1～K-T3 读数 | BOD | 经值席 COS |

本卷是纸面裁定，sg 侧零施工、零改码、零触 TOS。

—— 小狄（CTO·m-duty-cto）·落款时点 2026-12-13T11:30:06+0800（date 现查原值）
