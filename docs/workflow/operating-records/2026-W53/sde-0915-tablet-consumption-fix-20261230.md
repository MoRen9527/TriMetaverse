# SDE 部署卷十四·TABLET 消费位勘定+0.9.14 补装（§1540 矛盾闭环·冷起接续件）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W53/sde-0915-tablet-consumption-fix-20261230.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-30T03:27:03Z（11:27:03+08·date 现查）
- **执行席**: m-sde（小布·11:12:41 冷起新会话·§1541）
- **令源**: BOD 接续指令（11:12 冷起件·读台账 §1538-§1540 接续 TABLET 矛盾修链）·CTO 0.9.14 发版令（ACCEPTED 在案·本卷=补齐该令 TABLET 腿）
- **构件**: trirlc-0.9.14.tgz（md5 `29f0ac2af5fda3962ad8ddcd303c0b91`·与 sde-0914 卷记录全等·10:20 build）→ 经 nvm4w npm 推装消费位

## 一·勘定定谳（§1540 矛盾根因）

**TABLET 腿今晨从未执行——矛盾=卷面域标注错位，非安装位漂移。**

1. **今晨 0.9.14「双域」真域=TOS+sfc-pro**（transcript 尾卷 58249dfb 第一手命令）：
   - tcos 腿 ✓真：`sudo env PATH=/opt/node22/bin:/usr/bin:/bin npm install -g /tmp/trirlc-0.9.14.tgz`（TOS fleet）
   - sfc-pro 腿：`scp trirlc-0.9.14.tgz sfc-pro:trirlc-0.9.14.tgz`（BOTH_SCP_OK）→ `cmd /c npm install -g %USERPROFILE%\trirlc-0.9.14.tgz`——**sfc-pro 侧落位 C:\Users\Administrator\AppData\Roaming\npm\thc=0.9.14**（旧会话临终探针实锚）
2. **sfc-pro=远端机非本机**（ssh config 定谳）：`Host sfc-pro`→HostName 127.0.0.1 Port 18722 User administrator·ProxyCommand 经 fleet@39.108.232.105（TOS）中转——另一台 Windows 机。本机 hostname=`TABLET-0BGCRCP5`（机位断言先行照守）。
3. **TABLET 现状自洽**：nvm4w（C:\nvm4w\nodejs→symlink→v22.21.1）trirlc 0.9.12+thc shim 三件 mtime=12-29 21:32（与 §1532 毕报 12-29 晚 21:3x 同窗）——0.9.12 为昨夜 §1532 正确落位，此后零触碰。CEO/BOD 消费面读数从头到尾自洽，矛盾全在 sde-0914 卷「TABLET thc 0.9.14 ✓（login/cmd type 单路径）」一行——该读数实探于 sfc-pro，错写进 TABLET 行。
4. **判据⑤失准机理**：探针在会话继承 env 内自证（探 TOS+sfc-pro 绿）→读数未带机位断言直写全域状态行——**同夜第二次机位断言缺失**（§1533 自领段「第一轮考古误在 TOS 机展开」同族·教训未固化为探针形即再犯）。

## 二·修正执行（补装 TABLET 腿）

- 前置探针：本会话（冷起新 env）`npm prefix -g`=C:\nvm4w\nodejs=消费位 ✓（注册表 PATH Machine/User 双节均 nvm4w 先于 PF\nodejs 与 Roaming\npm·新登录壳全序枚举解析位唯一=nvm4w）。
- 执行：`& "C:\nvm4w\nodejs\npm.cmd" install -g "D:\Code\ai\TriRLC\trirlc-0.9.14.tgz"` → **changed 141 packages in 17s·RC=0**（11:26）。
- TriMLC 8713/河源 daemon/tcos server/tcos CLI：零触 ✓（本卷纯 TABLET 本机 CLI 面）。

## 三·验锚双读（BOD 钦定形·八项全绿）

| # | 探针 | 读数 |
|---|---|---|
| 1 | `where.exe thc` | C:\nvm4w\nodejs\thc + .cmd（解析位=消费位） |
| 2 | `type -a thc` | /c/nvm4w/nodejs/thc 单位 |
| 3 | 解析位 `thc --version` | **thc 0.9.14** |
| 4 | 消费位二进制直读 thc.cmd --version | **thc 0.9.14** |
| 5 | v22.21.1 槽 package.json | 0.9.14 |
| 6 | shim 三件 mtime | 12-30 11:26（新） |
| 7 | smoke `thc --help` | usage 出·RC=0 |
| 8 | **新登录壳消费面**（注册表全序枚举=CEO 手测等价面） | 解析位 C:\nvm4w\nodejs\thc.cmd → **thc 0.9.14** |

## 四·全域状态同步行（§1485 形·域标注带机位断言）

| 域面 | 终态 |
|---|---|
| TABLET thc CLI | **0.9.14** ✓（本机 TABLET-0BGCRCP5·nvm4w/v22.21.1·验锚八项绿） |
| tcos thc CLI | 0.9.14 ✓（TOS 39.108.232.105·fleet /opt/node22·§1539 在役·零触） |
| tcos server | 18584af（TOS·§1539 在役·零触） |
| TriRLC 河源 | e6b9bb4（R-HY·§1539 在役·零触） |
| sfc-pro thc CLI | 0.9.14（sfc-pro 机·Roaming\npm 层·§1539 实落·**其消费面解析位双层候窗勘**·零触） |
| TriMLC 8713 | 零触 ✓ |

## 五·回滚档（双档在案）

- **档一（快）**：`trirlc-0.9.13.tgz`（D:\Code\ai\TriRLC\·md5 `bbb610a2ac670a01d2ad1bd57cd1a0fc`·CTO ACCEPTED 版）→ `npm install -g` 即回。
- **档二（准）**：TriRLC git `b553992`（0.9.12 bump·cat-file commit ✓）→ checkout 后 npm pack 重铸 trirlc-0.9.12.tgz（§1532 同构件）→ 推装。

## 六·防复发条款（判据⑤升维·候 CTO 认采入域知识）

1. **机位断言先行**：任何版本/落位探针落卷必带 `hostname` 读数；跨机腿必带 ssh 目标行逐字留痕（D-24 增补 2026-12-28 CTO 认采照守）。
2. **消费面探针=双读**：注册表 Machine+User PATH 全序枚举解析位 + 该解析位 `--version`——**禁会话继承 env 内自证**（本件根因即「探针与推装同一漂移语境互证绿」）。
3. **全域状态行写入前对表**：每行读数须可指认机位（hostname/ssh 目标行），无机位断言的读数不得写入域标注行。

## 七·移交与候办

- **CEO 可测**：TABLET 消费位 thc 0.9.14 在役——正序流+已读态两样候手测（§1539 复测锚照用）。
- **sfc-pro 消费面双层**（nvm4w+Roaming\npm 并存）候窗勘：其解析位到底走哪层、0.9.14 是否在其消费面——候 CTO 排程，非本卷动作。
- 旧会话（§1541 clear）临终勘定残卷由本席接续完成——勘定链闭环。
- 候窗建议：TABLET 推装腿脚本化（push-tablet：机位断言+显式 nvm4w npm+消费面双读四合一定形）——D-30 先源后部，候令。

## 使用依据

BOD 接续指令（§1538-§1540）·sde-0913/sde-0914 两卷·transcript 尾卷 58249dfb 第一手命令/探针残片（rg 取证）·ssh config sfc-pro 定义·nvm4w/v22.21.1 盘面时戳链·注册表 PATH Machine/User 全序实勘·trirlc-0.9.14.tgz md5 现验·TriRLC git log/cat-file。
