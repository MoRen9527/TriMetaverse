---
sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-t1-tcos-dispatch-probe-20261226.md
syncMode: 随卷快照
lastSyncedAt: 2026-12-25T22:35:44Z
executor: SDE（小布）
order: §1231 T1 承接面对表（COO 派工·排工单 0073a1fbb·COS 联署 519af42f2 TS 2026-12-25T22:33:46Z·纯对表零变更）
---

# §1231 T1 施工卷：TCOS 8708 统一调度位承接面对表

时刻轨注：+08 现读（06:33-06:36 段）·front-matter UTC Z。

## 一、服务态（绿）

- 8708 **LISTENING**（node pid 152041·fleet·lstart 12-16 00:50:40·cwd=/srv/deploy/tricompany/releases/20261215T165040Z-93c1be0684c4）
- systemd `tcos.service`（TriCompany OS·star-city-39·12-11 自 sg 迁入）enabled·Restart=on-failure/5s
- `/healthz` → **200**：`{"ok":true,"service":"tri-company-os","port":8708,"routes_loaded":true,"auth":{"caller":true,"daemon":true},"uptime_s":884693(≈10.2 天),"supervisor":{"last_sweep_at":"2026-12-25T22:35:09Z","interval_ms":30000},"board":{"status":"ok"},"node":"v22.23.4"}`
- 资源承载：avail=5780MB·load 0.25（14 天 uptime）——余量充裕

## 二、调度能力/巡检 job 承载面（绿·附黄注记）

- 构建内调度族模块在位：**cron-adapter.js / dispatch-proxy.js / employee-scheduler.js / fade001-workflow.js**——调度/派工/巡检承载能力形态齐备
- **supervisor 环活体在扫**（30s 间隔·last_sweep 现读前 35 秒）——常驻轮询面已实证运转
- 黄注记：**巡检 job 注册路径未实测**（现职 supervisor/board 面·patrol job 尚未注册——T3 迁移即首验·T4 双跑对表为准）；路由面未逐条勘（routes_loaded=true·细节候 T2 设计对接时实勘 API 形）

## 三、派工通道形（确认）

- **8708 仅绑 127.0.0.1**（loopback-only·与 R 面 TriRMC 8710 同族形态）——跨机直连不可达（ECONNREFUSED 形）·零暴露面
- **通道形=ssh→tcos 本机→127.0.0.1:8708**（TOS ssh 通道现役·O1/THC 先例）；T3 巡检拍落 TCOS 本机执行（本机 cron→本机 API·零跨机依赖）则 loopback bind **非缺陷反为优点**（零暴露）；远程 API 面如需=ssh 隧道形（bod-dsh-tunnel keeper 先例）
- API 带鉴权层（auth caller/daemon 双真）——派工凭据面候 T2 对接时对表（值面零入卷纪律照守）

## 四、三态判定

**总判=绿**（T3 前置满足）——服务态绿/调度能力绿/承载面绿·附黄注记一条（job 注册路径未实测·T3/T4 首验项）+通道形一条（loopback-only·T2 设计须按「本机执行或隧道」二择定形）。

## 五、读数依据

- tcos 活体现探两轮（06:33/06:36 +08·ss/healthz/systemd/ps/构建目录只读）·零变更零触
- 门槛产出按排工单 §二 T1：三态+通道形齐——呈 COS+COO·T2 定形门=T1 绿✓
