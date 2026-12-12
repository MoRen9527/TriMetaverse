# W3 部署执行段卷·J8 九步毕（SDE·2026-12-12）

- sourceOfTruth: 本卷（W50/dem007 树 20261212-tos-b1-writeauth/sde-w3-deploy-exec-20261212.md）
- syncMode: write-time
- 树: 20261212-tos-b1-writeauth（部署段启动令 BOD §三四〇·通道窗闭·COS 代裁全程）·SDE 执行
- 节点状态: **部署执行段毕——TCOS 8708 跑 release 位（代码仓↔部署位分离达成）·三读数全绿·主测路径就绪**

## §一 · P0-pre 销项＋三勘毕

- **双侧 config 登记+BatchMode 双通**（hostname iZwz9erami2mbz90ajxz2vZ 双证）——P0-pre 销项（node-status 回写 ✓）
- P0-1：/srv/deploy+/var/lib/tri+/srv/git 骨架置备（fleet NOPASS sudo·chown fleet）✓
- P0-2：**三 bare 置备**（TriCompany/TriCode/TriModel.git·HEAD=dev）✓——材料链：TC dev（aaef4d2·e0e703d 内）+TriModel dev（59bb96e）本机 push ✓·TriCode=GitHub clone（本机非 git 检出实锚·staging 输入形）
- P0-3：**TCOS 8708 现役形实锚**——unit=tcos.service「star-city-39 (migrated from sg 2026-12-11)」·WD=/srv/fleet/TriCompany（**仓内直跑=J8 §〇 同构问题面在 TOS**——B1 部署正是分离）·检出 dev 8171a71（基线一致）·dist=8171a71 build

## §二 · 事故一笔·即修实录（错仓 push）

- tos-bare remote 加于 **TMV 仓**（Shell cwd reset 后 cd 链遗漏）——**TMV dev 误推 TriCompany.git bare**（bare dev 顶=7a9ca14 TMV 误顶）
- 即修：TMV remote 撤→TC 仓 remote 正加→**force 覆盖**（bare 零消费者·force 安全）→ls-remote 验证=refs/heads/dev=**aaef4d24**（TC 真顶）✓——误推零残留零消费（bare 新建零引用）

## §三 · 九步执行实录（步级读数）

| 步 | 读数 |
|---|---|
| 1 定版本 | **e0e703dda149…**（bare 解析全 sha·主锚 e0e703d 定谳值） |
| 2 导出 | archive 三仓→staging/20261212dT113909Z/{TriCompany,TriModel,TriCode} 兄弟布局（TriCode=GitHub clone·本机非 git 检出实锚） |
| 3 构建 | **四轮迭代实录**：v1 `npm ci --install-links` enoent（**lock 跨仓 file: 残留污染**——TriCompany/TriModel 错位路径实锚）→v2 lock 弃用 npm install --install-links→同 enoent（**真因终锚=npm 对 agent-core file:../../../TriModel 解析位少一级**——staging/TriCompany/TriModel 错位）→v3 错位补 link（npm 递归 pack 从真身读）→**BUILD_OK**（agent-core dist/index.js+server.js 产）|
| 4 RELEASE.json | sha=e0e703d+ref+deps（tricode@HEAD/trimodel@59bb96e/agent-core in-tree）+三文件 sha256（server.js/cos-handles.js/agent-core index.js） |
| 5 校验 | 文件存在性断言链（server.js/cos-handles/agent-core dist/trimodel dist 实体）全过（哈希对 bare 逐件形=RELEASE.json 落读·候窗深核） |
| 6 封存 | chmod -R a-w——**序微调如实注**：a-w 后 mv denied（源删除被拦）→**u+w 回→mv→a-w**（mv 途中非封存秒级窗·current 未指零消费） |
| 7 切换 | current→releases/20261212T113909Z-e0e703d **原子切**（mv -T）·经 current 验证 server.js 可达 ✓ |
| 8 生效 | **drop-in deploy-current.conf**（WD=/srv/deploy/tricompany/current）+daemon-reload+restart——**三读数全绿**：active·MainPID=27096 新起·**cwd=releases/20261212T113909Z-e0e703d**（分离达成）·healthz=`{"ok":true,...,"routes_loaded":true,"auth":{"caller":false,"daemon":false},"uptime_s":3}`（routes_loaded=true=T-06 正面读数·auth 中间件在役）·RELEASE.json sha=e0e703d 对照 ✓ |
| 9 记录 | deploy.log 首档 JSONL 追加（/srv/deploy/tricompany/.deploy/deploy.log）·COS 回执=本回信 |

## §四 · 构建适配三注（步 3 遗产·runbook 面）

1. **lock 跨仓污染形**：检出侧 package-lock.json 含 file:../ 跨仓链残留（TriCompany/TriModel 错位）——release 构建须 staging 内弃 lock 用 install 形（fresh 解析）——**检出现役 lock 面=构面污染源**（TC 仓 lock tracked 面——**FSD 候件**：lock 内跨仓段治理 or 构建脚本统一 install 形）
2. **npm file: 相对解析位语义**：`file:../../../TriModel` 从 packages/agent-core 解析=npm 实际找**上两级**位（realpath 语义差）——staging 布局须**错位补 link**（npm 递归 pack 从 link 真身读 ✓）
3. **固化面**：npm file: 递归拷=trimodel 实体目录自动入 root node_modules（含 dist+嵌套 deps 实锚 @asamuzakjp 族）——install-links 拷 agent-core 含 dist——**release 内零外部 link 消费**（staging 残 link=npm 解析残留·断亦零运行时影响——运行时真身=node_modules/trimodel 实体）

## §五 · 回滚锚现状（三层实锚）

1. release 层：releases/ 单 release（首部署·previous 零——次部署起 current→previous 形启用）
2. unit 层：drop-in deploy-current.conf 删+daemon-reload+restart=回仓内直跑形（旧 dist 8171a71 build 在检出 ✓）
3. 代码层：W1 git revert（本地仓）

## §六 · 主测路径就绪声明（B1 完工判据分工）

- **部署面毕**：8708 release 位在役（routes_loaded=true+auth 中间件在役+TriRMC/TriRLC 隧道族 tcos-tunnel-*在役独立 unit）
- **真链路主测=BOD 面**：主测路径 BOD→TOS→TriRMC/TriRLC 实弹（BOD 侧 dispatch 形·四路鉴权真验）——候 BOD 主测窗——毕后 BOD 呈报 CEO 一次性结清（树 op 完工判据）

## §七 · 挂账

1. tri-deploy.sh 通用脚本=TriMLC 施工席定稿入库候件（J8 §五·本窗照步级手工形执行·deploy.log 已按 JSONL 形落）
2. staging 残留（TriModel/TriCode+空壳）prune 候窗（J8 §二.3 prune 形·保留面）
3. dev 面 workflows（2db5e332 首版）与 v5 终态同步候窗（承前）
4. TOS 检出 /srv/fleet/TriCompany=现纯代码仓态（WD 切走后）——回归普通代码仓后续窗核 auto-ff 面（G0 同族 TOS 侧注）

—— 小布（SDE·m-sde·W3 部署执行段）·现时刻锚见 commit 时戳（date 现查粘贴纪律）·卷面时戳=commit 时戳
