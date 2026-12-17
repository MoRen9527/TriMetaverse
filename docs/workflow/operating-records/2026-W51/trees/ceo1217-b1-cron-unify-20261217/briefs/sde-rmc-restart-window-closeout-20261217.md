# SDE 执窗毕报卷 · RMC 门生效重启+ALLOWLIST 注入（准令=18:34 §四百三十五 D-39 径裁·COO relay 20:17 承达）

- sourceOfTruth: 本卷（执窗段毕报·runbook c6c9f7b5d 之执行正身·2026-12-17 20:17:21+08 执窗起·date 现查原值）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）

## §一、两件序执行（毕 ✅）

**②注入（先于①·串行硬序）**：api-token.env 备份（bak-b1-n4-allowlist-<ts>）→机内构建自 jobs.json（TRIRMC_CRON_COMMAND_ALLOWLIST·逗号 join）→单键原子写 fleet 属主——终形=**双引号+反斜杠转义**（单引号形被命令内嵌引号截断：file 523→systemd 读 522/6 项=引号位截断·env 引号腐蚀族变体如实录）→**终态 6/6 命令全匹配**（comma 1 例除外=gate 逗号解析设计约束·该作业未来 re-PUT 403·挂账 gate 编码演进）

**①重启四步（systemd 形适配）**：POST /shutdown→**404 not_found**（TriRMC 无此路由·TriRLC 同族纪律在 TriRMC 形缺席·如实录）→**降级形=systemctl restart**（等效冷启·env 刷新）→port/pid 轮询→systemctl start 幂等——PID 1208790→1586825→**1587597**（两轮：首轮 gate 不在链见 §二）·进程级 ENV-KEY-PRESENT ✓（/proc environ 实锚）·healthz ok ✓

## §二、雷钉变体如实录（落位≠生效的构建层缺项）

首轮重启后 D1 探针=400 validation 先拒（gate 未拦）——**src 落位≠dist 生效**：运行真身=dist（ExecStart=node dist/src/index.js）·n4 落位仅 src 层（gate 件+routes 注入）·dist 零 gate 实锚（grep command_not_allowed=0+gate.js 缺）→**补 npm run build（fleet 形·tsc 在）→二轮重启→gate 活**。dist 门件复勘=command_not_allowed×2+gate.js 在 ✓。教训并入：落位≠生效雷钉的 layer 谱=src→**dist 构建**→daemon 重启三层。

## §三、完工三断言（COO 单面）

1. **生效探针读数（双面）**：D1 非白名单 dummy→**HTTP 403 {"error":"command_not_allowed"}**（gate 活·拒面）✓；D2 白名单命令缺字段→**HTTP 400 {"error":"bad_request","message":"name is required"}**（过门达 validation·开面）✓——门先于 validate 序生效实锚
2. **jobCount 对照**：7→7→7（重启前/两轮重启后/探针后·store 零扰全程）✓
3. **pid/CIM 对表**：1208790→1587597 换新 ✓+/proc environ 键名面 ✓+journal 旁证「service started with 7 job(s)」（watchdog log 形缺席·journal 代之如实注）✓

## §四、过程如实录（五笔）

1. shutdown 路由 404→restart 降级形（同上）
2. dist 构建层缺项（§二）
3. env 单引号截断→双引号转义终形（§一）
4. fleet systemctl 权限缺（Test-A 无效化一笔·root 形重启定形）
5. jobs.json 命令长度漂移一笔（作业自改家族嫌疑·终态 6/6 全匹配不受扰）

## §五、挂账

- comma 含命令 1 例不可表示（gate 逗号解析约束）——该作业 re-PUT 403 已知有界·gate 编码演进（JSON 数组/file 形）候 CTO/CA-02 演进窗
- POST /shutdown 路由缺席（TriRMC vs TriRLC 族差异）——候 CTO 裁是否补齐（GracefulStop 面）
- dist 构建步骤未入 n4 落位三步——FSD 面候勘（落位工序补 dist build+restart 两步）

## §使用依据

- COO 准令 relay（18:34 §四百三十五·三条件照守①四步全护②值零出机③窗满即停）·runbook c6c9f7b5d·n4 brief 双锚·河源活体探针全链（值面零出机·命令内容零打印·指纹/计数面 only）
