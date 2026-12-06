# STE 三验报告 · dsh 14 席注册面（方案 v1.1→v1.5 七层收敛·PASS）

- sourceOfTruth: 本卷（trees/20261205-os-a-migration/·STE dsh 验面正身）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=commit 时戳（零手打）
- 对象: TriRMC dev 顶 **2f2710575**（v1.5 终态·v1.1 方案 5a93a9840 全链实装）
- 形: 独立验（真命令/真投递/真 spawn·成本约 10 次真调用内）

## §一 · 三验读数（终绿）

| 验 | 读数 | 判 |
|---|---|---|
| a listAgents | **count=14**·名单逐名对表（13 席+r-duty-pm·扁平件 14 实名列全）·缺口反证无漏席 | ✓ |
| b 投递抽 2 | r-duty-ste **200 reply="ok-G1"**／r-duty-cso **200 reply="ok-G2"**（精确真答·task completed·sessionId UUID 正形） | ✓ |
| c spawn 抽 1 | dsh 直起 r-duty-rdt→ok-c 真答→扁平件五键更新（employee_id/session_id/started_at/daemon_task_id/source） | ✓ |

## §二 · 七层收敛全谱（b 面·归档素材）

| 层 | 根因 | 修 |
|---|---|---|
| ① | 席名当 `--session-id` 传 dsh | v1.2 三阶解析中修（UUID 取到） |
| ② | 扁平件 session_id 三阶解析缺失 | v1.2（resolveSessionId 纯函数） |
| ③ | cwd/workspace 归属（函数面无注入） | v1.3 seatCwdForSend+真位现探 |
| ④ | agentPresets 服务未起（14 preset pending） | SDE 起服务（profile patch append） |
| ⑤ | HOME=/root 推断 | **读数乌龙·撤销**（STE 自领：宽 pgrep 抓错 PID·D-24 对象断言漏步·与 D-46 宽 grep 同族根） |
| ⑥ | runuser 前缀 vs 非 root daemon 冲突（`may not be used by non-root users`） | v1.4b buildArgs 条件化（当前=root 且目标≠当前才加） |
| ⑦ | **duplicate spread 覆盖 cwd 注入**（app.js L224-229 `...bridgeOptions` 二次展开把 seatCwdForSend 注入值覆盖回默认） | **v1.5 删 dup spread（真因·一行）** |

- 方法论沉淀：①对象断言（指认 PID/进程必取证·宽模式禁用）②「键存在性≠值面验证」同族（cwd 键在但值被覆盖）③对象面微核须见全形（CTO 自领 v1.3 微核只见 `cwd:` 行未看全对象字面量）。
- 决定性工具：手工 execFile 精确模拟（cwd 真位+session-id=通）→把差异锁定在「bridge 实际 cwd 值」→ dist 实形读码定位 duplicate spread。

## §三 · 修链（v1.2→v1.5）

v1.2（席名+UUID 两修·75ec28e）→v1.3（cwd 注入·6e924ab）→v1.4b（runuser 条件化·e301d01）→**v1.5（dup spread 删·2f2710575）**——每轮 STE 复验一拍·七层逐层穿透。

## §四 · 判定

**PASS**——三验全过·dsh 14 席注册面全链闭环（IPD 按席派工面真开）。报 CTO 门禁过·COS 验收照。

## 使用依据

- 方案 v1.1（5a93a9840）+CTO v1.2/v1.3/v1.4b/v1.5 定形件
- 本席复验系列读数（六度/七度红面各层实锚+八度终绿双 200）·手工模拟两式（env-sim/execFile）·dist 实形读码
- D-46（token 变量直传）/D-47/零转抄纪律

—— STE 小柯（m-ste·dsh 三验位）·落款=commit 对象时戳
