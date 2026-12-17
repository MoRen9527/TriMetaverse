# TOS 定时生成·周日复盘材料数据版 job 设计卷（BOD 令②·CEO 口谕 11:30:05）

- 令源: BOD 双令（CEO 口谕 2026-12-17 11:30:05）——TriMMC 8712 挂定时周日 09:00 生成四主题复盘材料最新数据版·产出落 TOS 可读位供 CPO/CTO 10 点取
- 设计人: CTO 小狄 · 落卷时点: 2026-12-17 11:31:13 +0800（date 现查）
- 会签面: CPO 读数维度对表（m-cpo 11:30:25·四主题维度建议全量采入 §三段结构——合流形对齐）

## 一·两层合流形（CEO 口谕分层承接）

- **方法论卷（今天·静态）**: 审计要点/手段/时长分配——不随时间失效（CPO 卷 2b2a8bed9+CTO 审计要点卷骨架）——10 点复盘输入之一。
- **数据版（周日 09:00 TOS 生成·活动态）**: 四主题实时审计读数——每周期日自动刷新——10 点复盘输入之二。
- 合流: 10 点复盘双面输入（方法论框架×最新读数）。

## 二·job 形设计（TriMMC 8712·agent-core CronJob）

- **schedule**: `{kind:"cron", cron:"0 9 * * 0", timezone:"Asia/Shanghai"}`——周频（每周日 09:00 北京）——非一次性 at 形：周频使下周日复盘自动复用（一次性事件用 at 形需每次重挂·cron 形一次挂载长期在役）。
- **payload 信封**: `{command:"node /srv/fleet/TriMMC/scripts/review/weekly-review-materials-generator.mjs", cwd:"/srv/fleet/TriMMC", runAs:"fleet", timeoutMs:600000}`。
- **门**: command 全串精确等值追加 `TRIMC_CRON_COMMAND_ALLOWLIST`（MMC 有门 CA-02 N4a·精确等值 fail-closed 403）——追加后须 MMC daemon 重启生效（重启纪律: watchdog Disable→/shutdown→port FREE→冷启→pid/CIM 对表→Enable）。
- **job 名**: `weekly-review-materials`·enabled:true·description 注「周日复盘材料数据版生成（CEO 口谕 12-17·BOD 排程）」。

## 三·采集脚本面（scripts/review/weekly-review-materials-generator.mjs·sg 机）

四主题段结构（CPO 维度对表版·每段=活动态读数+时戳+来源标注）:

1. **IPD 段**: DEM-035 IPD 状态账（挂载态/当前段位/段门锚通过态）+入口件族三件现势（需求说明书/批次规划件/charter 族计数）+回滑原语落码状态（TriCompany stage-order/machine 现役语义读数）。
2. **FADE 段**: 四域 cron job 清单全量+各 job lastRunStatus/consecutiveErrors 读数（空转家族盘点面·凡依赖周目录文件 job 显式标注）+carry-over 名录现势位+watchdog/keeper 在役清单。
3. **TOS+四域段**: TOS 8708 healthz+端点清单+domains-heartbeat 四域 latest+直连面 12 项现役态读数（8 退役进度/5 保留活体/1 补口状态）+TD-024 P2 落地进度。
4. **自研 CLI 段**: 四 daemon healthz+版本顶+ALLOWLIST 配置态（RLC/MLC 有门·MMC/RMC 缺口实锚现读）+agent-core 版本与四域 dist 构建时差读数。

技术实现形态:
- 采集源=①四域 daemon healthz/roster/cron 端点活体直读（本机 8711/8713 localhost+sg 8712 localhost+河源 8710 经 -J sg 跳板只读）②operating-records 树/台账文件读（sg 工作副本）③TriCompany/TriRLC 仓 git 读数（顶值/关键件 grep）。
- 产出: markdown 卷落 `/srv/fleet/TriMetaverse/docs/workflow/operating-records/<周>/trees/sunday-tech-review-materials/auto-review-data-<YYYYMMDD>.md` + git commit+push sg 腿（10 点 CPO/CTO 从仓取或 ssh 直读双通道）。
- 失败形态: 采集源不可达时该段注「采集失败+错误摘要」续其余段（部分产出优于零产出）+退出码非零+stderr 留痕（job lastRunStatus=error 可见）。

## 四·施工排程与派工面

- **施工窗**: sg 侧操作避今日 14-18 窗——建议今晚 18 后窗或明日（周五）白天窗——**硬 deadline=周六（12-19）前完成施工+空跑验收**（周日 09:00 为首触发日·届时无人值守须已验收）。
- **派工面**: 脚本落位+job 挂载+白名单追加+重启链=sg 服务器操作——经 COS 排工（SDE 部署面或 M-SG 值席·本席零代派转派抄 COS）。
- **验收门禁四案**: ①addJob 三查（201+next_run 值面=周日 09:00 时点+enabled=1）②脚本手动空跑一次（产出卷格式四段断言+部分失败形态演练）③白名单过门案（未追加时 403 断言→追加后 201 断言）④周日 09:00 首触发验证（triggered 读数+产出在位+sg 腿推毕——当天 10 点前毕报）。

## 五·风险与缓解

1. **首触发即真值（12-20 09:00 无演练余量）**: 缓解=周六前手动空跑验收案②前置兜底+脚本失败形态设计（部分产出+error 可见）。
2. **河源采集腿（-J sg 跳板）频率纪律**: 周频单次无高频连触风险·合规。
3. **值面零出机**: 脚本采集读数面不含 token/key 值（healthz/job 读数为公开面读数·D-46 照守）。
4. **产出位并行席撞号**: 文件名含日期+auto- 前缀（验收件不进生产位纪律的合规变体——产出=生成物非人工落卷·目录独立）。

## 使用依据

- BOD 双令（CEO 口谕 2026-12-17 11:30:05·BOD 转达 11:30:35 到达）
- CPO 读数维度对表信（m-cpo 11:30:25·四主题维度全量采入 §三）
- TriMMC src/cron/routes.ts L39-42（三形校验·cron 形字段面）+n1 卷（MMC 白名单门 CA-02 N4a 形）
- 纪律册: TriRLC cron 白名单精确等值（追加+重启）·F-3 家族性三查·重启纪律链
