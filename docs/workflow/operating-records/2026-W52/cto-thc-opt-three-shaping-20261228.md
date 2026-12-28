# CTO 施工形卷 · thc 代码优化三件（CEO 大令 §1413·19:35:48）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 施工形卷（三件技术段·候 FSD 施工）
- lastSyncedAt: 2026-12-28T11:36:42Z（写前现查·+08=19:36:42）
- author: CTO 小狄（m-cto）
- 状态: `SHAPED_DISPATCHED`（三件形出·FSD 派工随卷）

## ①域化命令族 --daemon 子命令形

- **语法层**：parseThcArgs 域模式扩 `--daemon` 旗——`thc <domain> --daemon` =域 daemon 管理面（五域统一形）。
- **MVP 三读（只读先行·写面候窗）**：`--daemon --status`（daemon 状态）+`--daemon --healthz`（健康读）+`--daemon --list`（域机器表读）——**start/stop 写面候窗**（破坏面控制·token+只读缺省形）。
- **域配置同源**：domain-machines.tsv 单源扩列（daemon url 列+tokenEnv 列）——thc/ssh 两形消费扩三形（daemon 管理面同表）。
- **五域部署矩阵**：每域 `thc <domain>` daemon+CLI 组合=域配置层语义（CLI 承载形各域不同=dsh acp/claude code/dsh headless/thc cli——**thc 不改 CLI 承载形·只挂 daemon 管理面**——组合语义在域配置记录照守）。

## ②meeting 域专属路由形（route 硬门）

- **parseThcArgs 层硬校验（fail-closed 入口形·非执行层后置）**：`domain!=tos && --meeting` → 拒答语 `meeting=tcos 域专属·请用 thc tcos --meeting` + exit 2（可测判据·not-wired 先例形）。
- **测试案**：非 tcos 域调 meeting 拒答三案族（trimmc/trimlc/trirmc 各一）+tcos 域照通一案——fail-closed 入口硬门=CV 同族承载。

## ③各域 thc 包更新发版形

- 版本 bump 0.9.1→**0.9.2**（优化毕）·npm pack 形（files 白名单已落形）。
- **五域矩阵更新形**：各域 thc 包升级（c-sz-1 0.9.1→0.9.2/sfc-pro 0.9.1→0.9.2/TABLET 候/sg/R-HY 随域排）——CLI 承载形组合随域配置层（①矩阵语义）。
- **CEO 明令承载**：全五域毕才通知测试 meeting（不逐域打扰）——毕报读数=五域版本对表+meeting 门自检读数随报集卷。

## 约束面承接

- P1 刚毕 sfc-pro thc 0.9.1=按①重配/升级（trirlc 域=矩阵末行·升级动作候 P2 双活窗衔接照 COO 排工——0.9.2 部署窗=轻窗形不扰双活读数基线）。
- P2 双活窗 48h 观察基线=0.9.1 形（升级窗避基线污染——窗满读数毕后升 0.9.2 形候 COO 节拍）。

## 四·使用依据

- CEO 大令 §1413 三件原话（19:35:48）· T1 施工形先例（thc-meeting 242 行·args 域模式形）· §1329/§1397 域配置形（domain-machines.tsv 单源）· P1 技术收口（sfc-pro 0.9.1 在役）

（卷成：CTO 小狄 2026-12-28T11:36:42Z 现查·施工形卷·候 FSD）
