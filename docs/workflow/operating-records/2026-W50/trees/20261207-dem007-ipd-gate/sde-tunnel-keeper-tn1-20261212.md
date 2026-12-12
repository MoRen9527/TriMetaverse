# SDE 执行卷·TN1 隧道 keeper 正形化+TN2 r-local token 补键毕销面

- **tree**: 20261212-trimlc-tunnel-keeper（007 活树线附卷形·COO 22:07 派+CTO 裁卷 cto-tunnel-leg-tos-b2-verdict-20261212.md 4ae0b5eab）
- **executed_at**: 2026-12-12T14:17Z→14:48Z（现查原值·末读 14:48:58Z）
- **operator**: SDE（小布）
- **前置勘读**: CTO 裁卷原件全读+B1 卷全读+W3 对表卷+keeper.ps1/keeper-launcher.vbs 原参（禁凭记忆照办）

## §一 · 根因勘读与死窗真值（keeper.log 实证）

- **keeper 正身原参**（W4-a 2026-11-20 SDE 笔·M4 2026-12-12 扩展 +R 18711 TriRLC）：keeper.ps1 三段链形（本机 ssh -N -R 18713:8713 -R 18711:8711 sg-ecs-server→sg sshd 绑面→TOS tcos-tunnel-dev -L 投影 8711/8713）
- **死窗真值**（keeper.log）：13:52 alive→**13:53-13:59 六连 respawn**（keeper 侦到 tunnel down 每 60-77s 重拉——sg 侧 sshd 残留半开会话占 18713/18711 绑面→新 -R 绑冲突起即退 ExitOnForwardFailure）→**14:00:58 alive**（残留清自愈）恒稳至今——**keeper 守形（保活参+周期重拉）工作正常；缺面=宿主正形**（keeper-launcher.vbs→powershell 孤儿常驻·01:45 任务 onlogon 拉起 12h+·无 minute 复活+无幂等守）
- **CTO 勘时点注**（如实）：CTO 卷勘「本机 keeper 零进程」与 log/进程谱存在时点错位可能（22:39 log 面见 14:00 后进程在役）——但 CTO 裁方向正确（宿主正形化缺口真实+临时形验收不过教训真）

## §二 · TN1 施工（CTO 裁三件套正形化）

1. **幂等守补**（keeper.ps1 头插）：已有 keeper powershell 实例（CIM match keeper.ps1·pid≠自身）→Log+exit——**活体证**（14:39:14 log `instance alive (pid 4376) - exit`）
2. **双触发器重建**（Register-ScheduledTask）：TimeTrigger minute/5（RepetitionInterval PT5M·Duration 3650d）+AtLogon（jedih）——**minute 触发活**（Next Run 22:44:09+Last Run 22:39:09）
3. **电池豁免**（真因定谳面）：任务面拉起秒死三轮排查（RC=0 零执行零 log）→**任务 XML DisallowStartIfOnBatteries=true**+**poweronline=False+battery 53%**（本机电池供电态·CEO 拔插头记忆面对齐）——**电池面静默 skip=任务 RC0 零执行全对齐**——Settings 改 AllowStartIfOnBatteries+DontStopIfGoingOnBatteries（**keeper 任务专改**·其他任务族不动）→**任务面 keeper 活**（pid=4376·22:38:12 任务拉起·log keeper start+alive）
4. **D-29 形保持**：keeper-launcher.vbs（wscript hidden 形·11-20 原形恢复·诊断段撤）

## §三 · TN1 完工四断言（CTO 裁判据全谱）

| # | 断言 | 读数 | 判定 |
|---|---|---|---|
| ① | TOS 侧两口 healthz 双活 | 8711 trilc ok+8713 trimlc ok（respawn 后投影双绿） | ✅ |
| ② | keeper 进程在役勘定 | 任务 trilc-wake-tunnel-keeper Ready（minute 触发在役）+keeper-proc 4376（powershell -File keeper.ps1）+ssh-proc 38872（-N -R 双绑形命令行勘定） | ✅ |
| ③ | TCOS 8708 下单 r-local 真链路一例 | dispatch target=r-cos→**200**+msg_id=5db3cf77（delivered 面真投） | ✅ |
| ④ | 断线自愈演习 | kill ssh 25892→**68s 内 keeper respawn 38872**（log tunnel down→respawning ssh 记录） | ✅ |

## §四 · TN2（r-local token 补键+毕销面）

- **token 抽形链**（D-46 值面零出机）：trirlc-daemon.cmd（shim 注释面勘定 Secrets live in trirlc-daemon.env）→**trirlc-daemon.env TRILC_INTERNAL_TOKEN 抽**→PowerShell 管道 stdin→ssh tos python /tmp/ef-rlocal.py（值面零回显零 transcript）→EF TCOS_DAEMON_TOKENS 补键
- **token 值漂移注**（如实）：现值 sha8=**e8e7d5cf**≠B1 卷勘值 b6f72424（TM5 窗 daemon 13:35 重建后 env 档值变）——CTO 裁面=「值=本机 daemon env 现读」照走（现读=活体真值）
- **双键补**：COS 令面 **r-local** 键+码面勘正（authDaemon=`daemonTokens[x-daemon-id]===tok` 表键直查·daemon id=**trirlc**）——**双键全补**（r-local+trirlc 同值）→restart→healthz auth 双 true（parseJsonEnv 禁回落门过）
- **token 链通证**：submit 探 **401→400 翻转**（unauthorized_daemon→invalid_lifecycle_for_submit:parked——鉴权过·终态拒）
- **毕销面=候 CTO 裁**（如实报）：CTO 形 a 链（resume→submit→verifying→close）**对 parked 件码面不适用**——resume=400 invalid_lifecycle_for_resume:parked（parked 不在 resume 集）+submit=400 invalid_lifecycle_for_submit:parked+close=400 not_ready_for_closure:parked——**parked 终态全谱三拒证毕（码面 parked 即终态=裁决卷 b 形真形）**——final_lc=parked+closed_at=-（零捷径零伪造·码面门禁照走）——**候 CTO 裁**（b 形确认=毕销即 parked 终态/c 形=码改 parked→closed 路径不经济/或 b2-exit-probe 件 disposition 面另形）

## §五 · 环境面报（候裁/知会）

- **本机电池供电态**：poweronline=False+53% 放电中（CEO 拔插头未回）——keeper 任务已电池豁免专改；**其他任务族同 Settings 拦面**（DisallowStartIfOnBatteries=true 族——bod-dsh-tunnel 等）候知情/报 CEO 插电面
- sg 侧 sshd 残留绑面（18711/18713 半开会话占用）=自愈已清（14:00）——残留族面如实注
- TriModel 死链族（B1-B3 release 内 TriModel=staging 链接）承 ghost 卷勘修注

—— 小布（SDE·m-sde·TN1/TN2 执行段）·卷面时戳=commit 时戳（date 现查纪律）
