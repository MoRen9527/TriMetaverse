# B6 两件收口 brief（B6-2/B6-3）

- tree: 20261213-tos-b6-fabric-security
- author: FSD 小全（m-fsd）
- date: 2026-12-13T00:16:03Z（收卷时点现查原值）
- 交付锚: TriCompany **43fef7c**（sg 腿推讫 b72b833..43fef7c 快进·ls-remote 对表 ✓·GitHub 腿候网窗惯例挂账）

## B6-2·admin 门 fail-closed — done（server.ts·BOD §三五二闭合清单照）

| 面 | 改形 | 判据 |
|---|---|---|
| adminOk fail-closed | TCOS_ADMIN_TOKEN 未设=**永拒**（原「未设=开放」退役·F11 fail-closed）+构造面 unset 告警 | TC-F11 |
| /v1/config/snapshot GET | 无门→token 门 401（实测开放形退役——闭合清单①） | 闭合清单 |
| /v1/audit GET | 无门→token 门 401（闭合清单②） | 闭合清单 |
| /v1/dispatch/journal GET | caller 门**对称 dispatch 写面**（启用形无头/错 token=401·开放形照旧） | TC-F10（读面裁定口径=鉴权） |

## B6-3·投给 BOD 入口 — done（S6 G-a 前半·催办切 TOS 统一链）

- **POST /v1/bod/notify**：authCaller 门（**S6 三证②**无凭据 401 负例）+journal `bod_notify` 事件落痕（**三证③前半**=TOS journal 落痕·DispatchJournal.recordBodEvent 同文件 append）+200 回执 `routed_to: bod`（**三证①**应答面）
- 「BOD 侧收到」（三证③后半）=值席拾取面候 BOD 窗主测——**码面边界=催办路由+鉴权面**（派工令 B6-3 定义照·G-b sg 侧 caller 凭据配发=跨机面候令不入本件）
- sg 侧切换形（notify() 改发 18708）=S6 后半（G-b+M 面接线启用后·候令）

## 自测

- **B6 白盒 `test/os/b6-fabric-security.test.mjs` 5/5**：F11 未设三端点全 401/门通错 401 对 200/F10 journal caller 对称/bod 门负例 401/bod 正路径 200+journal 落痕（msg_id+from_caller 断言）
- **os 全族快照 79/80**（余 1=M1 环境形既有）——**STE 六案已由 STE 侧修绿**（T-16 拒启形时序差闭合·其 turn 毕自修实证）·build RC=0
- T-16 拒启形协同注：b6 白盒同形 gate 行（模块级 board env）——拒启门族形一致性

## 技术债务标记

1. 「BOD 侧收到」拾取机制（TriHubWatchdog 面与 bod_notify 的消费对接）=S6 后半+主测窗面——码面 journal 落痕已备·消费位对接候令
2. adminOk 未设告警=console.warn（启动日志面）——无 metrics 面（候运维正规化批）
3. GitHub 腿两仓候网窗（sg 腿均对表 ✓）

## next_agent

B6-5 STE 门禁（deps 三件·含 sde 的 B6-1——候 B6-1 毕）；部署段 tri-deploy 定稿形照 3104 卷·主测候 BOD 窗。
