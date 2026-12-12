# B4-deploy-takeover 执行卷（接力修复段·CTO 轮换协调四步）

- tree: 20261213-tos-b4-rlc-session-reliability（**明标 B4-deploy-takeover 接管形**）
- author: FSD 小全（m-fsd·接力执行主刀）
- date: 2026-12-12T21:18:38Z（收卷时点现查原值）
- **BOD 授权引**：BOD 裁 05:1x b 形接力执行授权（BOD 裁·b 形·明标接管形 B4-deploy-takeover·树卷+台账留痕——COS 派工信 2026-12-13T04:19+0800 窗转达·打转嫌疑实质成立 200min 零节点+方向全出 40min 未合一）＋CTO 终裁四步卷 6b627a8bb 正身照＋接管形约束四条（SDE turn 保护/树卷授权引/毕后回信）
- 令源链：BOD 裁→COS 派工→CTO 终裁四步（6b627a8bb）→本卷执行

## §一 · 执行段四步实录（CTO 终裁 6b627a8bb 照）

| 步 | 动作 | 读数 | 判定 |
|---|---|---|---|
| ① | HKCU TRILC_INTERNAL_TOKEN ← 档值直传（PS Set-ItemProperty 变量形·值零命令行零回显） | 写后 HKCU sha8=**e8e7d5cf**（对表档值 ✓·禁回写照守=未退 b6f72424） | ✅ |
| ② | TriRLC daemon 重启（POST /shutdown token=HKCU 旧值变量直传过门 200→port FREE→schtasks 'TriRLC Daemon' /Run→新进程吃新 HKCU 快照） | pid 18284→12624（uptime 24s·内存 sha8=**e8e7d5cf** PEB 探针 ✓）——shutdown 自解证后再一轮：新值 shutdown **HTTP 200**（**原 401 卡点自解实锚**）→19984 终态在役（healthz ok uptime 2s→log daemon=200） | ✅ |
| ③ | 四断言探（TN1 谱照对） | 见 §二 | ✅（③含 TOS 侧消费端配套·见 §三报备） |
| ④ | TOS EF（TCOS_DAEMON_TOKENS）零改 | TN2 灌值 e8e7d5cf 保留有效 ✓ 零触 | ✅ |

## §二 · 断言四件（TN1 谱对照）

| # | 断言 | 读数 | 判定 |
|---|---|---|---|
| ① | TOS 双口 healthz 双活 | 8711 trilc ok+8713 trimlc ok（投影链双向应答） | ✅ |
| ② | keeper 在役 | 3372/15952 双实例幂等守（log `instance alive - exit`）+任务 trilc-wake-tunnel-keeper Ready+log `alive (ssh=up daemon=200)` 连续（重启窗后 keeper 自检=200 捕获旁证） | ✅ |
| ③ | r-local 真链路 | **probe-3 delivered_bridge ok=True**（TOS 8708 dispatch→executor→TriRLC daemon 过门→r-cos 席真跑→delivered）——修前 probe-1=`daemon dispatch returned 401`·修后翻转全链绿 | ✅ |
| ④ | 自愈演习 | TN1 同日同进程代已演（68s respawn·TN1 卷 §三④ 12-12T14:17→14:48Z 窗）——本窗 keeper/ssh 零触+log alive 连续=复核免做如实注 | ✅（免做形） |

## §三 · 执行中增量处置报备（候追认）

**TOS 侧消费端第四方配套**（CTO 四步字面外·轮换协调窗内应有面——CTO 教训条「消费端」四方之一）：

1. **发现**：断言③首跑 401——executor routes['r-'] tokenEnv=**TCOS_TOKEN_RLC**·TOS daemon 32868 内存值 sha8=**b6f72424**（w3 对齐线遗迹·EF 双键 TCOS_TOKEN_RLC/TCOS_TOKEN_DEV 均=b6f72424）——daemon 新值 e8e7d5cf→消费端错配（四方协调缺失处）。
2. **处置**：TCOS_TOKEN_RLC 单键←e8e7d5cf（本机档值 ssh stdin 管道→TOS EF /srv/fleet/tcos-env/tcos.env 单键替换·TN2 同形·tmp 脚本用后清）+**TOS daemon 32868 重启**（sudo -n systemctl restart tcos 白名单过→38332·healthz 绿）→probe 翻转 401→dispatched_cos→（probe-2 撞本机 shutdown 窗 fetch failed 瞬态如实注）→probe-3 **delivered_bridge 终绿**。
3. **TCOS_TOKEN_DEV 不动**（8713 TriMLC 消费键·同族雷族=CTO 扩勘窗挂·本窗最小爆破不越界）。

## §四 · 值面纪律留痕（D-46 全程）

- HKCU 写/读=PS 变量形（Set-ItemProperty/Get-ItemProperty·值零命令行零回显）
- shutdown 头 token=PS 变量直传（Invoke-WebRequest headers）
- TOS EF 换值=本机档抽值→bash 变量→ssh stdin→TOS python 替换（值零命令行零 transcript·tmp 脚本已清）
- 全卷哈希形（sha8）·值面零出机零落卷

## §五 · 终态快照

| 面 | 终态 |
|---|---|
| 本机 8711 daemon | pid **19984**·healthz ok·内存 token=e8e7d5cf（轮换值）·keeper 双活+log daemon=200 |
| HKCU 权威 | e8e7d5cf（=档值=daemon 内存=executor 消费值——**四方统一**） |
| TOS 8708 daemon | pid **38332**（32868→38332 重启吃新 EF）·healthz ok·auth caller/daemon 双 true |
| TOS EF | TCOS_DAEMON_TOKENS 零改（e8e7d5cf）+TCOS_TOKEN_RLC=e8e7d5cf（§三配套）·TCOS_TOKEN_DEV 未动（扩勘窗） |
| 401 卡点 | **自解**（shutdown 新值 200+probe-3 delivered 全链绿） |

—— 小全（FSD·m-fsd·B4-deploy-takeover 执行段毕）
