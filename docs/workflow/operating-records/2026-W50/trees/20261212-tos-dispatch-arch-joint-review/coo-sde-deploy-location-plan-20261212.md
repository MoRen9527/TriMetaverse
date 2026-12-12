# J8 · 部署位置统一规划：部署位与代码仓分离（COO + SDE 联合主办）

> **候 CEO 批** —— 本卷只做设计。sg 不施工；CEO 批后按域施工（TriMLC / TriRLC / TriRMC，TOS 与 sg 宿主面经 BOD 派）。现役 D-100 hook（`TRI_COMPANY_ROOT=/srv/fleet/TriCompany`，14/14 零报错）在迁移前保持原样，不在其上再施工。

- 令源：BOD ntf-mxk6vwj8bbnjtr（CEO 直令·撤回「/srv/fleet/TriCompany 即部署位」）；任务书 §七（58e290b3d）
- 分工：§一 目录分离方案、§二 部署过程规范、§四 历史部署位处理 = COO 主笔；§三 现役消费面盘点与迁移步骤 = SDE 主笔；COS 统筹
- 起卷：m-duty-coo，2026-12-12T17:09:16+0800（现查原值）
- 输入：COS 根因卷 `cos-d100-gate-hook-failure-rootcause-20261212.md` §七（7.1 纪律三推论保留）；COS 脚本 `TriMetaverse/scripts/ops-sg/tricompany-gate-deploy.sh`（作输入，非定稿）；sg 只读实勘（读数时刻 2026-12-12T09:05–09:08Z）

---

## §〇 · 现状与问题（sg 实勘）

| 现象 | 读数 | 问题 |
|---|---|---|
| **daemon 直接在代码仓里跑** | `trimmc.service`：`WorkingDirectory=/srv/fleet/TriMMC`、`ExecStart=… dist/src/index.js`、`EnvironmentFile=/srv/fleet/TriMMC/.env` | 代码仓的任何 git 操作（切分支、reset、误删）都直接作用在运行面上；凭据文件和代码混在同一目录 |
| **unit 与实际进程不一致** | unit 写的是 `/bin/node`（v18），在跑的进程是 `/opt/node22/bin/node`（pid 3733661） | 说明有未入档的 drop-in 或手工起法，无法从 unit 复原现役起法——**候件 K-1** |
| **hook 读代码仓** | D-100/D-101/D-47 三闸经 `TRI_COMPANY_ROOT=/srv/fleet/TriCompany` 取闸件 | 12-11 19:56 代码仓被清空时三闸全部「闸身不可达」——这正是本题起因 |
| **file: 依赖指向邻仓** | TriRMC `package.json`：`file:../TriCompany/packages/agent-core` | npm 对 file: 缺省建**符号链接**，运行时实际执行的是邻居代码仓里的源码 |
| **运行态数据位置不统一** | TriMMC cron 账在 `/var/lib/trimc/`（正确）；但 notify 的 outbox / mailbox / ledger 在 `/srv/fleet/TriMMC/` 仓内 | 数据和代码混放，备份与回滚无法分开处理 |
| **影子进程** | sg 本机 8710：TriRMC，cwd=`/srv/fleet/TriRMC (deleted)`，已运行 8.2 天 | 目录被替换后旧进程仍跑旧代码，healthz 却报正常——「代码仓即运行位」的直接后果（J2 O6） |

**根本问题**：现在没有「部署」这一步。代码仓、运行位、数据位、配置位是同一个目录，所以「改代码」和「上线」分不开，也没有版本、记录和回滚点。

---

## §一 · 部署位与代码仓的目录分离方案（COO）

### 1.1 四个面，四个根，互不嵌套

| 面 | 用途 | Linux（sg / R-HY / TOS） | Windows（dev） | 谁能写 |
|---|---|---|---|---|
| **代码仓** | 开发、提交、推送 | `/srv/fleet/<Module>/`（现状不变） | `D:\Code\ai\<Module>\`（现状不变） | 开发者 / 施工席 |
| **部署位** | 运行面消费的、定版本的只读产物 | `/srv/deploy/<module>/` | `%LOCALAPPDATA%\TriDeploy\<module>\` | **只有部署脚本** |
| **运行态数据** | 账本、队列、信箱、cron 存储、会话档 | `/var/lib/tri/<module>/` | `%LOCALAPPDATA%\tri\<module>\data\` | 运行中的 daemon |
| **配置与凭据** | env 文件、token（0600） | `~/.config/tri/<module>.env` | `%APPDATA%\tri\<module>.env`（或 HKCU 用户级 env，现役 TriRLC 口径） | 运维（经 BOD） |

- **四个根不得互相嵌套**：部署位不放进代码仓目录；数据和凭据不放进部署位，也不放进代码仓。
- **模块键统一小写**：`tricompany`、`trimmc`、`trirmc`、`trimlc`、`trirlc`、`trimodel`；TOS 的运行态单独用 `tos`（TOS 的代码随 `tricompany` 发布，运行态数据在 `/var/lib/tri/tos/`）。
- **历史目录名保持兼容**：`/var/lib/trimc` 已在用。迁移期间建 `/var/lib/tri/trimmc → /var/lib/trimc` 软链，不搬数据，后续窗口再归一。

### 1.2 部署位内部结构（每个模块相同）

```
/srv/deploy/<module>/
├── releases/
│   ├── 20261212T090500Z-8171a71/   ← 一次部署=一个目录，建好后只读（a-w）
│   │   ├── RELEASE.json            ← 版本清单：sha、ref、构建时刻、执行人、关键文件哈希
│   │   └── …（git archive 导出内容 + 构建产物；不含 .git）
│   └── 20261210T…-745b999/
├── current  -> releases/20261212T090500Z-8171a71   ← 运行面只认这个路径
├── previous -> releases/20261210T…-745b999          ← 一键回滚目标
└── .deploy/
    └── deploy.log                  ← JSONL，只追加
```

为什么选「不可变 release 目录 + 原子切换软链」，而不是在部署位里做 git checkout：

1. **不会读到半新半旧的文件**：checkout 是逐个文件改写，hook 或 daemon 恰好在这时读取，就会读到混合版本；软链切换是一次原子操作（`mv -T`）。
2. **部署位里没有 .git**：内容用 `git archive` 导出，部署位不会「长回」一个代码仓，界线由结构保证，而不是靠纪律。
3. **回滚是 O(1)**：把 `current` 指回 `previous` 即可，不依赖网络，也不需要重新拉 bare。
4. **每个版本可以审计**：`RELEASE.json` 回答「这个文件来自哪个 commit、哪次部署」——即根因卷 7.1 推论 1。

### 1.3 运行面怎么指向部署位（迁移后的终态）

| 消费者 | 终态指向 |
|---|---|
| D-100 / D-101 / D-47 hook | `TRI_COMPANY_ROOT=/srv/deploy/tricompany/current`（sg 用户级 settings 只改这一个键，热加载已实证） |
| daemon（systemd unit） | `WorkingDirectory=/srv/deploy/<module>/current`；`EnvironmentFile=~/.config/tri/<module>.env`；数据目录 env 指 `/var/lib/tri/<module>/`；`ExecStart` 写死解释器绝对路径（如 `/opt/node22/bin/node`） |
| file: 依赖 | 构建时用 `npm ci --install-links`（拷贝而不是链接），release 里自带依赖副本；运行时不再沿符号链接回到邻居代码仓 |
| cron 任务 | `cwd` 指 `current`；需要读写的数据通过数据目录 env 传入 |

### 1.4 一次性前置（需要 root，经 BOD root 链）

`/srv` 归 root 所有，fleet 没有 sudo。参照 `/srv/git`、`/var/lib/trimc` 的先例（root 建目录后 chown 给 fleet），各 Linux 宿主一次性执行：

```
mkdir -p /srv/deploy /var/lib/tri && chown fleet:fleet /srv/deploy /var/lib/tri
```

此后部署全程用 fleet 身份，不再需要 root（daemon 重启仍按各域现行流程）。dev 用 `%LOCALAPPDATA%`，不需要提权。

---

## §二 · 部署过程规范（COO）

### 2.1 链路

```
dev 代码仓 ──push──▶ bare /srv/git/<Module>.git ──(部署脚本)──▶ /srv/deploy/<module>/releases/<id> ──原子切换──▶ current
```

部署只从 **bare** 取材料，不从任何代码仓工作区取。代码仓里没推送的改动，在部署之前到不了运行面（COS 根因卷 7.4 实验 B 已验证这一性质，本方案把它变成结构保证）。

### 2.2 九步（通用脚本 `tri-deploy.sh <module> deploy|rollback|status|prune`；COS 脚本为原型）

| 步 | 动作 | 失败处理 |
|---|---|---|
| 1 定版本 | 把 ref 解析成 bare 中的完整 sha；记录里只写 sha，**禁止用浮动 ref 作为部署结果** | ref 不存在 → 中止 |
| 2 导出 | `git --git-dir=/srv/git/<Module>.git archive <sha> \| tar -x -C releases/<UTC>-<sha7>/` | 目录已存在 → 中止（不覆盖） |
| 3 构建（按需） | 在新 release 目录内构建（daemon：`npm ci --install-links` + `tsc`）；纯文件型（如闸件）跳过 | 构建失败 → 删除这个未启用的 release，`current` 不动 |
| 4 写清单 | 生成 `RELEASE.json`：sha、ref、构建时刻、执行人@主机、关键文件 sha256（闸件逐件，dist 入口） | — |
| 5 校验 | 关键文件哈希与 bare 对象逐件比对（沿用 COS 脚本 `verify_gates` 的逻辑）；daemon 加入口语法检查 | 不符 → 中止，`current` 不动 |
| 6 封存 | release 目录 `chmod -R a-w` | — |
| 7 切换 | `previous` 指向旧的 current；`ln -sfn releases/<id> current.tmp && mv -T current.tmp current` | — |
| 8 生效 | hook 类：下一次调用即生效（路径不变）；daemon 类：按各域 restart discipline 重启（pid 验对 + healthz 留痕），healthz 报新 sha（对应 J2 O2 的构建身份） | healthz 不通 → 自动执行回滚（见 2.3） |
| 9 记录 | `deploy.log` 追加一行：`{at, action, module, sha, ref, release, prev_release, by, host, verify}`；同时原生 SendMessage 告知 COS | — |

### 2.3 回滚、保留、禁止事项

- **回滚**：`rollback` 把 `current` 指回 `previous`（或指定任一保留的 release），按步 8 生效，按步 9 记 `action=rollback`。不访问网络，不重新构建。
- **保留**：每个模块保留最近 5 个 release；更旧的由 `prune` 清理并记录。**禁止手工 rm**（根因卷 7.1 推论 2）。
- **禁止事项**：
  1. 不在部署位里改文件、跑 git
  2. 不用代码仓路径作为任何运行面的输入
  3. 不把数据或凭据写进 release 目录
  4. 不跳过步 5 校验做「热修」
  5. 自动同步脚本（`worktree-guarded-ff.sh`、`worktree-reverse-push.sh` 等）只作用于代码仓；部署位与归档前的历史部署位须在脚本中显式排除（SDE §三 C5 实测：现仅因部署位 detached 而偶然安全）
- **权限**：只有部署脚本写 `/srv/deploy`；脚本由各域施工席执行（sg 宿主由 BOD 派，sg 值席不执行）。

---

## §三 · 现役消费面迁移清单与迁移步骤（SDE 主笔）

> 本节正文由 SDE 主笔（独立稿 `coo-sde-deploy-location-plan-20261212-sec3-sde.md`·03b307a79，原样并入，标题降一级）。盘点时点 2026-12-12T09:08:57Z；sg 机位断言 hostname=iZt4n2ppusbxaxtj2qse7dZ（D-24）；河源经 ssh 只读探测。

**COO/SDE 对齐注（并卷时裁定，正文中的 `$DEPLOY` 等占位按此读）：**

1. **部署根**：`$DEPLOY` = `/srv/deploy`（§一.1）。部署根在 `/srv/fleet` 之外，`worktree-guarded-ff.sh` 一类只遍历代码仓的同步脚本天然不会碰到它；历史部署位在归档前仍在 `/srv/fleet` 下，须按 P5 显式排除。
2. **运行态数据根**：取 `/var/lib/tri/<module>/`（§一.1），**不用** P0.3 草拟的 `/srv/fleet/<模块>-data`。依据：sg 的 `/var/lib/trimc`、河源的 `/var/lib/trirmc`（cron runs 已在此）都是现役先例；数据放进代码仓根目录，会重新混淆「代码仓区」与「运行区」。河源 `trimodel-data` 迁移期保留，建软链兼容。
3. **P2 取方案甲**（依赖快照随消费方自己的 release 物化，即 §一.3 的 `npm ci --install-links`）。理由：方案乙让消费方的 `node_modules` 软链到另一个模块的 `current`，一旦被依赖方切版本，消费方会在**没有经过自己部署**的情况下改变行为，破坏「每个 release 可审计、可单独回滚」（§一.2 第 4 点）。代价（依赖变更须重部署各消费方）是显式的，可以接受。技术面候 CTO 确认。
4. **P7 勘正**：`TriCompany-sgb-deploy` 的 `.git` 文件指向 `/srv/fleet/TriCompany/.git/worktrees/TriCompany-sgb-deploy`，但该元数据**已不存在**（父仓 12-12 重新 init），`git -C` 报 not a git repository——它是孤儿 worktree，`git worktree remove` 无从执行。处置按 §四：冻结 → 确认 → 打包归档 → 删除目录；父仓若残留 worktrees 登记，补一次 `git worktree prune`。

### §三.1 · 总判

**现役消费面几乎全部直接消费代码仓工作区**（`/srv/fleet/<模块>`）：daemon 的 WorkingDirectory、node_modules 的 file: 依赖（实测全是指向工作区的 symlink）、hook 闸件、cron job 的 cwd、席会话 cwd。代码仓任何 checkout/reset/误删，都会在下一次启动/调用时直接影响运行面——D-100 事件只是其中最先暴露的一条。

### §三.2 · 现役消费面清单（实测）

图例：风险 H=仓变动会直接打到运行面 / M=启动时才受影响 / L=仅读文档类

#### C1 · hook 闸件（席会话入口）

| 消费者 | 消费的材料 | 当前路径形 | 风险 |
|---|---|---|---|
| `TriMetaverse/.claude/hooks/d47-gate-hook.mjs` | `TriCompany/scripts/ops/gate/d47-timestamp-gate.mjs` | 候选序：`$TRI_COMPANY_ROOT`→repo 根起推 `../TriCompany`→`$CLAUDE_PROJECT_DIR/../TriCompany`→worktree 深度形 | H→已缓解（见下） |
| `d100-gate-hook.mjs` / `d101-gate-hook.mjs` | `…/gate/d100-tool-entry-gate.mjs` / `d101-denied-retry-gate.mjs` | 同上（GATE_REL=`['..','TriCompany','scripts','ops','gate',…]`） | 同上 |
| `time-gate-hook.mjs` | 无外部依赖（仅 node:fs） | — | 无 |
| sg 用户级 `~/.claude/settings.json` | `env.TRI_COMPANY_ROOT=/srv/fleet/TriCompany`（今日 12-12 加） | 过渡形，指向代码仓同名目录 | M（本身是过渡） |

- 事实：三闸的**回落候选序已含 repo 相对形**（`../TriCompany`），即「代码仓相对路径」是设计内的兜底——这正是把部署位问题藏起来的那一层；迁移时必须把兜底也改掉，否则 env 缺失时会静默回落到代码仓。
- **河源面**：`~/.claude/settings.json` 无 `TRI_COMPANY_ROOT`（grep 计数 0）；`/srv/fleet/TriCompany/scripts/ops/gate` **不存在**。若河源有席会话挂载同形 hook，则会走 fail-open/闸正身不可达——**候核：河源是否有挂 TMV hooks 的会话（本节未实测 hook 挂载面）**。
- 被代码仓依赖的另一半：`TriMetaverse/.claude/hooks` 自身在 TMV 工作区，TMV 工作区同时是 14 席 tmux 的 cwd（见 C6）。

#### C2 · 包依赖链（file: 依赖，全部是活 symlink）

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

#### C3 · daemon / systemd 单元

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

#### C4 · cron job（daemon 内调度）

sg TriMMC 8712（16 job）按 cwd/引用：

| cwd / 引用 | job | 风险 |
|---|---|---|
| cwd=`/srv/fleet/TriCompany` | daily-progress-watcher、cos-decision-audit-0001（payload 另引用 TriCompany 路径：clock-skew-check、orchestrate-tick） | H（部署位若只读/换版本，这些 job 会受影响） |
| cwd=`/srv/fleet/TriMetaverse` | e7a37e66 sg-watchlist-patrol、d684f621 sg-8460-probe、oprec-sync-fade011（git push 面）、dem009-four-readouts | H（TMV 同时是运行位） |
| cwd=`/srv/fleet` + 调脚本 `/srv/fleet/bin/*.sh/.py` | bod-progress-report、hub-watch-snapshot、e15-window-reminder-scan、e14-ARC… | M（`/srv/fleet/bin` 非版本化目录，无来源记录） |
| 调 `TriMMC/dist/src/cli.js`、`TriMMC/docker/.env` | config-sync-apply | H |
| 调 `TriMetaverse/scripts/ops-local/e1-b2-heartbeat-watch.mjs` | e1-b2-8713-heartbeat-watch | M |

河源 TriRMC 8710（7 job）：`weekly-plane-shift`/`rmc-orchestrate-tick`/`tricompany-pull(disabled)`/`dem009-monday-migration-check` 引用 `/srv/fleet/TriCompany`；`e1b2-window-reminder-patrol` cwd=TriMetaverse；`lg099-pre/post-gate` 引用 `/srv/fleet/trirmc-gate`；`rmc-orchestrate-tick` 另引用 `/srv/fleet/dsh`。

#### C5 · 系统 crontab（fleet 用户，sg）

9 条：duty-night-patrol / sg-seat-watchdog / bare-fetch-all / worktree-guarded-ff / worktree-reverse-push / notify-poller / duty-urge-patrol×3 / liveness-tick。

- **与部署位直接冲突的一条**：`/home/fleet/worktree-guarded-ff.sh`（每小时 :40）遍历 `/srv/fleet/{TriMetaverse,TriCompany,TriCode,TriModel,TriMLC,TriRLC,TriMMC,TriRMC,…}` 20 个仓，对**工作树自动 `merge --ff-only origin/<当前分支>`**。设计语义=「sg 检出=施工面基底，只认 bare」，**与「部署位只由部署过程按版本更新」相互排斥**。
- 现状实测：TriCompany 现已 detached 钉版本（§七.2），`origin/HEAD` 不存在→脚本里 `rev-list HEAD..origin/HEAD` 报错→`behind=0`→**对 detached 的部署位恰好恒不动作**（偶然安全，非设计保证；若部署位改回分支形则会被自动 ff，部署版本被悄悄推进）。迁移时须显式把部署位排除出该脚本。
- `worktree-reverse-push.sh`（:10）方向相反（工作树→bare），同样要核是否会碰部署位。
- `/home/fleet/bare-fetch-all.sh`（:30）只动 bare，OK。

#### C6 · 席会话（tmux）

- 14 席 `m-duty-*` 的 pane cwd 全部=`/srv/fleet/TriMetaverse`；`duty-runner.sh` 也 cd 到该目录。席读取的 `.claude/agents`、`.claude/hooks`、`CLAUDE.md`、各席 prompt 里引用的 `TriCompany/docs/...` 路径都经此。
- 即 **TMV 工作区既是开发工作区、也是 14 席的运行位、又是 3 个 cron job 的 cwd**——最大的「仓=部署位」复合体。

#### C7 · 脚本族对 TriCompany 路径的硬编码

`scripts/sync_validator.py`、`scripts/fade/hub-watch-snapshot.sh`（及 `/srv/fleet/bin/hub-watch-snapshot.sh`，第 58 行起遍历 `/srv/fleet/TriMetaverse`、`/srv/fleet/TriCompany`）、`scripts/ops-sg/tricompany-gate-deploy.sh`（部署脚本自身把 `/srv/fleet/TriCompany` 当目标）；`.claude/agents/*.md`、`.claude/compass/*.session.md` 内有路径引用（文档类 L）。

#### C8 · 历史部署位

- `/srv/fleet/TriCompany-sgb-deploy`：10-09 22:49 建，是 `TriCompany` 的 **git worktree**（`.git` 文件→`/srv/fleet/TriCompany/.git/worktrees/TriCompany-sgb-deploy`），不含 `scripts/`，**零现役消费者**（systemd/cron/bin/脚本/源码全 grep 无引用，仅出现在历史 transcript）。
- `/srv/fleet/TriCompany-deploy`：12-12 试建已撤。
- 其余并存的非标准目录：`TriOrchKit-build`、`TriLC.quarantine-*`、`TriModel.quarantine-*`、`fade001-evolve-wt-*`、`fade001-loop-runner`、`backup*`——归类候 COO §一 命名规范统一处置。

### §三.3 · 风险聚类（迁移顺序依据）

1. **链式依赖**：C2 symlink 链把 C3 daemon 与 C1 闸件都挂在同一批工作区上；迁移必须按「被依赖在前」排序。
2. **自动同步冲突**：C5 `worktree-guarded-ff` 与部署位语义冲突（现仅偶然安全）。
3. **数据与代码混居**：TriModel（`CARDS_DIR/DATA_DIR`=代码仓）、TriRMC `data/cron/jobs.json`（在仓内）、TriMMC `data/config-cache*`——部署位若换版本/只读，这些**运行态数据必须先分出去**，否则切版本=丢状态或被覆盖。
4. **运行位=开发位**：C6 的 TMV 同时承担开发与 14 席运行。
5. **无来源的运行材料**：`/srv/fleet/bin` 脚本无版本/来源记录，部署位规范无法回答「它从哪个版本来」。

### §三.4 · 迁移步骤（设计稿·候 CEO 批·sg 不施工）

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

### §三.5 · 不可见面（候件，不在 sg 实测范围）

| 面 | 要盘什么 | 候谁 |
|---|---|---|
| dev 机（`D:\Code\ai` 布局） | 本机 TriRLC 8711/TriMLC 8713 的启动入口与 WorkingDirectory、Windows 计划任务（D-29 无窗直启）、hooks 的 `../TriCompany` 兜底在 dev 机的实际命中面、TriCade 打包链 | 本机席/BOD 直投（跨机路由） |
| TOS / M-SG 部署面（TCOS 8714、TriMMC 迁移后的新位置） | 同 C1–C5 在 TOS 的对应项 | 候 TOS 设计卷 |
| 河源 hook 挂载面 | 河源是否有席会话挂 TMV hooks（C1 候核项） | SDE 可补（需河源席会话清单） |
| `$DEPLOY` 命名/层级 | 本节引用占位，以 COO §一 为准 | COO |

### §三.6 · 本节读数方法与可复核性

- 全部为只读命令：systemd `cat`、`readlink -f`、`ps/ss`、cron API GET、`grep`、`ls`；零写、零重启、零改现役。
- 复核入口：本节每个「实测」断言均可由 `systemctl cat <unit>`、`readlink -f <repo>/node_modules/<pkg>`、`crontab -l`、`curl …/internal/v1/cron/jobs`（token 经 server-side 取、零回显）重现。
- 候核/未实测项已在文中显式标注（河源 hook 挂载面、sg 8710 进程归属、`trimc.service`/用户单元遗留判定）。

—— 小布（SDE·m-duty-sde）· 候 COO 并入合卷 §三 位并联署 · 候 CEO 批

---

## §四 · 与历史部署位的关系处理（COO）

| 目录 | 实勘 | 处理 |
|---|---|---|
| **`/srv/fleet/TriCompany-sgb-deploy`** | **孤儿 git worktree**（`.git` 指向的父仓 worktrees 元数据已不存在，git 认不出；COO 初勘误记为「非 git」，经 SDE 实测勘正）、50MB、最后修改 2026-10-09 22:49；内容是 TriCompany 全仓形，附 `stdout.json` / `stderr.txt`；README 自述是研发仓。**sg 可见面零消费者**：crontab、`~/.claude/settings.json`、systemd user unit、TriMMC cron jobs、TriMetaverse scripts 与 hooks 中 grep 全部为 0 | **冻结 → 确认 → 归档**：①立即只读（`chmod -R a-w`），防止被误当作部署位继续使用；②候件 K-2 确认 TOS / dev 侧没有消费者；③确认后打包到 `/srv/fleet/backup/`，保留 30 天后删除（经 BOD 授权）。**不复用为新部署位**：没有 sha、来源不可证，也不符合 §一 的命名 |
| **`/srv/fleet/TriCompany-deploy`** | COS 今日按前一版令试建（2 次部署 + 1 次回滚演练），已撤除，目录已不存在（实勘确认） | 无需处理。它的演练记录已并入 `/srv/fleet/TriCompany/.deploy/deploy.log`，迁移时整份搬到 `/srv/deploy/tricompany/.deploy/` 作为历史 |
| **`/srv/fleet/TriCompany`**（当前被 hook 当作部署位用） | detached 在 8171a71；`scripts/ops/gate/` 被设为只读；仓内有 `.deploy/deploy.log`；有 2 个文件与 dev 不同（`packages/agent-core/src/index.ts`、`loop.ts`，本地版少 45 行） | 迁移后**恢复为普通代码仓**：①hook 改指 `/srv/deploy/tricompany/current`，14 席复验通过后，再恢复闸件目录写权限；②`.deploy/` 搬出仓外；③那 2 个文件**不得直接 reset**，先由 CTO / BOD 定性——候件 K-3：是否有运行面（如 TriRMC 的 file: 依赖）正依赖这个旧版本 |
| **其余非标准目录**（SDE C8：`TriOrchKit-build`、`*.quarantine-*`、`fade001-evolve-wt-*`、`fade001-loop-runner`、`backup*`） | sg 可见 | 按用途归类：①临时 worktree 属代码仓区，可留在 `/srv/fleet`，命名统一为 `<Module>.wt-<用途>`；②隔离件并入已有的 `/srv/fleet/.quarantine/`；③构建目录（`TriOrchKit-build`）在消费方改为「release 内构建」（§二 步 3）后退役；④备份统一并入 `/srv/fleet/backup/`。逐项先确认无现役消费者再动 |
| **`/srv/fleet/TriDeployment`** | 模块代码仓（历史 TriDeployment 模块），不是部署位 | 不动。新方案的根是 `/srv/deploy`，与它不冲突 |
| **TOS / dev / R-HY 上的同类历史位** | sg 不可见 | 候件 K-4：盘点各宿主上 `*-deploy`、`*-sgb-*` 一类目录，按本节同一规则（冻结 → 确认 → 归档）处理 |

**通用规则**：凡是没有 sha 记录、来源不可证的历史部署目录，一律不复用、只归档；新部署位只经 §二 脚本产生。

---

## §五 · 实施归属（sg 只做设计；CEO 批后按域施工）

| 项 | 施工域 |
|---|---|
| §一.4 一次性 root 置备（`/srv/deploy`、`/var/lib/tri`） | 各 Linux 宿主经 BOD root 链：sg（TriMMC 宿主）、R-HY（TriRMC）、TOS 宿主 |
| §二 通用部署脚本 `tri-deploy.sh` | 以 COS 原型为底，由 **TriMLC** 施工席定稿入库（TriMetaverse `scripts/ops/`），各域复用 |
| tricompany 部署位（hook 闸件）迁移 | **sg 宿主面**经 BOD 派（sg 值席不施工）；dev 侧同形由 **TriMLC / TriRLC** 施工 |
| trimmc 部署位与 unit 改指 | **TriMMC**（sg 宿主）经 BOD 派 |
| trirmc 部署位与 file: 依赖改 `--install-links` | **TriRMC**（R-HY） |
| trimlc / trirlc 部署位（Windows 布局） | **TriMLC** / **TriRLC**（dev） |
| TOS 部署位与运行态目录 | **TOS 面**经 BOD 派 |
| §四 历史目录冻结与归档 | sg 宿主面经 BOD 派；K-2/K-4 读数到位后执行 |
| §三 各迁移项 | 见 §三.4 P0–P7（每步施工域与 root 通道需求在步内标注）；P3 daemon 重启须经 BOD root 链 |

---

## §六 · 候件（sg 不可见，经 COS 转 BOD 取读数，不推断补值）

- **K-1**：`trimmc.service` 的现役起法——unit 写 `/bin/node`，进程却是 `/opt/node22/bin/node`，是否存在未入档的 drop-in（本 shell 无用户 dbus，`systemctl --user cat` 读不到）
- **K-2**：TOS / dev 侧有没有读 `/srv/fleet/TriCompany-sgb-deploy` 的消费者
- **K-3**：`/srv/fleet/TriCompany` 中与 dev 不同的 2 个 agent-core 文件，是否有运行面正在依赖
- **K-4**：TOS / dev / R-HY 上的同类历史部署目录清单

——COO（m-duty-coo·J8 主办之一）·§一§二§四 起笔 2026-12-12T17:09:16+0800；§三 SDE 主笔并入（03b307a79）；COO+SDE 联署见 §七

---

## §七 · 联署

| 席 | 主笔节 | 联署 |
|---|---|---|
| COO（m-duty-coo） | §〇 §一 §二 §四 §五 §六；§三 对齐注 | 签（并卷 2026-12-12） |
| SDE（m-duty-sde） | §三（03b307a79） | 候确认 |

> 候 CEO 批。COS 统筹回执 BOD。
