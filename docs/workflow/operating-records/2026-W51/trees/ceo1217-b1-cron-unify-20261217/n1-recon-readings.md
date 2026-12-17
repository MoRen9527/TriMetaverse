# n1-recon 读数卷·四域 adapter 语义对表前置勘定（ceo1217-B1 树·只读零码面触）

- 树: ceo1217-b1-cron-unify-20261217·charter: ceo1217-B1·节点: n1-recon（14 点前窗勘定跑·COO 复核 PASS 11:24:17）
- 勘定窗: 2026-12-17 11:24-11:3x +0800（14 点前窗内 ✓）·落卷时点锚=git commit 时戳（D-47）
- 对表会材料卷（B 档动工前置件一·评估卷 §三）——n2 契约设计基

## 一·四域 cron API 现形谱（活体/仓面读数）

| 域 | 面 | schedule 形 | 时间形 | payload/命令形 | 白名单门 | job 存量 |
|---|---|---|---|---|---|---|
| **TriRLC 8711**（本机仓 src/cron 1354 行族） | 自有 engine（service/store/timer/types+scheduler/session-reaper） | **双形** {kind:"every";everyMs}｜{kind:"cron";expr;tz?} | ISO string（createdAt/nextRunAt 等 string） | 顶层 systemPrompt/command?/roleId?（roster 校验 skipped owner_not_active） | **有门** app.ts L250-256 `TRILC_CRON_COMMAND_ALLOWLIST` 逗号分隔精确等值（trim 后全等·不做前缀/通配）·fail-closed | —（healthz 面 20 job 前勘·评估卷） |
| **TriMLC 8713**（本机仓 src/cron 同构族） | 同 RLC 同构（**剥 CR 后唯二差=头注「TriLC」旧名+enabled 注段微异·类型面同构实锚**） | 同 RLC 双形 | 同 RLC ISO string | 同 RLC 顶层形 | **有门** app.ts L307 cronCommandHttpAllowed 同形镜像（**env 键=TRILC_CRON_COMMAND_ALLOWLIST 复用同键**·L4715/4774 两接线点） | 同 RLC 族（评估卷 20 job） |
| **TriMMC 8712**（sg 活体 ssh 只读） | **agent-core scheduler 共享形**（src/cron routes/service/allowlist-gate/command-handler/week-math 谱） | **三形**（agent-core CronSchedule kind 判别联合：at{atMs}/every{everyMs}/cron{cron;timezone?}） | ms 数字（createdAtMs/nextRunAtMs/state 族） | **payload 信封**（payload{command,cwd,runAs?,timeoutMs?}） | **有门·CA-02 N4a 已落** allowlist-gate.ts（TRIMC_CRON_COMMAND_ALLOWLIST 精确等值 fail-closed 403 拒形·**对齐 CA-01 R 面正形同形镜像**·N4a 注在） | 15 job（评估卷·degraded 设计内） |
| **TriRMC 8710**（河源活体 ssh 只读） | 同 MMC 族（健康读数 storePath=/srv/fleet/TriRMC/data/cron/jobs.json=**JSON store 实锚**） | 同 MMC 三形 | 同 MMC ms 数字 | 同 MMC payload 信封 | **活体无门**（河源 src/cron 零 allowlist-gate.ts——**本机副本面有 gate 件活体无=部署漂移实锚**·评估卷「RMC 无门」活体面仍真） | **活体 7 job**（healthz 19:2x 前勘：ok=true·degraded:true·consecutiveFailures=14 设计内形） |

## 二·正形候选勘（agent-core scheduler·TriCompany/packages/agent-core/src/scheduler）

- CronSchedule=**kind 判别联合三形**（at{atMs}/every{everyMs}/cron{cron;timezone?}）·computeNextRunAtMs 引擎
- CronJob=id/name/description?/enabled/schedule/**payload 信封**/staggerMs/state（nextRunAtMs/runningAtMs/lastRunAtMs/lastRunStatus/consecutiveErrors/lastDurationMs/runCount）·createdAtMs/updatedAtMs（ms 数字）
- 全套件=cron-engine/job-store/job-executor/backoff（BackoffPolicy+FAST_RETRY）/stagger/heartbeat-policy+__tests__
- **升格正形候选成立面**：M 面（MMC/RMC）已共享已验证——B 档=R 面两家 adapter（统一形→本地形翻译）·量级照评估卷 §四少一半

## 三·两族形差三轴实锚（评估卷 §一复验毕）

①存储轴：R 面 SQLite vs M 面 JSON store ✓②schedule 轴：R 面双形（every/cron·**expr/tz 字段名**）vs M 面三形（+at·cron/timezone 字段名——**字段名两族亦异**：expr≠cron/tz≠timezone）③payload 轴：R 面顶层 systemPrompt/command/roleId vs M 面 payload 信封 ✓——**没有两家全同构实锚复验成立**·**白名单门谱勘新**：四域门形 N4a 后=RLC/MLC/MMC 三域有门（精确等值族同构镜像）+RMC 活体无门（部署漂移）——评估卷「M 面无门」结论已被 N4a 闭（**升格契约必选件形输入更新：白名单门已三域同构镜像·RMC 面部署对齐=候 B4 式跨面项或 n4 差补面**）

## 四·语义对表会输入要点（n2 契约设计基）

1. schedule 三形并集：at/every/cron（R 面 adapter=every/cron 翻译+at 形 R 面**无原生承载**——at 形 R 面 adapter 落法=候 n2 裁量（拒绝/转 cron 表达/引擎补形——照 R 面引擎零改约束=at 形 R 面**不支持语义**契约注明·或 store 层补 at 行形候裁量）
2. 字段名归一：expr→cron/tz→timezone（adapter 翻译面）
3. 时间形归一：ISO string（R 面）↔ms 数字（M 面/agent-core）——契约正形=ms 数字（agent-core 形·M 面零改）·R 面 adapter 翻译
4. payload 归一：顶层形（R 面）↔信封形（M 面）——契约正形=信封（agent-core）·R 面 adapter 拆信封→顶层
5. 白名单必选件形：三域有门同构镜像（TRILC 键 MLC 复用+TRIMC 键）+RMC 活体无门——契约白名单段=「各域自门·统一形携 command 过各域门」+RMC 部署对齐候面（跨面项知会）
6. 存量兼容：cron-job-state-hygiene 纪律照守（nextRunAtMs 禁抹族）——adapter 零触存量 store

## 五·机位与活体面如实注

- 本机 TriRMC 检出（D:/Code/ai/TriRMC）=**副本面**（allowlist-gate.ts 等件领先活体）——权威位=河源活体（ssh 只读勘）——副本≠活体漂移实锚（部署对齐候面）
- TriMLC 本机仓=D:/Code/ai/TriMLC（8713 daemon 仓·活体同机）
- 跨机只读零码面触照守（MMC=sg 直连/RMC=河源 -J sg 跳板·值面零出机）

## 使用依据

- 评估卷 cpo-cto-unified-cron-api-assessment-20261207.md（§一实勘账/§三三档/§四会签）·DEM-030 cron 统一面章（company-demand-pool L412-424）·charter ceo1217-B1·四域活体/仓面读数（本卷 §一）
