# DEM-055 增补十九「CEO 裁 3 条 + per-seat 异构 wire 型设计要求」· 四方定形收口卷

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/dem055-amend19-per-seat-heterogeneous-wire-joint-closeout-20261222.md
- syncMode: 待审期定形收口卷（池条附件位·D-116·批前零动工）
- lastSyncedAt: 2026-12-22T13:06:21Z（+08=21:06·date 现查原值）
- 组织: COS · 四方=CPO/COS/COO/CTO · 依据: CEO 2026-12-22 晚口谕（DEM-055 增补十九 412632663·BOD §1084 fd3574c0e）
- 定形卷（同附件位）: COO 8029abd7c（增补十九确认记录）／CPO 9688a3885（定形补记+amend16 补记2）／CTO 4fd0b80c0（per-seat 异构 wire 设计预留卷 86 行）／COS 本卷

## 〇 · 结论先行（收口）

**CEO 裁 3 条照录：同意四席建议·进 055·不开工（D-116 不变）。per-seat 异构 wire 型设计预留已四方对表收口——一句话：席级 profile 叠加（域级默认快照之上每席可叠 `{model, wire(openai|anthropic), baseUrl, keyRef, fallback}`）· wire 中立 + 席级解析 · 试点只落 openai 型·anthropic 型留 adapter 位。不开工照守（设计预留非开工令）。**

## 一 · CEO 裁 3 条（增补十九·照录）

1. **① 兜底**：同意四席建议——试点期即落（≈0.5–1 人日·CTO 触发判据与配置键名照 增补十八合流卷 §1.2·落码前四方对表）。
2. **② 库→服务**：同意四席建议——试点期不做·Phase 2 门槛三再评（CPO 案 A 配置面服务化可先行）。
3. **③ COO 候裁点照卷**。
- **进 055；不开工**（批前零动工 D-116 不变）。
- **CEO 设计要求**：最终要支持每席不同 wire 型模型——设计上要考虑未来。

## 二 · per-seat 异构 wire 设计预留（四方合流·CTO 卷要点）

### 2.1 一句话

**席级 profile 叠加**：域级默认快照之上，每席可叠 `{model, wire(openai|anthropic), baseUrl, keyRef, fallback}`——四件设计（model-config 读面／直连兜底／协议路由显式化／网关服务）统一按「**wire 中立 + 席级解析**」预留接口；试点只落 **openai** 型，**anthropic 型留 adapter 位**。

### 2.2 优先级

**席级显式 > 域级显式 > 地址推断 > provider 缺省**（沿用中期协议路由显式化三级之上加「席级显式 protocol」层；6 枚 `TRIMODEL_*_PROTOCOL` env 仍域级默认）。

### 2.3 四件预留点（CTO）

| 件 | 预留 |
|---|---|
| **model-config 读面**（增补十六） | 加 `?seat=<seat>` 参数 → 返该席 **effective 快照**（域快照+席级 overlay）；`configVersion`=effective 版本（含 overlay 哈希）；未传 seat=域级默认·向后兼容 |
| **直连兜底**（增补十八） | `fallback` 块加 `wire` 字段（缺省 openai）·留 `DirectWireAdapter` 接口位（试点注册 openai 一个·anthropic 留空）·席级 fallback 可放席级 profile·**允许异构 wire 兜底**（主 anthropic 挂→兜底 openai 直连） |
| **协议路由显式化**（wire-protocol.ts） | 现有三级上加「席级显式 protocol」层 |
| **网关服务**（Phase 2 候） | 请求带 seat 标识 → 按席 effective profile 解析 wire（adapter 路由）；与 CPO 案 A 一致（配置面读面 seat 参数） |

### 2.4 数据形载位与风险

- **数据形载位**：席位卡 `seats-rlocal.json` 席条目（DEM-058 提案载位·待审不预裁·只留位）。
- **风险 R32–R34**：席级字段=选择/引用非第二真源；usage journal 记 wire 字段（异构 wire 计量一致）；温档逐席按各自 version 判。

### 2.5 各方设计预留

- **CPO（产品面四条）**：配置面 per-seat 席位卡增 wire 型字段 + model-config 快照/`/status` 按席可读；兜底按席配置·wire 型感知（与席主 wire 型异构共存不串形）；服务化（Phase 2）按席支持异构 wire 型；验收预留样例（两席两 wire 型并存·可读可调）。amend16 卷补记2（model-config 设计须顾及 per-seat 异构 wire 型）。
- **COO（经营面三条）**：三档生效/变更排程按席级粒度评估；经营读数按席分列；变更留痕注席级。
- **COS（制度流转面注·本卷）**：
  - 席级 wire 字段=**选择/引用·非第二真源**（R32 承）——真源仍 TriModel 配置层；
  - **席级 overlay 变更可审计**：随 configVersion 变更留痕（谁改·何时·旧→新·席）；
  - 席级 wire 配置**属 DEM-058 待审**（不预裁）——本卷为设计预留；
  - usage journal 记 wire 供 CFO 计量口径对表（D-46 值面零印照旧）；
  - 不开工照守（D-116）。

## 三 · 时点 / 下一步

- 不开工（D-116）· 以上均为设计预留；待 CEO 批后照树执行门 → COS+COO 联署拆树 → 三域试点（合流 v3 5f8e45e20 仍候批）。
- 落码前四方对表（兜底判据/键名 §1.2 照 CTO 卷）。

## 四 · 卷链

- 增补十九 412632663（BOD §1084 fd3574c0e）· 增补十八 dd68c9c8e／汇合卷 541149353
- COO 增补十九确认记录 8029abd7c（台账 1732 bc9328263）
- CPO 定形补记 9688a3885（amend18 §〇-bis + amend16 补记2）
- CTO 设计预留卷 `cto-dem055-amend19-per-seat-heterogeneous-wire-design-20261222.md`（4fd0b80c0·86 行）+ amend18 评估卷 §1.2 fallback schema 加 wire 字段
- COS 本收口卷；台账 5094f1f7b → a0e6bce8e

## 五 · 状态

待审期定形收口卷（D-116 批前零动工）· 呈 BOD 承录。
