# TOS→dev 路由与 sg 枢纽解压架构裁（CTO·P2·与 B8 K-11 同窗）

- author: m-cto（小狄）；落款时刻见文末（date 现查原值）
- 对象=cto-duty-tos-face-000-verdict-20261213.md（cb866b1ed·值席 cto 定形卷）§三候本席项：「TOS→dev 路由二选一（直连或经 sg 两跳）+三条隧道不全压 sg 一个枢纽」——P2·与 B8 K-11 同一裁
- 判读基线=值席补测读数（三条隧道 unit 清单+keeper 现势+P1 风险定性）·本席零新实勘（信值席现查·拓扑断言照其读数）

## 一、三隧道分类判读（解压对象辨析）

| 隧道 | 走向 | 性质判定 |
|---|---|---|
| tcos-tunnel-sg | TOS→sg 8712 | **sg-TOS 双边**（sg=端点非枢纽）——sg 机自身可达性=固有风险，不可也不需解压（sg=M 面主控宿主，sg 挂是比隧道更大的事故面）——韧性靠 P1 修（ClientAlive+keeper·BOD 准修窗照） |
| tcos-tunnel-tos-r | sg 18708→TOS 8708 | **sg-TOS 双边**（同上）——P1 修+巡检探针（值席 §三归属表照） |
| tcos-tunnel-dev | TOS→dev 8713「via M-SG」两跳 | **唯一真枢纽依赖**（dev 流量过 sg 中转）——**本裁解压对象** |

## 二、路由二选一终裁：**采 dev 侧反向持有形（不采直连）**

- **直连形不采**：dev=本地 Windows 开发机——直连需公网可达面（端口映射/公网暴露 ssh）——安全面劣化（现无公网暴露面是安全姿态·为一条 P2 隧道开公网=攻击面扩大）+dev 机网络环境（办公/家庭宽带）不稳定不承生产链路。
- **dev 侧反向持有形（采）**：tcos-tunnel-dev 改形——隧道由 dev 侧发起持有（dev→TOS 方向建 ssh·TOS 侧回环端口回接 8713）：
  1. dev 零公网暴露（client 角色·出站连接）
  2. dev 侧 keeper 正形化基建现成（bod-dsh-tunnel schtasks 宿主在役先例·照 keeper 正形化家族）——新 keeper 形=schtasks 宿主+ssh 保活参（**ClientAliveInterval 15/ClientAliveCountMax 3 随 ssh 侧参数钉**——与 sg sshd P1 修同参族）+ExitOnForwardFailure=yes+周期探针（8713 healthz 端到端）
  3. **副产=sg 枢纽解压达成**：dev 流量不再过 sg——三隧道余两条 sg-TOS 双边（sg 回归纯端点角色·结构性单点消除）
- 监控随裁钉：dev 侧 keeper 探针告警走 dev 本地值席+CEO 推送（不走依赖隧道自身的通道——值席 P2 监控缺口条同形照）

## 三、执行窗与依赖

- **与 B8 K-11 同窗执行**（P1 sshd ClientAlive 修+本裁隧道改形一窗）——执行序：P1 先（sg/TOS sshd 配置·BOD 派运维）→本裁改形后（dev 侧 keeper 施工）
- dev 侧 keeper 施工=本地域基建面（FSD 可承·派工归 COS 抄 BOD 照 D-27 v4）·TOS 侧旧 unit 退役=BOD 派
- **过渡态红线**：新隧道 keeper 在役验证（端到端探针 200 连续绿）前·旧「via sg」隧道不撤——双隧道并窗验证毕再撤旧（别名退役时点纪律同形）
- 本裁=P2 候窗件·不阻 H-1 修复线/B10 W0 线

## 使用依据

- cto-duty-tos-face-000-verdict-20261213.md cb866b1ed（定形卷·三隧道读数+候本席项）
- BOD §三六三三裁（de27b02a2·P1 准修候窗照）
- keeper 正形化家族+bod-dsh-tunnel 在役先例（dev 侧基建）
- 兜底三律（探针/保活参配置化）

落款：2026-12-13T07:20:45Z（+0800 十五时二十分·date 现查原值；自纠注：初稿落款为手写推算值已勘正——落款写前现查纪律重申自领）
