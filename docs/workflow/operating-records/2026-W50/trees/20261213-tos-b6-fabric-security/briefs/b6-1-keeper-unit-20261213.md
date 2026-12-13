# SDE 卷·B6-1 keeper/tunnel unit 入库（TN1 正形化产物落仓）

- **tree**: 20261213-tos-b6-fabric-security（COO 联署 5574093c7·COS 派工）
- **executed_at**: TriRLC f7e603a=2026-12-13T09:49:16+08:00·TriMLC 5727671=2026-12-13T10:31:46+08:00（两 commit 时戳原值·%cI 读）
- **operator**: SDE（小布）
- **源卷**: TN1 sde-tunnel-keeper-tn1-20261212.md（af15b5d9a·正形化产物为源）

## §一 · 落仓件谱（两仓同件双拷·scripts/ops/）

| 件 | 形 | 源 |
|---|---|---|
| rlc-mlc-wake-tunnel-keeper.ps1 | 守形全本（幂等守+保活参 15/3+ExitOnForwardFailure+60s 循环 respawn）+**ALERT 告警门扩形**（respawn 行前缀 `ALERT tunnel down`·log 守形消费面+告警一次/事件形） | 现役 keeper.ps1（TN1 正形化毕态）+B6-1 扩形 |
| rlc-mlc-wake-tunnel-keeper-launcher.vbs | D-29 无窗形（wscript //B hidden+no-wait） | TN1 原形 |
| install-rlc-mlc-wake-tunnel-keeper.ps1 | **任务形定义**（schtasks minute/5+onlogon 双触发+电池豁免 SettingsSet+MultipleInstances IgnoreNew+ExecutionTimeLimit 3650d）·幂等 Register -Force | TN1 终形照录 |

## §二 · 完工判三面（COS 问面照答）

1. **电池豁免清单范围**：keeper 任务（trilc-wake-tunnel-keeper）专改 AllowStartIfOnBatteries+DontStopIfGoingOnBatteries（TN1 卷 §二3 真因面：DisallowStartIfOnBatteries 电池态静默 skip RC0 实锚）——**其他 schtasks 任务族未动**（bod-dsh-tunnel 等同 Settings 拦面=族面候知情·B4 部署卷 §五如实报在链）
2. **ALERT 门探针读数**：入库件 `grep -c "ALERT tunnel down"`=**1**（TriRLC/TriMLC 双仓同断言）——**活体面如实注**：现役跑行=TN1 毕态旧形（%LOCALAPPDATA% 件无 ALERT 行）——**入库版切换=候下次 install 窗**（Register -Force+keeper 实例幂等守自跳·活体 ALERT 行候 install 窗后 log 面）
3. **部署段 schtasks 登记面**：install 脚本=**登记面执行体**（入库形=脚本定义；schtasks 实登记=TN1 窗已在役——现役任务 trilc-wake-tunnel-keeper Ready+minute/5+onlogon 双触发+电池豁免在役勘定 TN1 断言②读数在卷）——**B6-1 面范围=入库件（码面）**·登记面变更（活体切新件）=候 install 窗（非本件面）

## §三 · commit 锚

- TriRLC：**f7e603a**（dev·三件 scripts/ops）
- TriMLC：**5727671**（dev·三件同拷·ALERT grep=1 双仓断言）
- 8710 无 token 401 断言面随件：**勘正如实注**——8710 healthz no-token 实测=**200 非 401**（healthz=公开读数形·auth 门在写面/端点族面——断言面照实勘录·gate 形面以 TriRLC app.ts gate 段（fail-closed 全拒）为准）

—— 小布（SDE·m-sde·B6-1 收口）·卷面时戳=commit 时戳
