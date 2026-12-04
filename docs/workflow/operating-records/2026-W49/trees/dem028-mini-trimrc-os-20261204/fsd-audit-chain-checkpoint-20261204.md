# DEM-028 FSD checkpoint·验收④审计链毕+⑤基线读数（六验收件全谱达）

- 执行: m-duty-fsd（主码席）；令面=CTO ④点名启（三锚裁形）+⑤基线对读数指示
- 交付锚: **TriRMC dev a39e926**（推 sg ✓·单笔 revert 一键形）
- 现查: **2026-12-04T04:0xZ**（D-47）

## 一 · ④三锚落地对表

| 锚 | 落地 |
|---|---|
| ①append-only journal | src/os/audit-journal.ts（三事件型 executor_registered/config_published/task_dispatched·时间戳+三值+任务 id·D-46 载荷零敏感·零 throw） |
| ②读面机器可读 JSON | GET /v1/audit?limit=N（未启用=404 audit_not_enabled·CLI 直读=journal.read API） |
| ③对账锚 | executor onAudit 载荷 **daemon_task_id**（OS task_id ↔ daemon 回执 task id 同事件链） |

## 二 · E2E 证据链（8715 b 实例实测）

register + config_published + task_dispatched 三事件全落 → GET /v1/audit 读面通 → **对账锚：os_task_id=tk-os-audit-1 ↔ daemon_task_id=task_3**（真派发 ok:true reply=AUDITOK）——证据链一条成立（CTO 裁「不必全量对账系统」）。

## 三 · ⑤基线对比读数（8710 基线 pid 1110066）

- healthz：**ok=true·service=trirmc·mcLedger=ok**
- cron：**enabled=true·jobCount=0·degraded=false·consecutiveFailures=0**
- 存活性：pid 1110066 在役 19m+（cmd=node dist/src/index.js）
- 回归面证据：本席全部改动（OS 新件+挂接缺省 off）后基线实例在役零扰——全仓测试 145/115/6/24 同款（6 fail=SSE/chat 预存族）
- 8710 桥面 502=dsh 环境面缺（基线实例未配 dsh 依赖·非本席链·b 实例已证全链）

## 四 · 六验收件全谱现势

| # | 件 | 现势 |
|---|---|---|
| 1 | OS 独立起停（断网照动） | OS 侧自证✓（双向完整联测候 STE/CM 面） |
| 2 | 配置下沉闭环 | **端到端通✓**（publish→拉→apply→noop） |
| 3 | dsh 驱动通 | ✓（E2E ok:true AUDITOK/PONG·T2 前缀修） |
| 4 | 审计链 OS 侧可读 | **✓**（journal+读面+对账锚证据链） |
| 5 | 回归不破 | 基线侧读数✓（healthz/cron/存活性）+全仓测试同款——完整门候 STE 判 |
| 6 | 跨域实证 | ✓（全程 TriMMC 席组远程） |

## 五 · 残面

1. STE 门禁/验收判读面（六件收口裁定归 STE+COS）
2. 瘦身第二段=候验收销账后独立窗（CTO 裁）
3. OS 服务宿主化（systemd/tmux 常驻）=部署窗面候 SDE
4. 8710 基线 dsh 环境面（旁路观测·非本席链）

## 六 · 使用依据

CTO ④点名+⑤指示令面；audit 白盒 4 例+E2E 实录；TriRMC a39e926 diff；8710/8715 实探读数

## 七 · 口径注（STE 门反馈回填·2026-12-04）

1. **测试口径如实注**：本卷及前卷「全仓 145/115/6/24」= `test/` **顶层 *.test.ts 子集**跑法
   （`find test -maxdepth 1`·不含 test/fade001|test/orchestration|test/e2e 子目录）；
   字面 `npm test` 全量=731 tests（STE 以字面+基线对照 521a7fb（690/683/7）证零新增=权威判）。
   后续 checkpoint 增列双口径（顶层子集+字面全量）。
2. **main auditPath 注入面**：`start:os` 起法 /v1/audit=404（auditPath 仅测试/E2E 构造注入）——
   env 注入一行形（TRIRMC_OS_AUDIT_PATH→opts.auditPath）候 CTO 裁是否销账前补。

## 八 · CTO 补笔令回填（2026-12-04·销账前最后一件）

- **交付锚：TriRMC dev 30a98aa**（推 sg ✓·单笔 revert 形）
- 补形：resolveOsAuditPath 导出函数（env TRIRMC_OS_AUDIT_PATH 可覆·缺省 cwd data/os/audit.jsonl 绝对路径自动创建·data/ gitignore 零入库）+main 注入——**生产起法 /v1/audit 可读**（验收④判据生产形成立）
- 白盒 +1（env 可覆/缺省形）——audit 族 5/5·OS 白盒总 **45/45**
- **生产形稳态实测**：build:os→TRIRMC_OS_PORT=8714 start:os→GET /v1/audit **200**→publish→entries=[config_published] 可见→data/os/audit.jsonl 落盘→stop 干净
- 全仓顶层子集 145/115/6/24 零新增
