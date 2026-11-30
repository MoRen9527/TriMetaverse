# SDE 读数卷·r51 点火执行（P1-P3 前置+drop-in 五步+五样回执+自领事件）

- sourceOfTruth: 本卷（trees/dp012-r51-ignition-20261130/sde-ignition-readings-20261130.md）
- syncMode: write-time
- lastSyncedAt: 卷面时点锚=git commit 时戳（零手打·D-47 增补款正形）
- 执行席: SDE 小布（m-sde）·令源=CEO 2026-11-30 19:37「批 r51，点火」→CAO 19:47:59 签批（9ac590771·指纹 a3b57ce1e89b4f81）→COO 19:48:37 联署→COS 19:49:39 授权件（scope=m-sde·expiry 12-03T19:49:39+0800·order_msg_id ffc8426c）
- 读件先核: tree_mount_gate=CAO 批门通过（指纹 a3b57ce1e89b4f81·n=1）·任务书 blob `301c495ae999` == 授权件 tree_hash ✓

## P1–P3 前置（CTO 19:46 裁·COO 19:47:21 终裁即刻走）

| 步 | 动作 | 断言读数 |
|---|---|---|
| P1 | stash 保全 token-run.sh（实零差·`1 file changed, 0 insertions(+), 0 deletions(-)`·stash sha=4f048fd7c698687f97931cd808007f9a21d62449）→`fetch origin dp009`→`checkout -B dp058-deploy 21d04d7db` | src grep ADOPT=**5** ✓·blob 对表同 `cf5a0a8300eaa1345fb31b4ac1656f4dc64159ec` ✓·**dev 指向零动**=`d270239a4720` ✓ |
| P2 | `npm run build`（tsc -p tsconfig.json） | dist/src/fade001/round_runner.js grep ADOPT=**5** ✓ |
| P3 | `systemctl restart trirmc` | MainPID `3749933→3783543`·healthz ok·进程内 ADOPT=**0** ✓·运行版本=**21d04d7** ✓ |
| ⑤ | 网络面 | node 连接=1（101.30.16.117）=基线同向 ✓ |

- stash pop（CTO 19:48:38 核准）：stash blob `56790a768ba27e1d7f2dfdc73032a6f2cb958bdd` == pop 后 worktree blob ✓·status 回「 M scripts/token-run.sh」原态·stash 余 0。**归属待查**（非 CTO 面·COO 留笔）。
- COO②附加断言：daemon 不读 token-run.sh（ExecStart=`/usr/bin/node dist/src/index.js`·unit/dist 双零引用）✓

## drop-in 点火五步（11:50:26Z·hostname=iZf8ziw57ydktu77fsld9yZ）

1. mkdir `/etc/systemd/system/trirmc.service.d` ✓
2. `adopt-r51.conf`（`[Service]`+`Environment=FADE_CHARTER_BUILD_ADOPT=1`·49B·644 root）✓
3. `systemctl daemon-reload` ✓
4. `systemctl restart trirmc`（MainPID 3783543→**3784029**）✓
5. 五样回执：
   - ① `systemctl show trirmc -p Environment` 含 `FADE_CHARTER_BUILD_ADOPT=1` ✓（键名面核·他键值掩码）
   - ② `/proc/3784029/environ` 精确行 `^FADE_CHARTER_BUILD_ADOPT=1$` 命中 ✓
   - ③ healthz：`{"ok":true,...`cron`:{enabled:true,jobCount:7,degraded:true,consecutiveFailures:9}}`（cron 面同改前原样）✓
   - ④ HEAD=`21d04d7db864cdf5f6ac37447fbe52bdd0488b90`（同点火前）✓
   - ⑤ 网络面：稳态 node 连接=**1**（172.23.199.251:8710←101.30.16.117）=基线同向·非新端点；脚本瞬读 7=restart 期客户端重连噪声·稳态复读定 1 ✓

- 退出脚本 `adopt-off.sh` 在役（TC 70051b1·rm+reload+restart+三面零断言）
- CTO 19:51 独立核验：unit 精确行 1／进程精确行 1／healthz ok／HEAD 21d04d7db864／drop-in 49B 644——全绿

## 既有红段（与本次动作分开记·CTO 21:02 令）

- **cron.consecutiveFailures 9→12**：本窗涨 3=既有 cron 假红续涨（score_skill_spawn 每拍败·DP-005 待治面）·**非撤 env 造成**（CTO 21:02 独立读数同=12）。趋势 BOD/CTO 盯。
- **healthz `degraded:true` + consecutiveFailures=9（点火基线时）→12（撤 env 时）**：既有态·与本动作无因果。

## 自领事件入账（D-46·CTO 19:51:17 定性·21:02 二犯判）

- **事件**: adopt-on.sh 断言 a 面初版 `systemctl show -p Environment` 全串直出未掩码——`TRIRMC_INTERNAL_TOKEN` 值面进过本席终端回显（可能 transcript 本地文件）。
- **定性（CTO）**: 内部端点 token（X-Internal-Token 保护 /internal/v1/*）·非外部 API key·严重度中低（需河源网络边界才可利用）·CTO 已同呈 BOD。
- **处置**: ①掩码补丁已落（TC `91c911e`·断言 a 面改键名面+ADOPT 键计数）②轮换不即做——按 token 轮换三折（先勘消费对象/候选载入位/全键清点）·候 CAO/COS 判时点 ③本行为事件入账。
- 教训归族: 「值面字段禁进打印路径」族——断言脚本含密环境输出必须掩码前置（baseline 有掩码·adopt-on 初版漏=同人同窗双脚本不一致·写脚本时逐断言核对掩码面）。
- **二犯入账（CTO 21:02 判=系统性）**: 第二次=adopt-off.sh 断言 a 面同族漏掩码（21:00 撤 drop-in 时）·同一 token `TRIRMC_INTERNAL_TOKEN`（暴露面×2）。补丁=`5a824ab`（候 CTO 抽验）。定性（CTO 21:02）：同人同窗 on/off 双脚本漏掩码=系统性。轮换提入待办不今夜做——消费方勘明=TriRLC 出站同值双注·轮换需双端同步+在跑集成断点·明早或下一维护窗由 CAO/COS 裁时点。
- **正形入模板（CTO 21:02 令）**: 「凡 systemctl show / cat env / /proc environ 类断言一律先掩码后输出」——进 SDE 脚本模板强制条。

## 首轮读数（候）

- run 状态／评分在位校验（grade.a/b 非 null）／回退引擎动作（journal build_rollback 等）=候首轮拍（12-06 23:50 周日·或另令）出即报 CTO+COS。
- 授权 expiry=2026-12-03T19:49:39+0800——若拍前未续/未退候令处置（已提请 COS 注意）。
