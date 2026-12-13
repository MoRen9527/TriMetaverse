# B8-3 反向腿急修卷（dev→sg -R 18713 复活·假阳判活机理闭环）

- **tree**: 20261213-tos-b8-resident-bridge（BOD 快修请托·急修段 2026-12-13T13:29-13:34+08·落卷时点见尾戳）
- **operator**: FSD（小全·m-fsd）
- **码锚**: TriRLC **2b6f649**+TriMLC **0d90c83**（keeper 正则收紧·双仓同件同步）

## ① · 反向腿重建（pid/ss 读数）

- 勘面：bod-dsh-tunnel=R-HY 面（非 18713 持有者——令面勘正）·**真持有面=B6-1 wake-tunnel keeper**（`ssh -N -R 18713:127.0.0.1:8713 -R 18711:127.0.0.1:8711 sg-ecs-server`·任务 trilc-wake-tunnel-keeper Ready 周期 5min）。
- 死实锚：本机零 -R 18713 ssh 进程+sg 侧 `ss` 18713/18711 零监听。
- 重建：keeper 任务 Start 即拉→respawn ssh pid=**12800**（新正则形）→**sg 侧 18713/18711 双 LISTEN（IPv4+[::1] 四行）**→真链探 18713→8713=**HTTP 200** ✓。

## 真因机理闭环（上游链路静默降级家族·keeper 假阳判活）

- **TCOS tunnel（TOS 面 keeper 持有）CommandLine 同含 `18713:127.0.0.1:8713`+`18711:127.0.0.1:8711` 串**（`-R 18713/18711 -L 18708`→TOS 机·17480 实锚）——keeper CIM 正则两串 AND=**匹配到 TCOS tunnel→假阳判活（log "alive ssh=up"）→永不 respawn→wake-tunnel 真死静默**——8713 重启窗后 wake-tunnel 死+TCOS tunnel 活=keeper 判活假阳=降级持续（healthz 200 不反映隧道面·家族教训再证）。
- **防误杀面同修**：keeper 杀形同正则（旧形会误杀 TCOS tunnel——L41 匹配单串）。
- **修形**：alive+杀形双处收紧三重 AND（+`sg-ecs-server` host 串——TCOS tunnel 零该串）——三份同步（运行位 LOCALAPPDATA/trilc-wake-tunnel/keeper.ps1+TriRLC scripts/ops+TriMLC scripts/ops·vbs 链勘定运行位）。
- 附勘：keeper respawn ssh 曾 bind 失败假活（sg 侧旧 bind 残留窗——ExitOnForwardFailure=yes 下 20556 短活面）——时序死锁自愈（sg 面放后真成）。

## ② · 复测读数（链路层双证+token 面分界如实）

| 层 | 读数 |
|---|---|
| sg 侧监听 | 18713/18711 四行 LISTEN ✓ |
| 真链探 | sg `curl 127.0.0.1:18713/healthz` → **200**（18713→本机 8713 全通） |
| Host 闸面 | TOS 侧 probe `forbidden_host`→**Host 头重写形（127.0.0.1:8713·B6-1 值席面同形·零改闸）过闸**→**401 unauthorized=daemon 活体应答**（闸工作+链路通双证） |
| token 分界 | 本机 daemon token=TRILC_INTERNAL_TOKEN（session 64 位）·tcos.env 谱零该键（TRIRMC_INTERNAL_TOKEN/TCOS_TOKEN_* 五键在）——**TOS TCOS dispatch 自持形（escalated 实锚=其 dispatch 已达 daemon 闸面）**——TOS 侧真 dispatch 终测=**BOD 面**（TCOS 自持 token 形·我端零持 TOS token 值面·D-46） |

**链路层修复判据已实锚**（监听恢复+真链 200+活体应答 401）——跨机腿终判=候 BOD TOS 侧复测（四步②的 TCOS 面段）。

## ③ · 防线补项（3167 形·重启窗勘障清单补）

- **重启窗勘障清单（CR-4/8713 形）补项：`-R 18713` 反向腿持有位=trilc-wake-tunnel-keeper 任务+wake-tunnel ssh 进程断言（CIM 正则收紧形三重 AND）+sg 侧 `ss -tln | grep 18713` 远端复验**——重启窗六步之外第七断言（隧道面独立活体探·非 healthz 推定——上游静默降级家族照守）。
- keeper 假阳正则=闸脚本/keeper 改动面（在役消费面）——**CTO 裁+显式呈报形**（gate-script-change 教训·本卷承录呈报）。

—— 小全（FSD·m-fsd）·落卷时点=2026-12-13T13:35:49+0800（date 现查原值）

## ④ · 巡检补项·四席双 ref 勘定与单写断言（M-1 红线面·随卷 13:37）

- **双 ref 真面**：m-cmo/m-cho/m-cfo 各两 ref（ListAgents CC 册面）——活体勘=**同 sid 双进程双写者实锚**（交互形进程〔daemon 16272 时段拉·cmd 无 -p〕+keeper headless 形〔-p〕同 sid 并写 40 分钟）——**M-1 红线破面实锤**。
- 机理：8713 重启窗 16272 时段 daemon 席自动拉起拉交互形（四席会话死态零行→拉）+keeper headless 形并活——后续 daemon 重启（10116）活检跳过未再拉（=跳过面实锚）。
- **清理**：孤儿交互形三件 kill（23332/22232/7252·零触 keeper headless 持有席）——**单写进程断言 5/5 PASS**（m-rdt/cso/cmo/cho/cfo 各 1 进程·M-1 恢复）。
- **cso 单 ref 差异源勘定**：第二演杀净+daemon 10116 活检跳过=交互形未复活（与三席差异=时序窗）。
- **防线补项②（入清单）**：daemon 席自动拉起面加 roster mode=resident 跳过（现值=活检跳过窗面低险·码面候批——防线三：keeper 单拉 roster 驱动+幂等守已实装 ✓·防线四：本断言面随巡检清单）。
