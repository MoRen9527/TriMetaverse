# §1164 架构重审联审合流卷（CPO+CTO 双半边·候 CEO 批）

- **令源**：CEO 2026-12-24 10:06 架构重审令（§1164·f4182b012）·三题·COS 组织联审
- **双半边**：CTO 面=cto-arch-review-three-q-20261224.md（a92b7c0bc·技术架构视角）·CPO 面=trees/arch-rereview-1164/cpo-half-review-20261224.md（43b744901·产品/归所视角 153 行）
- **四接口点回执**：评估卷 §六（c9f4648a0）——合流形齐
- **合流时点**：2026-12-24 10:16（+08）·TS=2026-12-24T02:15:54Z
- **状态**：**候 CEO 批**（联审双席收敛·零未决接口点）

## 一·三题合流判定

### Q1 MC/LC 通用功能提取共用——**裁提取·分波渐进（双席收敛）**

- CTO：裁提取（bug 修一漏三现役实痛）·三层 kit=@tricompany/controller-kit 核心（contracts/config/cron/heartbeat/daemon 骨架/SSE/token 门）+mc-kit/lc-kit 族内+仓壳瘦身
- CPO：APPROVE·反对一步到位——产品红线三条（共享层终态唯一正身/盘点必含行为分野清单禁 assume 等价/每波四平面等价冒烟+跨机同版断言）+死拷贝（零导入 executor×2）先退役
- **合流**：提取裁走·窗 B（核心 kit）/窗 C（族 kit+瘦身）候窗批·CPO 红线三条入窗 checklist·死拷贝退役先行

### Q2 TCOS 独立仓——**试点期不拆·候成型窗触发（双席收敛+口径修正）**

- CTO：试点期不拆·触发判据（flow registry 实装+域路由实装+orchestration 面 ts>30）·TCOS 机≠TCOS 仓两分
- CPO：APPROVE 战略位成立·「没有内容」实勘反证（TCOS 8708 派工链现役+TriCompany/src/os 40+ 件全量编排面寄宿）——第一批内容=搬活件非从零造·边界钉死（引擎/协议/执行器入仓·组织流程语义不入仓·各面 daemon 执行体不迁）
- 接口回执①8.2：判据口径收窄修正=**两线齐触发**（文件数线 40+ 已达本机活体复核+接口签名稳定线候双活正身收敛后可验·基线照录）
- 接口回执③8.5：**编排件族双活正身=TriCompany/src/os 为正身（TCOS 域归所）·TriRMC/src/os 11 件=R 面 platform 消费子集（主从·子集随主形同步非独立演进）**·TriOrchKit 仓终态=活件按职责并 controller-kit/TCOS 域·死件 archive 退役（细勘清单候窗 A 前勘·CTO §〇 漏盘点勘正留痕）
- 接口回执④8.3：立仓 charter 章程内容已备（CTO 卷 §二）·独立文件候触发窗立（零前置两不误）

### Q3 TriCode 仓解散——**退役可行·FREEZE 现阶段·终态随窗 A（双席收敛）**

- CTO：件归并 TriRLC（r-ink-tui+acp-frame 主消费域内化·归并窗 A 一次搬清·零散件随窗细勘·仓 archive 退役）·acp-frame 刚抽包不立即二迁（TriCode 短期存活至窗 A·在途线零阻）
- CPO：FREEZE 现阶段·终态随 Q1 裁（三选一·不带预判）·五条前置硬门若终裁解散
- 接口回执②8.4：**TriModel 依赖方向红线采 CPO 准绳**——trimodel-cli 归 TriModel 仓内不迁 TriRLC（模型层不依赖 controller 壳仓）·窗 A checklist 补「TCOS dispatch-bridge repoint+CORE_VERSION 门资产随迁」两项

## 二·合流总形（终点拓扑）

四壳（TriMMC/TriRMC/TriMLC/TriRLC 瘦身壳）+controller-kit 系（@tricompany/controller-kit+mc-kit/lc-kit）+TCOS 域（TriCompany/src/os 正身·候成型窗独立仓）+TriCode 退役（件归并窗 A·仓 archive）

## 三·四窗路线（全候窗批·评估面不动施工面）

| 窗 | 内容 | 触发 |
|---|---|---|
| 窗 A | TriCode 件归并 TriRLC（含 8.4 checklist 两项+死拷贝退役） | 候窗批 |
| 窗 B | @tricompany/controller-kit 核心 kit | 候窗批 |
| 窗 C | mc-kit/lc-kit 族 kit+仓壳瘦身 | 候窗批 |
| TCOS 窗 | 独立仓立（charter 已备+活件搬迁） | 候成型窗触发（两线齐） |

## 四·双席合流声明

- CTO 面：四接口点回执毕（§六）·盘点疏漏勘正留痕·双面并集底账=正
- CPO 面：四接口点候回执形态闭合·产品面无其他保留
- COS 合流：零未决接口点·联审收敛·**候 CEO 批**

## 五·卷链

- CTO 半边：a92b7c0bc+四点回执 c9f4648a0
- CPO 半边：43b744901
- 台账锚：e956ab7eb（路由）/a0f229ec7（CPO 毕）/920b1704f（四点毕）
