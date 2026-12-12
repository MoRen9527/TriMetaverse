# B3 部署段卷·board 规则面纯码部署（SDE·2026-12-12）

- sourceOfTruth: 本卷（W50/dem007 树 20261212-tos-b3-board-rules/sde-b3-deploy-exec-20261212.md）
- syncMode: write-time
- 树: 20261212-tos-b3-board-rules（B3-3 门禁 PASS da175a354+TC 56fb030 双锚·COS 派工·J8 九步 B2 形全套）·SDE 执行
- 节点状态: **B3 部署段毕——release 20261212T132607Z-56fb030 在役·值面探针全过·deploy.log 3 档**·部署后主测候 BOD 窗（T-G2 正负真跑面）

## §一 · 材料与构建链（B2 形照抄+实体化定案新增）

- 主锚=TC 顶 **56fb030**（B3 门禁件顶·ae7b1dc B3 码在前·双锚链 ✓）——push tos-bare ff ✓（bare=56fb0303b10a 对表）
- staging=20261212dT132607Z（TriCompany archive 56fb030+TriModel cp B2 面+TriCode ln+错位 link 补）
- **构建迭代三形实录**（B2 enoent 同族三例谱完）：
  1. 预防性预补 link（B2 学到形）→**install 仍 ENOENT 同位**（npm reify 清 extraneous link 实证——预补被清）
  2. B2 成功序照形（炸位补+重 install）→**同位仍 ENOENT**（reify 清序=解析前——后补亦清）
  3. **实体化定案**：TriModel 面内 tricode link 实体化（rm link+cp -r v5/TriCode）——**零 link 零清零炸**→ROOT_BUILD_OK+B3_FACES_OK ✓
- **runbook 定案**：staging deps 面内 link 一律实体化（link 面=npm reify 清理盲区·实体化唯一正形——B2/B3 两例并档）

## §二 · RELEASE.json+封存+切换+生效

- RELEASE.json：sha=56fb0303b10a…+gate PASS da175a354 ref+deps 面（tricode=solidified-in-trimodel 新语义+trimodel/agent-core）+文件哈希（server.js/board-store.js）
- **语面歧义勘正**：COS 令面「board-store/board_event_log 新面哈希」双名——实锚 dist=**board-store.js 唯一**（board_event_log=board-store 内段·单文件实现非双文件——RELEASE files 键=server/board-store 双哈希·board_event_log 空键如实注=语面歧义非缺）
- 封存（u+w→mv→a-w B1 序微调形）+**PREVIOUS=releases/20261212T125911Z-67e43f3（B2 release 自联）**+CURRENT_SWITCHED 原子切 ✓
- **生效全绿**：PID 28330→**28747** 换新·cwd=releases/20261212T132607Z-56fb030·healthz=**ok+routes+auth_caller=True+auth_daemon=True+uptime=3**（值面探针必过·auth 保持+uptime 重置双验 ✓）
- deploy.log **3 档**（B3 档·prev_release=B2 release 记录形·纯码部署注）

## §三 · 数据分出复核在位（派工面核）

- TCOS_AUDIT_PATH=/var/lib/tri/tricompany/audit.jsonl+TCOS_DISPATCH_JOURNAL=/var/lib/tri/tricompany/dispatch-journal.jsonl——**B1 设在位复核 ✓**（B3 纯码部署零 env 变更——两键保持）

## §四 · 回滚锚三层

1. release 层：**previous=B2 release**（current→previous=回 B2 形 O(1)）+保留面
2. unit 层：drop-in 删回仓内直跑形
3. 代码层：B3 commit revert（ae7b1dc/56fb030 本地仓）

## §五 · 部署后主测（候 BOD 窗）

- T-G2 正负真跑面（B3 board 规则四枚举正形谱+neg 三类拒——BOD 侧主测形照 B1/B2 窗例）
- 无新隧道无 env 新键（纯码部署 ✓）——主测前置全在役（auth 中间件+数据分出+隧道族）

## §六 · 挂账

1. staging prune 候窗（B3 面依赖核承 B2 形：B3 release 内 trimodel 内 TriCode=实体（零链——B2 面依赖=TriCode ln（B2 release 内 trimodel 内 links 指 v5——**prune 依赖谱**=B1/B2/B3 三 release 面依赖链核表候窗）
2. tri-deploy.sh 定稿入库承前（B3 照步级手工·deploy.log 3 档）
3. **staging deps link 实体化定案入库**（runbook 面·B2/B3 两例并档——tri-deploy.sh 步 3 修订输入）

—— 小布（SDE·m-sde·B3 部署段）·现时刻锚见 commit 时戳·卷面时戳=commit 时戳
