# SDE 执行卷·ghost 修复部署（G1 ghost-a-fix·J8 九步 B3 形）

- **tree**: 20261212-ghost-a-fix（COS 派工·G2 门禁 PASS de88b3155+TC 6adb105 双锚）
- **executed_at**: 2026-12-12T13:51Z→13:59Z（现查原值·末读 13:59:52Z）
- **operator**: SDE（小布）
- **主锚**: TC dev 顶=6adb105（276592c G1 修复+6adb105 STE 驱动件·部署时 HEAD 对表 ✓）→push TOS bare ff ✓（56fb030..6adb105·ls-remote/log 对表顶=6adb105be）

## §一 · 材料与构建链（deps 毕面复用形+TriModel 实体化修）

- staging=20261212dT135552Z：git archive 6adb105→TriCompany+**deps 全 cp 复用**（node_modules 从 B3 在役 release 毕面·零 install 零 reify 零错位——ghost 批 deps 零变面最稳形）+**TriModel 顶实体化修**（cp -a node_modules/trimodel→TriModel 顶实体——**B1-B3 三批 release 内 TriModel=staging 死链族勘修**（B3 勘出：release/TriModel→staging 符号链接·prune 三批 staging 后成死链——运行时零消费已证（daemon 消费面=node_modules/trimodel 实体独立·healthz 全绿）·形态面缺已在本批实体化修入位）+packages/agent-core/node_modules cp（git 零 track·archive 不含）
- build=PATH 前置 /opt/node22/bin+`npm run build`（agent-core 面内 tsc+root tsc 两段）→**GHOST_BUILD_OK**（四 face 断言：server.js/native-first-router.js/**seat-registry.js（ghost 新面）**/board-store.js）
- **runbook 形增量**：①deps 毕面复用形（在役 release node_modules cp——零 install）②TriModel 顶实体化修（死链族勘修正形·tri-deploy.sh 步 3 修订输入二）

## §二 · RELEASE.json+封存+原子切+生效

- RELEASE.json：sha=6adb105be…+gate=G2 PASS de88b3155+TC 6adb105 STE 驱动件+deps 面（实体化修注记）+文件哈希四件
- 封存序：u+w→mv→**a-w**（releases/20261212T135552Z-6adb105）+previous←current（B3 release 自联 ✓）+current 原子切（ln -sfn tmp+mv -T）
- **生效全绿**：PID **29505** 换新（B3 形 28900→29505）+CWD=新 release（/proc 对表）+healthz=ok+routes_loaded+**auth_caller=True+auth_daemon=True**+uptime 重置双验 ✓
- deploy.log **4 档**（ghost 批·prev_release=B3 release·TriModel 实体化修+死链族如实注）

## §三 · 数据分出键族复核（B3 教训正形首用）

- EF 三键在位：TCOS_AUDIT_PATH=1/TCOS_DISPATCH_JOURNAL=1/**TCOS_BOARD_DATA_DIR=1**（B3 修复键在役）✓
- board 数据位现势：/var/lib/tri/tricompany/board/ 四件（members 六成员版+tokens env 七键+bak+event-log）✓
- **缺省落点扫描（B3 教训候补正形首用）**：release 内 data/ 零断言 ✓（No such——缺省 cwd/data/os 无件形验毕）

## §四 · 真跑验收三判据（本树特有段）

1. **ghost dispatch 显式拒 ✓**：POST /v1/dispatch target=r-ghost-probe→**400 SEAT_NOT_FOUND:r-ghost-probe**（显式拒正形·非 delivered 非 parked）+**journal 零落痕**（count 5→5 zero_add=True——TC-F1c 前置拒先例族活体证）
2. **新席首投实投不误拒 ✓**：target=r-duty-cos（未投过的合法席·活通道面 r-hy 8.155.54.79:8710 直连）→**200 delivered_bridge+lifecycle=accepted**（席侧真收讫·非 SEAT_NOT_FOUND）——seatDirectory 放行+首投注册面活体证；r-cos 面（B1 T3 先例 target）同证 seatDirectory 放行实质（未 400 SEAT_NOT_FOUND·过席校验门——后段=r-local 隧道腿断环境面挂→executor 超时 escalated 自愈落账 13:59:16）
3. **b2-exit-probe-1797080640 毕销=候裁**：close 一发→**400 not_ready_for_closure:parked**——码面 close 门（task-lifecycle.ts L85）=lifecycle 须 verifying+evidence_ref 必填+verifier≠target；parked→closed 全链=resume→**submit（daemon 身份面·TCOS_DAEMON_TOKENS 键谱=trirmc/trimmmc 两键·r-local daemon token 未配）**→verifying→close——**毕销执行链断在 submit 面·如实报候 COS/CTO 裁**（三形：a=配 r-local daemon token 走全链/b=parked 挂态释义为终/c=专用毕销路径候 B3+——不擅破门·码面门禁禁跳过）

## §五 · 环境面读数如实报（候裁面）

- **8711/8713 隧道腿断**（TOS 侧 127.0.0.1 两口 healthz 零响应）——**本机 TriRLC 8711 活**（healthz ok+mc_link=connected）=**反向隧道腿断非 daemon 死**——时点勘读：13:40 b1-t3r（BOD T3r 复测）delivered_bridge 通→13:56 我探死——B1 后段断·恢复形候 CTO/COS 裁（隧道族=B1/B2 树交付面·跨机网络面不擅修）
- 18712 X1 sg 面=活 ✓（trimc healthz 绿）/r-duty 面=活 ✓（delivered 证）

## §六 · 回滚锚三层

1. release 层：previous=B3 release（56fb030·current→previous O(1)）——注意 B3 release 内 TriModel 死链形态（运行时零消费·回滚功能态保全·deploy.log 注）
2. unit 层：drop-in 形不变
3. 代码层：276592c revert（本地仓）
