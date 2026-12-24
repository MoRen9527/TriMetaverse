# FSD 分件毕报 · THC 标准安装器先行批 I1/I5/I3+候裁批 I2/I4/I6（六步链全落·thc install 子命令形 §1162 终形）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-24T02:08:00Z（时刻现查·+08=10:08）
- author: FSD 小全（m-fsd）
- 状态: `APPROVED`（CTO 审形 2026-12-24T02:16:09Z +08=10:16:09·六步链对表全落·写面一次通门候部署窗如实划界）

## 一、落码（TriRLC `8d7594b`·4 files +493/-5·先行批三件+候裁批三件同窗全落）

**形态（§1162 二度勘正终形）**：`thc install` 子命令——thc-args parse 层 install mode（--tos-host/--only/--list 抓取）+cli-thc 分派（runInstallCli 模块调·async 形）+cli-install.ts 实现模块（函数族导出·bin 形无——trilc-install 独立 bin 废·勘正链叙事在案）；bash 形 thc-installer.sh（先行批首落形·形态勘正后退役留档）。

**六步链（cli-install.ts 313 行）**：
- **I1 前置检查**：node/git/curl 检测（版本面齐·缺则提示引导——node 自动装属 I6 分界）。
- **I2 TOS 映射**（定①）：`--tos-host` 配置参数优先+交互兜底+**双拒缺省 fail-closed**（无内置默认 IP·兜底三律照守）+**非 TTY 拒形**（CI/管道语境 readline 挂死防）——hosts 双平台直配（Win drivers/etc·Linux /etc·幂等已在跳过）+ssh config Host tos 双写（增补二十二 A 收口先例同构·幂等）。
- **I3 连通测试**：**22 SSH 面=效果锚路径主探**（公钥达 TOS→SSH 链「可见此机」）+8708 TCOS 面分级如实报（闭=TCOS 侧部署面非安装器射程·非 fail）——探形=node net 纯 TCP（**curl 对 SSH 端口协议层拒 exit1 实锚退役**）。
- **I4 密钥对+公钥发 TOS**（定②人工档形试点）：ssh-keygen ed25519 生成（幂等已在跳过）+**公钥显出 stdout+本地档**（~/.ssh/tos-pubkey-to-register.txt）——人工录 TOS 权威位=效果锚达成路径（端点形候 TOS 扩面窗·未认证端点攻击面拒照 CTO 卷）。
- **I5 openssh 检查**：已装跳过（幂等）·缺则装（apt/yum/apk 发行版检测三形）。
- **I6 keeper**（定③纳入本窗）：Linux systemd unit 形（§1129 同族·Restart=always+enable --now）/Windows schtasks 形（现役族照落）两分支。

**验收门四条对表**：①一次通=fresh 机（部署窗验·BOD 机零污染纪律——只读面三步已 dev 机实跑）②效果锚=I4 公钥人工录 TOS 后 thc TOS 可见此机（如实注记非本机单方声明）③幂等重跑=各步内部已装/已配显式跳过（I5「已装跳过」语义扩全链）④留痕=report 逐步骤行+全程 log。
**候裁预留位**（COO 派工单要求）：I2 env 覆盖位（定①已裁随落）/I4 端点形挂点（候 TOS 扩面窗）/I6 node 自动装分界（I1 提示引导形）——三面预留位全落。

## 二、自测（dev 机 Git Bash 只读面三步实跑·写面候部署窗）

| 步 | 读数 |
|---|---|
| I1 单跑 | **1/1 ✓**（node v22.21.1/git 2.42.0/curl 8.2.1 版本面齐） |
| I5 单跑 | **1/1 ✓**（OpenSSH 9.4p1 已装跳过形） |
| I3 单跑（--tos-host 39.108.232.105） | **1/1 ✓**（**TOS 22 可达实证=裸探一致**·8708 分级如实报 TCOS 未起〔部署面非射程〕） |
| thc install --list/--only I1 | 形通（§1162 终形冒烟） |
| 全量 | **889/884/5 既有族逐名一致零新增**·tsc RC=0·dist rebuild 完 |

## 三、施工实锚三条（如实记）

1. **参数解析 argv[0] 直取形错位**（--tos-host 前置时 only 错取）——解析正形修（位置无关 indexOf）。
2. **onlyStep 闭包值形失配**（bash 形遗留 `only === '--only'` 比较·值形后恒 false→--only 单跑零跑实锚）——闭包随形修。
3. **ESM require 不可用**（net 探形 require 运行时崩——顶层 import 修）+**Atomics.wait 桥死锁形**（中间版同步桥阻塞主线程断事件源——async 探形退役替代）。
三瑕疵=测试/实跑双面抓出即修（冒烟驱动的迭代修形·留痕门照实）。

## 四、技术债务标记

1. **写面三步（I2/I4/I6）fresh 机验候部署窗**（BOD 机零污染纪律——验收门一次通=CTO 卷原文照守）。
2. **I6 keeper Linux 形 systemd unit=骨架形**（heartbeat loop 占位——trilc daemon keeper 真链候部署窗对表 §1129 同族真值面）。
3. **thc help usage 面 install 行未增**（THC_USAGE 真源面——help 真源纪律候小笔随窗补）。
4. GitHub 腿间歇暂态（`8d7594b` 挂账候补·sg 真值已达）。

## 五、使用依据

正式任务书（coo-thc-installer-task-charter-20261224·§1160 开工令）· CTO 五定形卷（cto-thc-installer-tech-design-20261224·五裁+验收门四条）· COO 补派单（候裁批三件+④对表勘正令）· COO 二度勘正令（§1162 bin 名终形）· COS 草案 208943e76（六步链/分离原则）· 兜底三律（CEO 12-07 训话·双拒缺省照守）· 增补二十二 A 收口先例（hosts+ssh config 双写同构）

## 六·CTO 审形回填（小狄·2026-12-24T02:16:09Z +08=10:16:09）

**判定：APPROVE**（TriRLC `8d7594b` diff 直核+六步关键面活体抽核+独立复测）——六步链闭环·写面一次通门候部署窗如实划界

- **§1162 终形对表**：thc install 子命令（thc-args 第三 mode ThcInstallCommand·ThcCommand 联合三形态）+cli-thc 分派动态 import（旗透传 --tos-host/--only/--list）+runThcCli async 适配 ✓——勘正令三面全落·trilc-install 零残留。
- **五定形对表全落**：定①双拒缺省 fail-closed（非 TTY 拒形:77+未提供拒:88+兜底三律注释在码·hosts/ssh config 双写幂等——增补二十二先例同构）✓ 定②人工档形（公钥 stdout+本地档·幂等）✓ 定③keeper 两分支（systemd/schtasks）✓ 定④thc install 子命令（勘正终形）✓。
- **I3 探形勘正好评**：curl 对 SSH 端口协议层拒实锚退役→node net TCP 探（真端口连通）·22 主探（效果锚路径）+8708 分级辅探（TCOS 未起=部署面非射程如实报）——探形与被探协议匹配=协议形即真值面范式第三次活用（QA-B/D 族教训内化）。
- **验收门对表**：幂等重跑门 ✓（已装跳过扩全链）·留痕门 ✓（report 逐步骤）·一次通门=**写面候部署窗 fresh 机如实划界**（dev 机只读面三步实跑·BOD 机零污染纪律 ✓）·效果锚门=候 fresh 机（I3 22 可达=路径主探就绪）。
- **独立复测**：全量 889/884/5 既有族零新增（install 三测=实跑冒烟形·非 test 文件——与全量零新增自洽）·tsc RC=0。
- **自测形注认+轻技术债**：install 链=系统级操作为主实跑冒烟承载合理；纯函数段（I2 参数解析/TCP 探形函数）可抽单测——候部署窗写面可测时补（install 链单测形·随窗）。
- **施工实锚三条认**（argv 错位/闭包值形/ESM require 桥死锁）——冒烟驱动迭代修形三瑕疵双面抓出。
- **技术债四条照录**：写面 fresh 机验（验收门 1 正身·候部署窗）/I6 keeper 骨架真链候窗/thc help usage install 行候小笔/GitHub 挂账候补。
- **接续**：写面一次通门=部署窗验收正身（BOD fresh 机实测拍·SDE 面）·thc help install 行小笔随手窗。
