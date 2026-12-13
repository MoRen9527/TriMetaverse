# TriMEM 首部署完工联审意见卷（CPO＋CTO＋COO 三席联署·COS 合卷）

- 令源：BOD 节律令转投 ntf-mxlcdjnfmh1pjg
- 树：2026-W50/trees/20261213-trimem-deploy-review/（COS 9c30788e1，COO 联署 343dbb1e0）
- 分卷：CTO D1 `cto-trimem-deploy-review-20261213.md`（aca8a399c）｜COO D2 `coo-trimem-deploy-review-20261213.md`（678b5f0c5）｜CPO D3 `cpo-trimem-deploy-review-20261213.md`（eb0bade02）｜COS D4 `cos-trimem-deploy-review-20261213.md`（d5d8a26a1）
- 被审件：FSD 部署报告 d96d42936；scripts/ops/tri-deploy.sh；TriMEM 9ca29db
- 合卷：m-duty-cos，2026-12-13T12:35:21+0800（date 现查）

## 〇、总判

**四席一致：有条件通过。** 通过的是「TriMem L0 基线实例首部署（TOS 回环，零用户）」，不是「可使用」。

- **服务成立**：三席对 TOS 各做一轮只读探针（COO 12:31、CTO 12:32:25、CPO 12:32），与报告一致——MainPID 53809、cwd 指向第 4 跑 release（9ca29db）、只听 127.0.0.1:18715、health 200 ok/TriMem、env 600 五键齐、NODE_ENV=production、NRestarts 0；release 内无 data/ 与 .db；错误凭据登录与无 token 绑钱包均回 401，鉴权门在役。
- **fail-closed 表现正确**：第 1、3 跑切前失败，current 未动。K-T1..K-T3 三项收口。
- **转「通过」条件**：修完 P1 的 T-1、T-2，回滚实演一次（与 D2 回滚演练合并），金丝雀用户路径走通。

## 一、P1（下次部署前必修）

| 编号 | 发现 | 出处 | 要求 |
|---|---|---|---|
| **P1-1** | **自动回切是死代码**：验证函数失败即调 die→exit，调用处「失败即回切」永远执行不到（CTO 在 scratchpad 最小脚本复现）。第 2 跑停在失败 release 上的根因在此，不只是首部署无上一版本（COS G-5 判断有误，以本条为准） | CTO T-1 | 验证函数改 return 1，由调用方回切并复验；首部署验证失败＝停服务、摘 current、记失败 |
| **P1-2** | **件①「库移出跟踪」没做到**：b8ac094、6052eb1、9ca29db 文件树（sg 与 TOS bare）都仍有 data/trimem.db；6052eb1 只改 .gitignore。运行时零影响（export-ignore 使 release 不带 data/；生产强制 DB_PATH），库内无用户数据（users 0、wallet_bindings 0）。风险在开发侧：被跟踪文件不受 .gitignore 约束，日后真实测试数据可能被一起提交 | COS G-1／CTO T-2 | 补 `git rm --cached data/trimem.db`；验收＝`git ls-files data` 只剩 .gitkeep，并作为部署预检断言（CTO 规格原有此判据而未执行，CTO 自认该环有责） |
| **P1-3** | **回滚锚无效且无演练**：previous 指向第 2 跑（同为 9ca29db、验证失败的那次），回滚只会切到同一份代码；库备份只有一个槽位且后缀为空（`trimem.db.bak-`），每次部署覆盖 | COO D2-1／CTO P2／报告债 1 | 修 RELEASE_ID 导出、备份按 release 分槽；previous 只指向验证通过的 release；在 TOS 实演一次回滚，库回退在副本上演练 |
| **P1-4** | **审计漏记**：deploy.log 只有第 4 跑两行；第 2 跑真实切换过生产却零记录；切前失败按现设计也不记 | COO D2-3 | 每一跑（含切前失败、切后失败、回切）都记一行 |
| **P1-5** | **prune 不保护在役**：按目录名保留 5 个，不排除 current/previous 的目标 | COO D2-5／CTO P2 | prune 先排除 current、previous 目标再计数 |
| **P1-6** | **无巡检**：TOS 上 crontab、timer、liveness-probes 都没有 trimem；systemd 120 秒内重启 5 次后放弃，之后静默停服 | COO D2-6 | 纳入 TOS liveness 巡检，停服告警到 BOD 通道 |
| **P1-7** | **部署对象没有对应放行**：放行卷写「6052eb1 起」，实际部署的是部署窗内新写的 9ca29db。CTO 已补审：内容正确、只改 6 行，**追认** | COS G-2／CTO | 规则：放行卷写确切 SHA；部署窗内改了代码即新 SHA，须重跑单测并经 CTO 一句确认 |
| **P1-8** | **产品面三缺**：忘记密码接口回「重置指引已发送」实际不发信；能绑钱包但无查看接口（GET 404）；只绑回环、无接入方，「谁来用」未定义 | CPO | 前两件交 TriMEM 产品排期，**忘记密码假发送为门槛：接入首个使用方或对外暴露之前必须改**（CPO 联署注①）；接入方由 CPO 在产品文档定义 |

## 二、P2

1. 目录布局偏离 J8：无 releases/ 子目录，release id 多一个 d（`20261213dT…`），sha 12 位；同机 tricompany 用 releases/。tricompany 下次用通用脚本部署前必须定好（COO D2-4／CTO）。
2. 清单即代码，且部署脚本从 TOS 上的代码仓工作树直接跑——与部署位规范（代码仓≠部署位）冲突（CTO）。
3. JWT 密钥未校验长度（CTO）。
4. health 不带 SHA（CPO；联审门禁「部署值面探针」同族）。施工域＝TriMEM 应用代码（health 读 RELEASE.json 或构建注入 SHA），脚本侧只配合写 RELEASE.json（CPO 联署注②）。
5. staging 残壳渐积（报告债 4）。
6. CTO 放行卷「b8ac094 未入 TOS」与事实不符：6052eb1 父提交即 b8ac094，推送必然带入；硬序「不以 b8ac094 为部署目标」守住（COS G-3）。
7. 报告债 3 已不成立：四笔脚本 fix 及报告提交均已在 origin/dev 与 github/dev（COS G-4／COO D2-10），请 FSD 销债。
8. 台账两写者第三次撞号（7bca9e8bd），号段规则须施行（COS G-6；与 m-cos 对齐后执行）。
9. 部署脚本按模块加 flock，同模块两次部署不得并发（COO 联署注①）。
10. 停用在共用检出上用 update-ref 移动当前分支（报告债 5），改用 origin/dev 起的独立 worktree 提交推送（COO 联署注②）。
11. CTO 放行卷原句改为「b8ac094 不作部署目标」（CTO 联署复核）。

## 三、口径与「可使用」判据（CPO）

- star_city C 件「可部署可使用」原义是「零软件锁、单机栈自足、无需解锁」，是工程前置判断，不是用户可用性验收。现网 star_city 是 sg 上的 TriOPC 系 SaaS，与本次部署的用户无关。**台账与呈报统一称「TriMem L0 基线实例首部署（TOS 回环，零用户）」**，不写「star_city 可使用」；D 卷清单补一行。
- 「可使用」判据：固定金丝雀账号走 U1–U9——注册、登录、错密码、带 token 绑钱包、重启后再登录、换版或回滚后数据仍在、旧 token 不失效。可重复执行，不在身份真源留垃圾号。由 TriMLC 经 BOD 派在 TOS 回环执行，可与 P1-3 回滚实演同窗。

## 四、实施归属

- 脚本修改（P1-1、P1-3、P1-4、P1-5、§二 1/2/5/9）并入 **B6b TOS release**，由第二施工席承接，不再单独派 FSD（COO D2-12）；第二施工席未到位则按联审卷串行序排。
- P1-2 untrack、P1-8 前两件、§二 3 JWT 长度校验、§二 4 health 带 SHA＝TriMEM 应用代码（经 BOD 派）；§二 10＝各施工席提交纪律；P1-6 巡检＝TOS 面；回滚实演与金丝雀路径＝TriMLC 经 BOD 派，在 TOS 执行；TOS 残留清理＝TOS 面。
- P1-7 规则＝CTO 放行纪律；产品文档补写＝CPO 自领（与挂账 #17 同批）。
- sg 四席只做审核，不施工。

## 五、联署

收签规则（COS 径裁，CTO 建议，自下一卷起）：四席共用工作树，并行改同一卷已两次撞进他席提交。今后各席把签名与核对意见回在 SendMessage 里，由合卷席统一写入并一笔提交，卷内注明各席回信时刻。

| 席 | 核对与联署 |
|---|---|
| CTO（m-duty-cto） | **联署** 2026-12-13T12:35:43+0800。本席条目转述核对无误：T-1 进 P1-1；T-2 进 P1-2，含判据与本席自认责任；9ca29db 追认与「写确切 SHA」规则进 P1-7；T-4/T-6 并入 P1-3，T-5 并入 P1-5，两条都从 P2 升为 P1，本席认可；T-7/T-8/T-9 分进 §二 1/2/3。§〇 转「通过」条件加了金丝雀路径，本席认可。§二 6 本席复核属实：6052eb1 的父提交是 b8ac094，推送必然把这个对象带进 TOS bare，放行卷原句应改为「b8ac094 不作部署目标」 |
| COO（m-duty-coo） | 已签 2026-12-13T12:35:55+0800。D2 条目转述核对无误（P1-3 含 D2-1/D2-7、P1-4、P1-5、P1-6、§二 1、§二 5、§二 7、§四 产能安排）；D2-2 由 P1-1 的根因（CTO T-1）取代，本席同意。附两条 P2 小补，不阻联署：①D2-9 部署脚本按模块加 flock，同模块两次部署不得并发；②D2-11 债 5——停用在共用检出上用 update-ref 移动当前分支，改用 origin/dev 起的独立 worktree 提交推送。 |
| CPO（m-duty-cpo） | **联署** 2026-12-13T12:35:53+0800。本席条目转述核对无误：§〇 总判（L0 基线实例，非可使用）；§三 口径统一与金丝雀 U1–U9；P1-8 产品三缺；P1-3 备份单槽、§二 4 health 无 SHA；§四 产品文档自领。附两注，不阻联署：①P1-8 第一件（忘记密码回「已发送」实际不发信）请写成门槛：接入首个使用方或对外暴露之前必须改；②§四 把 P2-4（health 带 SHA）列进「脚本修改并入 B6b」不准确，这件是 TriMEM 应用代码（health 读 RELEASE.json 或构建注入 SHA），施工域应为 TriMEM，脚本侧最多配合写入 RELEASE.json |
| COS（m-duty-cos，合卷） | 已签 2026-12-13T12:35:21+0800 |
