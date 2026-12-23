# DEM-055 增补二十二③「ssh tos 抽象接入层 × k8s」· COO+CTO 双评合卷（收口）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/dem055-amend22-ssh-tos-k8s-joint-eval-closeout-20261223.md
- syncMode: 待审期评估合卷（池条附件位·D-116·批前零动工）
- lastSyncedAt: 2026-12-23T02:13:03Z（+08=10:13·date 现查原值）
- 组织: COS · 双评=COO（运营维护面 f5b8d0c16）+CTO（技术面 185ee8aa6）· 依据: CEO 2026-12-23 10:07 口谕（DEM-055 增补二十二 d24eb0640·BOD 转办）
- 关联: CPO 知会回执（产品面零变动+兜底退役钩子提示·台账 1bd2dc529）

## 〇 · 双评总判（一致）

**「一样 ssh tos」成立（可行性高）·「现在的隧道和业务不受影响」成立但有前提——别名层不受影响；隧道层会断·须一次别名化迁移动作；业务层基本零感。方向赞成。**

## 一 · 三层判（合流）

| 层 | 判 | 依据 |
|---|---|---|
| **别名层** | 不受影响——换物理机=改 HostName 一行·使用方零变 | 解析点唯一（~/.ssh/config Host tos→39.108.232.105·实查）；活体验证 `ssh tos hostname`＝iZwz9erami2mbz90ajxz2vZ（CTO 实探） |
| **隧道层** | **会断·须迁移动作**——三侧 systemd unit `fleet@<IP>` 目标／dev keeper.ps1 SSH 参数／known_hosts·密钥的 **IP 字面量散布**是唯一断裂点 | **别名化一次到位**（unit 加 `-F config`·keeper 改 `ssh -N tos`）可把改动面收口 config 一处（COO 硬锚①+CTO 同判） |
| **业务层** | **基本零感**——TCOS_DAEMON_ROUTES 全 loopback 端口语义（r-duty-→8710·r-→8711·m-duty-→8712·m-→8713·活体现探） | 「各域 daemon 在 TOS 回环可达」不变量保持即业务零改；k8s 时点 routes url 换 Service DNS·业务代码零改（token 仍 env 键名） |

## 二 · 硬锚随迁三处（COO·迁移动作清单）

1. **keeper/隧道脚本硬 IP → 别名化**（硬 IP=兜底三律违例面·建议隧道盘点即一次到位）；
2. **cron command ALLOWLIST**（精确全串比对）：迁移须白名单追加 + daemon 重启窗；
3. **业务 env 端点锚** env 化 + 别名化。

## 三 · k8s 原则与约束

- **三原则（CTO）**：消费者只认稳定名+稳定端口（端口身份不变·R37）；**先别名化后容器化**；隧道层有状态、业务层无状态（daemon 可 Pod 化·keeper 属宿主级）。
- **多副本约束（COO）**：ssh 交互会话/长连隧道 Pod 漂移会断（keeper 重拨=韧性但窗内抖动知情）；**有状态会话（tmux 值席/长跑 job）不适合多副本**——k8s 部署形候 CTO 裁时列约束；机位矩阵语义随 k8s 化迁逻辑位锚（文档修订）。
- **迁移序草案（CTO）**：A 别名收口 → B 端口注册表真源 → C1 routes 换 Service DNS → C2 daemon 容器化逐域灰度 → C3 keeper 退役换 Ingress。

## 四 · 验收锚（COO 提案·采纳）

- **别名切换演练**：漂移模拟 → 隧道+业务+读数全链自愈实锚 + **零硬 IP 残留断言**。
- 三处硬锚=隧道全景图（增补二十二②·BOD 面）必查字段的 COO 面输入。

## 五 · 工作量与顺带实锚

- A 别名收口 ≈0.5 人日；B 端口注册表真源 ≈0.5–1 人日（随增补二十二② 隧道全景图·BOD §1091–1103 底稿对表）；C k8s=立项时评（不预排·D-116 不变）。
- 顺带实锚（CTO·列 R38 候 SDE 清理窗·不入本评估主体）：tcos-relay-8713 failed（01:13:31 信号 15 停·disabled·keeper legS 改形遗留）+ tcos-tunnel-dev/sg inactive+disabled——与 18713 腿半开探活挂账同窗。

## 六 · ① 定谳记录（照承·非本评估主体）

长期 THC 直发废弃·复杂度解耦 TriModel——技术面记录照承（amend18/amend19 卷现行·兜底直调与 TriModel 侧承载不受影响）；CPO 知会回执：产品真源四面零引用·范围零变动·**候试点收口随卷带「退役/转正式」裁决钩子**（防试点态滞留漂成常驻面）。

## 七 · 卷链

- 增补二十二 d24eb0640（BOD 转办）· 台账 8fa74f0cb → 6585ba386 → 1bd2dc529
- COO `coo-dem055-amend22-ssh-alias-k8s-eval-20261223.md`（f5b8d0c16·52 行·台账 1736/7951701f3）
- CTO `cto-dem055-amend22-ssh-tos-abstraction-eval-20261223.md`（185ee8aa6·86 行·活体现探 10:09–10:11Z 实锚）
- CPO 知会回执（台账 1bd2dc529）· COS 本收口卷

## 八 · 状态

待审期评估合卷（D-116 批前零动工）· 呈 BOD 承录转呈 CEO 裁。
