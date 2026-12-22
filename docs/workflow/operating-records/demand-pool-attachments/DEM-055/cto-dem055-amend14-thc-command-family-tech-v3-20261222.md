# CTO 面卷 v3 · DEM-055 增补十四 THC 命令族定形 + -c 引擎切换 + 三域常驻档落法

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/cto-dem055-amend14-thc-command-family-tech-v3-20261222.md
- syncMode: 待审期评估卷 v3（池条附件位·D-116·批前零动工）；v2=同目录 cto-dem055-amend12-unified-thc-tech-perspective-v2-20261222.md（8f77a829f）
- lastSyncedAt: 2026-12-22T11:36:37Z（+08=19:36·date 现查原值）
- 依据: CEO 2026-12-22 19:35 口谕（BOD §1069·commit d8fcd9f8c·DEM-055 增补十四「合流 v2 五点确认 + THC 命令族新定」）；COS 转办征询（按此更新技术面卷 → 20:30 前 → COS 21:00 合流 v3）
- 域界: 技术面（THC 命令族定形 / -c 引擎切换裁定 / 三域常驻档落法）

## 〇 · 修订说明（v2 → v3）

CEO 增补十四已答 v2 §七 三点 + 新增 THC 命令族要求：

| 项 | CEO 裁 | 本卷落点 |
|---|---|---|
| ① 短旗定谳 | `-n <seat>` 席名=同 claude code 的独立进程 CLI；`-n <seat> + -p`=以前 headless 有席位名拉起式；不加 -n 不是常驻·不加 --daemon 不是守候进程；THC 域名=TOS/TriMMC/TriMLC/TriRMC/TriRLC | §一 旗位语义定谳表 + §二 命令族语法 |
| ② 试点常驻档 | tos 域常驻（未来变更·现在 dsh acp）；TriRMC 先 dsh headless→转 thc headless→最后 thc 常驻可选变更；TriRLC 直接 14 席常驻+域（共 15 个单独进程） | §三 三域常驻档落法（迁移路径表） |
| ③ 总编排 | TOS 总调度编排（物理归属=TOS·确认 v2 §2.1） | v2 §二 照旧有效 |
| ④ DEM-056 承载面 | 归「总编排」：是 | 记：056 的 TOS 调度承载面=总编排层（非域 daemon） |
| ⑤ CFO/CHO 会签 | 未答（候） | v2 §五 照旧·候 |
| 增补·THC 命令族 | 学习 claude code cli 工具：实现 thc 命令行安装 + 对其他 cli 的统御命令行格式（thc trimmc=单独 daemon 承载域；thc -n m-duty-cos --daemon -c claude-code=-c 关 thc cli·无 -p 非 headless·=watchdog 拉起 claude code -n 会话；dsh 类似）；**-c 引擎切换定形让 CTO 裁** | §二 命令族定形 + §2.6 -c 引擎切换裁定 |

## 一 · 短旗定谳（照 CEO·技术语义表）

| 旗位 | CEO 定谳 | 技术语义 |
|---|---|---|
| `-n <seat>` | 席名=与 claude code 一样的独立进程 CLI | 命名会话：该进程=按席名注册的独立 CLI 进程（常驻的前提） |
| `-n <seat> + -p` | 以前的 headless 有席位名拉起式 | headless 懒拉起持续会话（按需拉起·拉起后保留） |
| `--daemon` | 守候属性 | 守候属性独占进程（守候进程的前提；无 --daemon 不是守候进程） |
| 无 `-n` | 不加 -n 不是常驻 | 不是命名常驻席（域模式 daemon 除外·见 §二） |
| 域名 | TOS / TriMMC / TriMLC / TriRMC / TriRLC | THC 合法域枚举（命令词=小写：tos / trimmc / trimlc / trirmc / trirlc） |

## 二 · THC 命令族定形（技术面裁定）

### 2.1 命令入口与安装

- `thc` = TriMetaverse Harness CLI 命令入口（自研 CLI 统称·CEO 2026-12-19 定名）。
- 安装形（提案）：随 TriRLC 仓发一个 `thc` bin（package `bin: thc` → 入口复用现 trirlc cli.ts 的 argv 层；Windows 侧 .cmd shim）；各机 `npm link`/包安装后 `thc` 可达；`thc --version` / `thc --help`。
- 现状对照：现 TriRLC 席命令=`trirlc chat --headless --agent <a> -n <seat> ...`（seat-sessions.ts spawnSeat）→ v3 的 `thc -n <seat> -p ...` 即其升格形；`thc` 命令族=同一入口的新语法层（不新写引擎）。

### 2.2 语法总纲（二模式 + 四旗）

```
thc <domain>                          # 域模式（五域名之一）
thc -n <seat> [-p] [--daemon] [-c <engine>] [引擎附加旗...]   # 命名会话模式
thc --version | --help
```

- **域模式**：`thc tos|trimmc|trimlc|trirmc|trirlc`
  - 开启该域 = 起域 daemon（**域自动带 daemon 属性·不用 --daemon 参数**）；
  - 该域总编排缺省：**tos=开**；其余域=关（tri… 默认无总编排）；
  - 该域席位档按域配置（§三）：`thc trirlc` → 域 daemon + 14 席常驻（试点·共 15 进程）；`thc tos` → tos 域现役席位面=dsh acp 池（阶段①）；`thc trirmc` → TriRMC 域现役=dsh headless（阶段①）。
  - `thc trimmc` / `thc trimlc` = 单独 daemon 承载域（域 daemon 一进程）。

- **命名会话模式**：`thc -n <seat> [-p] [--daemon] [-c <engine>]`
  - `-n <seat>`（无 -p）= 命名常驻独立进程 CLI（同 claude code 的 `-n` 形）；
  - `-n <seat> -p` = headless 懒拉起持续会话（旧 headless 形）；
  - `-n <seat> --daemon` = daemon 属性独占进程的命名常驻会话；
  - `-n <seat> -p --daemon` 合法（守候的懒拉起席·候用）；
  - `-c <engine>` = 引擎切换（§2.6）。

### 2.3 旗位→行为判定（定谳矩阵·fail-closed）

| 组合 | 判定 | 说明 |
|---|---|---|
| 无 `-n`（且非域名）| 非法·usage 退出 | 无席名的会话调用不成立 |
| `-n <seat>` | 常驻（缺省）·独立命名进程 | 无 -p → 非常 headless |
| `-n <seat> -p` | headless 懒拉起持续会话 | 首次 deliver 拉起·拉起后保留 |
| `-n <seat> --daemon` | 守候属性独占进程的命名常驻会话 | 独占进程命名 |
| 无 `--daemon` | 不是守候进程 | — |
| 域名 + `-n` | 非法·拒（域模式与命名会话模式互斥） | 一次只取一模式 |
| `-c <engine>` 与 `-p`/`--daemon`/`-n` | 可组合（正交） | 引擎选择不影响档位语义 |
| 未知域名 / 未知 -c 值 | 非法·usage 退出（fail-closed）| — |

### 2.4 示例表（CEO 四例 + 补形）

| 命令 | 效果 |
|---|---|
| `thc tos` | 开 TOS 域·总编排默认开·域自动带 daemon 属性（不用 --daemon）·席位面现役 dsh acp |
| `thc trirmc` | 开 TriRMC 域·默认无总编排·席位面现役 dsh headless |
| `thc trirlc` | 开 TriRLC 域（总编排关·daemon 自动）+ 14 席常驻 = 15 个单独进程（试点） |
| `thc trimmc` | 单独 daemon 承载域（TriMMC） |
| `thc -n t-cos --daemon` | daemon 属性独占进程的命名常驻会话 |
| `thc -n t-cos -p` | headless 懒拉起持续会话 |
| `thc -n m-duty-cos --daemon -c claude-code` | -c 关 thc 引擎·无 -p 非 headless → watchdog 拉起 claude code -n 会话 |
| `thc -n <seat> --daemon -c dsh` | watchdog 拉起 dsh headless 命名会话（§2.6 裁定形） |
| `thc -n <seat> -c dsh-acp --profile acp-<seat>` | dsh acp 池席（TOS 现役 acp 形·§2.6） |

### 2.5 「域模式 vs 命名会话模式」边界

- 域模式=**域级**（一域一 daemon·席位档按域配置·总编排缺省随域）。
- 命名会话模式=**席级**（一席一进程·常驻/headless/守候/引擎四旗）。
- `thc trirlc` 域模式 = 域 daemon 进程 + 按 roster 自动拉起 14 个 `thc -n <seat>` 常驻进程（每席独立进程·15 进程总）。
- 「无 -n 不是常驻」= 席级语义（单进程调用没 -n 不常驻）；域模式是例外（域模式 = 显式开域·带席位档配置）。

### 2.6 `-c <engine>` 引擎切换定形（CTO 裁定·CEO 授权「dsh 类似让 CTO 裁」）

**语义总则**：`-c` 出现 ⇒ **不使用 THC 自研引擎**（=增补十三 `--disable thc` 的「会话级」等价·但保留 THC CLI 作壳）；THC CLI 此时 = **watchdog 守候者 + 注册/投递壳**（seat contract 仍由 THC 壳对域 daemon 承担，引擎内部对 daemon 不可见）。

| -c 值 | 引擎 | THC CLI 角色 | 拉起形（提案） |
|---|---|---|---|
| （缺省）= `thc` | 自研 THC 引擎（trirlc chat --headless 族）| 本体 | 现状 |
| `claude-code` | 外部 Claude Code CLI | watchdog + 注册/投递壳 | 拉起 `claude -n <seat>` 命名会话（无 -p 常驻形·watchdog 守护）|
| `dsh` | 外部 dsh 引擎——**dsh headless 子形**（缺省）| watchdog + 注册/投递壳 | watchdog 拉起 dsh headless 命名会话（对标 claude-code 形）|
| `dsh-acp` | 外部 dsh acp 池子形 | acp 客户端持有者/壳 | profile acp-<seat>·stdio serve（TOS 现役 14 席 acp 池形）·需 `--profile acp-<seat>` |

- **dsh 裁定**：`-c dsh`（缺省子形）= dsh headless 命名会话形（与 claude-code 同构·watchdog 拉起）；`-c dsh-acp` = TOS 域现役 acp 池形（stdout/stdin ACP stdio serve·按客户端一进程）；二子形以旗值区分，不一值混用。
- **-p 语义跨引擎一致**：`-c claude-code -p` = headless 式拉起（若引擎支持）·否则按 watchdog 一次性。
- **-c 与 `--disable thc` 的区别**：`-c` 是**会话级**切引擎（席仍存在·壳在）；`--disable thc` 是**域级**关断（无 THC 席面·只有域 daemon）——互不替代。
- **适配器面**：`-c claude-code`/`-c dsh`/`-c dsh-acp` 各一薄适配器（拉起+stdin/stdout 协议翻译→seat contract 帧）；外部 CLI 行为差异（可否 -n 命名/是否支持 stdin 多轮）候 FSD 勘定·本卷只定 CLI 面契约与枚举。
- **引擎枚举 fail-closed**：未知 -c 值 → usage 退出。

### 2.7 安装形（「thc 命令行安装」技术落形·提案）

- bin：`thc`（Node 入口·复用现 trirlc CLI argv 层 + 新语法解析）；package.json `bin: {"thc": "dist/cli-thc.js"}`（或同入口 alias）。
- 各机安装：`npm link`/仓库脚本（Windows 生成 thc.cmd shim）·纳入部署清单。
- `thc --help` 打印二模式+四旗+五域名（本卷 §2.2/2.4 即 help 文本源）。

## 三 · 三域常驻档落法（裁点②·迁移路径）

| 域 | 目标档 | 现在/试点期 | 迁移路径（步）| 本次施工 |
|---|---|---|---|---|
| **TOS** | 常驻（未来变更）| **现在=dsh acp**（DEM-054 现役 14 席 acp 池·总编排开）| 未来变更时点候 CEO（先保 dsh acp） | 总编排归属登记+域 daemon 面（v2 §三·≈1–2 人日）|
| **TriRMC** | thc 常驻（可选变更·最后）| **先 dsh headless**（现役保持）| ① dsh headless（现）→ ② 转 thc headless（`thc -n <seat> -p`）→ ③ 最后 thc 常驻（可选变更）| 阶段① 0 施工；② ③ 后置候序 |
| **TriRLC** | **直接 14 席常驻 + 域 = 15 个单独进程** | 试点期即做 | 直接档：域 daemon 1 进程 + 14 × `thc -n <seat>` 常驻进程 | 域 daemon + 14 席常驻 + seat contract + SendMessage（≈2–3 人日）|

技术注：
- TriRLC 15 进程 = 1 域 daemon + 14 席（`-n <seat>` 无 -p 常驻形·非 headless）；席进程 = 独立命名进程（非 daemon 子进程·v1 §4.1 落法）。
- 资源账（硬约束·v1 §4.2 照旧）：15 进程上线前先实测单席 RSS（目标机小内存机）·上限 env 可调·`-n` 全驻是 CEO 已裁档·实测作数（若超限候 CEO 报数降档）。
- TOS 常驻档=未来变更→本轮不启 THC 席（`--disable thc` / 域配置 dsh acp）。
- TriRMC 阶段②（thc headless）是否与 TriRLC 同批施工=候 COO 排程；技术依赖同 seat contract（`-n <seat> -p` 形）。

## 四 · 工作量重估（v3）

- 公共件（seat contract·SendMessage 端点+journal+inbox·registry）≈2–3 人日
- **THC 命令族**（argv 语法层·thc bin 安装·域模式/命名会话模式·判定矩阵·help）≈1–2 人日
- TriRLC 试点（域 daemon + 14 席常驻 15 进程 + SendMessage 实锚）≈2–3 人日
- TOS（总编排归属登记·域 daemon 面）≈1–2 人日
- TriRMC：阶段① 0·②③ 后置（≈1–2 人日·候序）
- 裁点4 metrics 面 ≈1 人日（可并公共件）
- **试点必需合计 ≈6–11 人日**（FSD 落码+SDE 部署+STE 门禁·不含推广）

## 五 · 风险（v3 增量）

- R15 **命令族语法面扩张**（二模式×四旗×五域名）→ 判定矩阵+非法组合 fail-closed+help 即真源。
- R16 **-c 外引擎壳依赖外部 CLI 行为**（claude-code/dsh 的命名/多轮 stdin 能力）→ 薄适配器·先 thc 引擎后外引擎·FSD 先勘 dsh/claude-code 实际协议。
- R17 **15 进程资源**（TriRLC 目标机）→ 实测 RSS 先行（照旧硬约束）。
- R18 **多档并存**（thc 常驻 / dsh acp / dsh headless / -c 外引擎）→ 域配置单一来源（-c/域档写一处 env·不散写）·防模糊。
- v1/v2 R1–R14 照旧（R3 已关闭·R11 已定谳（短旗定·v3 §一））。

## 六 · 候答/待办

- CFO/CHO 会签域信息面口径：CEO 未答（候）。
- （v2 三点已全裁：短旗定谳=§一·常驻档=§三·总编排=TOS）

## 使用依据

- CEO 2026-12-22 19:35 口谕（BOD §1069·d8fcd9f8c·DEM-055 增补十四）
- 合流 v2（23b806ac1）· CTO v2 卷（8f77a829f）· CTO v1 卷（8210e964c）
- TriRLC src/orchestration/seat-sessions.ts spawnSeat（chat --headless --agent -n <seat>）· src/cli/chat-headless.ts
- DEM-054 验收卷 661d3d483（TOS dsh acp 池）· SDE 实勘 e73b1ef86
