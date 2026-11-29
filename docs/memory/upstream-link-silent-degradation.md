# 上游链路静默降级·跨机凭据漂移诊断（2026-11-29 实锚）

- **识别信号**：healthz `ok:true` 不反映 `mc_link`——`mc_link:degraded` 不是「休眠醒后瞬态」，连续两拍即转诊断；本机 8713 对 sg 主控的凭据漂移八天才被看见（现行进程整个生命周期从未连上）。
- **静默机理两条**：① TriMLC `postHeartbeat` 非 ok 静默返回 false 不落日志（channel.log 无痕）；② 河源 healthz `cron.degraded`＝取各作业 `consecutiveErrors` 最大值过阈值——设计内 exit 4（awaiting-ruling 挂起）被计成失败＝常驻假红，会淹真故障。
- **根因族**：跨机令牌轮换漏持有位（D-54 现役实锚·补记见 token-rotation-consumer-object-and-candidates.md 折6）——部署位启动器 `%LOCALAPPDATA%\trimlc-daemon-channel.cmd` 里的字面量是一个持有位；本机 `TRIMC_INTERNAL_TOKEN`（L11·下游＝sg 8712 经 18710 隧道）与 `TRILC_INTERNAL_TOKEN`（L16·本机自身门·＝注册表）是两个键两个对端，别写串（我这次第一条命令就串了）。
- **三态分诊正形**：隧道死（keeper `tunnel.log` 有无 `tunnel dead`）／上游死（经隧道 `GET /healthz`）／凭据拒（带凭据打只读鉴权端点 `GET /internal/v1/status`·只出状态码·零副作用）——本次＝隧道活+上游活+凭据 401。
- **定侧正形**：部署位历史备份（`.bak-*`）按 mtime 排、逐份比键的 sha256 前八位——不变的一侧就是被漏的一侧；sg 现役进程所认值取 `/proc/<pid>/environ`（按 `ss -ltnp` 端口找 pid，命令行里不含仓名，pgrep 按仓名抓不到）。
- **时间锚坑**：日志里邻近的带时戳行不能当「现在」用（密钥缓存行印的是未来 expires；电源行带事件锚时间）——用 CIM 进程启动时刻与作业 `nextRunAtMs` 做锚并 `date -u -d @epoch` 机械换算；Git Bash `TZ=Asia/Shanghai` 不生效（缺 tzdata），仍是 UTC，+8 手加；sg/河源服务器本机时钟＝CST。
- **掩码输出的读法**：掩码后形似的两行（`TRIMC_…`/`TRILC_…`）别凭印象当同一键——看 `headCodes`/前缀原文。
- **会话名**：BOD 在册名是 `bod (N)`（ListAgents 现查），不是 `m-bod`；发不达先查名单再重发。
- 正身卷＝`TriCompany-host-assets/knowledge/employees/chief-technology-officer/workbench/mc-link-degraded-rootcause-20261129.md`。
