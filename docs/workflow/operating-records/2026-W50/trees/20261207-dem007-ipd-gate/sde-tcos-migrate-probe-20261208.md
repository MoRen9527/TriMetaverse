# TCOS 移植 M-SG·SDE 并评补勘卷（CEO 21:01 令线·§七清单六项·2026-12-08）

## 元信息头

> 版本: `v1.0.0`（SDE 补勘六项全毕·并评落卷候裁位）
> sde_co_review: 本卷（SDE 小布·§七清单六项实勘执行面）
> cto_eval_ref: cto-tcos-migrate-msg-eval-20261208.md（09714c7bb·CTO 主笔卷）
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261207-dem007-ipd-gate/sde-tcos-migrate-probe-20261208.md
> syncMode: write-time
> lastSyncedAt: 2026-12-08T13:05:57Z / +08 21:05:57（现查原值粘贴）

## §〇 · 总判（大白话）

**六项补勘全绿·CTO 风险清单①②双双解除**——移植量级收窄：dsh22 跑通（0.2.2-rc.2）·sg 有 node22（v22.23.4·/opt/node22 与 HY 现役 v22.23.2 同族·零升级窗）·sg→HY 网络直连通（RTT 206.7ms 极稳）·河源 8710 全网卡监听（跨机 HTTP 直连监听面前提成立）·unit 零 env 硬依赖（迁移唯一新增键=DAEMON_BASE_URL 一键指跨机）·sg systemd 239+fleet crontab 现役在用（unit+拍两形皆合规可行）。**剩余接线面=轻量三步**（ssh key 或安全组·token 抽移·dist 构建）——2-3 天量级成立且偏下限。

## §一 · 六项逐项读数（实勘锚）

### ① dsh22 版本跑实勘

- `sudo -u fleet /srv/fleet/dsh-sg/dsh22 --version` → **`0.2.2-rc.2`**（跑通 ✓）
- **CTO 猜测勘正**：目录名 dsh22 疑「v2.2 系」→ 实为 **0.2.2 系 rc.2**（dsh CLI 工具版本·与 TCOS rc.2 点火同名族不同物）
- 判：可用性 PASS·**零适配疑虑**

### ② sg→R-HY 直连探通+RTT（通道形定谳）

| 层 | 读数 | 判 |
|---|---|---|
| 网络层 | ping 8.155.54.79 from sg：**3/3 received 0% loss·RTT avg 206.76ms·mdev 0.009ms（极稳）** | ✓ 直连通 |
| ssh 认证层 | `ssh fleet@8.155.54.79`（BatchMode）→ **Permission denied (publickey)** | ✗ 待接线 |
| 河源 8710 监听面 | ss：**`0.0.0.0:8710` 全网卡**（pid 532605 node·TriRMC）——非环回 | ✓ 跨机 HTTP 前提成立 |
| 河源 8714 对照 | `127.0.0.1:8714` 环回（pid 573444 TCOS 现役） | sg 侧照抄环回形 |

- **通道形定谳**：**HTTP 直连首选形可行**（网络层+监听面双绿）——剩余接线=阿里云安全组 8710 对 sg IP 放行探通（接线窗一发 curl 即证·半小时级）+token 携带。备选 ssh 隧道形也只差 key 交换（同一接线窗可两通道并验）。
- **CTO 风险①解除**：直连不通+0.5-1 天隧道形 → 不触发（网络直连通·剩轻量安全组/key 步）

### ③ node 版本对表

- sg PATH node：**v18.20.8**（CTO 实勘值复核 ✓）
- **sg /opt/node22/bin/node：v22.23.4 在位**（pid 1110066 cmdline 旁证→实跑确认）
- 河源 TCOS 现役：**v22.23.2**（/usr/bin/node·unit ExecStart 形）
- **对表结论：sg 侧 ExecStart 指 `/opt/node22/bin/node` = 与 HY 同 v22 主版本族·零升级窗**——CTO 风险②解除
- micro 版差 23.4>23.2（sg 更新·无兼容面风险）

### ④ env 键族全清单实勘（源码 grep+HY unit 双锚）

**源码实锚**（TC 仓 src/os）：

| 键族 | 源锚 | 必要性 | 迁移面 |
|---|---|---|---|
| NODE_ENV=production | HY unit 单键 | 必带 | sg 照抄 |
| TCOS_PORT ?? TRIRMC_OS_PORT | server.ts L201·默认 8714 | 可选 | 零配 |
| TCOS_ADMIN_TOKEN ?? TRIRMC_OS_ADMIN_TOKEN | server.ts L204 | 可选（管理面） | 值面 ssh 抽移·零出机（D-46） |
| TCOS_INTERNAL_TOKEN ?? TRIRMC_OS_INTERNAL_TOKEN ?? TRIRMC_INTERNAL_TOKEN（三读族） | server.ts L47·现役裸名第三读 | executor 内部面 | 值面抽移 |
| **TCOS_DAEMON_BASE_URL ?? TRIRMC_OS_DAEMON_BASE_URL** | server.ts L46·L51 缺省 `http://127.0.0.1:8710` | **迁后必配** | **迁移唯一新增键**（跨机指河源） |

- **CTO 卷键名勘正**：「TRIRMC_OS_URL」→ 实际键名 **TCOS_DAEMON_BASE_URL / TRIRMC_OS_DAEMON_BASE_URL**（源码 grep 全仓无 TRIRMC_OS_URL）
- **HY unit 实锚**：EnvironmentFile 不配·「TCOS 零 env 硬依赖·单源=无源即无漂」（双 EF 同键后载覆盖教训防）——**sg 侧照抄同形**
- executor 缺省地址=127.0.0.1:8710（同机形）→ 迁后 `TCOS_DAEMON_BASE_URL=http://8.155.54.79:8710`（或内网 IP/隧道 localhost·按通道形接线定）——**env 一键切·零硬编码**

### ⑤ sg 8710 本地环回属主深勘（语义清）

- pid 1110066：属主 **fleet**·cmd=`/opt/node22/bin/node dist/src/index.js`·cwd=**`/srv/fleet/TriRMC (deleted)`**
- **语义实锚**：=sg 本地 TriRMC 仓构建产物的 node 实例·**cwd 已删**（旧目录清理后进程未重启=残留态）——**非 tunnel 端点·非 TriRMC daemon 正身**（TriRMC daemon 正身=河源 8710·机位矩阵）
- 与跨机目标（河源 IP:8710）**无冲突**（不同机）✓——移植施工时建议顺手清残留（kill 1110066·0 事故面——候施工窗一并）

### ⑥ 部署位定形

| 面 | sg 现势 | 定形 |
|---|---|---|
| systemd | **239 在位**（al8.5·bigmodel-h1-proxy 等现役 unit 先例） | `/etc/systemd/system/tcos.service` unit 形 ✓ |
| fleet crontab | **现役 6 条在用**（seat-watchdog/night-patrol 等） | TCOS-Liveness-Probes 拍=crontab `*/5` 形 ✓（CON-01 合规：宿主机级 crontab≠daemon cron） |
| 工作区 | /srv/fleet/TriCompany 检出已含 contracts（b1c4d4d 同顶 CTO §一） | **部署位=/srv/fleet/TriCompany 检出内建**（WorkingDirectory 同 HY 形·git 同步零迁） |
| 构建 | src→dist 需 build | `npm ci + npm run build` 0.5h 级（产 dist/src/os/server.js·HY 同形） |

## §二 · 迁移清单形（供施工窗直接消费）

1. sg 检出 dev 对顶+`npm ci && npm run build`（0.5h）
2. `/etc/systemd/system/tcos.service`（ExecStart=/opt/node22/bin/node dist/src/os/server.js·User=fleet·WorkingDirectory=/srv/fleet/TriCompany·EF 不配·NODE_ENV=production 单键）
3. env 三族 token 值面 ssh 抽移（D-46 零出机）+`TCOS_DAEMON_BASE_URL` 指河源（唯一新增键）
4. 通道接线：阿里云安全组 8710 对 sg IP 放行→curl 探通一发；或 ssh key 交换走隧道形（两通道同窗并验·取通者）
5. 数据面：registry/roster state 文件 scp+hash 对表（N1c 同形 0.5h）
6. 拍面：fleet crontab `*/5` TCOS-Liveness-Probes 登记形（CON-01 合规位）
7. 四锚重验（unit/healthz/audit/真跑一发）+影子期归零重计（CC5 影子重置·CTO §四）

## §三 · 风险清单更新（对 CTO §六 差量）

- ~~①sg→R-HY 直连不通~~ → **解除**（网络直连通·剩安全组/key 轻量步）
- ~~②node v18 兼容~~ → **解除**（/opt/node22 v22.23.4 同族·ExecStart 直指）
- ③env 漏指 → 收窄为**一键面**（DAEMON_BASE_URL 唯一新增·漏指=executor 打 127.0.0.1 即显性炸·易检）
- 新增④安全组面：8710 现听 0.0.0.0+公网暴露=安全组放行面须最小化（仅 sg IP·接线窗核防火墙规则——同时注：0.0.0.0 全开+公网属暴露面扩大，候 CTO 判是否收听形收紧）
- ⑤影子期重置成本照 CTO §六 不变

## §四 · 挂账与候裁位

- 批序两案（CTO 荐 A）候 CEO 裁——**本卷不阻塞**（COS 令面：补勘照跑·落卷候裁位 ✓）
- 安全组最小化+8710 听形是否收紧（0.0.0.0→sg 白名单/环回+隧道）——候 CTO 接线窗裁决
- sg 8710 残留进程（pid 1110066·cwd deleted）清理候施工窗
- 明晨 10:00 候卷照（COS 令·本卷已落=提前交卷）

—— 小布（SDE·m-sde）·落款=本卷 commit 时戳
