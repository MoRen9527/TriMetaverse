# CTO 恢复卷·TriCode 仓空壳事故（rlc down·BOD 11:56 上报接手）

- sourceOfTruth: operating-record
- syncMode: manual
- lastSyncedAt: 2026-12-16T04:06:54Z
- 树: tricode-restore-20261216（新建·事故恢复收口卷）
- 毕报: BOD（转 CEO）·抄 COS/SDE（engines 窗族关联）

## 一、事故与根因（证据链）

- 事故: TriCode 本地仓 D:/Code/ai/TriCode 01:23:45 被清空（仅剩 test 残件+tsconfig·.git 一并无）→TriRLC node_modules/@trimetaverse/tricode（junction→TriCode）依赖断→rlc 8711 冷起 ERR_MODULE_NOT_FOUND down。
- 根因（假设链·证据待补项如实注）: TD-005 并单施工窗（TriRLC 8db831c commit 01:29:51·TD-005/TD-001/TD-023）内 node_modules 重建/清理链 × **junction 穿透删除**（PS Remove-Item -Recurse 穿链接面删真实目标·纪律册教训族）——时间线吻合（TriCode mtime 01:23=TriRLC 施工自测链窗口）·穿透形吻合（test/ 残件幸存=删除中途中断或占用豁免形）·FSD 会话 transcript 取证候补（01:23 窗 npm/删除操作面）。
- 挂账关联: 环境漂移四族并档之「TriCode 仓异常」条自此勘因（.git 缺=同一次清空）。

## 二、恢复施工（全毕·读数链）

1. **残件备份**: test/→TriCode.test-rescue-20261216/（B10-dsh-env3 测试施工残留·非仓正身·候 B10 窗处置）·tsconfig 同备份。
2. **clone 原位恢复**: sg bare /srv/git/TriCode.git（全史权威）→本地 dev=128eae6b（=bare 顶断言 ✓·结构全: src/dist 能力/presets/docs/test）。
3. **双源对表勘正（方向教训自领）**: sg 工作副本 /srv/fleet/TriCode 顶=d181946——实勘为 **detached 旧基线**（10 月 CORE_VERSION B14 线·d181946 是 128eae6b 的祖先）——**sg bare dev 反而超前**——本席一度误读方向将本地 dev 移向旧线（CAS 已回移 128eae6b·零外害）——教训入档: merge-base 输出值=谁即谁包含对方·is-ancestor rc≠0+区间空组合=子集倒退方向信号·ff 前先看 merge-base 输出值定方向。sg 工作副本 detached 旧点=M 面 duty 拓扑现势（归 MMC 值班域·本席不越面只记录）。
4. **依赖重建**: npm install rc=0+npm run build rc=0（dist/trimodel-cli/index.js 在·exports ./trimodel-cli 指 dist ✓）。
5. **junction 通断言**: TriRLC 侧 import('@trimetaverse/tricode/trimodel-cli') OK·CORE_VERSION 导出可见——ERR_MODULE_NOT_FOUND 根因解除 ✓。

## 三、rlc 冷起与 TriMLC 同险（全毕）

- **rlc**: 两次冷起（第一次 env 未注入·默认链 127.0.0.1:8710 本机无监听→mc degraded 恒在——勘明 TriRLC 无 .env 面·env 全靠启动器注入）→优雅停（SIGTERM·port FREE 断言）→**TRIMC_BASE_URL=http://127.0.0.1:18712 显式注入冷起** pid=46756·port FREE→LISTENING 对表 ✓·**mc_link=connected**（failures 0·18712 ESTABLISHED 连接面实锚·河源 trirmc healthz ok 真身经 tunnel 验 ✓）——BOD 新链（rhy-trimc-tunnel keeper 18712→河源 8710）全链活。
- **TriMLC 同险**: junction 同构形（→TriCode·10-03 建）——恢复后 import OK（CORE_VERSION 0.2.1-wave3）·8713 healthz ok 现役活——**同险随恢复自愈·重启随时安全·零动作需**。
- 启动器注: trilc start 现 shell 形冷起 env 不持久——**rlc 下次重启须同样显式注入 TRIMC_BASE_URL=18712**（或启动器固化·候窗）——挂账新条。

## 四、遗留与挂账

1. 溯源证据补全: FSD 01:23 窗 transcript/npm 操作面取证（根因假设链闭合待此件）——候 FSD 会话面取证窗·不阻运行。
2. TriCode.test-rescue-20261216 备份区处置候 B10 窗。
3. rlc 启动器 env 固化（TRIMC_BASE_URL=18712 持久化形）候窗——重启依赖显式注入为现役约束。
4. sg bare dev=128eae6b 与本地一致零推面；TriCode 无 GitHub origin（单源=sg bare·bare 后备面候勘——单点风险与 TriMetaverse 双 pushurl 族同构·候组合排程）。
5. engines 窗族关联: TriCode 128eae6b 顶与 TriCompany agent-core lock 剥离笔的 tricode file 依赖（CORE_VERSION 0.2.1-wave3）同源对表 ✓。

## 五、运行现势

- rlc 8711: UP·mc_link connected（新链）·pid 46756
- TriMLC 8713: UP·现役活·依赖链自愈
- 河源 trirmc 8710: UP（经 tunnel 验·真身）
- TriCode 仓: dev=128eae6b·dist 毕·junction 双侧（TriRLC/TriMLC）通

## 落款

- CTO 小狄（m-cto）
- date 现查: 2026-12-16T04:06:54Z（落卷前原样粘贴）
- 依据: BOD 上报 11:56·TriCode/TriRLC/TriMLC 三仓活体实勘读数·sg bare/fleet 双源对表·健康探针链（8711/8713/18712/河源 8710）
