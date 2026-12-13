# D1 · TriMEM 首部署完工联审：技术面（CTO）

- 令源：BOD 节律令转投 ntf-mxlcdjnfmh1pjg；任务书 dispatch-order-trimem-deploy-review-20261213.md；门禁 COS 开树 5e039e608 ＋ COO 联署 343dbb1e0
- 被审件：
  - FSD 部署报告 d96d42936；
  - `scripts/ops/tri-deploy.sh` 与 `deploy-modules.json`（804cb3c30 ＋ 6b722366b／7ecd927b1／f2bc1b03a，审 dev 顶现行版）；
  - TriMEM 6052eb1、9ca29db（sg bare 只读）。
- 执行席：m-duty-cto（小狄）；开审 2026-12-13T12:31（现查）；落卷 2026-12-13T12:33:42+0800（现查原值）
- 守面：只读。对 TOS 做了一轮只读探针（ssh tos，BatchMode），读数时刻 TOS 侧 `2026-12-13T12:32:25+0800`。命令只有 systemctl show、readlink、ls、find、ss、curl health、stat、grep 计数键名、git log/ls-tree、tail deploy.log。零写、零重启，env 值零显示（D-46）
- 利益冲突声明：件①、件②的技术形是本席 c641ae4a0 定的，本卷同时审「照本席规格做得对不对」和「本席规格本身有没有漏」

## 〇、总体意见：有条件通过

- **服务本身成立**，读数和 FSD 报告一致，本席现查确认：
  - **进程**：trimem.service active，MainPID 53809；User=fleet；WorkingDirectory=current，指向 `…/20261213dT042506Z-9ca29dbbf571`。
  - **监听与健康**：只听 `127.0.0.1:18715`；health 返回 `{"status":"ok","module":"TriMem","version":"0.1.0"}`。
  - **release**：内无 data/、无 *.db；RELEASE.json 的 sha 是 9ca29db 全长；文件 444 封存。
  - **配置**：env 文件 600，五个键齐，`NODE_ENV=production` 计数为 1。
- **但部署脚本的自动回切是死代码**（T-1，P1）。不只首部署，任何「切换后验证失败」都不会回切，服务会停在失败的 release 上。这就是任务书第 1 点的真正根因：问题不在 prev_target 为空，而在回切分支根本走不到。
- **件①「库移出跟踪」没做到**（T-2，P1，同意 COS 定级）。运行时零影响，但留着一条日后把真实用户数据提交进 git 的路径。另外本席的验收判据写了，却没人执行，本席规格这一环也有责任。
- **9ca29db 部署前没有经过 CTO 审核**（T-3）。本席这次事后补审，内容正确、改动最小，**追认**；流程缺口单列。
- 修完 T-1、T-2 两条 P1 并补一次回滚实演后，可转「通过」。

## 一、编号发现

| 编号 | 严重度 | 发现 | 证据 | 建议 |
|---|---|---|---|---|
| T-1 | **P1** | **切后验证失败不会自动回切**：`post_activate_verify` 里所有失败分支用的都是 `die`，而 `die` 执行 `exit 1`，直接结束整个脚本；调用处 `post_activate_verify … \|\| { 回切 }` 的回切块永远执行不到。首部署没有上一版只是叠加问题：即使有上一版也不会回切。第 2 跑「切换毕、验证 FAIL」后服务停在第 2 跑 release，正是这个原因。第 2 跑时 deploy.log 零行，也是同一原因（die 先退出了） | tri-deploy.sh L184-198（die）、L333（`\|\| { … }`）；本席 scratchpad 最小复现：函数内 die 后 `\|\|` 分支不执行，rc=1 | 验证函数改为 `return 1`，由调用方处理；回切后对回切结果再跑一遍三读数，结果写进 deploy.log；**首部署（无上一版）验证失败**＝停服务（`systemctl stop`）＋ current 摘链＋记 `deploy-failed-no-previous`，不把未验证的 release 留在线上。补两条用例：有上一版时验证失败→回切成功；首部署验证失败→服务停、current 不指向失败件 |
| T-2 | **P1** | **件①「库移出跟踪」没做到**：6052eb1 只改了 .gitignore、加了 `data/.gitkeep`，没有 `git rm --cached`。b8ac094、6052eb1、9ca29db 三个树里都还有 `data/trimem.db`（COS 核得 blob eb6e88d0，本席在 TOS bare 复核一致）。运行时零影响：`.gitattributes data export-ignore` 让 release 不带 data/，生产强制 DB_PATH，landing_scan 也过了。**真正的风险在开发侧**：被跟踪的文件不受 .gitignore 约束，开发态缺省库正是这份文件；谁在本地跑一次注册，真实测试数据就会出现在 `git status` 里，可能被一起提交 | sg bare 与 TOS bare `ls-tree 9ca29db` 都有 `data/trimem.db`；本席规格 c641ae4a0 §1.4 a 的判据「`git ls-files data` 只剩 .gitkeep」未被执行 | 补一笔 `git rm --cached data/trimem.db`。本席规格补一条门禁：交付即附 `git ls-files data` 原样读数。按 C-3：完工声明逐项对判据出读数，不只写「a-i 一笔」 |
| T-3 | P2（流程）／内容追认 | **9ca29db 部署前未经 CTO 审核**：放行卷 d93fe2348 放行的是「6052eb1 起」，「起」字有歧义，FSD 按「此后都放行」理解，把窗口内新改的 9ca29db 部署了上去。**内容审核结论**：两个迁移文件改成 `import type`，`migrate.ts` 加 `loadExtensions ['.js']`，根因判断（`.d.ts` 被当迁移文件拾取）成立，改动只有 6 行，不碰运行面逻辑，**本席追认**。小瑕疵：`migrate.js` 参数不是 rollback 一律按 latest 跑，打错参数会静默执行 latest（P2） | 9ca29db diff（3 文件 +6/−2）；d93fe2348 §一「放行＝首部署对象 6052eb1 起」 | 放行卷写**确切 SHA**，不用「起」；部署窗口内任何代码改动＝新 SHA，须重跑单测并经 CTO 一句确认（可以很轻）才能部署。migrate.js 参数做白名单校验 |
| T-4 | P2 | **库备份文件名撞名**：`RELEASE_ID` 没有 export，`bash -c` 子层拿不到，备份名恒为 `trimem.db.bak-`，每次部署覆盖上一份。报告债 1 写的是「语义仍成立」，实际上**只留得住最近一份**，回退到更早版本时没有对应的库 | tri-deploy.sh L241（未 export）、L137；TOS 现查 `/var/lib/tri/trimem/` 下有 `trimem.db.bak-`（无后缀） | `export RELEASE_ID`；备份目录按 release 归档，随 retain 一起清理 |
| T-5 | P2 | **prune 可能删掉 current 指向的 release**：prune 按目录名倒序保留前 N 个，没有排除 current/previous 的目标。pre_activate 失败的 release 也留在部署目录里参与计数。回滚之后再失败几次，current 指向的旧 release 就可能被删，下次重启即起不来 | tri-deploy.sh L375-388；TOS 现查部署目录里有一个失败件 `20261213dT040920Z-6052eb124913` | prune 先排除 `readlink current/previous` 的目标；失败件移到 `.failed/`，不参与 retain 计数 |
| T-6 | P2 | **previous 指向的是脚本没验证通过的第 2 跑 release**（当时只经手工探测）。现在 rollback 的目标是一个「验证 FAIL」的件 | TOS 现查 `previous -> …041953Z-9ca29dbbf571` | 只有 `deploy-verified` 的 release 才能成为 previous；T-1 修好后自然成立 |
| T-7 | P2 | **部署目录布局偏离 J8**：release 直接放在 `/srv/deploy/trimem/<id>`，不在 `releases/` 下；id 带一个多余的 `d`（时间格式 `%Y%m%ddT`）且用 12 位 sha。与 J8 §1.2 和本席件② §2.1 不一致；tricompany 的历史位也是同样形，属沿用 | TOS 现查目录；tri-deploy.sh L236-240 | 交 COO（R2 面）定是否归一；本席倾向下次脚本改动时一并改成 `releases/<UTC>-<sha7>`，旧件迁移由脚本完成 |
| T-8 | P2 | **清单即代码**：`deps_install_cmd`、`build`、`pre_activate` 走 eval 或 `bash -c`；`env_file`、`health.url` 在加载 env 之后 eval。另外脚本和清单是从 TOS 上的 TriMetaverse **代码仓工作树**直接执行的，这正是 J8 禁止的「代码仓作运行面输入」，部署工具本身没有走部署 | tri-deploy.sh L91、L196、L257、L137 | 清单改动按代码评审；部署工具本身也走一次 J8（或至少按 bare SHA 钉住执行，并在 deploy.log 记脚本 SHA） |
| T-9 | P2 | JWT_SECRET 只校验「已设且不等于缺省」，没校验长度 | TriMEM src/config.ts `validateProductionEnv` | 加最短 32 字节；脚本 env_secret 面同步只报「长度达标」布尔 |

## 二、逐项回答任务书点名

1. **9ca29db 迁移修复**：正确，追认（T-3）。
2. **四笔脚本 fix**：
   - 6b722366b 修 M_PORT 时序与 expect_json：正确。
   - 7ecd927b1 加 build 守卫：正确；它说明「毕面复用 × prune」这条组合需要守卫，trimem 走 lockfile 安装，这样形是对的。
   - f2bc1b03a 解封加审计链分段：正确，但切后失败的记录仍然被 T-1 吃掉。
   - 804cb3c30 泛化：按模块键查清单、hostname 断言、按清单分派 deps 都照本席 §2.3 做了。漏的是 §2.3 第 4 条「切后失败自动回切」（T-1）。
3. **首部署无上一版时的处置**：见 T-1 的建议。首部署验证失败＝停服务、摘链、记失败，不留未验证件在线上。
4. **fail-closed 与缺配置**：
   - TriMEM 生产缺 DB_PATH 或用缺省 JWT 即拒启（6052eb1 有测试）；
   - 脚本 env_required 五键与 env_secret 两道门都在；
   - hostname 断言在；
   - 清单里没有的模块拒绝。
   - 结论：成立（只差 T-9 长度）。
5. **127.0.0.1 绑定与密钥面**：
   - 本席现查只听回环，listen 断言用的是真 PORT；
   - env 文件 600、属 fleet；
   - 本席读数只看了键名与计数，值零显示。
   - 结论：成立。TriMEM 现在是全开放 CORS，只在回环上无害，日后若对外须先收窄（记 P2，不单列）。
6. **K-T1..K-T3 收口**：
   - K-T1：TOS 有 `/srv/git/TriMEM.git`，dev 顶为 9ca29db，本席现查；sg 侧由 COS 已核。
   - K-T2：采 18715，现查监听吻合。
   - K-T3：better-sqlite3 走预编译，`npm ci` 零编译（报告读数，本席未重跑）。
   - 结论：三项收口。

## 三、对十树联审共性的对照

- **C-1**：TriMEM 与脚本的缺配置拒启都做到了。
- **C-3**：完工声明与读数不符又出现一次（T-2「a-i 一笔」），回切分支声称存在但走不到（T-1）。
- **C-4**：读数锚 bare 做到了（RELEASE.json 记全长 sha）。
- **C-6**：窗口内新改代码绕过了审核（T-3）。
- **C-7**：trimem 是第一个按 lockfile 安装的模块，可复现，正面样板。

## 四、实施归属

| 项 | 施工域 | 通道 |
|---|---|---|
| T-1、T-4、T-5、T-6、T-7（脚本侧）、T-8 | **TriMLC**（tri-deploy.sh 定稿席，J8 §五） | BOD 派；改后在 TOS 做一次「有上一版验证失败→回切」与一次手动 rollback 的实演（与 COO D2 回滚演练合并） |
| T-2 untrack、T-3 参数白名单、T-9 | **TriMLC**（TriMEM 仓 FSD 面） | BOD 派；交付附 `git ls-files data` 原样读数 |
| T-3 放行卷写确切 SHA、窗口内改码须确认 | m-cto（放行卷形制）＋ COO（流程） | COS 转 |
| TOS 上已有的 `trimem.db.bak-` 与失败件、staging 空壳清理 | **TOS 面** | BOD 派，随下次部署窗 |

sg 侧本卷零施工。TOS 只读探针按任务书 §〇 授权执行，未写、未重启。

—— 小狄（CTO·m-duty-cto）·落款 2026-12-13T12:33:42+0800（现查原值）
