# DEM-039 T4a · acp 池基建骨架 + 传输实测首日 · SDE 施工毕报

- **sourceOfTruth**: 本卷=SDE 承接 DEM-039 T4a（COO 派工 2026-12-18 00:14 台账 1594）执行记录；施工基准=设计卷 cto-dem039-t3-acp-pool-design-20261218.md（b7e3258b0）
- **syncMode**: 树协议落卷（毕报 COS 台账 + COO；架构验收候 CTO T4 关口六案）
- **lastSyncedAt**: 2026-12-18 00:18:55 +0800（UTC 2026-12-17T16:18:55Z 现查原值粘贴）

## 一·承接范围（COO 派工令原文两件）

1. **池基建骨架落 TOS**（跨机落位加签五护栏必守：落位≠生效雷钉／重启面四步+回滚锚／值零出机／fleet 属主／机位断言活体现探+TOS 安全基线对表最小权限）
2. **传输实测首日**（勘②残余=acp 传输形活体实测·只读探针形）

并行线：FSD T4b（恢复链码面）——file-claim 照守，本卷范围=**池基建域**（目录树/亲和路由表/守护骨架/传输探针），零互踩声明见 §六。

## 二·传输实测首日（勘②残余收口 · PASS）

**探针形**：只读 initialize 握手（无 session/new·无变异·进程随 stdin EOF 退出）。

**双验证**：
1. 手工 printf 帧 → `dsh22 --profile acp`（TOS fleet 在役实测）：
   ```json
   {"jsonrpc":"2.0","id":1,"result":{"protocolVersion":1,"agentInfo":{"name":"deepseek-harness-acp","version":"0.0.1"},"agentCapabilities":{"mcpCapabilities":{"http":true},"promptCapabilities":{"image":false,"audio":false,"embeddedContext":false},"sessionCapabilities":{"close":{},"list":{},"resume":{}}},"authMethods":[]}}
   ```
2. 骨架封装版 `acp-pool-manager.py probe-transport`（同帧走 subprocess·读数一致 PASS RC=0）。

**读数四要点**：
- **勘②坐实**：`dsh22 --profile acp` = 官方 ACP-over-stdio serve；`/home/fleet/.dsh/profiles/` 仅含 `headless`——**acp profile 属 shipped 内建**（非 profiles 目录条目），零配置即役。
- **勘③原生实锚（给 T4b 的关键料）**：`sessionCapabilities = {close, list, resume}`——**resume 能力在 agent 侧原生在册**，恢复链的 server-side replay 通道有协议级入口（session/resume），非自拼补丁。
- **内网形合设计**：`authMethods=[]`，与设计卷 §三.6「网关认证=远期注记」一致（池内网不设鉴权，网关面远期）。
- protocolVersion=1，agentInfo=deepseek-harness-acp@0.0.1。

## 三·池基建骨架落位读数（TOS /srv/deploy/acp-pool/）

**目录树**（fleet:fleet 属主·00:18 落位）：
```
/srv/deploy/acp-pool/
├── bin/acp-pool-manager.py      # 755·161 行·TriCompany 源=scripts/ops/acp-pool-manager.py@426484f
├── registry/                     # affinity.json 亲和路由表（sessionId→{pid,profile,started_at,workdir}·tmp+rename 原子写）
├── sessions/                     # 一会话一进程工作目录（空池基线）
└── logs/                         # 会话进程 stdout/stderr
```

**骨架能力四命令**（安全形态已探）：
| 命令 | 面 | 自检读数 |
|---|---|---|
| `status` | 只读 | `affinity entries=0`（空池基线） |
| `probe-transport` | 只读探针 | PASS（读数见 §二） |
| `spawn <id>`（无 --arm） | **gated** | `计划形（未 arm·工作目录已备）——spawn 候 CTO T4 验收`·affinity 零入表·**零 dsh22 进程**（ps 直查断言 CLEAN-ASSERT PASS；另注：pgrep -af 首探曾自命中本次 bash -c 包装命令行=伪影已澄清） |
| `guardian-once` | 只读 | `池内=0 崩检=0（骨架态：只报不拉——拉起面候 T4 验收 arm）` |

**systemd 守护单元**（落位≠生效雷钉对照）：
- `acp-pool-guardian.service`（oneshot·User=fleet·guardian-once）+ `acp-pool-guardian.timer`（`OnCalendar=*:0/10`）——**双双 is-enabled=disabled，`systemctl list-timers "acp-pool*"` 零列出**：装而未启，候 CTO T4 验收后 `systemctl enable --now` 一令激活。

## 四·五护栏对照表

| 护栏 | 执行面 | 读数 |
|---|---|---|
| 落位≠生效雷钉 | 单元双 disabled·spawn 无 arm 不进程化·guardian 只报不拉 | §三三处断言全 PASS |
| 重启面四步+回滚锚 | 本骨架**零 daemon 触零现役面扰**（独立树新落位·不重启任何在役服务）；回滚锚=`sudo rm` 单元+`daemon-reload`+`rm -rf /srv/deploy/acp-pool` 即全卸净 | 零现役服务触碰 |
| 值零出机 | 全程无 token/密钥读写（骨架面零凭据依赖；握手帧为公开协议常量） | 零值面过机 |
| fleet 属主 | 树+脚本+单元 User=fleet 全程 | `ls -ld` fleet:fleet ✓ |
| 机位断言活体现探 | `ssh TOS` whoami=fleet·hostname=iZwz9erami2mbz90ajxz2vZ·/srv/deploy 与 dsh22 实勘在位后才施工 | §三首步断言 ✓ |

## 五·commit 锚

- TriCompany：`426484f`（dev·D-94 五步·post-check 净·2026-12-17T16:18:46Z）——scripts/ops/acp-pool-manager.py 161 行新增。
- 本卷（TriMetaverse）随本 commit 落链。

## 六·并行线声明与挂账

- **FSD T4b 恢复链码面**：本卷只动池基建域（/srv/deploy/acp-pool 树+manager 骨架），T4b 的 acp 客户端码/session-resume 调用链不在本卷文件集；file-claim 照守零互踩。**移交料**：`sessionCapabilities.resume` 原生在册（§二）——T4b 的 replay 重建断言案（CTO 关口六案之一）可走协议原生通道。
- **挂账（本骨架）**：①spawn/guardian 拉起面 armed 候 CTO T4 验收六案毕后一令激活 ②会话健康探针（现在=os.kill(pid,0) 存活面·活体响应面探针=armed 后窗补）③affinity 表并发写锁（骨架态单写者·多写者窗原子写升级）。
- **next_agent 判断**：CTO（T4 关口六案验收·含 replay 重建断言案）＋COO（台账收口）。
