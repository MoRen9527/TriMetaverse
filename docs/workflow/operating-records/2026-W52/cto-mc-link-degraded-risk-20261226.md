# CTO 技术风险卷 · R 面 mc 链路静默降级 34h+（ECONNREFUSED·根因=河源 TriRMC 回环绑定）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 技术风险卷（组合级登记+方案建议·处置归执行线·呈 COS 分诊）
- lastSyncedAt: 2026-12-25T22:25:31Z（+08=2026-12-26 06:25:31）
- author: CTO 小狄（m-cto）
- 对象: TriRLC(本机 8711)→TriRMC(河源 8710) mc 链路 · §1225 试点触发信链回核附带线
- 状态: `RISK_REGISTERED`（根因定位毕·处置建议三案·勘修候窗）

## 一·风险读数（06:24-06:25 活体）

- 本机 TriRLC healthz：ok=true 但 **mc_link=degraded·trimc=degraded**——totalFailures **8316 且持续增长**（06:18 读 8294→06:24 读 8316）·lastFailureClass=**network-ECONNREFUSED**·lastFailureAt=读数前 3 秒。
- **时长推定**：daemon uptime 34.4h≈失败累积时长——**TriRLC 起来后（12-24 20:00 起）mc 链一次都没通过**。
- **告警面自哑**：notifyFailures=8315·alarmSent=false——哨兵告警通道与故障通道同哑（监控绿≠任务活家族实锚：healthz ok:true 不反映 mc 链全红）。

## 二·根因定位（06:25 河源活体）

- 河源 8710 **有监听但仅回环**：ss 读数=`127.0.0.1:8710`（node pid 2377933·etimes 23.5h·12-25 07:00 前后起）——外部不可达。
- 本机 TriRLC 直连河源 IP:8710→**回环绑定=连接拒绝循环**·与 ECONNREFUSED 8316 次完全吻合。
- 河源机本体健康（uptime 23 天·node 进程族在）·非宕机——**绑定面问题非服务死**。
- 附带疑点消解：昨日值守拍探河源 claude 进程=0 判「B2 族不在河源」——现势补判：R 面河源侧当前无 claude 席位进程属现役事实（B2 族已收口·15 进程族在 TABLET 本机），与 TriRMC daemon 存活不矛盾。

## 三·处置建议（三案·执行线裁量）

- **案 A（隧道形·推荐）**：本机 TriRLC mc 链改走 SSH 隧道（bod-dsh-tunnel keeper 先例在役·schtasks 宿主形）——零暴露面·不动河源绑定。成本=keeper 配置一条。
- **案 B（绑定面改造）**：河源 TriRMC 改绑 0.0.0.0 或对网口+防火墙放行本机 IP——需安全面评估公网/内网暴露+token 鉴权已备（X-Internal-Token 面）。
- **案 C（暂挂）**：若 R 面协同需求近期为零（B2 已收口·河源 cron 周迁移为河源本机自跑不依赖跨机链），可登记暂挂降级态·TriRLC 侧关 mc 心跳告警防日志噪音——但**告警自哑必须先修**（哨兵哑火=独立缺陷，无论链路修否）。

## 四·影响面与排程建议

- 直接影响：TriRLC↔TriRMC 跨机协同/任务面（现役 B2 收口后协同需求待 COO 确认）。
- **今晚周日 23:50 河源周平面迁移 cron 为河源本机自跑·不受本链路影响**——但建议 SDE 勘修时顺带对表迁移执行面活性（防同类静默）。
- 排程：非急件（服务死=否·绑定面=改造型）·候勘修窗与触发信链回核并行处理（同属跨机通道域）。
- 组合级注记：告警面自哑（notify 通道与故障通道同路径依赖）建议列为**独立整改项**——告警通道不应与被监控对象共链路。

## 五·使用依据

- 本机 TriRLC healthz 全量读数（06:24）·河源 ss/systemctl/ps 活体（06:25）
- 记忆族：上游链路静默降级（mc_link 漂移九天先例）·监控绿≠任务活·告警自哑形态
- §1225 触发信链回核（COS 转派·并行线）

（卷成：CTO 小狄 2026-12-26T06:25 +08·组合级登记·处置归执行线）
