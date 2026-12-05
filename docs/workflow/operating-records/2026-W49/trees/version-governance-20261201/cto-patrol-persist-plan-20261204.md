# 巡检持久化转宿主面·技术方案（CTO·COS 派工·2026-12-04）

## 元信息头

> 版本: `v0.3.0`（+CT-记录：电池策略 WakeToRun 禁用形实锚·12-05）
> version_approved_by: `pending`
> cao_reviewed_by: —
> cao_review_at: —
> cao_review_ref: —
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/version-governance-20261201/cto-patrol-persist-plan-20261204.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-05T09:14:35+0800`（现查原值）

- 令源：COS 09:24 派工（BOD 令转）——会话级 cron 三次丢跳（12-03 09:28／12-04 08:27／09:07）·根因之一=S0 低电量待机（Kernel-Power 506/507·如 08:12:52→08:42:04）期间会话级 cron 不跑·且随会话结束消失。
- 约束：①信到箱≠信到人·须唤醒 ②避开 :00/:30 ③无窗纪律（D-29）④会话重启后可用·投递目标唯一 ⑤待机态下 schtasks 执行/唤醒须答。

## §一 现役勘读（活体）

| 件 | 形 | 判 |
|---|---|---|
| 会话级 cron（COS 现用·20min 7/27/47） | ScheduleWakeup/会话 cron | **弱**：会话死=消失；待机=不跑 |
| `Notify-Poller`（schtasks·wscript） | notify-track sync+toast+pending 计数 | **只落箱+toast=不唤醒**（约束①不满足） |
| `Seat-Watchdog`（schtasks·wscript） | 席位存活拉起 | 席级保活（拉起=重建非续） |
| `trilc-wake-tunnel-keeper`（schtasks·LogonTrigger·无限循环） | ssh 隧道保活（18713→8713） | 名含 wake 实为隧道 keeper·非会话唤醒 |
| `claude --resume <id> -p "<prompt>"`（CLI 2.1.336 实读） | **「若会话已在运行=投递·否则起副本并告知」** | **=会话外→会话内唤醒通道** ✓ |

## §二 方案（推荐 B·A 为对照）

**B·宿主 cron 直投会话（推荐）**：

```
schtasks「COS-Patrol-Tick」(每 20min·:07/:27/:47·WakeToRun)
  → wscript launcher.vbs（D-29 无窗）
    → powershell tick.ps1：
        1) 读「COS 会话 id」真源位（文件·由 COS 启动器写入·席位重启后重写=约束④唯一）
        2) **前置探测**（COS 硬要求 09:28·未运行不起副本只告警）：进程面核该会话活（运行中才投；不活=跳过投递+log 告警「COS 会话不活·候 Seat-Watchdog」——**永不主动起副本**〔授权面归 CEO 明示〕）
        3) `claude --resume <cos_session_id> -p "<巡检 prompt 原文>"`（运行中=投递唤醒）
        3) 落 tick.log（时戳/RC/会话 id）+失败 toast
```

- **约束对表**：①`--resume -p` 对运行中会话=投递=**真唤醒**（非落箱）②:07/:27/:47 避 :00/:30 ③wscript 无窗（现役 keeper 同形）④会话 id 文件=启动器写（**COS 席启动器须加一行写 id**——Seat-Watchdog 拉起后自动重写）⑤**待机面见 §三**。
- **prompt 形**：`/loop` 原巡检 prompt 原文（tick 只投递·逻辑仍在会话内=COS 现役巡检 prompt 零改）。

**A·会话内 cron+防待机（对照）**：保现状+电源面改不休眠——**不满足**约束④（会话死即消失）→**不采**。

## §三 待机态答（约束⑤）

- **schtasks 待机行为（Windows 实义）**：默认「仅在计算机使用交流电源时运行」+**「唤醒计算机运行此任务」（WakeToRun）**——现代待机（S0 低电量）下 **WakeToRun 可把系统拉出待机执行任务**（条件=电源策略允许·AC 供电时可靠；电池供电时部分策略禁唤醒）。
- **本次实锚**：08:12→08:42 待机 30min 期间会话级 cron 零跑=schtasks 是否也停须一次实测——**方案内置探针**：tick.ps1 每拍落 log·**待机后首拍核对 log 缺口**（缺口=schtasks 亦停→升级电源面）。
- **结论**：**B 方+WakeToRun=待机下最大概率执行**；若实测仍缺→**电源面候 CEO 裁**（「不睡眠/仅屏幕关」=根治·与今晨 power 面同族）。
- **CT-记录（12-05 09:13 巡检实锚·电池策略 WakeToRun 禁用形）**：healthz `power={percent:81, acOnline:false, lastReadAt:2026-12-04T14:56, lastWakeSeenAt:2026-12-05T01:12}`——**AC 未接**；COS 面实锚=昨夜 8.5h 待机（506/507 22:57→07:25）+07:25 醒后至 09:13 约 1h48m 无巡检落卷（醒后恢复延迟同族）——**WakeToRun 在电池供电下被禁=由「可能」升「高度可能」**。**探针判据（待机窗验）**：待机后首拍核对 tick.log 缺口（缺口≥2 拍=电池策略禁唤醒实证）；**该实锚随本卷上报**（电源面裁件补强料=acOnline:false 原始读数）。

## §四 排期（SDE 施工）

| 步 | 件 | 估 |
|---|---|---|
| 1 | tick.ps1+launcher.vbs（读会话 id 文件→`--resume -p`→log） | 0.5d |
| 2 | COS 启动器加「写会话 id」行（Seat-Watchdog 拉起后自动重写） | 0.5d |
| 3 | schtasks 注册（:07/:27/:47·WakeToRun·D-29 无窗）+活体验证（投递到会话=巡检 prompt 跑） | 0.5d |
| 4 | 待机探针窗（一次待机→首拍 log 核对） | 候窗 |

- **验证门**：①运行中 COS 会话收 tick→巡检 prompt 真跑（会话内有回应）②会话未运行时告警落 log ③无黑窗 ④避 :00/:30。

## §五 风险

- **双开撞号**（今晨席双开·候 BOD 核）：会话 id 文件=唯一真源·启动器**先清旧 id 再写**；`--resume` 对已运行会话只投递不起副本（CLI 语义）。
- **投递风暴**：tick 20min 一拍=与现役节奏同·无新增负载。
- **待机不执行**：§三探针+电源面候裁兜底。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
