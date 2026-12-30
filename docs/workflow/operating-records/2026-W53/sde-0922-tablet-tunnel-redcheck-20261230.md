# SDE 部署卷二十一·§1592 TABLET TUI 通道断点红检+并窗复用毕（三断言①②绿·③候 CEO 复测）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W53/sde-0922-tablet-tunnel-redcheck-20261230.md
- **syncMode**: 落卷即真源（本文件）
- **lastSyncedAt**: 2026-12-30T14:00:04Z（22:00:04+08·date 现查）
- **执行席**: m-sde（小布）
- **令源**: BOD 红检（§1592·21:54·CEO 手测「轮询失败 exit 3·TCOS unreachable」）+CTO 修形裁（a=keeper 隧道主修·b=sg:18708 备援·c=绑面改否）

## 一·红检读数（双面合成）

- **TOS server 面全绿零涉**：tcos active·NRestarts=0·ActiveEnter 20:10:37（D-46 轮换窗后零重启=零撞手测）·healthz ok:true·council.db 385024B mtime 21:38 写入活·journal 零错误栈。
- **根因坐实（TABLET 侧·码面 L101）**：TABLET env-file 零 `THC_TOS_BASE_URL`→TUI base 缺省 `http://127.0.0.1:8708`→TABLET 本机零 server→poll fetch fail→exit 3 unreachable (TypeError)——**TABLET→TOS 部署通道层缺**（TABLET 本机 TUI 首测暴露·此前 CEO 手测通=TOS 侧语境）。

## 二·修形执行（CTO 裁 a 形）——撞面预警转并窗复用

- 铸形前撞面预警：tcos-tunnel 目录 leg 系列（legT1/T2/N/R/S/X/C/D）21:50-21:56 活跃=同域施工候选——**撞面即停先对表**（CTO 面「非我面」+活体指纹定谳）。
- **归属定谳**（CommandLine 断言照守）：keeper.ps1 pwsh 47204（**17:20:02 起=board 构件施工窗配套通道施工形**）+domain-pick.sh tcos 多腿（jedih .ssh 工具·ssh -L/-R/-W 多形）+TABLET 127.0.0.1:8708 LISTENING 双栈（pid 21988=keeper 腿）——**通道已被 board 施工形拉起在役**→**我面 a 形 keeper 铸形=并窗复用现役 keeper 零重复铸**。
- 史锚如实注：tcos-tunnel.vbs.bak-retired-20261228=12-28 旧形（keeper.cmd v2/ps1 v3 迭代在档）静默退役**卷面零理由注**——现役 keeper=17:20 新起形非旧档复活。

## 三·断言读数

| 断言 | 读数 |
|---|---|
| ① keeper 在役+TABLET 8708 监听 | ✓ LISTENING 双栈（127.0.0.1+::1·pid 21988）+keeper.ps1 CommandLine 实锚 |
| ② TABLET 消费面真链路 | ✓ `curl 127.0.0.1:8708/healthz`→**ok:true 完整响应**（uptime_s=6540 实体·board ok·过隧道→TOS 8708 全链通）——TUI 缺省 base 打中隧道口=零改 env 即通 |
| ③ CEO 复测通 | 候手测（TUI 非作者手测家训照守·不代测） |

## 四·值面破防自报（如实段）

红检中 `cat` TABLET env-file 全量→该档=杂物档含 CEO 个人第三方多密值面（OpenAI/GLM/DS/telegram/GitHub PAT/阿里云 AK·**非 TCOS_CALLER_TOKENS 链密**）→值进我 transcript——零转述止损毕（毕报零值复现）——轮换/止损裁面归 CEO 知情权。教训已入 value-face 家族主题文件（未知档 cat 前键名面探测正形）。

## 五·全域状态行（§1485 形·机位断言随行）

| 域面 | 终态 |
|---|---|
| TABLET→TOS 8708 通道 | **补齐在役** ✓（keeper.ps1 17:20 起·LISTENING 双栈·消费面 healthz 绿） |
| TOS server | 86766d9 在役零涉 ✓（§1592 面全绿） |
| TriMLC 8713 / 河源 | 零触/stop 保留 ✓ |

## 六·候办

1. 断言③=CEO 复测通（TUI 手测——通即全锚毕）
2. b 备援预案（sg:18708）实锚注记候 CTO 面
3. keeper 归属实名=board 构件施工席（候 BOD 并行面对表）
4. GitHub TM 补推候窗

## 七·实名定谳补笔（BOD 对表答承接·22:05 补笔）

- **keeper 实名=TOS-LC tunnel keeper（TriMLC 域设施）**——keeper.ps1 头注逐字：「unified engine v5·2026-12-23 CEO 产品级同构令·宿主 TABLET（TriMLC·8713 注册）」——腿表 8 条含 **legC=8708/-L**（TABLET 8708 LISTENING=keeper legC 腿）——触发链=TriMLC-keeper-watchdog 任务→tcos-tunnel.vbs→keeper.cmd→pwsh（17:20:02 触发窗）。
- **我面「board 构件施工形」判读勘正自领**：17:20 触发窗误读施工在途——实为 watchdog 常态触发+keeper 60s 拍探活 respawn 常态运转（「leg 21:50-56 活跃」=常态非施工）——撞面预警系**假阳性**（撞面即停谨慎执行 ✓·定性翻案如实）——实名歧义（BOD「非 BOD 铸形」✓/我面 board 形 ✗）以 keeper.ps1 头注逐字实锚解。
- domain-pick.sh（tcos 腿 ProxyCommand）=12-28 本席施工件（§1393 CTO 出形·头注逐字）在役选活。
- b 备援注记合流（CTO）：sg 18708 loopback 在役但 TABLET 侧双层未通=条件备援非推荐；**a 形自愈语义=在役实锚**（v5 while(true) 60s 探活+死腿 respawn+mutex 单实例+watchdog 三层）——候补注记零缺。

## 使用依据

BOD 红检 §1592+CTO 修形裁（a/b/c）·thc-meeting-tui.ts L101 码面·tcos-tunnel 目录活体指纹（CommandLine 断言·msys pid 教训照守）·keeper.ps1 在役读数·healthz 双读数（TOS 直+TABLET 过隧道）·D-124/D-24/D-29 照守。
