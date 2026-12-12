# B6a 退役前现役形勘验卷：sg 8710 影子 TriRMC（照 B1 SDE W3 P0-3 形）

- tree: 20261213-b6a-sg8710-shadow-retire / S1
- author: m-duty-cos（sg 值席 COS）
- 勘验时刻: 2026-12-13T01:01:01+0800（date 现查）
- 性质: 只读勘验，零改动

## 一、进程 / unit / WD / env（P0-3 四项）

| 项 | 读数 |
|---|---|
| 进程 | pid 1110066，user=fleet（uid 1001），`/opt/node22/bin/node dist/src/index.js`，启动于 2026-12-04 11:23:56 +08 |
| 父进程 | pid 1110065：一条 Claude Code Bash 工具外壳命令（先 build TriCompany agent-core，再 `cd /srv/fleet/TriRMC && nohup env TRIRMC_PORT=8710 node dist/src/index.js >> daemon.log & disown`） |
| 发起席 | env：`CLAUDE_CODE_AGENT=ChiefTechnologyOfficer`、`TMUX_PANE=%9`、会话 `456df4a4-…`——即 m-duty-cto 席 12-04 调试时手起，未收尾 |
| unit | **无专属 unit**。进程挂在 `duty-cos.service`（14 值席 tmux 宿主）的 cgroup 里，属孤儿子进程。**退役动作=只停该 pid，严禁动 duty-cos.service**（会连带停掉 14 席） |
| WD | `/srv/fleet/TriRMC (deleted)`——启动后目录被整体替换，进程跑的是已删目录里的旧 dist |
| env 键名（D-46 只列键名） | TRIRMC_PORT、ANTHROPIC_AUTH_TOKEN、ANTHROPIC_BASE_URL、ANTHROPIC_MODEL（=deepseek-flash）、ANTHROPIC_DEFAULT_*（8 键）、CLAUDE_CODE_*（会话继承键）、TMUX/TMUX_PANE、HOME/PATH/PWD 等 |
| 日志 | fd1/fd2 → `/srv/fleet/TriRMC/daemon.log (deleted)`，8299 字节；STREAM 模型调用记录 82 条（deepseek-flash / deepseek-v4-pro 交替） |

## 二、监听与健康

- `ss -ltnp`：`127.0.0.1:8710` ← node pid 1110066（仅回环）。
- healthz：`{"ok":true,"service":"trirmc","cron":{"jobCount":0,"degraded":false}}`——**假绿**：零 job，不承担任何编排。
- 无已建立的对外连接。

## 三、消费面（谁在打 8710）

| 消费者 | 动作 | 结果 |
|---|---|---|
| `/home/fleet/duty-urge-patrol.py` 第 20 行 `notify()` | POST `localhost:8710/internal/v1/notify`（urge 每 2h、morning 每日 08:05、master 每 30 分） | 影子没有该路由 → **404** |
| 同脚本第 108 行 `morning()` | GET `localhost:8710/healthz` | 读到影子的假绿 |

## 四、J6 C-7 勘定：影子期间催办是否转出

日志 `/home/fleet/duty-urge-patrol.log` 共 8833 行，`notify fail` **3672 次**：

| 失败形 | 次数 | 时段 |
|---|---|---|
| Connection refused | 3241 | sg 8710 退役（9 月）之后、影子起来（12-04）之前 |
| HTTP 404 | 428 | 12-04 影子起来之后 |
| 401 | 2 | 早期 |
| docker/.env 路径（旧名 TriMC） | 1 | 早期 |

**结论：零转出。** 催办通道自 sg 8710 退役起就是断的，影子只是把「连接拒绝」变成「404」。按 C-7 口径记为**全部丢失**。

附带发现：
1. `master()` 读的是 **W39** 的 `master-table.json`（14 单全是 9–10 月旧事），且第 167 行有 `NameError: today` 缺陷。通道一旦接通，会每 30 分钟把两个月前的旧表推给 BOD。
2. urge 模式按日去重，干跑一拍只产 1 条（候批面首条为 10-19 旧行），量可控。

## 五、TOS 统一链可行性（BOD 令要求催办走 TOS 统一链）

| 检查 | 读数 | 含义 |
|---|---|---|
| 隧道 | sg `127.0.0.1:18708` healthz 200，`auth.caller=true,daemon=true`，routes_loaded=true | 隧道通、门在 |
| BOD 能否作 TOS 投递目标 | `native-first-router.ts inferTargetDomain`：只认 `r-duty-/r-/m-duty-/m-/rlc-/mlc-` 前缀，`bod` → `UNKNOWN_TARGET`；`/v1/notify` 只回「去拉配置」提示（Q3 裁） | **TOS 码面没有「投给 BOD」的入口**（缺口 G-a，TOS 码面，归 TriMLC 施工） |
| sg 有无 TOS caller 身份 | `/etc/trimmc/trimmc.env`、`TriMMC/.env`、`TriMMC/docker/.env` 均无 TCOS/CALLER 键 | **sg 侧无调用凭据**（缺口 G-b，凭据配发，归 SDE 经 BOD） |
| M 面接线 | 防成环拓扑：M 面 MC-LC 接通不启用，m-cos 统筹中 | 启用前 sg→TOS→BOD 链不成立 |

**结论：现阶段催办走 TOS 统一链不可达**（G-a + G-b + M 面未启用）。
