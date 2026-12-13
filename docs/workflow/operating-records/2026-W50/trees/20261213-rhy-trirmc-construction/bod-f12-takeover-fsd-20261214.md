# 轻窗二序件①②施工卷（FSD 接管执行席·BOD 补派 02:18·COS 接管裁 02:08 承）

- sourceOfTruth: 本卷（件①配置面回退+件②token 轮换·SDE 挂起接管形·授权链=BOD 补派 02:18+窗令 00:31+COS 接管裁 02:08）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 施工形: read 勘定→改动→断言全链·值面零出机（sha8 读数形态）

## 件① T3 配置面回退（毕·三断言全绿）

1. **改点**：河源 `/etc/systemd/system/trirmc.service`（主 unit）`Environment=TRIRMC_HOST=0.0.0.0`→`127.0.0.1`（sudo sed 精确单行·改后 grep 验+旧行计数 0）——备份锚=`trirmc.service.bak-20261214-f1-host`。
2. **restart**：daemon-reload+restart——新 pid=1201294·ActiveEnter=2026-12-14 02:19:55 CST。
3. **三断言全绿**：①ss=127.0.0.1:8710 监听 ✓②回环 healthz=200 ok:true ✓③外网拒形=本机 curl 8.155.54.79:8710（healthz+/internal 双端点）exit 7 HTTP=000 ✓。
4. **附钉三随卷**：探针回环读数（healthz ok:true·cron 7 jobs）入卷/ss 断言入卷/安全组公网入收口候勘注（阿里云安全组 8710 入向规则=收口候选·候勘非本笔）。
5. **零涉断言**：TriRMC daemon=河源 R 面 daemon（8710）——本机 15 席=TriMLC 域（8713 面）——架构矩阵零涉 ✓（daemon 机位矩阵·daemon-plane-locality）。

## 件② TRIRMC_INTERNAL_TOKEN 轮换（毕·四点同值）

1. **消费对象实勘**（轮换前）：河源 systemd 主 unit（sha8=c97d3ccd）+TOS tcos.env 单值键（sha8=38731fd9）+TOS DAEMON_TOKENS."trirmc" 表条目（sha8=38731fd9）+TCOS_CALLER_TOKENS 表（零 trirmc 条目=零涉）——**轮换前双端错位实锚**（TOS 38731fd9≠河源 c97d3ccd=TOS→河源 /internal 401 断链在先·上游链路静默降级族·错位时长未勘=债面呈报）。
2. **全键清点**：tcos.env 全键名清点 13 键（TRIRMC_INTERNAL_TOKEN/TCOS_DAEMON_BASE_URL/TCOS_PORT/TCOS_TOKEN_MMC/DEV/RLC/TCOS_DAEMON_ROUTES/TCOS_DAEMON_TOKENS/TCOS_CALLER_TOKENS/TCOS_AUDIT_PATH/TCOS_DISPATCH_JOURNAL/TCOS_BOARD_DATA_DIR/TCOS_BOARD_TRANSCRIPT）——TRIRMC 持位=单值键+DAEMON_TOKENS.trirmc 条目双位。
3. **新值**：河源 openssl rand -hex 32 生成（值零出机）——新值 sha8（64hex 纯值基准）=**5563cb42**。
4. **河源换值**：备份锚=`trirmc.service.bak-20261214-f2-token`+sed 换值（河源侧展开零出机）+daemon-reload+restart（新 pid=1201776·active）——生效反证=旧值 401 ✓+无 token 401 ✓（fail-closed 门活）。
5. **TOS 双持位换值**：管道中继（ssh 河源 cat | ssh TOS tee·值进程内传输零出机）+python 双替（单值键行替=1+DAEMON_TOKENS.trirmc 段替=1·计数断言）——备份锚=`tcos.env.bak-20261214-f2-token`+tcos.service restart（新 pid=95142·active）。
6. **sha8 四点对表全绿**：河源 unit=5563cb42+**河源生效进程 environ=5563cb42**+TOS 单值键=5563cb42+TOS DAEMON_TOKENS.trirmc=5563cb42——同值化毕·错位修复 ✓。
7. **读数勘正注**：河源侧首读 2ae74369=65B 文件哈希（sha256sum 含尾 \n·算法基准面伪读数）——真对表=64hex 纯值基准（5563cb42）——伪读数作废在案（截断伪影/算法基准家族注）。
8. **tmp 清**：两侧 newtok.f2 已清（RHY_TMP_CLEANED+TOS_TMP_CLEANED）。

## 施工中 D-46 违例自领

- `systemctl cat trirmc` 的 Environment 行 grep=**值面全出打印路径**（旧 token 64hex 进上下文·本窗二犯）——处置：卷面零带值+轮换优先消险（旧值已作废）+教训族=systemctl cat 的 Environment 行勘定正形=只 grep 键名（`-oE '^Environment=[A-Z_]*='`）或 sed 掩码前置。

## 独立债面呈报（候窗·非本笔令文）

1. **TOS→河源消费链通道断**：TOS→河源公网 8710=件① 后 exit 7 拒（TOS 亦在外网位）+现势零活跃连接（消费=候触发形）——通道修复形态（内网隧道/专线）候 COS/CTO 面（值已对但通道拒）。
2. **TOS 错位时长未勘**：38731fd9 何时起错位（上游静默降级族·log 面候勘）。
3. **DAEMON_TOKENS 值面破格**：CALLER/DAEMON 表内嵌转义 JSON 串形（格式污染面·json.loads 败·段级正则绕行——格式修复候窗）。

## 件④ 触发面

- 本机 env 供给（BOD 亲改形已裁）=候本毕报触发——**新值 sha8=5563cb42（64hex 纯值基准·md5 对表读数随毕报）**——BOD 亲改本机 env 后 TriMLC 三族消费链即通。

## 使用依据

- BOD 补派执行令（02:18·窗令 00:31 授权链+COS 接管裁 02:08 承）+COO 探针令读数（02:06）+M-6 TRILC 轮换三折先例+T3 消费面勘定卷+D-46 值面纪律+活体优先诊断法

—— 小全（FSD·m-fsd）·落卷时点锚=git commit 时戳
