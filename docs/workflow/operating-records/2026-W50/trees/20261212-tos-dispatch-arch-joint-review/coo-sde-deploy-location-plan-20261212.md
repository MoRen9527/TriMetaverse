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
- **权限**：只有部署脚本写 `/srv/deploy`；脚本由各域施工席执行（sg 宿主由 BOD 派，sg 值席不执行）。

---

## §三 · 现役消费面迁移清单与迁移步骤（SDE 主笔）

> 〔SDE 位〕四域 + TOS 中所有直接读代码仓的点位全盘点（COS 初勘：三闸 GATE_REL、TriRMC `file:` agent-core、cron `cos-decision-audit-0001` 的 cwd、TriMMC 等 file: 依赖链；COO 附：trimmc.service 仓内直跑与 .env、notify 三文件在仓内、§〇 各项），逐项给迁移步骤和回退。sg 可见面实测，不可见面标候件。

---

## §四 · 与历史部署位的关系处理（COO）

| 目录 | 实勘 | 处理 |
|---|---|---|
| **`/srv/fleet/TriCompany-sgb-deploy`** | 非 git、50MB、最后修改 2026-10-09 22:49；内容是 TriCompany 全仓形，附 `stdout.json` / `stderr.txt`；README 自述是研发仓。**sg 可见面零消费者**：crontab、`~/.claude/settings.json`、systemd user unit、TriMMC cron jobs、TriMetaverse scripts 与 hooks 中 grep 全部为 0 | **冻结 → 确认 → 归档**：①立即只读（`chmod -R a-w`），防止被误当作部署位继续使用；②候件 K-2 确认 TOS / dev 侧没有消费者；③确认后打包到 `/srv/fleet/backup/`，保留 30 天后删除（经 BOD 授权）。**不复用为新部署位**：没有 sha、来源不可证，也不符合 §一 的命名 |
| **`/srv/fleet/TriCompany-deploy`** | COS 今日按前一版令试建（2 次部署 + 1 次回滚演练），已撤除，目录已不存在（实勘确认） | 无需处理。它的演练记录已并入 `/srv/fleet/TriCompany/.deploy/deploy.log`，迁移时整份搬到 `/srv/deploy/tricompany/.deploy/` 作为历史 |
| **`/srv/fleet/TriCompany`**（当前被 hook 当作部署位用） | detached 在 8171a71；`scripts/ops/gate/` 被设为只读；仓内有 `.deploy/deploy.log`；有 2 个文件与 dev 不同（`packages/agent-core/src/index.ts`、`loop.ts`，本地版少 45 行） | 迁移后**恢复为普通代码仓**：①hook 改指 `/srv/deploy/tricompany/current`，14 席复验通过后，再恢复闸件目录写权限；②`.deploy/` 搬出仓外；③那 2 个文件**不得直接 reset**，先由 CTO / BOD 定性——候件 K-3：是否有运行面（如 TriRMC 的 file: 依赖）正依赖这个旧版本 |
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
| §三 各迁移项 | 〔SDE 位填〕 |

---

## §六 · 候件（sg 不可见，经 COS 转 BOD 取读数，不推断补值）

- **K-1**：`trimmc.service` 的现役起法——unit 写 `/bin/node`，进程却是 `/opt/node22/bin/node`，是否存在未入档的 drop-in（本 shell 无用户 dbus，`systemctl --user cat` 读不到）
- **K-2**：TOS / dev 侧有没有读 `/srv/fleet/TriCompany-sgb-deploy` 的消费者
- **K-3**：`/srv/fleet/TriCompany` 中与 dev 不同的 2 个 agent-core 文件，是否有运行面正在依赖
- **K-4**：TOS / dev / R-HY 上的同类历史部署目录清单

——COO（m-duty-coo·J8 主办之一）·§一§二§四 起笔 2026-12-12T17:09:16+0800；§三 候 SDE
