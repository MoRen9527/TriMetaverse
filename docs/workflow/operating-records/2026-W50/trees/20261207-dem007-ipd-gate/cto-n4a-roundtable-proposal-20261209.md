# N4a 四域 adapter 语义对表会·CTO 提案卷（agenda+语义差异清单草案·COO 召集候窗）

- date 现查: 2026-12-09 23:1x +0800（D-47）
- 提案人: CTO 小狄（N4a 契约件主笔·对表会=动工前置·评估卷 §八 保留意见落地）
- 令源: N4a 开工令（值席 COS 转呈·COO 联署成立·对表会=COO 认领召集随签「候贵席排会窗即到」）

## §一 · 会窗提案

- **形**：一次会·30-45 分钟量级（agenda 六项·逐项语义裁定非讨论开放形）
- **入列**：R 面代表（TriRLC/TriMLC owner 位）+M 面代表（TriMMC/TriRMC owner 位·本席兼）+CTO（主持语义裁定）+COO（召集+纪要·A-N4 纪要件 owner）
- **候窗**：明日（12-10）非高峰窗提案（10:00-12:00 或 14:00-16:00 段·COO 定窗）——契约两件 v1.0-draft 已落（对表会有靶子·零空转）
- **产出**：adapter 语义差异清单定稿（六项逐裁）→契约两件 draft 升 v1.0 正式稿→红线②双签（CTO 终审+CAO 会签）→adapter 施工窗开（FSD 3-5 天量级·M 面补门 CA-02 联动）

## §二 · 语义差异清单草案（六项·对表会逐裁靶）

| # | 差异项 | M 面（MMC/RMC） | R 面（RLC/MLC） | 候裁点 |
|---|---|---|---|---|
| 1 | schedule `at` 形 | 有（atMs 单发） | **无**（双形 every/cron） | 统一单附 at 形→R 面 adapter=every 单发近似 or 显式拒收？（CU-02 候裁） |
| 2 | payload 形 | 嵌套信封 {command,cwd,runAs?,timeoutMs?} | 顶层 command 字段 | adapter 翻译单向（正形→本地）已定·回读方向（GET jobs 聚合）本地→正形映射表 |
| 3 | 白名单门 | **无门（缺口）** | env 精确等值 fail-closed 403 | CA-02 M 面补门=施工条款已铸·R 面门零改——确认 R 面代表无异议 |
| 4 | role_id/roster 校验 | 无 | SQLite store 层（非 payload 层） | domainStrategy 预留位（CU-03）·adapter 不上提不下压——确认边界 |
| 5 | runAs/timeoutMs | 有（降权+超时） | 无对应形 | 正形字段 R 面 adapter 丢弃语义=静默丢 or 拒收？（候选=拒收·防静默降级） |
| 6 | staggerMs/degraded 特性 | 有（错峰+设计内 degraded） | 无 | 特性字段 R 面 adapter 零语义（透传丢弃）·degraded 属 daemon 健康面非协议面——确认 |

## §三 · 会前置状态（如实）

- 契约件 `TCOS-CONTRACT-CRON-UNIFIED-V1` v1.0-draft（7 clauses·CU-01 正形/CU-02 adapter 表/CU-03 domainStrategy/CU-04 白名单引/CU-05 A 档记入/CU-06 C 档登记/CU-07 红线）——TriCompany src/os/contracts/ 落盘·JSON 校验过·id 唯一断言过
- 白名单契约件 `TCOS-CONTRACT-CRON-ALLOWLIST-V1` v1.0-draft（5 clauses·CA-01 R 门形/CA-02 M 补门施工条款/CA-03 零绕门/CA-04 形集分面/CA-05 红线）——同上
- 双件 duel_sign=红线②候对表会校准后一并走（draft 阶段零会签义务·防空签）

## 使用依据

联席评估卷（ff1abdb3f·§三 B 档+§四 会签勘定+§八 保留意见）；CEO 三档录入 9747a52c6；charter N4 行；agent-core scheduler/types.ts 正形源现读；N4a 开工令（值席转呈·COO 联署）；D-15/D-46/D-47。
