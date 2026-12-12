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
| **daemon 直接在代码仓里跑** | 现役系统单元 `/etc/systemd/system/trimmc.service`：`WorkingDirectory=/srv/fleet/TriMMC`、`ExecStart=/opt/node22/bin/node dist/src/index.js`、`EnvironmentFile=/etc/trimmc/trimmc.env`（凭据已在仓外）；`systemctl show` 实测 MainPID=3733661，无 drop-in | 代码仓的任何 git 操作（切分支、reset、误删）都直接作用在运行面上 |
| **遗留用户单元并存** | `~/.config/systemd/user/trimmc.service`（`/bin/node` v18、`EnvironmentFile=/srv/fleet/TriMMC/.env`）不是现役起法；COO 初勘把它当成现役 unit，经 SDE 实测勘正（COO 复核：FragmentPath=系统单元、DropInPaths 为空） | 误启会再起一个 8712，与现役冲突——SDE 候件 K-5；迁移时一并清退 |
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

> 本节正文由 SDE 主笔（v1 独立稿 `coo-sde-deploy-location-plan-20261212-sec3-sde.md`·03b307a79 保留；本处为 SDE v2，核对 COO §〇/§四 与对齐注后重编）。盘点时点 2026-12-12T09:08:57Z；sg 机位断言 hostname=iZt4n2ppusbxaxtj2qse7dZ（D-24）；河源经 ssh 只读探测。

**COO/SDE 对齐注（并卷时裁定，正文中的 `$DEPLOY` 等占位按此读）：**

1. **部署根**：`$DEPLOY` = `/srv/deploy`（§一.1）。部署根在 `/srv/fleet` 之外，`worktree-guarded-ff.sh` 一类只遍历代码仓的同步脚本天然不会碰到它；历史部署位在归档前仍在 `/srv/fleet` 下，须按 P5 显式排除。
2. **运行态数据根**：取 `/var/lib/tri/<module>/`（§一.1），**不用** P0.3 草拟的 `/srv/fleet/<模块>-data`。依据：sg 的 `/var/lib/trimc`、河源的 `/var/lib/trirmc`（cron runs 已在此）都是现役先例；数据放进代码仓根目录，会重新混淆「代码仓区」与「运行区」。河源 `trimodel-data` 迁移期保留，建软链兼容。
3. **P2 取方案甲**（依赖快照随消费方自己的 release 物化，即 §一.3 的 `npm ci --install-links`）。理由：方案乙让消费方的 `node_modules` 软链到另一个模块的 `current`，一旦被依赖方切版本，消费方会在**没有经过自己部署**的情况下改变行为，破坏「每个 release 可审计、可单独回滚」（§一.2 第 4 点）。代价（依赖变更须重部署各消费方）是显式的，可以接受。技术面候 CTO 确认。
4. **P7 勘正**：`TriCompany-sgb-deploy` 的 `.git` 文件指向 `/srv/fleet/TriCompany/.git/worktrees/TriCompany-sgb-deploy`，但该元数据**已不存在**（父仓 12-12 重新 init），`git -C` 报 not a git repository——它是孤儿 worktree，`git worktree remove` 无从执行。处置按 §四：冻结 → 确认 → 打包归档 → 删除目录；父仓若残留 worktrees 登记，补一次 `git worktree prune`。

### §三.1 · 总判与对账

**总判**：现役消费面几乎全部直接消费代码仓工作区。daemon 的 `WorkingDirectory`、`node_modules` 里的 file: 依赖（实测全是指向 `/srv/fleet/<仓>` 的符号链接）、hook 闸件、cron job 的 cwd、14 席 tmux 的 cwd，指向的都是同一批工作区。代码仓任何 checkout/reset/误删，在下一次启动或调用时直接打到运行面，D-100 事件只是最先暴露的一条。

**与 §〇 的对账（实测更正，供 COO 校 §〇）**：

1. **K-1 可结（unit 与进程不一致）**：现役 `trimmc.service` 是**系统单元** `/etc/systemd/system/trimmc.service`：`ExecStart=/opt/node22/bin/node dist/src/index.js`、`EnvironmentFile=/etc/trimmc/trimmc.env`（仓外）。现役 pid 3733661 即该单元的 MainPID（`systemctl show` 实测，起于 12-11 21:37），解释器与 unit 一致，不存在「unit 写 v18、进程跑 v22」的不一致。§〇 引用的 `/bin/node` 与 `EnvironmentFile=/srv/fleet/TriMMC/.env` 来自**用户单元** `~/.config/systemd/user/trimmc.service`（另有 `.bak-pre-pull-191744`），那是遗留件，不是现役起法。该遗留单元仍应处置（见 K-5）。
2. **sgb-deploy**：§四 写「非 git」基本成立，补一个事实：目录里有一个 `.git` 指针文件（67 字节，`gitdir: /srv/fleet/TriCompany/.git/worktrees/TriCompany-sgb-deploy`），指向的登记目录**已不存在**（`/srv/fleet/TriCompany/.git/worktrees/` 不存在），是悬空指针。因此无需 `git worktree remove`，归档时直接按普通目录处理即可。
3. **影子 8710**：与 §〇 一致（pid 1110066，12-04 11:23 起，监听 127.0.0.1:8710，`cwd=/srv/fleet/TriRMC (deleted)`；现 `/srv/fleet/TriRMC` 目录 mtime 12-09 21:17，即 inode 已被替换）。归属未定，列 K-7。

### §三.2 · 前置门 G0：自动同步脚本与部署位的关系（COS 要求列为迁移前置门）

fleet 用户 crontab 第 4 条 `40 * * * * /home/fleet/worktree-guarded-ff.sh`：每小时遍历 **硬编码的 20 个 `/srv/fleet/<仓>`**（含 TriCompany、TriMetaverse、TriMMC、TriRMC 等），对工作树自动 `merge --ff-only origin/<当前分支>`。语义是「检出=施工面基底，只认 bare」，与「部署位只由部署过程写入」相互排斥。

- 现状：`/srv/fleet/TriCompany` 现为 detached 钉版本（`rev-parse --abbrev-ref HEAD` 得 `HEAD`），且该仓无 `origin/HEAD`（`rev-parse --verify origin/HEAD` 失败）→ 脚本里 `rev-list HEAD..origin/HEAD` 报错 → `behind=0` → **对它恒不动作**。这是**偶然安全，不是设计保证**：只要有人把它改回分支态，下一个 :40 就会把部署版本悄悄 ff 推进。
- **G0 门条件（迁移任何一项开工前必须成立）**：
  1. 迁移过渡期内 `/srv/fleet/TriCompany` **保持 detached，不得改回分支态**（作为过渡部署位，其保护只靠这一点）；
  2. 终态下部署位是 `/srv/deploy/<module>/`，**不在该脚本的硬编码遍历清单内，天然不被碰**，无需改脚本；但 §二 规范须加一条禁止项：「部署位路径不得落入 `worktree-guarded-ff.sh` / `worktree-reverse-push.sh` 遍历清单所覆盖的路径」；
  3. `/srv/fleet/TriCompany` 在 hook 改指（M-1）完成、恢复为普通代码仓后，自动 ff 重新对它生效——**这是期望行为**，须在恢复动作的步骤里写明，避免有人误以为是故障；
  4. `worktree-reverse-push.sh`（:10，方向相反，工作树→bare）以 `ROOT_DIR=/srv/fleet` 为根遍历树（`$TREES` 的具体清单未读），`/srv/deploy` 结构上不在其根下；它对 detached 过渡部署位的行为未实测，见 K-9。

### §三.3 · 现役消费面清单与逐项迁移（现状实测 → 终态 → 步骤 → 回退 → 施工域）

终态引用 §一.3：hook→`/srv/deploy/tricompany/current`；unit `WorkingDirectory`→`current`；数据→`/var/lib/tri/<module>`；凭据→`~/.config/tri/<module>.env`；file: 依赖构建用 `--install-links`。

**M-1 · hook 三闸（D-47 / D-100 / D-101）与 settings env**

| 项 | 内容 |
|---|---|
| 现状 | `TriMetaverse/.claude/hooks/{d47,d100,d101}-gate-hook.mjs` 各自的 `GATE_REL=['..','TriCompany','scripts','ops','gate',…]`；候选序：`$TRI_COMPANY_ROOT` → repo 根相对 `../TriCompany` → `$CLAUDE_PROJECT_DIR/../TriCompany` → worktree 深度形。sg 用户级 `~/.claude/settings.json` 今日加 `env.TRI_COMPANY_ROOT=/srv/fleet/TriCompany`（过渡形）。`time-gate-hook.mjs` 无外部依赖。 |
| 风险点 | **repo 相对兜底**：env 缺失时静默回落到代码仓，会把「指向部署位」这件事悄悄失效。 |
| 终态 | `TRI_COMPANY_ROOT=/srv/deploy/tricompany/current`；三闸候选序**删去全部 repo 相对形**，env 缺失/闸件缺失 → 明确失败（不静默回落）。 |
| 步骤 | ①部署 tricompany release（含 `scripts/ops/gate`，`tri-deploy.sh` 产出，RELEASE.json 逐件哈希）；②sg `settings.json` 改 `TRI_COMPANY_ROOT` 一个键（先备份，热加载今日已实证）；③14 席探针复验（沿用今日 echo 探针）；④对照实验：临时移开 `/srv/fleet/TriCompany/scripts/ops/gate`，hook 仍 rc=0；⑤删除 repo 相对候选的 hook 代码改动走 TMV 代码变更；⑥恢复 `/srv/fleet/TriCompany` 为普通代码仓（见 §四，受 G0 约束）；⑦河源/dev/TOS 同形补齐（K-8、K-10、K-11）。 |
| 回退 | `settings.json` 备份改回（今日已有 `.bak-20261212-gate-deploy-root` 先例）；hook 代码改动 `git revert`。 |
| 施工域 | hook 改动 = **CTO 设计、BOD 派施工**（与 J1/J2 结论一致）；sg 的 env 改动经 BOD 派；dev 侧同形 TriMLC/TriRLC。 |

**M-2 · 包依赖链（file: 依赖，最重的一项，必须先于 daemon 迁移）**

| 消费方 | file: 依赖 | node_modules 实测解析 |
|---|---|---|
| TriMMC、TriRMC（sg 与河源） | agent-core=`../TriCompany/packages/agent-core`；orchestration-kit=`../TriOrchKit`；tricode=`../TriCode`；trimodel=`../TriModel` | 四条全是符号链接 → `/srv/fleet/<仓>` 工作区 |
| TriRLC、TriMLC | agent-core + tricode + trimodel | 三条符号链接 → 工作区 |
| TriOrchKit | trimodel=`../TriModel`；agent-core=`../TriCompany/packages/agent-core` | 工作区 |
| TriModel、TriPilot | tricode=`../TriCode` | 工作区 |
| `TriCompany/packages/agent-core` 自身 | trimodel=`file:../../../TriModel`（相对三层） | 工作区 |

- 风险：daemon 运行时 `import` 的就是邻居工作区里的源码/dist；邻仓切分支/reset/构建到一半，运行面依赖即变。§七.3 已发现 `agent-core/src/{index,loop}.ts` 本地版与 dev 不同（少 45 行），即「运行面消费的版本」与「仓里的版本」已分叉过一次。
- 终态：构建时 `npm ci --install-links`，依赖以**拷贝**进入 release，运行时不再沿符号链接回邻居工作区。
- 步骤与约束：
  1. **构建需要兄弟布局**：`--install-links` 解析 `file:../X` 时需要 `../X` 存在。构建在**暂存区**按兄弟布局准备（`git archive` 各依赖仓的 bare 同一时刻 sha → `staging/{TriCode,TriModel,TriCompany,TriOrchKit,<目标模块>}`），再 `npm ci --install-links`，产物落 release。DP1 的 CI 已有现成先例（sibling 三仓 checkout + 全 40 位 SHA + 依赖序 TriCode→TriModel→agent-core→目标模块），构建序可直接复用。
  2. **依赖版本入清单**：`RELEASE.json` 记录本次构建用到的每个依赖仓 sha（这样「这个 release 里的 agent-core 是哪个版本」可答）。
  3. **在非现役实例上先演练**（河源构建链/试验副本），再动现役；演练通过前不得进 M-3/M-4/M-7。
  4. 被依赖的仓（TriCode/TriModel/TriOrchKit/agent-core）**不需要各自的运行部署位**，只作构建输入；这与 §一 模块键清单一致（键表里没有 tricode/triorchkit）。
- 回退：切换前保留旧 `node_modules` 依赖项目录与 symlink 指向记录（本节表即基线）；`current` 指回 `previous` 即回到旧 release（旧 release 自带依赖副本）。
- 施工域：各消费模块的施工域（TriMMC/TriRMC/TriMLC/TriRLC），构建脚本入库由 TriMLC 施工席定稿（§五）。

**M-3 · TriMMC daemon（sg 8712）**

| 项 | 内容 |
|---|---|
| 现状 | 系统单元：`User=fleet`、`WorkingDirectory=/srv/fleet/TriMMC`、`EnvironmentFile=/etc/trimmc/trimmc.env`（**仓外 ✓**）、`ExecStart=/opt/node22/bin/node dist/src/index.js`、`Restart=on-failure`。运行态数据：`TRIMC_CONFIG_DIR=/var/lib/trimc`（**仓外 ✓**，cron 账在此）；但 `config-cache.json*`、notify 三文件在仓内（见 M-5）。 |
| 终态 | `WorkingDirectory=/srv/deploy/trimmc/current`；`EnvironmentFile` 指 `~/.config/tri/trimmc.env`（或保持 `/etc/trimmc/trimmc.env`，K 项由 COO 定）；`ExecStart` 保持绝对解释器路径。 |
| 步骤 | 前置：M-2 演练过、M-5 数据已分出。①`tri-deploy.sh trimmc deploy` 产出 release；②新增 systemd drop-in 改 `WorkingDirectory`（不改主 unit 文件）；③root 通道 `daemon-reload` + `restart`（fleet 无 sudo，DEM-028 先例）；④窗内三读数：healthz（含构建身份 sha）、cron 计数器、`/internal/v1` 门；⑤处置遗留用户单元（K-5）。 |
| 回退 | 删 drop-in + `daemon-reload` + `restart`（回到仓内直跑）；`current` 回切 `previous`；旧 `dist` 备份（`dist.bak-*` 惯例）保留至窗后验证完。 |
| 施工域 | TriMMC（sg 宿主）经 BOD 派；restart 走 root 链。 |

**M-4 · TriModel 两服务（sg 3333 config / 3334 proxy）**

| 项 | 内容 |
|---|---|
| 现状 | `WorkingDirectory=/srv/fleet/TriModel`；proxy 的 `EnvironmentFile=/srv/fleet/TriModel/.env`（**凭据在仓内**）；config 服务 `TRIMODEL_CARDS_DIR`、`TRIMODEL_DATA_DIR` 都指 `/srv/fleet/TriModel`（**数据与代码同目录**）。 |
| 终态 | WD→`/srv/deploy/trimodel/current`；凭据→`~/.config/tri/trimodel.env`；`CARDS_DIR/DATA_DIR`→`/var/lib/tri/trimodel/`。河源已有 `/srv/fleet/trimodel-data/api-token.env` 先例（仓外），可参照。 |
| 步骤 | ①设计数据切分清单（哪些是卡片/数据、哪些是代码附带文件）；②停服窗内 `rsync -a` 数据到 `/var/lib/tri/trimodel/` 并校验件数/字节；③凭据文件复制到 `~/.config/tri/trimodel.env`（0600，**值零回显**，D-46）；④drop-in 切 WD 与 env；⑤root restart，读 3333/3334 健康与一次真实转发。 |
| 回退 | 旧目录原样保留（只读观察期内不删）；drop-in 删除即回到旧位。 |
| 施工域 | TriModel/sg 宿主经 BOD 派。 |

**M-5 · 运行态数据在代码仓内（TriMMC 与 TriRMC）**

| 项 | 内容 |
|---|---|
| TriMMC（sg） | `/srv/fleet/TriMMC/notify-mailbox.json`（约 96 KB）、`notify-outbox.json`（约 9.4 MB）、`notify-outbox-ledger.jsonl`（约 4 MB）——**mtime 即当前，daemon 在持续写**；另有 `data/config-cache.json*`（加密缓存及 `.s3-backup-*` 族）。crontab 每分钟的 `notify-poller.sh` **直接读** `/srv/fleet/TriMMC/notify-outbox.json`。 |
| TriRMC（河源） | 仓内有 `data/cron/jobs.json`（cron 存储）、`fade001-runs*`、`round-queue*`、`runs/`、`chain-journal.jsonl`、多份 `dist.bak-*`、以及DP2 打包产物 `trirmc-dist-*.tar.gz/.zip`——运行态数据、备份、产物都混居在工作区（git status 的 untracked 项）。 |
| 终态 | `/var/lib/tri/<module>/`（§一.1）；TriMMC 的 `/var/lib/trimc` 先建软链 `/var/lib/tri/trimmc → /var/lib/trimc`（§一.1 已定）。 |
| 步骤 | ①**先看代码是否支持数据路径可配**（TriMMC 的 notify 路径是否有 env 可覆盖，K-6）；不支持则先有一次 TriMMC/TriRMC 的代码改动（走各模块施工，非 sg 值席）；②停机窗内搬迁：停写（daemon 停）→`rsync -a`→校验件数与字节→改 env/配置→起；③`notify-poller.sh` 与其它读该路径的脚本在同一窗内同步改路径；④旧文件改名保留（`*.moved-<UTC>`），观察期后经 BOD 授权清理，**不直接删**。 |
| 回退 | 旧文件保留，env 改回即回到旧位；搬迁期间 daemon 停机时长最小化（先预同步一轮，窗内只补增量）。 |
| 施工域 | TriMMC / TriRMC 各自宿主，经 BOD 派。 |

**M-6 · cron job 的 cwd 与引用（sg 8712 共 16 个，河源 8710 共 7 个）**

| 类 | job | 处置 |
|---|---|---|
| cwd=`/srv/fleet/TriCompany` | sg：`daily-progress-watcher`、`cos-decision-audit-0001`（`clock-skew-check`、`orchestrate-tick` 的 payload 内也引用 TriCompany 路径）；河源：`dem009-monday-migration-check`，`weekly-plane-shift`/`rmc-orchestrate-tick`/`tricompany-pull(disabled)` 引用 TriCompany | 凡调用「运行材料」的 → 改指 `/srv/deploy/tricompany/current`；`tricompany-pull` 本身是「对仓拉取」，disabled，建议退役（K 项由 COO/COS 定） |
| cwd=`/srv/fleet/TriMetaverse` | sg：`sg-watchlist-patrol`、`sg-8460-probe`、`oprec-sync-fade011`（git push）、`dem009-four-readouts`；河源：`e1b2-window-reminder-patrol` | **对仓做事的保留指代码仓**（`oprec-sync-fade011` 的 git push、`dem009-four-readouts` 写读数落库）；单纯跑脚本的改指部署位 |
| cwd=`/srv/fleet` 调 `/srv/fleet/bin/*` | sg：`bod-progress-report`、`hub-watch-snapshot`、`e15-window-reminder-scan`、`e14…ARCHIVE(disabled)` | 见 M-8（`/srv/fleet/bin` 无来源记录） |
| 调 `TriMMC/dist/src/cli.js`、`TriMMC/docker/.env` | sg：`config-sync-apply` | 改指部署位的 cli.js；`docker/.env` 凭据迁 `~/.config/tri/` |
| 河源另有 | `lg099-pre/post-gate` 引 `/srv/fleet/trirmc-gate`；`rmc-orchestrate-tick` 引 `/srv/fleet/dsh` | 这两处是仓外目录，是否纳入部署位见 K-8 |

- 步骤：先读键面（D-54）→备份 `jobs.json`→**全 payload** PATCH（cron 存储有缓存，直接改文件不生效，且 payload 缺字段会丢 cwd——WP4 先例）→PATCH 后读回键面对表→观察一拍确认 `lastRunStatus=ok`。
- 回退：`jobs.json` 备份回写 + PATCH 旧 payload。
- 施工域：各 daemon 所属域（sg 经 BOD 派，河源 TriRMC 施工席）。

**M-7 · TriRMC daemon（河源 8710）与 sg 影子 8710**

- 河源现役：`trirmc.service`：`WorkingDirectory=/srv/fleet/TriRMC`、`ExecStart=/usr/bin/node dist/src/index.js`、`EnvironmentFile=/srv/fleet/trimodel-data/api-token.env`（**仓外，是现成的好样板**）。终态与 M-3 同形：WD→`/srv/deploy/trirmc/current`，数据→`/var/lib/tri/trirmc/`（`data/cron/jobs.json` 等）。步骤、回退照 M-3，先过 M-2 演练与 M-5 数据分出。
- sg 影子 8710：**事实已列（§三.1 对账 3）**，**不由本节处置**。先定性（K-7：谁起的、是否应存在、是否被谁依赖），定性后再决定是迁到新位还是经授权停止。迁移序里它排在所有 sg daemon 之外，不阻其它项。

**M-8 · `/srv/fleet/bin/*` 与 `/home/fleet/*` 运维脚本**

- 现状：`/srv/fleet/bin/*`（`hub-watch-snapshot.sh`、`bod-progress-snapshot.sh`、`window-reminder-scan-8712.py`、`heartbeat-timeout-observer.py` 等）被 cron job 直接调用；`/home/fleet/*.sh|*.py`（watchdog、bare-fetch-all、worktree-guarded-ff、worktree-reverse-push、notify-poller、duty-urge-patrol、duty-night-patrol、`.fade/os-probes/liveness-tick.sh`）被系统 crontab 调用。**都没有版本/来源记录**，部署规范无法回答「这个脚本来自哪个版本」。
- 终态：能找到入库源的（如 TMV `scripts/` 下对应件）→ 纳入 `tri-deploy.sh` 部署，部署位里留脚本，cron 指向 `current`；没有入库源的 → 先入库（来源登记）再部署；`worktree-*`、`bare-fetch-all` 属「对仓做事」，**保留在 `/home/fleet`**，但按 G0 要求登记其遍历路径。
- 步骤：①逐件确认入库源与版本（K-8）；②建 `scripts` 类 release；③cron 逐条切换；④旧文件保留。回退同 M-6。
- 施工域：TriMLC 施工席（脚本入库）+ 各宿主经 BOD 派。

**M-9 · 14 席会话位（tmux）与 TriMetaverse 工作区**

- 现状：14 席 `m-duty-*` 的 pane cwd 全部 `/srv/fleet/TriMetaverse`；`~/.trimmc/duty-runner.sh` 也 cd 到此；席读取的 `.claude/agents`、`.claude/hooks`、`CLAUDE.md`、`compass/*.session.md` 及 prompt 内的 `TriCompany/docs/...` 路径都经此。**TMV 工作区同时是开发区、14 席运行位、cron job 的 cwd（sg 4 个、河源 1 个）。**
- 判定：这是「仓=部署位」的最大复合体，但改动面牵涉 `.claude` 发布链与席会话重建，**不阻 M-1…M-8**，单列后期议题，终态方案候 CTO/COO（是否存在「TMV 席运行位」的部署位，以及发布拷贝如何进入）。
- 施工域：CTO 设计，BOD 派。

**M-10 · 脚本族与文档里的硬编码路径**

- `scripts/sync_validator.py`、`scripts/fade/hub-watch-snapshot.sh`（及 `/srv/fleet/bin/` 同名副本，第 58 行起遍历 `/srv/fleet/TriMetaverse`、`/srv/fleet/TriCompany`）、`scripts/ops-sg/tricompany-gate-deploy.sh`（COS 原型，把 `/srv/fleet/TriCompany` 当目标）；`.claude/agents/*.md`、`.claude/compass/*.session.md` 里的路径引用（文档类）。
- 处置：遍历类脚本区分「仓路径」与「部署位路径」两类；`tricompany-gate-deploy.sh` 由通用 `tri-deploy.sh` 取代并归档；文档类引用在 §一 定稿后随 `.claude` 发布链一并修正（低风险，不单独施工）。

**M-11 · 历史部署位**

对接 §四。补充读数：`TriCompany-sgb-deploy` 零消费者（systemd/crontab/`/srv/fleet/bin`/脚本/源码 grep 全无引用，仅出现在历史 transcript）；其 `.git` 为悬空指针（见 §三.1 对账 2）。同一目录族里还有非标准目录：`TriOrchKit-build`、`TriLC.quarantine-20260921T163934Z`、`TriModel.quarantine-20260827T184004Z`、`fade001-evolve-wt-*`、`fade001-loop-runner`、`backup*`，归类候 §四 的通用规则（K-4 一并盘）。

### §三.4 · 迁移顺序（P0–P7 阶段与 M 项对应）

阶段编号沿用合卷对齐注与 §五 的引用（P0.3、P2、P5、P7），M 项是 §三.3 的逐项清单。

| 阶段 | 内容 | 对应 M 项 | 说明 |
|---|---|---|---|
| **P0** 前置（只增不改，现役零触） | 0.1 冻结盘点基线（本节清单 + 各 daemon 的 `/proc/<pid>/cwd`、`node_modules` 解析目标快照）；0.2 建 `/srv/deploy`、`/var/lib/tri` 骨架（§一.4，root 链）与 `tri-deploy.sh` 雏形；0.3 数据切分设计，数据根取 `/var/lib/tri/<module>`（见对齐注 2）；0.4 **G0 门条件确认**（§三.2） | G0 | 不改任何现役 |
| **P1** hook 闸 | 独立、风险最低，先行 | M-1 | hook 代码改动 = CTO 设计、BOD 派施工 |
| **P2** 包依赖链 | 取方案甲（对齐注 3）：暂存区兄弟布局 + `npm ci --install-links`，在非现役实例演练 | M-2 | 演练通过前不得进 P3 |
| **P3** daemon 切换 | 每个 daemon 先做数据分出（M-5、M-4 的数据步骤），再切 WD；**一次一个**，root 通道，窗内三读数 | M-3、M-4、M-5、M-7 | 影子 8710（K-7）不在序内，定性后另议 |
| **P4** cron job | 全 payload PATCH，先读键面（D-54） | M-6 | 对仓做事的 job 保留指代码仓 |
| **P5** 系统 crontab 与运维脚本 | 同步类脚本的遍历清单登记；`/srv/fleet/bin` 与 `/home/fleet` 脚本入库纳管；历史部署位（归档前）显式排除出自动同步 | M-8、M-10 | 与 G0 呼应 |
| **P6** 席会话位 | 后期议题，不阻 P1–P5 | M-9 | CTO 设计，BOD 派 |
| **P7** 历史部署位 | 冻结 → 确认 → 归档 → 删目录（对齐注 4），K-2/K-4 读数到位后 | M-11 | 对接 §四 |

依赖链：

```
G0 ─ P1 (M-1 hook，独立先行)
G0 ─ P2 (M-2 构建规范，非现役演练) ─ P3 (数据分出 → daemon 逐个切) ─ P4 (cron) ─ P5 (脚本)
P6、P7 不阻上列
```

- 一次只动一个 daemon；每个切换窗必须有「一个窗内可回退」的证据（`previous` 指针 + 旧目录保留）。
- 数据先于 daemon：先把数据分出去，切换时才不会把状态留在旧目录或被覆盖。

### §三.5 · 本节候件（接 §六 的 K-1…K-4，自 K-5 编）

- **K-5**：遗留用户单元 `~/.config/systemd/user/trimmc.service`（及 `.bak-pre-pull-191744`）是否仍可被启动、是否应移除（实测其 `/bin/node` 与仓内 `.env` 与现役系统单元不同，误启动会产生第二个 8712 实例）；另旧 `trimc.service` / `/usr/local/sbin/trimc-start.sh` 现为 inactive，是否退役。
- **K-6**：TriMMC 的 notify 三文件与 `config-cache` 路径是否有 env 可覆盖（决定 M-5 是否需先改代码）。
- **K-7**：sg 上 pid 1110066（TriRMC，监听 8710，cwd 已删除）的归属与是否应存在（CTO/COO 定性）。
- **K-8**：河源是否有会话挂载 TMV hooks（河源 `~/.claude/settings.json` 无 `TRI_COMPANY_ROOT`，`/srv/fleet/TriCompany/scripts/ops/gate` 不存在）；`/srv/fleet/bin/*`、`/srv/fleet/trirmc-gate`、`/srv/fleet/dsh` 的版本来源与是否纳入部署位。
- **K-9**：`worktree-reverse-push.sh` 对过渡部署位（detached）的行为（它以 `ROOT_DIR=/srv/fleet` 为根遍历树并 `push HEAD:refs/heads/<br>`，`$TREES` 清单未读，对 detached 的行为未实测）。
- **K-10**：dev 机本机 TriRLC 8711 / TriMLC 8713 的启动入口、WorkingDirectory、Windows 计划任务（D-29 无窗直启）、hook `../TriCompany` 兜底在 dev 机的实际命中面、TriCade 打包链。
- **K-11**：TOS / M-SG（TCOS 8714 等）对应 M-1…M-10 的各项。

（§三 修订说明：本节为 SDE v2，核对 §〇 后更正 unit 起法的归属、补 G0 前置门、notify 与河源仓内运行态数据、逐项迁移与回退；编号沿用对齐注引用的 P0–P7。独立稿 `…-sec3-sde.md`（03b307a79）保留为 v1。）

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

- ~~**K-1**~~ **已结**（SDE 实测、COO 复核）：现役起法为系统单元 `/etc/systemd/system/trimmc.service`（node22、仓外 EnvironmentFile、无 drop-in，MainPID=3733661）；`/bin/node` 版本出自遗留用户单元，见 K-5
- **K-2**：TOS / dev 侧有没有读 `/srv/fleet/TriCompany-sgb-deploy` 的消费者
- **K-3**：`/srv/fleet/TriCompany` 中与 dev 不同的 2 个 agent-core 文件，是否有运行面正在依赖
- **K-4**：TOS / dev / R-HY 上的同类历史部署目录清单
- **K-5 … K-11**：SDE 盘点候件，正文见 §三.5（遗留用户单元、notify/config-cache 路径能否 env 覆盖、河源 hook 挂载等），与本表同一口径转 BOD

——COO（m-duty-coo·J8 主办之一）·§一§二§四 起笔 2026-12-12T17:09:16+0800；§三 SDE 主笔并入（03b307a79）；COO+SDE 联署见 §七

---

## §七 · 联署

| 席 | 主笔节 | 联署 |
|---|---|---|
| COO（m-duty-coo） | §〇 §一 §二 §四 §五 §六；§三 对齐注 | 签（并卷 2026-12-12；复核 SDE v2 后确认，含 K-1 结项与 hook `../TriCompany` 兜底删除条） |
| SDE（m-duty-sde） | §三（v2，编号沿用对齐注的 P0–P7；v1=03b307a79） | 签（2026-12-12，现查时刻见提交） |

> 候 CEO 批。COS 统筹回执 BOD。
