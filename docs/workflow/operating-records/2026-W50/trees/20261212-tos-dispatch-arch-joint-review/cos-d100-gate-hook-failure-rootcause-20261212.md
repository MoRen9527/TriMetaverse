# D-100/D-101 闸「hook failed / 闸身不可达」根因与修复卷（sg 域内自修）

- date 现查：2026-12-12T16:08:38+0800（D-47 原值）
- 令源：BOD 派修 ntf-mxk4p2du1sf2eg（CEO 直令转派·sg 域内自修·不占联审主线）
- 牵头：m-duty-cos；验证：sg 14 席
- 范围：sg 本机 `/srv/fleet/TriCompany/scripts/ops/gate/` 闸件归位——**零改 settings.json·零改 hook 代码·零动本地域/R 面**

## §一 · 现象

CEO 观察：M-SG 14 席大量出现「PreToolUse:Bash hook failed」「[d100-gate] 闸身不可达」（同族还有「[d101-gate] 闸正身不可达」，COO 席本日 15:4x pane 实录）。

## §二 · 根因（实证）

**根因：sg 的 `/srv/fleet/TriCompany` 在 2026-12-11 19:56 被收敛成只剩 `node_modules/ packages/ runtime/` 三个目录（非 git 检出），`scripts/ops/gate/` 闸正身随之消失。** 三个 PreToolUse hook 都按固定相对路径找闸正身，找不到即按设计 fail-open 并以退出码 1 + stderr 留痕——这正是「hook failed / 闸身不可达」的来源。

| 证据 | 读数 |
|---|---|
| 目录现场（修前） | `/srv/fleet/TriCompany` 只有 node_modules（12-11 12:02）、packages（12-11 16:54）、runtime（11-08）；目录 mtime=2026-12-11 19:56:03；`git rev-parse` 报 not a git repository |
| hook 闸正身解析 | `.claude/hooks/d100-gate-hook.mjs:16` `GATE_REL=['..','TriCompany','scripts','ops','gate','d100-tool-entry-gate.mjs']`；d101/d47 hook 同形（d101-denied-retry-gate.mjs / d47-timestamp-gate.mjs） |
| fail-open 退出码 | `d100-gate-hook.mjs:92-95`：`if (r.missing) { console.error('[d100-gate] 闸正身不可达…'); process.exit(1); }`——退出码 1=非阻断错误，Claude Code 将其显示为 hook failed |
| 闸件来源完好 | bare `/srv/git/TriCompany.git` dev（8171a71）`scripts/ops/gate/` 三闸齐全 |

**排除项（逐条核过）**：

1. **BOD 改 settings.json 不是原因**：`~/.claude/settings.json` 对 `.bak-20261212-model-tiers` 的 diff 只有新增 `ANTHROPIC_DEFAULT_*_MODEL(_NAME)`、`ANTHROPIC_MODEL`、`model` 等模型档键；**用户级 settings 修前修后都没有 hooks 段**。hooks 全部挂在项目级 `.claude/settings.json`，该文件最后一次改动是 2026-12-02（212f3262c 时刻闸 enforce 挂载），本次未动。
2. **2.1.346 升级不是根因**：hook 事件名、入参形（`hook_event_name/tool_name/tool_input/cwd/session_id`）在本版照常工作——修复后三 hook 真 envelope 模拟均 rc=0，time-gate hook 本日 15:57（CTO 席）和 16:06（本席 SendMessage）都正常拦截，说明 hook 链本身在跑。升级的作用只是**放大可见度**：14 席本日 15:4x 统一重启到 2.1.346 后，退出码 1 的 stderr 以「hook failed」显式呈现，于是大面积被看见。闸件缺失本身从 12-11 19:56 起就存在（CTO J1 d101 顺判与 COO 席 pane 实录同源）。

## §三 · 修复

- 动作：`git -C /srv/git/TriCompany.git archive dev scripts/ops/gate | tar -x -C /srv/fleet/TriCompany`——**只补回闸件目录**，不覆盖、不删除既有的 node_modules/packages/runtime（谁收敛了该目录、为何收敛=另案候查，本修不翻其决定）。
- 完整性：三闸 sha256 前 16 位与 bare dev 逐件对表一致——d100 `5be47e74a9b2a7ef`、d101 `c844b9976b28b01e`、d47 `990c02f5e244f3e6`。
- 修复时刻：2026-12-12 16:05:54（目录 mtime）。

## §四 · 验证

**本机自测**：d100 hook `--selftest` ALL PASS；d47 hook `--selftest` ALL PASS；d101 hook 自测需正身样本（SKIP·非故障）。真 envelope 模拟（Bash `ls`）：d100 rc=0、d101 rc=0。

**抽席验证（3 席）**：FSD／STE／SDE 各执行一次 Bash 探针（echo d100-probe-<席> ; uname -n），均回报**无**「hook failed / 闸身不可达 / 闸正身不可达」字样。

**14 席全量复验**（原生 SendMessage 派探针·席位原生回执）：

| 席 | 结果 | 席 | 结果 |
|---|---|---|---|
| m-duty-cos（本席） | 无（本席自 16:05 起 Bash 调用零 hook 报错） | m-duty-cso | 无 |
| m-duty-coo | 无 | m-duty-pm | 无 |
| m-duty-cto | 无（并注 time-gate 拦截正常＝hook 链在跑） | m-duty-rdt | 无 |
| m-duty-cpo | 无 | m-duty-sde | 无 |
| m-duty-cmo | 无 | m-duty-fsd | 无 |
| m-duty-ste | 无 | m-duty-cfo | 无 |
| m-duty-cho | 无 | m-duty-cao | 无 |

**结论：14/14 席 Bash 工具调用零 hook 报错（复验收齐 2026-12-12T16:09:25+0800）。**

## §五 · 残面与建议

1. **复发风险**：`/srv/fleet/TriCompany` 现仍不是 git 检出，闸件是单点归位——**谁在 12-11 19:56 收敛了该目录**需查清（疑为部署/清理脚本或某席手动操作）；若再次收敛，闸件会再丢。建议（设计面·候 BOD 派定）：①恢复 sg TriCompany 只读检出（并定期 fetch 跟 dev），或 ②给 sg 席位设 `TRI_COMPANY_ROOT` 指向专用只读检出（hook 已支持该 env·`d100-gate-hook.mjs:21-23`）——②需写 settings env，属配置面，须 CEO 直接确认。
2. **可见度建议**：hook 缺闸时目前退出码 1（每次 Bash 都报），在长期缺件场景下会淹没真告警；可考虑「首次报+之后静默计数」——属 hook 代码改动，归 CTO 设计、BOD 派施工，不在本次自修范围。
3. **联审互引**：CTO J1 卷「d101 sg 闸停用（P2）」按本卷**已归位销项**（CTO 16:0x 回执确认）；J4 汇总 P2 清单相应标注。

## §六 · 实施归属

- 本次修复：sg 域内自修（BOD 明令·闸件归位=数据面恢复·不涉代码与配置改动）。
- 残面 1/2：设计建议，施工候 BOD 派定（TRI_COMPANY_ROOT 涉 settings=CEO 直接确认）。

—— m-duty-cos（D-100 闸派修牵头·根因卷）

---

## §七 · 二期：部署正形落地（BOD 裁 ntf-mxk6mygoy3refa＋BOD 补正·CEO 定谳·取代 §五 两案）

> **⚠ 定位更正（BOD 撤回 ntf-mxk6vwj8bbnjtr·2026-12-12T17:05:50+0800 承）**：「/srv/fleet/TriCompany 即部署位」的定谳已撤回——/srv/fleet/<模块> 是代码仓工作区，部署位不能与代码仓混用。本节所述现状=**过渡可用形·非定稿**：hook 仍经 TRI_COMPANY_ROOT 指 /srv/fleet/TriCompany（14/14 零报错保持可用），不再在此基础上施工；部署位置统一规划由 COO+SDE 主办（树节点 J8），候 CEO 批后按域施工。§七.1「部署位＝/srv/fleet/TriCompany」一句按此作废，其余纪律条款（代码仓≠部署位/部署过程定版本有记录可回滚/部署位不得手工清理）保留作规划输入。

### 7.1 架构纪律：代码仓 ≠ 部署位

- **代码仓（开发真源）**＝dev 机 `D:\Code\ai\TriCompany`；改动推送汇合到 bare `/srv/git/TriCompany.git`。四域干活改的是代码仓。
- **部署位**＝sg `/srv/fleet/TriCompany`（**现名即部署位，不另起 -deploy 后缀**·BOD 补正）。部署位的内容**只由部署过程按版本更新**；sg 不在部署位上开发改码。
- **部署过程**＝显式、定版本、有记录、可回滚。hook 只消费部署位，不消费任何代码仓。
- **纪律推论**：
  1. 任何运行面消费的材料（hook 闸件、daemon 构建产物、契约件）都要回答「它从哪个版本、经哪个部署动作来」；答不出来＝把代码仓当部署位用了。
  2. 部署位不得被手工清理/改写；需要瘦身或变更，走部署过程（换版本），并入部署记录。
  3. 代码仓的任何改动（含提交、分支切换、误删）在执行部署动作之前，不得影响部署位。

### 7.2 部署过程（文档）

- 脚本：`TriMetaverse/scripts/ops-sg/tricompany-gate-deploy.sh`
  - `deploy [<ref>]`：从 bare fetch→**detached 钉到该 commit**（不跟分支漂移）→闸件逐件与 bare 对象哈希比对（不符即失败）→闸件目录只读（`chmod a-w`）→记录。
  - `rollback`：切回上一次部署的 commit（按记录取）→同样哈希核＋记录。
  - `status`：当前部署版本、本地修改数、最近记录。
  - 保护：部署位里未提交的本地修改不被覆盖——若新版本与之冲突，git 拒绝切换，脚本中止报告。
- 记录：`/srv/fleet/TriCompany/.deploy/deploy.log`（JSONL·append-only·不入版控·已加 `.git/info/exclude`）。
- hook 指向：sg 用户级 `~/.claude/settings.json` 的 `env.TRI_COMPANY_ROOT=/srv/fleet/TriCompany`（hook 首选此 env·`d100-gate-hook.mjs:21-23`）；改前备份 `settings.json.bak-20261212-gate-deploy-root`；只加一键，其余键零改动（键名级 diff 实证）。该文件不在 git 内，不影响 dev 机。
- 现役版本：**8171a71**（bare dev 顶）。

### 7.3 执行与演练读数

| 步 | 读数 |
|---|---|
| 部署位恢复为 git 工作树 | `git init`→fetch bare→`reset --mixed origin/dev`（工作树零覆盖）→只补回 771 个缺失件；**本地已存在且与 dev 不同的 2 个文件保留不动**：`packages/agent-core/src/index.ts`、`packages/agent-core/src/loop.ts`（本地版比 dev 少 45 行·疑为 TriRMC file: 依赖所用旧版·不擅改·挂账候 BOD/CTO 定性） |
| 部署 | `deploy origin/dev` → HEAD 8171a71（detached） |
| 定版本切换演练 | `deploy 745b999` → HEAD 745b999 |
| 回滚演练 | `rollback` → HEAD 回 8171a71 |
| 闸件只读 | `scripts/ops/gate/` 目录 `dr-xr-xr-x`、闸件 `-r--r--r--` |
| 过程试建撤除 | 按补正前先试建的 `/srv/fleet/TriCompany-deploy`（2 次部署+1 次回滚演练）已撤，记录 note 入新 deploy.log |

### 7.4 验证

**① 仓变动不影响 hook（两层实验）**
- 实验 A（补正前·hook 指独立部署位时）：把 `/srv/fleet/TriCompany/scripts/ops/gate` 临时移开——有 env 时 d100/d101 hook rc=0；去掉 env 的对照组报「闸正身不可达」rc=1。**14 席在移开期间全量复验零报错**（ROOT=部署位）——证明全部 14 席的 hook 都按 `TRI_COMPANY_ROOT` 取闸、且 settings env 热加载生效（无需重启）。实验后闸件已归位。
- 实验 B（补正后·部署位=本位）：克隆 bare 作「代码仓模拟」，在其中把 d100 闸件改坏并提交（4e0e0ad）——部署位 d100 sha16 仍为 `5be47e74a9b2a7ef`、部署 HEAD 仍为 8171a71、hook rc=0。**代码仓的改动在部署动作之前到不了部署位。**

**② 抽 3 席＋14 席全量复验（终验·ROOT=/srv/fleet/TriCompany）**：见 §七.5。

### 7.5 终验表

| 席 | 结果 | ROOT | 席 | 结果 | ROOT |
|---|---|---|---|---|---|
| m-duty-cos（本席） | 无 | /srv/fleet/TriCompany | m-duty-cso | 无 | 同 |
| m-duty-sde（抽） | 无 | 同 | m-duty-pm | 无 | 同 |
| m-duty-fsd（抽） | 无 | 同 | m-duty-cfo | 无 | 同 |
| m-duty-ste（抽） | 无 | 同 | m-duty-cmo | 无 | 同 |
| m-duty-coo | 无 | 同 | m-duty-rdt | 无 | 同 |
| m-duty-cto | 无 | 同 | m-duty-cho | 无 | 同 |
| m-duty-cpo | 无 | 同 | m-duty-cao | 无 | 同 |

**终验结论：14/14 席零 hook 报错，ROOT 全部=/srv/fleet/TriCompany（收齐 2026-12-12T17:05:14+0800）。**

### 7.6 「谁清了目录」调查结论（能查到多少算多少）

- **时刻**：`/srv/fleet/TriCompany` 目录 mtime=2026-12-11 19:56:03（+08）。
- **操作面**：当时段 sg 上有一个 **root 管理终端会话**在做运维排障——journal 显示 19:42–19:58 期间 root 经 sudo 连续执行 trimmc cron 排障（`journalctl -u trimmc`、healthz、cron 配置 grep）、star-city 站点探活（q/gw.star-city.top）等命令。
- **关键旁证**：目录改变两分钟后，**19:58:52 同一 root 会话执行 `test -d /srv/fleet/TriCompany/runtime/cognition && echo runtime-ok`**，19:59:04 又以 fleet 身份在该目录验证 `runtime.cognition.orchestrate_tick` 等模块可导入——与「有意清理目录、刻意保留 runtime」的操作形完全吻合。
- **查不到的部分**：删除命令本身没有记录——root shell 直接执行的命令不经 sudo，journal 不留命令行；fleet 侧各 Claude 会话 12-11 19:4x–19:5x 时段零相关工具调用（全量 transcript 扫描 hits=0）。
- **结论**：清理动作出自 12-11 19:5x 的 **root 管理终端会话**（BOD/管理员运维窗），意图疑为瘦身目录、保留 runtime 供 cron（orchestrate_tick 等）使用；没有意识到 hook 闸正身也在该目录下。属「把部署位当可随手清理的目录」——正是 §七.1 纪律所要杜绝的形态。

### 7.7 残面

1. `packages/agent-core/src/{index,loop}.ts` 本地版与 dev 不一致（保留未动）——候 BOD/CTO 定性：是否为 TriRMC 所依赖的固定旧版；若是，应纳入部署过程管理（钉版本），而不是作为部署位里的手工差异存在。
2. dev 机与 R 面若也有「hook 读代码仓」的同类形态，宜同步按本纪律改为部署位——候 BOD 派本地域/R 面评估（sg 不越域）。
