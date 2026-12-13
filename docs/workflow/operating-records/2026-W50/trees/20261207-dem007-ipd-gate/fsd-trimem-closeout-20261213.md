# TriMEM 件①+件② FSD 完工 brief（码面即止·dem007 树卷线）

- **tree**: 20261207-dem007-ipd-gate
- **date**: 2026-12-13（时点=date 现查：2026-12-13T11:54:06+0800 后施工段）
- **operator**: FSD（小全·m-fsd）
- **依据令面**: COS 派工（TriMEM 件① a–i 九条+泛化五条·码面即止）+CTO 卷 `cto-trimem-techform-ratify-20261213.md`（追认 CONFIRM）+CTO 卷 `cto-trimem-db-untrack-and-j8-registration-20261213.md`（§1.4 a–i/§2.2 表/§2.3 五条）

## 交付双锚

| 仓 | commit | 面 |
|---|---|---|
| TriMEM（sg bare+GitHub 双腿） | **6052eb1** | 件① 库移出跟踪+路径单一来源+生产 fail-closed+回环绑定（10 文件+113/−6） |
| TriMetaverse（sg+GitHub 双腿·ls-remote 双验顶对表 804cb3c30f252） | **804cb3c30** | 件② tri-deploy.sh 泛化+deploy-modules.json 清单（3 文件+469） |

## 实现方案

### 件①（TriMEM 6052eb1·a–i 一笔）
- **库路径单一来源**：`config.dbPath` 为唯一权威——`src/db/migrate.ts`（新建）复用 `config.dbPath` 连库，migrations 指向 `dist/db/migrations`（编译同层）；`knexfile.ts` development 只认 `DB_PATH`（开发便利缺省保留·双迁移入口设 DB_PATH 即同库）——「同一笔提交把库路径单一来源放同一笔」达成（CTO §〇）。
- **生产 fail-closed**：`validateProductionEnv(env)` 纯函数形（直传 env 对象·可测不触模块级）——`DB_PATH` 未设/非绝对→throw；`JWT_SECRET` 未设/==缺省 `dev-secret-change-me`→throw；模块级 `NODE_ENV=production` 挂钩自动启用。
- **回环绑定**：`HOST` 缺省 `127.0.0.1`·`app.listen(config.port, config.host)`（g 条）。
- **archive 面断言前置成立**：`git rm --cached data/trimem.db`+`data/.gitkeep`+`.gitignore data/*`（盖 -wal/-shm/-journal 副文件）+`.gitattributes data export-ignore`——J8 步 8 landing_scan（release 内无 data/ 无 *.db）直成立。
- **迁移入口**：`package.json` 加 `migrate:prod`/`migrate:prod:rollback`（`node dist/db/migrate.js latest|rollback`·不再用 `npx knex … knexfile.ts`——CTO §三回填对表）。

### 件②（TriMetaverse 804cb3c30·§2.3 五条）
- **条 1**：入口 `tri-deploy.sh <module> deploy|rollback|status|prune [<sha>]`——按 key 查同仓 `deploy-modules.json`（未知键=python 层列 known+拒）。
- **条 2**：路径全由 key 派生：`/srv/deploy/<key>/`、`/var/lib/tri/<key>/`（清单 data_dir）、`~/.config/tri/<key>.env`、`/srv/deploy/<key>/.deploy/deploy.log`（JSONL）。
- **条 3**：deps 按清单分派 `npm-ci-lock`（trimem）/`reuse-or-install-nolock`（tricompany）+lockstep 零变判定（`deps_lockstep_files` 逐件 cmp→毕面复用）+`deps_extra_copy` 实体化清单化（tricompany 的 TriModel 顶/agent-core 内层特有形从写死改清单承载·行为不变）。
- **条 4**：pre_activate/health/landing_scan 按清单执行；切前失败→current 不动（release 留勘验）；切后 restart/三读数失败→自动回切 previous+restart+`auto-rollback` 落 log。
- **条 5**：未知模块键拒+hostname 断言拒（`hostname -s` 对清单 hosts/hostname_alias·大小写不敏感·D-24）。
- **值面纪律（D-46）**：env 值零打印；`env_required` 只报 `n/total` 计数；`env_secret_keys` 只报「已设且≠缺省」布尔（缺省集=`env_secret_defaults`·trimem=dev-secret-change-me）。
- **九步管线**照定稿卷 §二：archive 导出（单层仓根形）→deps→build+face 断言→RELEASE.json（sha+faces 逐件 sha256·目录 face 存在断言注记）→封存（u+w→mv→a-w）→previous←current 自联+原子切→restart 三读数（MainPID 换新+/proc cwd 对表+health·可选 ss listen 断言+expect_json 逐键对表）→deploy.log。

## 代码变更

- **TriMEM**：`src/config.ts`（validateProductionEnv+host）/`src/db/migrate.ts`（新）/`src/index.ts`（listen host）/`knexfile.ts`（DB_PATH）/`package.json`（migrate:prod 系）/`test/config.prod.test.ts`（新三案）/`.gitignore`/`.gitattributes`（新）/`data/.gitkeep`（新）+`git rm --cached data/trimem.db`/`docs/registry/code-state.md`（data 行改）。
- **TriMetaverse**：`scripts/ops/tri-deploy.sh`（新·390 行）/`scripts/ops/deploy-modules.json`（新·tricompany 迁入第一项+trimem 第二项 25 字段全备）/`scripts/ops/.gitattributes`（`*.sh/*.json eol=lf`·TOS bash 解释保障）。

## 自测结果

### 件①
- `npx tsc --noEmit` → **rc=0 零错**。
- `npm test` → **Test Suites 3 passed / Tests 16 passed**（含新增 `config.prod.test.ts` 三案：production 缺 DB_PATH throws `/DB_PATH/` 含相对路径案·缺省 JWT_SECRET throws `/JWT_SECRET/` 含 ==dev-secret-change-me 案·齐备正路径 not.toThrow）。
- commit 后 `git status` 面净（tracked 零残留）。

### 件②（本机可跑面·码面即止）
- `bash -n` → PASS；三件 CRLF 检查 → 零 \r。
- 清单校验：JSON load PASS+§2.2 字段 **25/25 双模块全备**+key 自洽。
- fail-closed 三门实测：未知模块键拒（rc=1·known 列表回显 tricompany,trimem）/hostname 断言拒（本机 `TABLET-0BGCRCP5` 不在 tos hosts 内→拒·rc=1）/缺参拒（rc=1·用法回显）。
- mget 字段型读数：数组（faces/pre_activate）/dict（health）/null（listen_assert）三型输出面逐一验证。

## 技术债务标记

| # | 项 | 处置 |
|---|---|---|
| 债1 | `tricompany.faces` 四件路径=src/os→dist/os 标准映射**推定**（B5 面名有卷面依据·dist 路径形候 TOS 实勘） | 候 TOS 首跑 face 断言实锚·错则改清单字段（脚本逻辑不动） |
| 债2 | `tricompany.env_file=~/.config/tri/tricompany.env`=CTO 条 2 派生式赋值·**现役 EF 实际位候实勘**（若异位→改清单字段或 BOD 前置环迁移） | 候 TOS 前置环对表 |
| 债3 | `hostname_alias=[]` 空——TOS 机 hostname 实值未勘（K 候件面） | BOD 实勘后回填清单（fail-closed 形=未回填前 TOS 上脚本也拒·正是断言本意） |
| 债4 | trimem `health.url` 含 `${PORT}` 占位——依赖 env_file 的 PORT 已就位（K-T2 候 BOD 现查定值后写入 EF） | 后三环 BOD 面 |
| 债5 | 本机自测无法覆盖 TOS 实跑链（bare push 后顶对表/archive/systemd/health 全链）——码面即止边界如实注 | TOS 首部署=后三环·候 P0 放行 |

## 使用依据

- CTO 卷 `cto-trimem-techform-ratify-20261213.md`（四判全过追认 CONFIRM·部署架构面=deploy-modules.json 清单形定形采）。
- CTO 卷 `cto-trimem-db-untrack-and-j8-registration-20261213.md`（§1.4 a–i 正身/§2.2 25 字段表/§2.3 泛化五条/§三回填表/§四实施归属）。
- 定稿卷 `trees/20261213-tos-b5-supervision-ops/tri-deploy-final-20261213.md`（§二九步/§六骨架/教训①②——deps_extra_copy 实体化照 B3 定案）。
- D-46（值面零出机）/D-24（机位断言）/D-94（五步提交形·TriMetaverse 段遇 index.lock 并行撞窗→候窗重验 staged 再 commit）。

## 后三环（非本席·候令面）

1. TOS 一次性前置：`/srv/deploy/trimem`+`/var/lib/tri/trimem`（root 链）+`trimem.service` 单元安装——**BOD 派 TOS 面**。
2. P0「未审净禁直接接产」书面放行——CTO 或 BOD（涉云账号凭据轮换读数）。
3. 首部署 `tri-deploy.sh trimem deploy`——**部署对象=6052eb1 及之后 sha·b8ac094 禁用**（CTO §2.3 硬序）；`rollback_db=manual`：库回退不自动（人工 migrate.js rollback 或 pre_activate 备份还原）。
