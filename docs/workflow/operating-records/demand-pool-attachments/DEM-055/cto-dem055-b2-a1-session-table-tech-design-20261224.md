# CTO 技术方案卷 · DEM-055 批 2 A1「daemon 内会话表」形定（裁点 3 退位后承裁）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/
- syncMode: 落卷即正身·CTO 技术方案
- lastSyncedAt: 2026-12-23T19:57:00Z（时刻现查·+08=2026-12-24 03:57）
- author: CTO 小狄（m-cto）
- 状态: `FORM_DEFINED`（A1 形定毕·批 2 A 族工单成输入·A4 联动输入同卷）

## 一、形定承裁语（裁点 3·增补十三 v2 §2.4）

方案 A（每回合现读配置）**退位承裁**——退位理由：回合内现读配置=同轮可混两模型（轮中翻车面）+每回合读盘 IO 摊到热路径；保留的有用部分=六条提取件（会话表数据结构/per-turn config/单飞锁/transcript 照用/拆模块/env 快照痛点条款）——本卷把六条组织成 A1 施工形。

## 二、数据结构：会话表=SeatSessionManager 现役扩展（非新表）

- **真源落点**：daemon 内存会话态真源=`SeatSessionManager`（orchestration/seat-sessions.ts）state 面——A1 在其 state 条目上扩**会话级字段组**，不建第二张表（防双源）。
- **扩字段（A1 施工面）**：`sessionId`（resume 锚·现役已有）+ `configVersion`（TriModel 配置 sha256·增补十六 key-cache configVersion 同源）+ `modelProfile`（本轮生效 {model, wire, baseUrl, keyRef}·per-seat 增补十九 profile 解析输出）+ `turnBoundaryAt`（最近轮界时刻）。
- **读面投影**：P1.3 `GET /internal/v1/registry/seats` 快照在会话字段组落地后补投影（registry=读面·会话表=真源——投影单向，禁回写）。
- **持久化边界**：会话表=daemon 内存态（daemon 重启重建=由 roster+resume 链恢复，不落盘会话表本体）；transcript/落盘归 SessionHistoryStore（现役）——两分。

## 三、per-turn config 轮界快照条款（提取件②⑥·增补四/十七/A3 同调）

- **轮内恒定**：一轮（turn）内模型/端点/协议/键集固定——从会话表 `modelProfile` 取，不回合现读（方案 A 退位本体）。
- **轮界检查**：turn boundary 时读一次 `configVersion`（内存比较·非盘读）→ 版本差=下一轮用新 profile（轮界快照生效）；版本同=沿用。
- **A3 对表**：①段（key/端点/协议/策略热档·每轮可变）=轮界检查覆盖；②段（模型默认 thc daemon 席温档下一轮）=本条款同形——A1 会话表提供 `configVersion`+`modelProfile` 字段即 A3 依赖的底座，A3 不另立机制。
- **env 快照痛点（提取件⑥）**：spawn 子进程 env 快照（seat-sessions.ts:468 现役 childEnv）在轮界换 profile 时随下一轮 spawn 重建——轮内不换。

## 四、模块拆分（提取件⑤·与 A2 划界）

- **A1 拆三块（TriRLC orchestration 域内模块化）**：
  1. `SeatSessionStore`——会话表本体（state 字段组+get/set/configVersion 比较·纯态可测）
  2. `turn runner 接线面`——现役 agent loop 轮界处插 configVersion 检查点（薄钩·不动 loop 本体）
  3. `transcript store`——SessionHistoryStore 现役照用（A9 尾悬挂截断守卫 a05bf1e 复用）+提取件④ resume 链照用
- **A2 划界（增补三）**：A2=适配层拆独立包（trimodel 适配面独立 npm 包化）——另一窗另一卷；A1 三块全在 TriRLC orchestration 域内，不碰包拓扑。两件依赖序=A1 先（会话表在域内成）→A2 后（拆包时随迁）。

## 五、单飞锁与钩子接口（提取件③+A4 联动）

- **单飞锁沿用**：现役 SeatSessionManager 单飞闸照用——会话表不引入第二把锁（双锁=死锁面）。
- **A4 联动接口（A1 对外暴露两读一钩）**：
  - `getSessionMeta(sessionId)`——读面（configVersion/modelProfile/turnBoundaryAt）
  - `listSessions()`——读面（registry 投影同源）
  - `registerTurnBoundary(sessionId, cb)`——轮界回调钩（A4 session-history 钩子接此位·增补五）
- **钩子纪律**：cb 抛错不阻断轮推进（钩子失败 warn 留痕·会话主链不受染）。

## 六、门禁与测试（A1 工单验收门）

1. 会话表字段组快照断言（set→get 往返+configVersion 比较三态：同/差/缺）
2. 轮界快照测例：版本差→下一轮 profile 翻转·轮内不翻转（同轮恒定断言）
3. 单飞锁回归：现役单飞面全测零回归（50/50 基线）
4. resume 链回归：A9 守卫（尾悬挂 tool_use 截断）+SessionHistoryStore 基线零回归
5. 钩子面：cb 抛错→主链不受染（warn 留痕断言）
6. 全量回归：既有族 7 fail 同名单零新增

## 七、依赖序与工单成条件

- **依赖序（任务书 73 行 CTO 建议序）**：A1 → A4（联动钩子）·A3 底座同卷已备·A2 后置拆包窗·A5 候定性不排·A6/A7 另卷。
- **工单成条件**：本卷 FORM_DEFINED=FSD 可拆 A1 工单；A4 工单候 A1 码面 `registerTurnBoundary` 接口位落地后成。
- **裁文冲突消解**：任务书 A1 标注「⚠裁文冲突」随本卷定形自动消解（A1 形=退位后有用部分·本卷即形）——COO 拆树时引本卷。

## 八、使用依据

增补十三 v2 §2.4 裁点 3（方案 A 退位+可提取 6 条）· 增补四（per-turn 同调）· 增补五（A4 钩子）· 增补十六/十七（configVersion/轮界快照/两段）· 增补十九（per-seat modelProfile）· COO 任务书 amend27（A 族表 30-50 行·依赖序 73 行）· 现役码面实锚（seat-sessions.ts:468 childEnv·P1.3 registry 投影·A9 a05bf1e 守卫）
