---
sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/sde-007-tree-stall-verdict-20261226.md
syncMode: 随卷快照
lastSyncedAt: 2026-12-26T08:41:55Z
executor: SDE（小布）
order: §1230 附·COS 分诊机械活性事件查证（tcos-liveness-wake 16:35 机械信·台账承录随巡检行）
---

# 007 树停滞机械信定性卷（三问全答·误报机理+判据修订候选）

## 一、三问答卷

### ① 007 树身份

`docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate`（W50 树·sg /srv/fleet/TriMetaverse 面）——**dem007 IPD gate 树**（CEO 12-07 立项·内含 dem030 子树族/TriMEM 部署环/starcity 前材料/roster-registry 等多环·大半环节已完成落卷）。

### ② 树状态=**挂账态·非真停滞**

- node-status.jsonl 尾行（sg 面 16:15 拍后实证）=`{"id":"HOLD","status":"hold",…}`——**CEO 23:43 三裁之一 007=B 停**：D2 施工停干净 checkpoint（stage1 DISCOVERY·state/journal/PRD 三件齐零在途）·候 dem030 契约 v1 抽取完成（1-2 天）后续建·**非废弃**。
- stall_sec=1135558 的来源=git log 末次触树 epoch+journal mtime 取 max（≈12-13T05:29Z）——B 停后树面零新笔=停滞数是真值，但**语义上是挂账等待，非施工断链**。

### ③ watcher 扫描面与误报机理（watch.log 时序铁证·UTC）

| tick | LP-01 行 | 判读 |
|---|---|---|
| 08:20:02Z / 08:25:02Z | **LP01_HOLD_SKIP** ✓ | HOLD 笔 sg 面 08:15Z 拍落地后 skip 正常命中·flag 复位 0 |
| 08:30:03Z | （无 LP-01 行·TICK missing=4） | **瞬态读数缺失**（hold 探 ssh 超时簇·sg 侧 16:30 拍负载窗） |
| 08:35:03Z | **LP01_STALL WAKE_DISPATCHED** | hold 读失败（空→skip 不命中）+stall 读成功（12-13 旧值）+flag=0 → 误发**单枚** |
| 08:40:03Z | LP01_HOLD_SKIP ✓ | 自愈·flag 复位 |

- **误报根因=瞬态读数错位三联**：①hold-skip 探针（第一路 ssh）瞬态失败 ②stall 探针（第二路 ssh）同拍成功 ③flag 恰被 08:25 green 复位为 0——三联齐发即误报；watcher 自带去重（flag=1 抑制重发）·08:40 起自愈。
- 事件定性=**误报一枚·单发·已自愈**；007 树挂账处置面（BOD/COS 知悉即可·免续办动作）。

## 二、判据修订候选（候 CTO 裁·闸脚本改动纪律照守）

liveness-probes.ps1=在役消费面（改动=在役行为变更·「CTO 裁＋显式呈报 BOD」纪律 gate-script-change-reporting 照守——本席只提案不动手）：

1. **red 去抖（双拍确认）**：WAKE 仅在连续两 tick red 时发（本案 16:35 红为孤立拍·16:40 即绿——去抖即全防）。
2. **hold 读失败 fail-safe**：$holdProbeRaw 为空/异常 → LP-01 标 `expected-inconclusive` 不进红判（skip 源是唯一 hold 探测器——其失败不得反向武装 WAKE）。
3. 阈值语义注记：300s 阈值仅对活跃树有意义；挂账树防护完全依赖 hold-skip——skip 读数可靠性=关键路径（与 1/2 互补）。

## 三、产出与知会

- 定性卷落 W52·知会 COS（分诊线回执）/COO（督办线）/CTO（判据修订候选裁决线·含在役脚本改动呈报形）。
- BOD 侧 wake 已达——随本卷知悉免处置（挂账态）。
- 与在途线零冲突（勘修窗 23:00+R2 timer 明晨照排）。
