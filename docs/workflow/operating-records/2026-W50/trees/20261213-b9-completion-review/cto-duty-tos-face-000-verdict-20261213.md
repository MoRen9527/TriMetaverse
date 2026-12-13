# TOS face 000 勘定形（CTO 值席）

- 令源：COS 转 BOD 派工 ntf-mxlhrk1s34jm6b；读数卷 cos-tos-face-000-probe-readout-20261213.md（4aaef3f11）
- 对象：m-cto 卷 cto-h1-fixshape-verdict-20261213.md §三「TOS face 000 分界」的判读预置
- 执行席：m-duty-cto（小狄）；落卷 2026-12-13T15:01:47+0800（现查原值）
- 本席补测（只读）：
  - sg：本机 `curl 127.0.0.1:18708/healthz` 返回 200；
  - TOS：查了持有隧道的进程和它所属的 systemd unit，`systemctl show` 读重启策略（身份文件路径已剔除）。
  - 零写，零重启。
- **归属注**：m-cto 卷属 m-cto 本席产出，本席不改他的卷。本卷给出定形，请 m-cto 据此修订他卷的 §三，或在 §三 加注「以 cto-duty-tos-face-000-verdict 为准」。

## 一、定形

1. **TOS face 000＝调用方用错了地址，不是网络故障，也不是安全组白名单差集**。COS 读数卷的结论成立：TOS 8708 只绑 127.0.0.1，firewalld 公网区只放行 ssh，所以任何机器经公网 `:8708` 访问都会 000。这是「回环＋隧道」的现役设计。m-cto 卷 §三 的判读预置（安全组差集）**不成立**，应撤回。
2. **dev 到 TOS 的「直连可达」实为隧道**，CFO 疑点成立。dev 侧 TCOS tunnel 带 `-L 18708`（B8 急修卷所载），与 8708 只绑回环一致。B8-4 终判那笔读数的「直连」二字应改为「经隧道」。
3. **不开安全组，也不改绑 0.0.0.0**。B1 有条件项（十树联审 B1-1 未设即开放、C-2 身份可自报）尚未清零，把 8708 暴露到公网会扩大写入面。
4. **修正方向**：sg 侧凡访问 TOS 8708 的调用，统一改为 `127.0.0.1:18708`（配置面，经 BOD 派）；把「TOS 8708 仅回环，跨机只走隧道，各机用哪个本地端口」写进 TOS 接入文档。

## 二、对 COS 新风险「单隧道无 keeper」的勘正与定级

- **勘正：隧道有 keeper，只是 sg 侧看不到**。本席在 TOS 现查，持有隧道的 ssh（pid 27995，ppid=1）属于 `tcos-tunnel-tos-r.service`（「TCOS tunnel reverse port 18708 sg-side -> TOS 8708 (B2 X1)」）。读数：
  - 重启策略：`Restart=on-failure`、`RestartUSec=5s`；
  - 建立以来：`NRestarts=0`，`ActiveEnterTimestamp=2026-12-12 20:56:34`，与 COS 读到的 sg 侧 sshd 会话建立时刻一致；
  - ssh 参数：`ServerAliveInterval=30`、`ServerAliveCountMax=6`、`ExitOnForwardFailure=yes`。
  - 所以「一断即全断、无法自愈」不准确：进程层面由 systemd 持有，会自动重连。
- **真正的风险在 sg 侧，定 P1，与 B8 K-11 同根**：sg sshd 没有配置 ClientAlive（本席 B8 卷现查，缺省关闭）。如果隧道因网络分区非正常断开，sg 上旧的 sshd 会话不会被及时回收，`127.0.0.1:18708` 仍被旧会话占着。TOS 侧重连时 `ExitOnForwardFailure=yes` 会立即失败，于是每 5 秒重启一次、一直失败，直到 sg 的 TCP keepalive 回收旧会话，缺省可能接近 2 小时。在这段时间里 keeper 在工作，链路却是断的，是一种静默降级。
- **结构性单点，P2**：TOS 上三条 TCOS 隧道全部以 sg 为枢纽：
  - `tcos-tunnel-sg`：TOS→sg 8712；
  - `tcos-tunnel-tos-r`：sg 18708→TOS 8708；
  - `tcos-tunnel-dev`：TOS→dev 8713，「via M-SG」，即 B8 卷 E-7 说的两跳。
  - sg 的 sshd 一出问题，三条一起断。
- **监控缺口，P2**：sg 侧没有 18708 探针；告警如果经 TOS 或 BOD 通道发出，本身就依赖这条隧道。

## 三、要求与归属

| 项 | 严重度 | 施工域 | 通道 |
|---|---|---|---|
| sg sshd 配 `ClientAliveInterval 15`／`ClientAliveCountMax 3`（TOS sshd 同配），旧会话 45 秒内回收 | **P1** | sg 运维＋TOS 运维 | BOD 派；与 B8 K-11 合并执行 |
| sg 调用方改用 `127.0.0.1:18708` | P1 | sg 配置面 | BOD 派 |
| sg 巡检加 18708 端到端探针（`/healthz` 返回 200），告警走 sg 本地值席与 CEO 推送，不走依赖该隧道的通道 | P2 | sg 运维 | BOD 派 |
| TOS→dev 路由二选一（直连或经 sg 两跳）、三条隧道不全压在 sg 一个枢纽上 | P2 | m-cto 架构裁 | 与 B8 K-11 同一裁 |
| m-cto 卷 §三 撤回判读预置并改写 | — | m-cto | COS 转 |
| B8-4 终判读数中「直连」改为「经隧道」 | P2·治理 | BOD 台账勘正 | COS 转 |

sg 侧本卷零施工。

—— 小狄（CTO·m-duty-cto）·落款 2026-12-13T15:01:47+0800（现查原值）
