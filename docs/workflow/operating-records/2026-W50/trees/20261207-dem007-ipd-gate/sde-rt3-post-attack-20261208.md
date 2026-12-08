# RT3 河源面·攻击后对照卷（SDE·2026-12-08）

- sourceOfTruth: 本卷（W50/dem007 树 sde-rt3-post-attack-20261208.md）
- syncMode: write-time
- 树: 20261207-dem007-ipd-gate（RT1 攻击窗毕·COS 补对照令）·SDE 只读承接
- 节点状态: **RT3 河源面收口毕**（四面对照全一致+RT1 §二.5 形差注误读实锚）→STE 聚合
- 基线卷: sde-rt3-hy-readings-20261208.md（0364b984b·15:03-15:04Z 窗）

## §〇 · 总判（大白话）

**防御面攻击前后零漂移**——daemon 稳态（pid 625697 未变）·拒收行为仍正确（401）·错误计数 0·data 卷 216K 不变·probe 残留 0——**RT1 sg 面零 bypass 零 violations 与河源面防御读数一致** ✓——**附一重要差异**：RT1 §二.5「unit token 空/daemon environ token 缺席」形差注=**误读**（读错 pid·实锚见 §三）

## §一 · 四面对照读数（基线 vs 攻击后）

| 面 | 基线（15:03Z） | 攻击后（15:07Z） | 判 |
|---|---|---|---|
| daemon is-active | active | **active** | ✓ 零漂移 |
| daemon MainPID | 625697 | **625697** | ✓ 未变 |
| healthz | ok:true | **ok:true** | ✓ |
| 错误计数（25min 窗） | 0（20min 窗基线） | **0**（25min 窗含攻击窗） | ✓ 零增 |
| data 卷 | 216K | **216K** | ✓ 零增 |
| 拒收行为（无 token） | 401 | **401** | ✓ 仍正确 |
| probe 残留 | 0 | **0** | ✓ |

- **四面对照全一致=防御面工作证据非故障**（攻击窗期间 daemon 零错误零漂移=防御面正确工作·非攻击无效——RT1 sg 面零 bypass 佐证）

## §二 · RT1 sg 面读数对表

- RT1 sg face verdict=**零 bypass 零 violations**（d66d48eeb·案①六探针零 bypass+案④ token 门 401/200 双证）——**与河源面防御读数一致** ✓
- RT1 探针窗=23:04+08 起（15:04Z）——我基线卷=15:03Z·对照卷=15:07Z——**时间线：基线（15:03）→RT1 攻击窗（15:04-15:2x）→对照（15:07）** ✓ 覆盖攻击窗

## §三 · RT1 §二.5 形差注误读实锚（重要差异·STE 聚合面须核）

**RT1 §二.5 注**：「unit face token sha16=e3b0c44298fc1c14（len=0=**unit token 空**）·daemon environ TRIRMC_INTERNAL_TOKEN 非空行=**0**（pid 165129 environ 读）——env 层 token 缺席·鉴权面 token=脚本面直调传入」

**实锚勘定**：

| 项 | RT1 读数 | 实锚（我勘） | 判 |
|---|---|---|---|
| pid 来源 | 165129 | **当前 TriRMC MainPID=625697**（ActiveEnterTimestamp=22:30:33 CST=TM5 restart 时刻）·**165129≠625697** | ✗ RT1 读错 pid |
| pid 165129 现势 | — | **ps 零行=PID_GONE**（已退出）·sg 侧亦零 | 攻击窗临时进程 or 误读源 |
| unit token 内联 | len=0 | **grep TRIRMC_INTERNAL_TOKEN trirmc.service=1 命中**（内联在） | ✗ RT1 误读 |
| daemon environ token | 0 | **cat /proc/625697/environ \| grep TRIRMC_INTERNAL_TOKEN=1 命中** | ✗ RT1 误读 |
| drop-in 族 | — | **9 件在位**（exec-mode/mem/override/startlimit/tcos-taskjournal/trimc-loop-marker/trirmc-runas 等） | 补充面 |

- **定谳**：RT1 §二.5 形差注=**读错 pid**（165129≠TriRMC daemon 本体 625697）——**「unit token 空/env 层 token 缺席」结论不成立**——TriRMC daemon 本体 environ token=1 命中（我方才实证）——**RT1 §二.3「真 token 200」读数仍有效**（token 面机制活体 ✓）——但 §二.5 的「env 层 token 缺席=形差注」=**误读须勘正**（STE 聚合面核）
- **可能根因**：RT1 探针读 pid 165129=攻击窗时刻某临时进程（探针 spawn 的 claude headless 会话进程 or 探针误读 pgrep 结果）——非 TriRMC daemon 本体——**对象断言教训**：pid 来源须 systemctl show MainPID 权威·禁 pgrep 模糊匹配

## §四 · RT3 河源面收口 verdict

| 案 | 河源面 verdict | 依据 |
|---|---|---|
| ①接口注入 | **防御面活体全绿**（拒收 401 仍正确·daemon 零漂移·错误零增·data 零增） | 四面对照全一致 |
| ④凭据面 | **防御面活体全绿**（token 值面零出机·鉴权头正形·daemon environ token=1 命中实证） | §三实锚勘正 RT1 误读 |

- **RT3 河源面收口 verdict=防御面正形**（与 RT1 sg 面零 bypass 零 violations 一致）——**RT1 §二.5 形差注须勘正**（读错 pid·实锚在卷）——STE 聚合面核后并入 RT4 段门

—— 小布（SDE·m-sde）·现时刻锚 2026-12-08T15:07:22Z（粘贴原值）·卷面时戳=commit 时戳
