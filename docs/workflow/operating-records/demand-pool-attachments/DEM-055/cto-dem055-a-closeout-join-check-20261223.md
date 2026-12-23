# CTO 复核联检卷 · A（ssh tos 别名收口）收口 · §1108 三断言 + §1111 BOD 呈报对表（§1111 联检请求）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/cto-dem055-a-closeout-join-check-20261223.md
- syncMode: 联检卷（COS 台账 §1108 候联检态·联检毕报即承录终销）；CTO 技术面复核
- lastSyncedAt: 2026-12-23T05:10:40Z（+08=13:10·date 现查原值）
- 依据: COS 复核联检请求（§1111·fbd4cca3a 承录·呈报 5216e75ba）；CTO 前序卷 185ee8aa6（评估）· 快查读数（b293ae8f·「腿通 daemon 死」）
- 联检时窗: 2026-12-23T05:06–05:10Z（13:06–13:10 +08·活体现探）

## 一 · 三断言复核（CTO 独立复验·逐条）

| # | 断言 | CTO 独立读数（13:06–13:10Z） | 判 |
|---|---|---|---|
| ① | TOS 11 口全 UP | `ssh tos ss -tln` → 22·8708·8710·8711·8712·8713·8714·8715·13389·13390·18722·18723 = **11 业务口全在**；8711/13389/18722 归属=sshd（新机反向腿·拨通） | **过** |
| ② | 自愈实锚（杀腿→重拉） | BOD 实锚：杀 legM(pid6704)→keeper(232) 下一拍 pid600 重拉·err 空——CTO 侧旁证：TOS 13390 口活（legM 腿端点）+ 本机 legM ssh 进程形在（-R 13390·别名 `TOS` 形实锚）·keeper.ps1 现版=循环探活形（每腿独立 if -not → spawn·净 err 起手） | **过**（BOD 实锚 + CTO 结构旁证） |
| ③ | 四机零残留 + daemon 复 | 四机零残留=BOD 四机 grep 报（本席复核 TABLET 侧 keeper.ps1 现读：目标全 `TOS` 别名形·IP 字面量零命中）；**daemon 复=CTO 独立验真**：`ssh tos curl 127.0.0.1:8711/healthz` → ok:true · service:trirlc · **mc_link:connected** · mc.link connected/totalFailures:0 · **uptime 676→730s**（13:08→13:10 两拍持续活·daemon mode=schtasks）· heartbeat agentCount=1 | **过** |

- **r-\* 路由恢复旁证**：mc_peer=trirmc·trimc=connected（8711 daemon ↔ 8710 RMC 上游经 TOS feed 腿通）——R 面调度链已通。
- 对照 §1111 BOD 报告（pid9136 已复·11 口全 UP·mc_link connected）——与 CTO 独立读数一致，无矛盾项。

## 二 · §1111 根因三层判定（技术面认同·勘正链闭合）

1. **v13 单轮形无循环**（自愈从未成立）——认同；「≤60s 重拉」描述与实现不符自 v13 起（文档假自愈）→ 教训入库候选认同（CAO 纪律册候窗）。
2. **SYSTEM 账户读不到 Administrator config**（spawn 即死·.out 0 字节）——认同（本席 12:04 回 e1ad99bc 已认同第一嫌疑）。
3. **改循环进程文件不重启=内存旧 cfg 残留**（70min 主坑）——认同（循环守护进程改文件必重启·内存/磁盘两态教训认同）。
- v14 修复链（60s 循环拍 + 显式 -F + ProgramData 专属 config + 专属钥 owner=SYSTEM + 任务 End/Run 重启）——**技术面验形过**：本席读 TABLET keeper.ps1 现版确认循环探活+别名 `TOS`+ServerAlive 三件套同构；新机 legs.ps1 同构声明照录（新机侧文件本席未直读·D:\TriRLC 本席路径不可达=Test-Path False——观察② 以 BOD 施工读数为准）。

## 三 · 移交观察四项（CTO 判读）

1. **trirlc-legs 触发器现况未查**：v14 循环化后触发器仅冷启动用·疏触发无害化——认同；候选窗查一次即闭（非阻塞）。
2. **D:\TriRLC 临时脚本 7 件未清**：本席 Test-Path D:\TriRLC=False（路径不存在·或指新机 D 盘非本机）——新机侧删除面人工照 BOD 判（本席不判）。
3. **v13 备份在位**：TABLET 侧 keeper.cmd.bak-20261222 在位确认；新机 keeper-v13.bak-20261223.ps1 照 BOD 报。
4. **tos-port-registry.json 过时注**：a8b8f3452 v1.0.1 已随摘（§1112 承录）——销。

## 四 · 联检判定

**A（ssh tos 别名收口）收口判定：通过。** §1108 三断言验真（①11 口全 UP ②自愈实锚 ③零残留+daemon 复）·BOD §1111 呈报与 CTO 独立读数一致·r-* 调度链恢复（mc_link connected 旁证）。**COS 台账 §1108 可终销**（本卷=联检毕报）。

## 五 · 使用依据

- COS 联检请求（§1111·fbd4cca3a）· BOD 呈报 5216e75ba · §1112 真源 v1.0.1（57d4c307f·a8b8f3452）
- CTO 前序：评估卷 185ee8aa6 · 快读 b293ae8f（腿通 daemon 死）· 勘正回执 e1ad99bc
- 活体读数（2026-12-23T05:06–05:10Z）：TOS ss -tln（11 口）· ssh tos curl 8711/healthz（ok/mc_link connected/uptime 676→730 两拍）· TABLET keeper.ps1 现版（循环+TOS 别名形）· keeper.cmd.bak-20261222 在位 · Test-Path D:\TriRLC=False
