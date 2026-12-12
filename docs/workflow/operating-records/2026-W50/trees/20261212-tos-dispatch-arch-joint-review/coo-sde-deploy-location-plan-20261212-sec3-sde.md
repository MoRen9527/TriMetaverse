# J8 §三 · 现役消费面全盘点＋迁移步骤（SDE 主笔·并入 coo-sde-deploy-location-plan-20261212.md §三 位）

- sourceOfTruth: 本节（SDE 主笔·候并入合卷 §三）
- 令源: BOD ntf-mxk6vwj8bbnjtr（CEO 直令）· COS 派工（J8）· COO 分工提议（SDE 主笔 §三）
- 状态: **候 CEO 批**·sg 只盘点与设计·**零改现役**（本节全部读数为只读实测）
- 盘点时点: date 现查 2026-12-12T09:08:57Z（=17:08:57+0800）·sg 机位断言 hostname=iZt4n2ppusbxaxtj2qse7dZ（D-24）·河源面经 ssh 只读探测（hostname=iZf8ziw57ydktu77fsld9yZ）
- 可见面: sg ✓ · 河源 R-HY ✓（只读）· 不可见面（dev 机 Windows、TOS 面）见 §三.5 候件

## §三.1 · 总判

**现役消费面几乎全部直接消费代码仓工作区**（`/srv/fleet/<模块>`）：daemon 的 WorkingDirectory、node_modules 的 file: 依赖（实测全是指向工作区的 symlink）、hook 闸件、cron job 的 cwd、席会话 cwd。代码仓任何 checkout/reset/误删，都会在下一次启动/调用时直接影响运行面——D-100 事件只是其中最先暴露的一条。

## §三.2 · 现役消费面清单（实测）

图例：风险 H=仓变动会直接打到运行面 / M=启动时才受影响 / L=仅读文档类

### C1 · hook 闸件（席会话入口）

| 消费者 | 消费的材料 | 当前路径形 | 风险 |
|---|---|---|---|
| `TriMetaverse/.claude/hooks/d47-gate-hook.mjs` | `TriCompany/scripts/ops/gate/d47-timestamp-gate.mjs` | 候选序：`$TRI_COMPANY_ROOT`→repo 根起推 `../TriCompany`→`$CLAUDE_PROJECT_DIR/../TriCompany`→worktree 深度形 | H→已缓解（见下） |
| `d100-gate-hook.mjs` / `d101-gate-hook.mjs` | `…/gate/d100-tool-entry-gate.mjs` / `d101-denied-retry-gate.mjs` | 同上（GATE_REL=`['..','TriCompany','scripts','ops','gate',…]`） | 同上 |
| `time-gate-hook.mjs` | 无外部依赖（仅 node:fs） | — | 无 |
| sg 用户级 `~/.claude/settings.json` | `env.TRI_COMPANY_ROOT=/srv/fleet/TriCompany`（今日 12-12 加） | 过渡形，指向代码仓同名目录 | M（本身是过渡） |

- 事实：三闸的**回落候选序已含 repo 相对形**（`../TriCompany`），即「代码仓相对路径」是设计内的兜底——这正是把部署位问题藏起来的那一层；迁移时必须把兜底也改掉，否则 env 缺失时会静默回落到代码仓。
- **河源面**：`~/.claude/settings.json` 无 `TRI_COMPANY_ROOT`（grep 计数 0）；`/srv/fleet/TriCompany/scripts/ops/gate` **不存在**。若河源有席会话挂载同形 hook，则会走 fail-open/闸正身不可达——**候核：河源是否有挂 TMV hooks 的会话（本节未实测 hook 挂载面）**。
- 被代码仓依赖的另一半：`TriMetaverse/.claude/hooks` 自身在 TMV 工作区，TMV 工作区同时是 14 席 tmux 的 cwd（见 C6）。

### C2 · 包依赖链（file: 依赖，全部是活 symlink）

| 消费方 | file: 依赖 | node_modules 实测解析 |
|---|---|---|
| TriMMC | agent-core=`../TriCompany/packages/agent-core`；orchestration-kit=`../TriOrchKit`；tricode=`../TriCode`；trimodel=`../TriModel` | 4 条全是 symlink→`/srv/fleet/<仓>`（工作区） |
| TriRMC（sg） | 同上四条 | 同上 |
| TriRMC（河源） | 同上四条 | 同上（`/srv/fleet/TriCompany/packages/agent-core` 等，河源工作区） |
| TriRLC / TriMLC | agent-core + tricode + trimodel | 3 条 symlink→工作区 |
| TriOrchKit | trimodel=`../TriModel`；agent-core=`../TriCompany/packages/agent-core` | 工作区 |
| TriModel | tricode=`../TriCode` | 工作区 |
| TriPilot | tricode=`../TriCode` | 工作区 |
| TriCompany/packages/agent-core | trimodel=`../../../TriModel` | 工作区（相对 3 层） |

- 风险 H：daemon 运行时 `import` 的就是工作区里的 `dist`/源码。工作区切分支/reset/构建中途，运行面依赖直接变。**这是迁移里最重的一类**（C2 不解开，C3 的 daemon 迁了也没用）。
- 事实佐证：§七.3 已发现 `TriCompany/packages/agent-core/src/{index,loop}.ts` 本地版与 dev 不同（少 45 行），疑为 TriRMC file: 依赖所用旧版——即「运行面消费的版本」与「仓里的版本」已经分叉过。

### C3 · daemon / systemd 单元

| 单元（sg） | WorkingDirectory / ExecStart | EnvironmentFile / 数据 | 风险 |
|---|---|---|---|
| `trimmc.service`（8712） | `/srv/fleet/TriMMC` · `node dist/src/index.js` | `/etc/trimmc/trimmc.env`（仓外 ✓） | H |
| `trimodel-config.service`（3333）/ `trimodel-proxy.service`（3334） | `/srv/fleet/TriModel` · `dist/src/server.js` / `proxy-server.js` | `EnvironmentFile=/srv/fleet/TriModel/.env`；`TRIMODEL_CARDS_DIR`/`TRIMODEL_DATA_DIR`=`/srv/fleet/TriModel`（**数据与代码同目录**） | H（数据+代码混） |
| `trimc.service`（旧）/ `/usr/local/sbin/trimc-start.sh` | WD `/srv/fleet/TriMMC`·读 `/srv/fleet/TriModel/.env` | 现 inactive | 候核是否应退役 |
| `duty-cos.service` | tmux 起 `/home/fleet/.trimmc/duty-runner.sh`（cwd→`/srv/fleet/TriMetaverse`） | — | M |
| 用户单元 `~/.config/systemd/user/trimmc.service`（+`.bak-pre-pull-191744`） | 遗留 | — | 候核（疑遗留，勿误启） |

| 单元（河源） | WD / ExecStart | EnvironmentFile |
|---|---|---|
| `trirmc.service`（8710） | `/srv/fleet/TriRMC` · `node dist/src/index.js` | `/srv/fleet/trimodel-data/api-token.env`（**仓外，是现成的好样板**） |

- **异常事实（须 COO/CTO 知）**：sg 上存在 `pid 1110066`（`/opt/node22/bin/node dist/src/index.js`，12-04 11:23 起，监听 127.0.0.1:8710）的 `cwd=/srv/fleet/TriRMC (deleted)`——工作目录 inode 已被替换（现 `/srv/fleet/TriRMC` mtime 12-09 21:17）。这是「代码仓目录被重建、运行进程还拿着旧 inode」的活例子：该进程下次重启会换到新目录内容。**本节只记事实，不判定其归属（sg 上为何有 8710 的 TriRMC 候 CTO/COO 定性）。**

### C4 · cron job（daemon 内调度）

sg TriMMC 8712（16 job）按 cwd/引用：

| cwd / 引用 | job | 风险 |
|---|---|---|
| cwd=`/srv/fleet/TriCompany` | daily-progress-watcher、cos-decision-audit-0001（payload 另引用 TriCompany 路径：clock-skew-check、orchestrate-tick） | H（部署位若只读/换版本，这些 job 会受影响） |
| cwd=`/srv/fleet/TriMetaverse` | e7a37e66 sg-watchlist-patrol、d684f621 sg-8460-probe、oprec-sync-fade011（git push 面）、dem009-four-readouts | H（TMV 同时是运行位） |
| cwd=`/srv/fleet` + 调脚本 `/srv/fleet/bin/*.sh/.py` | bod-progress-report、hub-watch-snapshot、e15-window-reminder-scan、e14-ARC… | M（`/srv/fleet/bin` 非版本化目录，无来源记录） |
| 调 `TriMMC/dist/src/cli.js`、`TriMMC/docker/.env` | config-sync-apply | H |
| 调 `TriMetaverse/scripts/ops-local/e1-b2-heartbeat-watch.mjs` | e1-b2-8713-heartbeat-watch | M |

河源 TriRMC 8710（7 job）：`weekly-plane-shift`/`rmc-orchestrate-tick`/`tricompany-pull(disabled)`/`dem009-monday-migration-check` 引用 `/srv/fleet/TriCompany`；`e1b2-window-reminder-patrol` cwd=TriMetaverse；`lg099-pre/post-gate` 引用 `/srv/fleet/trirmc-gate`；`rmc-orchestrate-tick` 另引用 `/srv/fleet/dsh`。

### C5 · 系统 crontab（fleet 用户，sg）

9 条：duty-night-patrol / sg-seat-watchdog / bare-fetch-all / worktree-guarded-ff / worktree-reverse-push / notify-poller / duty-urge-patrol×3 / liveness-tick。

- **与部署位直接冲突的一条**：`/home/fleet/worktree-guarded-ff.sh`（每小时 :40）遍历 `/srv/fleet/{TriMetaverse,TriCompany,TriCode,TriModel,TriMLC,TriRLC,TriMMC,TriRMC,…}` 20 个仓，对**工作树自动 `merge --ff-only origin/<当前分支>`**。设计语义=「sg 检出=施工面基底，只认 bare」，**与「部署位只由部署过程按版本更新」相互排斥**。
- 现状实测：TriCompany 现已 detached 钉版本（§七.2），`origin/HEAD` 不存在→脚本里 `rev-list HEAD..origin/HEAD` 报错→`behind=0`→**对 detached 的部署位恰好恒不动作**（偶然安全，非设计保证；若部署位改回分支形则会被自动 ff，部署版本被悄悄推进）。迁移时须显式把部署位排除出该脚本。
- `worktree-reverse-push.sh`（:10）方向相反（工作树→bare），同样要核是否会碰部署位。
- `/home/fleet/bare-fetch-all.sh`（:30）只动 bare，OK。

### C6 · 席会话（tmux）

- 14 席 `m-duty-*` 的 pane cwd 全部=`/srv/fleet/TriMetaverse`；`duty-runner.sh` 也 cd 到该目录。席读取的 `.claude/agents`、`.claude/hooks`、`CLAUDE.md`、各席 prompt 里引用的 `TriCompany/docs/...` 路径都经此。
- 即 **TMV 工作区既是开发工作区、也是 14 席的运行位、又是 3 个 cron job 的 cwd**——最大的「仓=部署位」复合体。

### C7 · 脚本族对 TriCompany 路径的硬编码

`scripts/sync_validator.py`、`scripts/fade/hub-watch-snapshot.sh`（及 `/srv/fleet/bin/hub-watch-snapshot.sh`，第 58 行起遍历 `/srv/fleet/TriMetaverse`、`/srv/fleet/TriCompany`）、`scripts/ops-sg/tricompany-gate-deploy.sh`（部署脚本自身把 `/srv/fleet/TriCompany` 当目标）；`.claude/agents/*.md`、`.claude/compass/*.session.md` 内有路径引用（文档类 L）。

### C8 · 历史部署位

- `/srv/fleet/TriCompany-sgb-deploy`：10-09 22:49 建，是 `TriCompany` 的 **git worktree**（`.git` 文件→`/srv/fleet/TriCompany/.git/worktrees/TriCompany-sgb-deploy`），不含 `scripts/`，**零现役消费者**（systemd/cron/bin/脚本/源码全 grep 无引用，仅出现在历史 transcript）。
- `/srv/fleet/TriCompany-deploy`：12-12 试建已撤。
- 其余并存的非标准目录：`TriOrchKit-build`、`TriLC.quarantine-*`、`TriModel.quarantine-*`、`fade001-evolve-wt-*`、`fade001-loop-runner`、`backup*`——归类候 COO §一 命名规范统一处置。

## §三.3 · 风险聚类（迁移顺序依据）

1. **链式依赖**：C2 symlink 链把 C3 daemon 与 C1 闸件都挂在同一批工作区上；迁移必须按「被依赖在前」排序。
2. **自动同步冲突**：C5 `worktree-guarded-ff` 与部署位语义冲突（现仅偶然安全）。
3. **数据与代码混居**：TriModel（`CARDS_DIR/DATA_DIR`=代码仓）、TriRMC `data/cron/jobs.json`（在仓内）、TriMMC `data/config-cache*`——部署位若换版本/只读，这些**运行态数据必须先分出去**，否则切版本=丢状态或被覆盖。
4. **运行位=开发位**：C6 的 TMV 同时承担开发与 14 席运行。
5. **无来源的运行材料**：`/srv/fleet/bin` 脚本无版本/来源记录，部署位规范无法回答「它从哪个版本来」。

## §三.4 · 迁移步骤（设计稿·候 CEO 批·sg 不施工）

约定：`$DEPLOY` 为 COO §一 将定的部署根（命名/层级以 COO §一 为准，本节只引用占位）；每个模块部署位按「版本目录 + `current` 指针」形态假设（回滚=指针回切）；**每步均「先增后切、可逆、不删旧」**。

**P0 · 前置（只增不改，现役零触）**
- 0.1 冻结盘点基线：本节清单 + 各 daemon 当前 `/proc/<pid>/cwd`、`node_modules` 解析目标做快照入卷。
- 0.2 为每个模块在 `$DEPLOY` 下建空骨架与记录文件；用现有 `tricompany-gate-deploy.sh` 的「定版本·哈希核·只读·记录」模型作为统一部署器雏形（向 COO §二 部署过程规范对齐）。
- 0.3 **先分运行态数据**：把 TriModel `CARDS_DIR/DATA_DIR`、TriRMC `data/`、TriMMC `data/` 的目标位设计到 `/srv/fleet/<模块>-data`（河源已有 `trimodel-data` 先例）；此步先设计、不搬。
- 回滚锚：无（零改动）。

**P1 · hook 闸（风险最低，机制已具备）**
- 1.1 部署位物化（含 `scripts/ops/gate`）；`settings.json` 的 `TRI_COMPANY_ROOT` 改指部署位；14 席热加载验证（今日已证 env 热加载生效、无需重启）。
- 1.2 **删除三 hook 的 repo 相对兜底候选**（`../TriCompany`），env 缺失时改为明确失败而非静默回落到代码仓（须走 TMV 代码改动 + CAO/CTO 评审，不在 sg 改）。
- 1.3 河源：补部署位闸件与 env（先核 §三.2-C1 候核项）。
- 验证：14 席探针（沿用今日 echo 探针）+ 故意移开代码仓闸件的对照实验（今日实验 A/B 形）。
- 回滚锚：`settings.json` 备份（今日已有 `.bak-20261212-gate-deploy-root` 先例）。

**P2 · 包依赖链（最重）**——二选一，候 COO/CTO 定：
- 方案甲 **「按版本 pin 的依赖快照」**：每个消费方在**自己的部署位**内 `node_modules` 物化 file: 依赖（构建期 `npm pack`/`cp -a` 出只读副本，版本号写入记录），不再 symlink 到工作区。优点：与仓彻底解耦；代价：每次依赖变更需重新部署所有消费方。
- 方案乙 **「依赖也走部署位」**：agent-core/trimodel/tricode/orchestration-kit 各自先部署到 `$DEPLOY/<模块>/current`，消费方 `node_modules` symlink 指这些 current。优点：改依赖只部署一处；代价：依赖链的部署顺序/兼容性成为部署规范必答项。
- 无论甲乙：先在**非现役实例**（河源 `dsh` 构建链/试验副本）演练，再动现役；P2 完成前不得进 P3。
- 回滚锚：旧 symlink 指向记录入卷（本节 §三.2-C2 表即基线）；切换前备份各消费方 `node_modules/@tricompany` 等目录项。

**P3 · daemon**
- 3.1 对每个 daemon（trimmc 8712、trimodel-config 3333、trimodel-proxy 3334、河源 trirmc 8710）：新增 drop-in 把 `WorkingDirectory`/`ExecStart` 指向 `$DEPLOY/<模块>/current`，数据/EnvironmentFile 指仓外；**需 root 通道执行 restart**（fleet 无 sudo，见 DEM-028 先例）。
- 3.2 重启窗口择机，一次一个 daemon，窗内三读数（healthz / 关键路由 / cron 计数器）；对 sg 上 `cwd (deleted)` 的 8710 进程先定性再动。
- 回滚锚：旧 unit/drop-in 备份 + 旧 `dist` 备份（`dist.bak-*` 惯例）+ 指针回切。

**P4 · cron job**
- 4.1 job 的 `cwd`：凡调用「运行材料」的改指 `$DEPLOY/<模块>/current`；凡属「对仓做事」的（oprec-sync-fade011 的 git push、dem009-four-readouts 读 TMV）保留指代码仓（这类**本来就该在仓里**）。
- 4.2 `/srv/fleet/bin/*` 纳入部署（有版本、有记录）。
- 注意：PATCH 须全 payload（cron 存储缓存特性，见 D-54），改前读键面。
- 回滚锚：`jobs.json` 备份链（前序已有 `.bak-*` 惯例）。

**P5 · 系统 crontab 与同步脚本**
- 5.1 `worktree-guarded-ff.sh` 与 `worktree-reverse-push.sh` 显式排除 `$DEPLOY` 与历史部署位；仅对「代码仓」生效。
- 5.2 `hub-watch-snapshot` 等遍历脚本区分「仓」与「部署位」两类路径。

**P6 · 席会话位**
- 6.1 评估把 14 席运行位（TMV）从开发工作区拆出：运行位只读部署位，开发仍在工作区。此步牵涉 `.claude` 发布链，**单列为后期议题**，不阻前 5 步。

**P7 · 历史部署位处置（对接 COO §四）**
- `TriCompany-sgb-deploy`：零消费者，可按 COO §四 规则归档/移除（git worktree 需先 `git worktree remove`，勿直接删目录以免残留 `.git/worktrees` 登记）；`quarantine-*`、`fade001-evolve-wt-*` 等并入同规则。

## §三.5 · 不可见面（候件，不在 sg 实测范围）

| 面 | 要盘什么 | 候谁 |
|---|---|---|
| dev 机（`D:\Code\ai` 布局） | 本机 TriRLC 8711/TriMLC 8713 的启动入口与 WorkingDirectory、Windows 计划任务（D-29 无窗直启）、hooks 的 `../TriCompany` 兜底在 dev 机的实际命中面、TriCade 打包链 | 本机席/BOD 直投（跨机路由） |
| TOS / M-SG 部署面（TCOS 8714、TriMMC 迁移后的新位置） | 同 C1–C5 在 TOS 的对应项 | 候 TOS 设计卷 |
| 河源 hook 挂载面 | 河源是否有席会话挂 TMV hooks（C1 候核项） | SDE 可补（需河源席会话清单） |
| `$DEPLOY` 命名/层级 | 本节引用占位，以 COO §一 为准 | COO |

## §三.6 · 本节读数方法与可复核性

- 全部为只读命令：systemd `cat`、`readlink -f`、`ps/ss`、cron API GET、`grep`、`ls`；零写、零重启、零改现役。
- 复核入口：本节每个「实测」断言均可由 `systemctl cat <unit>`、`readlink -f <repo>/node_modules/<pkg>`、`crontab -l`、`curl …/internal/v1/cron/jobs`（token 经 server-side 取、零回显）重现。
- 候核/未实测项已在文中显式标注（河源 hook 挂载面、sg 8710 进程归属、`trimc.service`/用户单元遗留判定）。

—— 小布（SDE·m-duty-sde）· 候 COO 并入合卷 §三 位并联署 · 候 CEO 批
