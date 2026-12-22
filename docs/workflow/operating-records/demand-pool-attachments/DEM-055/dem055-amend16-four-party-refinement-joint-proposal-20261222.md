# DEM-055 晚令细化「总调度编排 + 各域管理」· 四方联合规划合卷（收口）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/dem055-amend16-four-party-refinement-joint-proposal-20261222.md
- syncMode: 待审期规划合卷（池条附件位·D-116·批前零动工）
- lastSyncedAt: 2026-12-22T11:50:20Z（+08=19:50·date 现查原值）
- 组织: COS · 四方=CPO/COS/COO/CTO · 依据: CEO 2026-12-22 晚口谕（BOD 转办·v3 定稿 5f8e45e20 批暂缓「不急，把总调度编排具体内容和流程还有各域的管理也细化出来，让四席给规划和意见」）；台账 82377fc67
- 四规划卷（同附件位）: COS f81d96b24（勘字 d456bd493）／COO 8ee35eaf5／CPO f0e465928（+附件位行 2791226ae）／CTO 928708e50

## 〇 · 结论先行

**四规划卷齐。合卷：总调度编排 = TOS 域内全公司制度流程调度总流程层（非第六种 daemon）· 域 daemon 四维护 = 本域识别/席位维护/工作维护/通信维护 · 席管干活。边界判据一句话：「选域归总编排 · 选席归域 daemon」。试点只接 direct-dispatch 单步 flow；工作量增量 ≈2–3 人日（全试点 ≈8–14 人日·粗估）；候确认 7 点呈 CEO 阅。v3 定稿 5f8e45e20 仍候批（批前零动工 D-116）。**

## 一 · 总调度编排（职责 / 对象 / 边界）

### 1.1 三层一句话（CPO）+ 三句无歧义（CTO）

- **总编排**管流程调度｜**域 daemon** 管本域管理｜**席**管干活。
- 三句无歧义：**总编排不直管席 · 域 daemon 不跨域调度 · COS 不做调度**（COS 做记录/呈批/催办/台账）。

### 1.2 管什么（对象与职责）

- **对象**：五对象（CPO）＝流程定义 / 流程实例 / 节点 / 派工单 / 回执；兼经营调度状态与节律输入（COO 三类对象）。
- **职责**：七职责（CPO 卷 §②）+ 技术三件套（CTO）：**flow registry**（静态 JSON 起步·版本化）+ **task ledger**（append-only JSONL·回放重建）+ **域路由与交接**；锚=**task_id ↔ step_id ↔ message_id**。
- **不做（负清单·合）**：不干活／不管本域席／不做 COS 记录呈批催办／不做 COO 节律排程／不改跨域路由／不定门禁判据／不做战略·产品·技术专业裁决／不做节律制度设计。
- **边界铁律（CTO）**：总编排不直管席生命周期；域 daemon 不跨域调度；域 daemon 不依赖总编排（TOS 挂·域内照常）；域 daemon 不判在岗/计价（CHO/CFO 口径）。

## 二 · 执行流程（四方同轴映射）

| # | 步骤 | 做什么 | owner / 说明 |
|---|---|---|---|
| 1 | 受理 | 入口收请求 → task id | 总编排·`POST /internal/v1/orchestration/submit`（薄端点·幂等键·缺 flow 422 fail-closed） |
| 2 | 定流程 / 分诊 | 选 flow·归属路由 | 总编排读入 flow 参数；分诊=COS 制度面（归属路由）·总编排不代决 |
| 3 | 排程 | 派工单·deadline 形 | COO（总编排不自定节律·deadline 读入） |
| 4 | 选域 + 派发 | 选域 → 域 daemon → 选席 | **选域归总编排·选席归域 daemon**；现役 `POST /internal/v1/agents/{employeeId}/message` → 试点后 `/internal/v1/messages/send` |
| 5 | 执行 | 域 daemon + 席执行 | 域 daemon 本域管理四件 |
| 6 | 等回执 | result 帧·step 状态 | 总编排收 |
| 7 | 判门 / next | 门禁（树执行门·D-116·D-39）·推进 | 总编排按 flow 走·不自设新门 |
| 8 | 验收 / 收口 | owner 验收 · COS 收口（合入证据核+销账） | 验收人/收口归原席位；总编排留留痕 |
| 9 | 归档 / 销账留痕 | 台账行 + 调度 journal | COS 台账（LG）+ journal（task_id↔step_id↔message_id） |

- **状态机（CTO）**：task `accepted→running→closed|failed|timeout`；step `pending→dispatched→succeeded|failed|timeout|deferred`；**>24h 超时督办读数**（COO）。
- **四视角同轴**：COS 七段（受理→分诊→排程→派发→执行→验收收口→销账留痕）／COO 八步（立单→拆树→排程→派发→执行→复核→收口→归档）／CPO 五步（接入→解析定流程→按域派发→推进门禁→收口）／CTO 七步（受理→定流程→选域→派发→等回执→判门/next→收口）——同一链的四视角，无第二套流程。
- **入口处置**：新薄端点 `POST /internal/v1/orchestration/submit`（TOS 侧·提案）；现役 `tasks/submit`、`/internal/v1/agent`、8708 `/v1/dispatch` 语义登记·**试点期物理不动**（D-116）。
- **首批流程目录候选 5 项**（CPO·只登记不实装）：IPD／FADE／评审流水／树协议／周迁移。
- **MVP 四件**（CPO）：实例登记／按域派发／可审计 id+journal／状态可读；**不做通用工作流引擎**（不新建 DAG/broker/DB）。

## 三 · 承载物

- **flow registry**（静态 JSON·版本化·schema/解释器=CTO 面；流程内容/门禁/归属席=COS/COO 制度面；谁改谁签）。
- **task ledger**（append-only JSONL·可回放重建）+ **调度 journal**（task_id/step_id/message_id/状态/时间）。
- 域路由与交接表 · 入口面 · 只读读面（状态可读·COS 巡检/催办腿可消费）。
- COS 面要求照旧：**可引用 id 全链对表**（task_id↔step_id↔message_id）；COS 记录/呈批/催办与跨域路由（BOD↔该域 COS 中转）照旧。

## 四 · 各域管理（域 daemon 四维护·合）

| 项 | 内容（增补十三原话） | 技术接口（CTO 提案） | COS/COO 面要点 |
|---|---|---|---|
| **本域识别** | 域身份 + roster 对表 | `GET /internal/v1/domain/identity` | 域名=五域正名；roster 只读 source-agents（不得改名册·无名席不上） |
| **席位维护** | seat registry/心跳/起停/重启/re-attach | `seats/hello`·`heartbeat`·`GET /internal/v1/seats` | 席态/档位（-n/-p/--daemon/-c）可读；增席走 source-agents 变更链 |
| **工作维护** | 会话/任务状态·单飞锁·超时·队列 | `deliver`·`messages/send`·`GET /internal/v1/work/status`·单飞闸·超时硬清·busy DEFER | 工作状态可读（task id↔状态）；产出落 operating-records；经营面锚=在岗率/在途链/时延 |
| **通信维护** | SendMessage·journal·inbox·兜底 | `messages/send`·journal·inbox·message_id 幂等·notify+seat-wake 兜底·seat token | message journal 供台账对表；message_id 全链路稳定 |

- **域 daemon 边界**：不直接跨域（跨域经总编排）；不依赖总编排（TOS 挂·域内照常）；不判在岗/计价（CHO/CFO 口径）；不改名册；不做董事会记录/呈批/催办。
- **接口面禁止项（试点门审形·CTO R21）**：总编排无 seats/restart 端点；域 daemon 无 `/orchestration/*`。

## 五 · 验收锚与度量（合）

- **COS 面锚**：① `task_id↔step_id↔message_id` 同 id 对表实锚（台账可引用）② 调度 journal append-only 实锚 ③ flow registry 版本化 ④ 域 daemon 四维护接口可读实锚 ⑤ 席态/档位可观测（ps 双证）。
- **CPO 度量 5 条**＋MVP 四件＋流程目录只登记（不实装）。
- **COO 经营锚**：在岗率／在途链判据／派工到接令时延／>24h 超时督办读数／双轨一致性。
- 边界审形入试点门：接口面禁止项 + 边界表入卷（R21·R12）。

## 六 · 工作量（CTO 粗估）

- 增量 **≈2–3 人日**（TOS 总编排层 1–1.5 + 域 daemon 四件接口面 1–1.5）→ 叠 v3 6–11 → **全试点 ≈8–14 人日**。
- 不新建工作流引擎/DAG/broker/DB。批前零动工（D-116）。

## 七 · 候确认（四方提案·非新增 CEO 裁点·供 CEO 阅）

1. CTO：总编排入口命名 `POST /internal/v1/orchestration/submit`（旧入口语义登记·试点期物理不动）。
2. CTO：flow 定义归口——schema/解释器=CTO，流程内容/门禁/归属席=COS/COO 制度面；flow 版本化谁改谁签。
3. CTO：域 daemon 四件接口面命名/字段（identity·seats·work·messages·metrics）提案·四方可提修订。
4. CTO：试点 flow 范围=只接 `direct-dispatch` 单步；IPD/FADE 只定 schema 零实现。
5. COO 候裁点 A：D-27 v4 派工在总编排时代形态（COO 意见：语义层不变·派发归总编排·COO 留节律督办）。
6. COO 候裁点 B：COO 节律排程与总编排调度的一源分工（COO 建议：总编排=唯一调度执行体·COO=规则+督办 owner）。
7. CPO 产品意见 6 条（MVP 四件／选域选席判据／流程目录只登记／四项各带可读能力／度量／口径统一「总调度编排=总编排」）——已汇入 §二·§五。

## 八 · 卷链

- COS 规划卷 `cos-dem055-refinement-orchestration-domain-mgmt-20261222.md`（f81d96b24）
- COO 规划卷 `coo-dem055-amend16-orchestration-management-plan-20261222.md`（8ee35eaf5）
- CPO 规划卷 `cpo-dem055-refinement-orchestration-domain-mgmt-20261222.md`（f0e465928·附件位行 2791226ae）
- CTO 规划卷 `cto-dem055-amend16-orchestration-domain-tech-plan-20261222.md`（928708e50·176 行）
- 前置：增补十三 9feb55882 · 增补十四 d8fcd9f8c · 增补十五 6eb67b989 · 合流 v3 5f8e45e20（批暂缓）· 台账 82377fc67

## 九 · 状态

待审期规划合卷（D-116 批前零动工）· 呈 BOD 承录转呈 CEO 阅。
