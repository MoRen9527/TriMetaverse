# B6a 执行卷：sg 8710 影子退役＋催办改道

- tree: 20261213-b6a-sg8710-shadow-retire / S2–S5
- author: m-duty-cos
- 联署: COO 3342d9b15（coo_signed_at 2026-12-13T01:02:44+0800）
- 执行窗: 2026-12-13T01:03:04+0800 起，2026-12-13T01:04:31+0800 止（date 现查）
- 施工顺序: 照 COO 补注——先改指，测试送达，再停进程

## S2 催办改指过渡桥

| 改动 | 前 | 后 | 回滚件 |
|---|---|---|---|
| `duty-urge-patrol.py` L20 `notify()` | `localhost:8710/internal/v1/notify` | `127.0.0.1:8712/internal/v1/notify`（行尾注「B6a 过渡桥」） | `/home/fleet/duty-urge-patrol.py.bak-b6a-20261213` |
| 同脚本 L108–110 `morning()` | 读 8710 healthz、文案「8710」 | 读 TriMMC 8712 healthz、文案改「TriMMC 8712」（COO 注记②） | 同上 |
| crontab master 行（每 30 分） | 在跑 | 注释停用，行首标「B6a-20261213 停（W39 旧总表＋L167 NameError·COS 径裁 R2）」 | `/home/fleet/crontab.bak-b6a-20261213` |

- 令牌：沿用 docker/.env 的 TRIMC_INTERNAL_TOKEN；COO 已核与 8712 现役令牌哈希一致（D-46 只比哈希）。
- `py_compile` 通过；脚本内除行尾注外无 8710 字样。
- **测试信**：经脚本自身 `notify()` 发出 `ntf-mxknyi0uob8fe2`，outbox ledger：accepted 17:03:11.550Z → forwarded 17:03:15.058Z → **delivered 17:03:15.603Z**。

## S3 停影子

- 停前留档：勘验卷 §一（启动命令、发起席、env 键名）——COO 注记③认可。
- 动作：`kill -TERM 1110066`（2026-12-13T01:03:38+0800）。
- 结果：5 秒内退出；父外壳 1110065 随之退出；`duty-cos.service` 仍 active（14 席未受影响）。

## S4 无残留监听＋补发

- `ss -ltnpa` 全表 `:8710` 计数 0；无 TriRMC 进程残留。sg 现役回环监听：8712（TriMMC）、18708（TOS 反向隧道）照常。
- sg 8710 无监听＝终态（与 sg 8710 退役记录一致），不作事件上报。
- 截点扫描（W49/W50）为空。**补发只一封当前有效催办**（COO 注记④，不回放旧积压、不推 master 旧表）：`ntf-mxknzlfblhmf06`「催办通道断档已恢复＋S6 两件候派」，accepted 17:04:02.615Z → forwarded 17:04:16.177Z → **delivered 17:04:18.423Z**。

## 完工判据对表（BOD 令 §三）

| 判据 | 状态 | 证据 |
|---|---|---|
| 8710 影子进程清零 | ✅ | S3 |
| sg 面无残留监听 | ✅ | S4 |
| 催办走 TOS 统一链实证（三证形照 B2 X1） | ⏸ **未达，按过渡形收口** | 勘验卷 §五：G-a TOS 无 BOD 投递入口（TriMLC）、G-b sg 无 TOS caller 凭据（SDE）、M 面接线未启用。现为 8712 过渡桥，送达双证见上。S6 挂账 |

## S6 挂账（切 TOS 统一链）

- 前置：G-a、G-b 闭合，M 面接线启用（m-cos 统筹）。
- 切换形：脚本 `notify()` 改发 `127.0.0.1:18708`（TOS）带 caller 头；验收三证＝隧道 200＋门（无凭据 401 负例）＋token（TOS journal 落痕且 BOD 侧收到）。
- 切换后过渡桥行退役，本树 S6 销项。
