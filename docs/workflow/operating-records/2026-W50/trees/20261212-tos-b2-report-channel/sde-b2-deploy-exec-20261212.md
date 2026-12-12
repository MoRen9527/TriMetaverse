# B2 部署段卷·X1 隧道段＋B2 代码部署（SDE·2026-12-12）

- sourceOfTruth: 本卷（W50/dem007 树 20261212-tos-b2-report-channel/sde-b2-deploy-exec-20261212.md）
- syncMode: write-time
- 树: 20261212-tos-b2-report-channel（X4 门禁 PASS dadfa7964+TC 67e43f3 双锚·COS 派工·照 J8 九步管线 B1 形复用）·SDE 执行
- 节点状态: **B2 部署段毕——X1 反向隧道真链路 PASS＋B2 release 在役（67e43f3·值面探针必过）**

## §一 · X1 隧道段（B2 新增面·X 形上报通道）

- **反向隧道开通**：TOS 侧 `tcos-tunnel-tos-r.service`（照 tcos-tunnel-sg 参数形）——`ssh -R 127.0.0.1:18708:127.0.0.1:8708 fleet@sg`（tcos-tunnel-key 复用）——enable+start=**active** ✓
- **sg 侧监听实锚**：`127.0.0.1:18708` sshd 监听（pid 3374815=**TOS 发起 ssh 的远端转发**）✓——sg authorized_keys tcos-tunnel 行零 options（自由转发·-R 直通零改实锚）
- **真链路读数（T-13 面）**：sg daemon（TriMMC·trimmc 身份）POST `127.0.0.1:18708/v1/tasks/b1-t3r-…/heartbeat`（x-daemon-id+x-daemon-token）→**HB_CODE=200**·task 对象回（delivered_bridge 全形）——**隧道+门+token 三证** ✓
- **前置配套**：DAEMON_TOKENS 加 trimmc 键（=TCOS_TOKEN_MMC 复用·server-side 自铸同 B1 形）+restart（trimmc 键载入·auth 双 true 保持实证）
- **submit 面**：同门同隧道（heartbeat 200=门+隧道核心证·submit handler 面=TriRLC 侧接线窗候·如实注）

## §二 · B2 代码部署（主锚 67e43f3·九步复用）

| 步 | 读数 |
|---|---|
| 材料 | TC dev（aaef4d2→67e43f3 ff）push TOS bare ✓·archive 67e43f3+TriModel cp（v5 build 毕面复用·含 links）+TriCode ln（v5 面）+错位解析 link 补（TriCompany/TriModel——B1 教训形） |
| 构建 | agent-core ✓（AGENT_CORE_OK）+root `npm install --install-links`——**enoent 同族第二例**（node_modules/TriCode 装位规划读·B1 TriModel 位同族）——错位补 link 修→**ROOT_BUILD_OK** |
| 固化 | trimodel=npm file: 递归实体目录（B1 同形）+agent-core dangling link 清 ✓+node 冒烟双面（trimodel main=dist/src/index.js·agent-core main ✓）+**SERVER_SYNTAX_OK**（node --check 入口语法·J8 步 5 形 ✓） |
| 4 RELEASE.json | sha=67e43f3+X4 gate PASS ref+deps 面+三文件哈希（server.js/task-lifecycle.js（B2 新面）/native-first-router.js） |
| 5-6 校验封存 | 语法 ✓+u+w 回→mv→a-w（B1 序微调形照）——RELEASE_MOVED+SEALED |
| 7 切换 | **PREVIOUS=releases/20261212T113909Z-e0e703d（B1 release 自联·release 层回滚锚首启）**+CURRENT_SWITCHED 原子切 ✓ |
| 8 生效 | **PID 28019→28330** 换新·cwd=releases/20261212T125911Z-67e43f3·healthz=**ok+routes+auth_caller=True+auth_daemon=True+uptime=3（值面探针必过教训全过**——auth 保持+uptime 重置双验） |
| 9 记录 | deploy.log **2 行**（B2 档·prev_release=B1 release 记录形） |

## §三 · caller token 值面注入复核

- EF 现值=B1 铸形不动（B2 部署面零改 EF）——**复核读数=healthz auth 双 true**（值面探针=token 面在役实证·restart 后保持 ✓）+DAEMON_TOKENS 加 trimmc 键（X1 配套·server-side 形照 B1）
- TCOS_TOKEN_RLC 对齐态=B1 终验修复对齐值保持（终验修复卷 b211cb613 承）✓

## §四 · 回滚锚现状（三层全备）

1. release 层：**previous=B1 release 首启**（current→previous=回 B1 形·O(1)）+保留面 5 release 内
2. unit 层：drop-in 删回仓内直跑形
3. 代码层：B2 commit revert（本地仓）

## §五 · Y 形缓建=照裁

- 触发条件制（隧道受阻超 1 部署窗才启 Y 形）——X1 反向隧道 in place·隧道受阻零现势——**Y 形不启** ✓ 照裁执行

## §六 · 挂账

1. submit handler 面=TriRLC 侧接线窗候（X1 heartbeat 200=门+隧道核心证）
2. staging prune 候窗（B2 面依赖核：B2 release 内 trimodel 内 links=绝对指 v5 面——v5 面 prune 须含 B2 依赖核——候窗形）
3. tri-deploy.sh 定稿入库承前（本窗照步级手工·deploy.log 2 档 JSONL 形在案）

—— 小布（SDE·m-sde·B2 部署段）·现时刻锚见 commit 时戳·卷面时戳=commit 时戳
