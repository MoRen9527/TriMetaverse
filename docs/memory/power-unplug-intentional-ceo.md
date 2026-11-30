---
name: power-unplug-intentional-ceo
description: 本机（Surface Pro 7+ 值守机）断外电系 CEO 主动拔插头非故障——电源告警只看电量水位不看 AC 态
metadata:
  node_type: memory
  type: feedback
  originSessionId: e887ddf3-dac4-4e15-8291-466a72a3b389
  modified: 2026-11-30T01:58:21.552Z
---

CEO 2026-11-30 09:58 勘正：本机外电断开=**CEO 主动拔掉电源**（规律性行为·非系统故障非松脱）。此前 BOD/席位三次「外电断·请插电」告警全部误判意图（2026-11-29 22:26/2026-11-30 01:26/09:27 三案）。

**Why**：把「外电断开」当故障告警=对 CEO 主动行为反复打扰；真正要紧的只是「剩余电量能否覆盖在手工作」。

**How to apply**：
- 断电事件本身**不告警不催插电**；只在「电量水位 × 当前负载」构成实际威胁时才报（经验线=全席活跃 11-14W 时余量 <2h 报·如 <40%）；
- 报告形=「电量 X%·按当前负载约 Y 小时·是否继续当前排面」供 CEO 决策，不预设「请插电」结论；
- CEO 自己会在需要时插电（夜里 01:41 即是）。
- 关联：[[m-plane-duty-workspace-design]]（本机=值守机但物理使用自由在 CEO）。
