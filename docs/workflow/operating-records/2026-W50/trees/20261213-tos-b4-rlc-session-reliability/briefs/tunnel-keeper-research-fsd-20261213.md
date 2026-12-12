# 8711 /shutdown 401 只读勘验卷（FSD 接力线·撤线形+增量报备）

- author: FSD 小全（m-fsd）
- date: 2026-12-12T20:23:22Z（落卷时点现查原值）
- 约束四条照守：①不动 daemon（零 stop/零重启/零 shutdown 探针——空 token 探亦未发·零赌面）②不写盘（python heredoc stdin 形·零脚本落盘）③不重启④只读+哈希对表（值面零打印·全链 sha8）
- 撤线声明：CTO 研判卷（cto-trilc-shutdown-401-research-20261213.md·1d35d0247）方向已出——本卷同面勘验部分（daemon 值健康/keeper 断排除）**与 CTO 卷重叠即撤**；增量发现（§三）CTO 转述面未见·报备对表。

## §一 · 勘面读数（哈希对表形·零值面）

| 面 | 读数 |
|---|---|
| daemon 活体 | pid 18284·8711 LISTENING·healthz ok=true·uptime 15531s（boot≈12-12T16:05Z=北京 00:05——与 SDE「boot 00:02」吻合±3min）·mode=schtasks |
| **daemon 进程 env**（ctypes PEB 读·纯读零写） | TRILC_INTERNAL_TOKEN **在·sha8=b6f72424**；TRILC_ENV_FILE=`C:\Users\jedih\AppData\Local\trirlc\daemon\trirlc-daemon.env`；TRILC_DATA_DIR=`...\Local\trirlc`；TRILC 系键 10 个 |
| **ENV_FILE 显式档** | mtime=12-11T19:07Z（=北京 12-12 03:07 与 SDE 读数吻合）·token sha8=**e8e7d5cf** |
| 工作区根 D:/Code/ai/.env | mtime 11-29·**无 token 键** |
| TriRLC 根 .env | 不存在 |
| dataDir 相邻 .env | mtime 08-15·无 token 键 |
| schtasks 任务 cmd | 全表扫描零 TRILC/token 嵌值命中（哈希面·任务 cmd 不含键） |
| daemon 父进程链 | parent 17848=GONE（orphan/schtasks-reaped）——启动器已退场 |

## §二 · 与 CTO 卷对表（重叠面·撤）

- daemon 进程内 token sha8=b6f72424=HKCU 权威——**独立实锚同值** ✓（PEB env 块读）
- keeper 传值断排除——父链 orphan+tasks 零嵌 token 同向 ✓
- 401 形判定：gate=请求期现读 process.env（app.ts L1961 注释明示不缓存启动快照）——daemon 值健康→401=调用方 supplied 头缺/错·CTO 二路（TCOS_DAEMON_TOKENS r-local 键值对表 or Bearer 前缀/头名形）方向自洽 ✓

## §三 · 增量发现（CTO 转述面未见·报备）

**档/内存值分歧实锚+分歧机理**：

1. **分歧**：ENV_FILE 显式档（trirlc-daemon.env·12-11T19:07Z 改）token=e8e7d5cf ≠ daemon 内存=b6f72424。
2. **机理**（env.ts loadEnvFileFallback L93）：`if (!(key in process.env))` ——**不覆盖已存在进程 env 键**。daemon 启动链（boot 时父进程 env）已带旧值 b6f72424→档新值 e8e7d5cf 被键存在性挡→**boot 晚于档改 21h 仍保持旧值**（值≠档值即证遗传——若 fallback 注入则应=档值）。
3. **401 形推定**：调用方按档值 e8e7d5cf 打头→daemon gate 现读 b6f72424→timingSafe 不等→401 `unauthorized: missing or invalid`（非 `internal_auth_disabled`——gate 非空）。401 响应体 error 字段辨形可证（SDE 自证一步·CTO 已指）。
4. **边界含意（对 CTO 解方向的补充）**：调用方对表基准必须=daemon 内存值 b6f72424（HKCU 权威·CTO 已标）；**任何按 ENV_FILE 档取值的消费者会拿 e8e7d5cf 打 401**——「最新档」面≠权威面，择错源即撞。ENV_FILE 档 13 键含 ANTHROPIC/DEEPSEEK/TRIMODEL 系——token 类键在档与内存分歧=潜伏雷（其余键同理存疑·候值面对表扩勘）。

## §四 · 修向研判（只研判·执行段候 SDE turn 毕原席——防双写照裁）

| 形 | 内容 | 评估 |
|---|---|---|
| A | 调用方对表 b6f72424（HKCU 权威·CTO 方向） | 立即可做零写面——TCOS_DAEMON_TOKENS r-local 键值/Bearer 形对表 |
| B | 档值回写对齐内存值（e8e7d5cf→b6f72424） | 消除档/内存分歧·但若档改意图=轮换则被回退——候裁 |
| C | daemon 侧重启吃档新值 | 动 daemon 禁面+HKCU 权威翻转风险——不荐 |
| D | env.ts fallback 例外覆盖（token 类键破 L93） | 语义改动候 CTO 裁（现役不覆盖=防意外覆写设计） |

## §五 · 勘验纪律留痕

- 进程 env 块读=ctypes ReadProcessMemory 纯读（OpenProcess QUERY_LIMITED+VM_READ）——零写零触
- 档读=python 内存内 sha256——值面零打印零落卷
- 未发任何 POST /shutdown 探针（空 token 探有 gate 空串巧合 theoretical 面——零赌纪律）

—— 小全（接力线撤·增量报备毕）
