# C7 checkpoint · overlay 随轨切换件（SDE·2026-12-07 演练毕）

- sourceOfTruth: 本卷（W50 树 sde-c7-checkpoint-20261207.md）
- syncMode: write-time
- 令源: COO 补派令四 C7（经 COS 10:25·owner=m-sde·与 C7b 同机顺手）·树 C7 条目（78f526b38 后现势）
- 节点状态: **done**（双轨演练全过·三层教训正形化落件）

## 一、演练读数（双轨全验·一次过）

| 段 | 动作 | 同改实证 | 残留核 | 真跑 session model | 判 |
|---|---|---|---|---|---|
| 现态勘 | — | profile=DS·overlay=DS（**overlay 11-24 显式 deepseek-flash 残留=rc.1 面差教训活体证据**·昨晚令五手工切未动 overlay·脚本落成后首跑） | — | — | 勘明 |
| 段1 GLM | `switch-dsh-track.sh glm` | profile+overlay **model=glm-5.3-flash 双同**（mtime 同秒 10:30:12.453 双写实锚）·provider 键不动（正形） | deepseek-flash=0·dump 残留=0 | **glm-5.3-flash**（TRACK-OK·fleet 身份） | ✓ |
| 段2 DS | `switch-dsh-track.sh ds` | profile+overlay **model=deepseek-flash 双同** | glm-5.3-flash=0 | 首跑=粘旧模型（假绿风险实锚）→**session 位移后新桶终验 deepseek-flash ×7 全同**（TRACK-DS-FRESH） | ✓ |
| 终态 | — | DS 轨复原（现役轨）·双件一致 | — | — | ✓ |

## 二、三层教训实锚（C7 知识增量·正形化落件）

1. **第一层 profile**（patch 四点）+**第二层 overlay**（模型行）——脚本已同切（防漏切正形·昨晚落）
2. **第三层 session 粘模型（本次新实锚）**：轨切对**在途 session 无效**——旧 session 续写粘启动时模型（演练实锚：切 DS 后旧桶续跑真答 OK 但尾部 model 序列全=旧轨 glm）——**dsh session 按 cwd 桶+桶内恒续接**（换 cwd=新桶新 session·root≠fleet 桶异）
3. **落件**：runbook `dsh-track-switch.md` 验证三步绑死新 session 形+坑五→**坑六**（session 粘模型）·脚本尾提示行补注——commit **17dab6c**（TC 仓 dev）+河源 scp 同步

## 三、回滚形（在册）

- 双 bak：GLM 形 `.dsh.bak-track-glm-20261207T023004Z.tgz`·DS 形 `.dsh.bak-track-ds-20261207T023202Z.tgz`
- 回滚=`tar -xzf <bak> -C / --strip-components=1`（runbook §回滚）+重跑验证三步
- 演练副产物：污染 session（58cbb9b8·10KB·GLM/DS 探针混合回合）已 mv `~/.dsh/sessions-archive-c7probe/`（可逆归档·非删）

## 四、施工注记（如实）

- 脚本部署位=**scp 部署位**（河源 TC 检出=3a10989f 分叉不含 6df28c3/17dab6c——推 dev 归 FSD 面候办·检出对齐后部署位自动回归 git 面）——部署位对真源（TC 仓 6df28c3→17dab6c）复核一致
- 真跑身份=fleet（root 跑=MISSING_CREDENTIAL 假红·HOME 凭据面）——已注 runbook
- **D-46 自领一笔**：credentials 键名勘时 grep 模式误带值面回显（本意键名面）——后续命令已修（cut 键名段）·私通道输出未落盘未转信·纪律违例如实记
- 演练真跑 token 消耗：3 小轮（GLM×2+DS×1·各单 turn）——量级可忽略

—— 小布（SDE·m-sde）·卷面时戳锚=git commit 时戳
