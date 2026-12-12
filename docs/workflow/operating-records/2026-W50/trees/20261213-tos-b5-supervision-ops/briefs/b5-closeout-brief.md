# B5 两件收口 brief（B5-1/B5-2·监督/运维九件）

- tree: 20261213-tos-b5-supervision-ops
- author: FSD 小全（m-fsd）
- date: 2026-12-12T22:09:59Z（收卷时点现查原值）
- 交付锚: TriCompany **d8d9b9f**（sg 腿推讫 d3b18d2..d8d9b9f 快进·ls-remote 对表 ✓·GitHub 腿候网窗挂账）
- 同仓竞态注照守：窗三 caller 引用形改造错峰候 B5 后（本窗独占 src/os ✓）

## B5-1·监督器五件 — done（task-supervisor.ts + dispatch-journal.ts）

| # | 件 | 机械形 | 判据 |
|---|---|---|---|
| ① | 扫描全量非终态 | journal.list 硬顶 1000→**100000**（T-09 1001 件漏面退役）+count 对表截漏告警 | T-09 |
| ② | 未送达重驱 | dispatched 超 redriveMs（TCOS_WATCH_REDRIVE_MS 缺省 30min）且未重驱→同 msg_id 重发一次——`redrive_used` 一次性闸（DispatchTask 持久字段·journal `redrive_scheduled/sent/failed` 留痕） | T-11 |
| ③ | 催办带正文 | send description 增「—— 原任务正文 ——」段（task.message 全文） | T-11 |
| ④ | 有界并发 | 动作收集+worker 池（maxConcurrency=4 缺省·TCOS_WATCH_MAX_CONCURRENCY）——慢执行器单件不拖全队 | T-12 |
| ⑤ | 重启抖动 | lastSweepAt 内存面+**启动首轮缓扫**（boot 后 intervalMs 内不 sweep·防重启重复催办面） | T-17 面 |

## B5-2·board/server 四件 — done（board-store.ts + server.ts）

| # | 件 | 机械形 | 判据 |
|---|---|---|---|
| ① | board 加载降级 | loadMembers 坏 JSON try/catch（空表+`degraded` 标志·healthz 消费）——照常启动不拖垮派发 | T-15 |
| ② | 绝对路径强制 | 无 TCOS_DISPATCH_JOURNAL/TCOS_BOARD_DATA_DIR env=启动日志打印 cwd 派生**绝对路径并告警**（不静默带空账·告警形选型保兼容） | T-16 |
| ③ | healthz 扩字段+构建身份 | supervisor（last_sweep_at/interval_ms/startup_grace·T-17）+board（ok/degraded·T-15）+build（git_commit/started_at/node 版本） | T-15/17 |
| ④ | onAudit 接线 | 缺省构造 executor onAudit→audit journal `task_dispatched`（对账锚双域 id·D-46 零正文）+**OsServerOptions.dispatchExecutor 注入缝**（T-17 可测性·缺省零变） | T-17 |

## 自测

- **B5 白盒 `test/os/b5-supervision-ops.test.mjs` 9/9**：T-09 全量 1001 件最旧被催/T-11 重驱一次性+二 sweep 不再驱+催办正文含原任务/T-12 6 件慢执行器并发耗时<串行/T-05 r-local→r-cos 域 COS/T-15 坏 JSON 降级+dispatch 不炸+healthz degraded/T-16 绝对路径形/T-17 audit 接线（mock daemon 真执行形 task_dispatched 落痕）+healthz supervisor/build 段
- 调试实录：fixture config 解构缺（ReferenceError×5）+boardDir mkdir 缺+create 返回 {task,duplicate} 解构面（Invalid time value）+T-09 断言面修正（accept_timeout 催办 target=域 COS 为正确行为·T-05 同形自证）——T-15/T-17 案防挂形（daemonRoutes 伪键/mock daemon·真网络零触）
- **os 全族快照 74/75**（余 1=M1 环境形既有 fail·B2/B3/G1/B4 基线在案非本笔）·build RC=0

## 技术债务标记

1. supervisor lastSweepAt=内存面（重启归零+startup_grace 面——T-17 断言 2×intervalMs 内=重启后首轮 sweep 前读=last_sweep_at null 形——healthz 消费方须知）
2. list 硬顶 100000（超 10 万件任务账面再议分页 sweep——现役量级零虞）
3. T-16 选型=告警形（拒启形候 CTO 域裁——判据原文两形态二选一）
4. GitHub 腿两仓候网窗（sg 腿均对表 ✓）

## next_agent

B5-3 STE 门禁（deps 两件毕·已解锁：T-05/09/11/12/15-17+快照）；部署段 J8 复用+tri-deploy.sh 定稿随本批部署窗（窗三对表·协作项）；同仓窗三 caller 改造错峰候 B5 后。
