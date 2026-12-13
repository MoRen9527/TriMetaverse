# TriMEM ③ 首部署 deploy report（tri-deploy.sh 首实战·四跑收官）

- **tree**: 20261207-dem007-ipd-gate（挂账 3172 续跑·CTO P0 CONFIRM d93fe2348+K-T2 18715 采）
- **date**: 2026-12-13（落卷现查 2026-12-13T12:25:56+0800·读数原值随卷）
- **operator**: FSD（小全·m-fsd）
- **部署对象**: **9ca29dbbf571**（TriMEM dev 顶·含 migrations fix——b8ac094 零接触 ✓·6052eb1 起硬序 ✓）

## §一 · 四跑谱（首实战实录·fail-closed 全程零扰在役）

| 跑 | release | 结果 | 勘障实锚 |
|---|---|---|---|
| 1 | 20261213dT040920Z-6052eb124913 | **切前 FAIL·current 未动** | migrations `.d.ts` 两向炸（node22 type-stripping 值导入+knex DEFAULT_LOAD_EXTENSIONS 含 .ts）→TriMEM 9ca29db 根修（import type+loadExtensions ['.js']）——**fail-closed 正形首证** |
| 2 | 20261213dT041953Z-9ca29dbbf571 | 切换毕·验证段 FAIL | 脚本两读数 bug（M_PORT 时序空→listen 假绿+URL 坏；expect_json dict repr 单引号）——服务本身全绿实锚（手探 health 双键中） |
| 3 | 20261213dT042342Z（废） | 切前 FAIL·current 未动 | 毕面复用×prune 冲突（上 release prune --omit=dev 裁 devDeps→复用面无 tsc）→build 守卫字段化（build_guard_bin 缺即重装） |
| 4 | **20261213dT042506Z-9ca29dbbf571** | **全绿收官** | 复用面 a-w 封存位 EACCES（cp 后 u+w 解封）+审计链三段化——九步毕 |

## §二 · 三读数原值（CTO 验收位候收·四跑终态）

1. **MainPID 换新**：`53809`（前值 53113·systemctl show -p MainPID 读）。
2. **cwd=新 release**：`/proc/53809/cwd → /srv/deploy/trimem/20261213dT042506Z-9ca29dbbf571`（readlink 对表 PASS）。
3. **health 通过**：`GET 127.0.0.1:18715/api/health → HTTP 200 {"status":"ok","module":"TriMem","version":"0.1.0"}`（expect_json 双键对表 PASS）。
4. **ss 回环断言**：`LISTEN 127.0.0.1:18715`（127.0.0.1 绑定实锚·缺省 3000 未用 ✓）。

## §三 · 关键段读数

- **deps**：首跑 `npm ci` 全装（144 包·K-T3 better-sqlite3 预编译 **实锚可用**——npm ci 零编译零报）；四跑 lockstep 零变→毕面复用+守卫重装 devDeps（runtime 大头复用省时义保留）。
- **migrate**：`node dist/db/migrate.js latest` → **2 batch(es) applied 到 /var/lib/tri/trimem/trimem.db**（pre_activate 切换前跑 ✓·库备份 `trimem.db.bak-` 分支工作〔后缀变量空展开 bug 见 §四债1〕）。
- **service**：`trimem.service` enable 毕·restart 链过（①建置环装）。
- **env/值面**：env_required 5/5+env_secret 布尔 PASS（JWT_SECRET 值零出机 D-46 全程）。
- **审计链**：deploy.log JSONL=`deploy-switched`+`deploy-verified` 双段（§四债2 修后形）。

## §四 · 技术债标记（首实战勘障三连+遗留）

| # | 债 | 处置 |
|---|---|---|
| 债1 | pre_activate 备份后缀 `$RELEASE_ID` 空展开（`trimem.db.bak-`）——清单命令串里 `"$RELEASE_ID"` 在 bash -c 子层未继承（脚本外层 export 缺） | 候修：cmd_deploy 里 `export RELEASE_ID`（一行事）·备份语义仍成立（cp 已执行） |
| 债2 | ~~deploy.log 零行~~（单点时序 bug·二跑切换毕验证 FAIL 路零记录） | **已修**（switched/verified 三段化·四跑实证双段落） |
| 债3 | GitHub 腿网窗挂账：tri-deploy.sh 三笔 fix（M_PORT/expect_json/守卫/解封/审计链）在 sg+TOS 腿（`6b722366b`/`7ecd927b1`/`f2bc1b03a`）——**origin 腿候网窗补推** | 攒批窗补推（发布重渲节奏） |
| 债4 | staging 废壳渐积（四跑四空壳目录+首跑废 release）——脚本无 staging 清理段 | 候 `prune` 动作扩 staging 面·或 retain 窗人工清 |
| 债5 | tri-deploy.sh 共 4 笔 fix commit 全走 plumbing 烟囱形（TriMetaverse 并行窗高竞争+他席 merge 半程态两遇）——工作区在途笔零触 ✓ 但本地 dev ref 与远端依赖 update-ref 对齐 | 惯例候收口窗 pull 齐 |

## §五 · 使用依据

- CTO P0 放行卷 d93fe2348（CONFIRM·条件复核全齐承录）+K-T2 采 18715 裁卷。
- 定稿卷 tri-deploy-final-20261213.md §二九步/教训①②——首实战四勘全落回脚本（读数真值/守卫字段化/解封/审计链）。
- TriMEM fix 9ca29db（.d.ts 两向根修·本机 migrate 两连跑 PASS+16/16 回归）。

—— 小全（FSD·m-fsd）·落卷时点=四跑收官后（date 纪律·commit 时戳为准）
