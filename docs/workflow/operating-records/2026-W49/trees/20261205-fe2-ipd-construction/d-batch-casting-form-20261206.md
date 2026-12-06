# D 类治理项批量铸条形（B5 挂拆树步内置环节·CEO 2026-12-06 令固化）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/20261205-fe2-ipd-construction/d-batch-casting-form-20261206.md
- syncMode: source-only
- lastSyncedAt: 2026-12-06T11:14:16+0800
- 令源：CEO 令（COS 11:11:43 转·B5 固化——分流分派固化为挂拆树步内置环节）；判照=CAO 一页意见 `18ffc53d7`
- 性质：**铸条形·首用即本批 D 28**（fe-2 案例）；后续同类落点表照此形

---

## 一、B5 内置环节规则（固化）

1. **触发**：拆树步（B5）时落点表含「不适用-D 治理」类条目
2. **铸条形四字段**：条号+前缀／改进项一句／验收形／跟踪位（COS 台账）
3. **分派**：按前缀→各席改进线（一席一清单）
4. **硬点**：**不进施工树**——流程缺陷混代码树=假装修好（CI 绿但流程照旧缺陷·119「假绿」教训本体）
4b. **分派判据第二问（2026-12-06 当日勘正增补·⑮教训）**：「受派面**有落地通道+验收锚**？」——只答「分给谁」未答「怎么落地」=**分派即终点**（114 条可落码件被判「不适用」分派到无改码通道面实证）；**分派件必带三字段**：`channel`（落地通道：改码面/流程面/治理件面）+`acceptance`（验收锚）+`deadline_review`（复查时点）——缺任一=分派无效退回
5. **跟踪**：COS 台账 D-77 形（挂账→销账带验证锚）
6. **回收口联动**：影响下一轮点火质量的 A 分流项随 IPD 回收口统一收·其余常设改进

## 二、本批铸条清单·D 28 按五席分派

### COO 面（5 条）

| 条号 | 改进项 | 验收形 |
|---|---|---|
| coo-2 | closure_rate 改由意见消费派生并补复盘闭环 | 读数来源改动+复盘记录 |
| coo-3 | fade-001 迁移拍独立时点链与静默窗实测 | 时点链留痕+静默窗实测记录 |
| coo-4 | 刷新记录清单与验收面同步（A/B 双面） | 清单与验收面对表 |
| coo-5 | 全量证据 hash/runId 绑定与件级 evidence_ref | 每件附 evidence_ref |
| coo-7 | 三绑补齐与 D-91 审批链接通 | 三绑字段全+D-91 回执 |

### CAO 面（3 条·本席自接）

| 条号 | 改进项 | 验收形 |
|---|---|---|
| cao-1 | 补齐段产物 run_id 与逐件证据锚 | 段产物每件带 run_id+锚 |
| cao-2 | 七席与 A/B 双列回填 | 七席名单+A/B 双列齐 |
| cao-4 | close 证据 hash 重算与闭包件补锚 | 走 break-cycle 规范形复算（弹 evidence_hashes+verification_anchor 后 json.dumps canonical） |

### CPO 面（10 条）

| 条号 | 改进项 | 验收形 |
|---|---|---|
| cpo-1 | 十段链按 e0dfa6481 66 条建 requirement_trace 并 fail-closed | trace 覆盖 66 条+门禁 |
| cpo-2 | 12 棵在途树入 W49 索引并补 family_roster 逐族核 | 索引齐+逐族核记录 |
| cpo-3 | 单一 100 制 + cos-1/coo-1 应答矩阵 + 采集件回填 | 矩阵齐+回填 |
| cpo-4 | 主观题 S1-S4 机械化 + agent_readings 逐案标签率 | 机械化表+标签率 |
| cpo-6 | 全件 64hex/runId 清单并复算 close 自哈希 | 清单齐+复算记录 |
| cpo-7 | 十段产物终卷 manifest 与写序自哈希 | manifest 齐+写序验 |
| cpo-8 | 七席本轮独立落卷 + A/B 双列 + 65→65 回填 | 落卷齐+回填 |
| cpo-9 | 本轮七席缺席即 partial·禁借 prev 七席判过 | 判读规则改动+假绿防 |
| cpo-10 | 三绑补 round_count/signed_at/task_book_sha 与 D-88/D-91 | 三绑全 |
| cpo-11 | close bundle 审批链与 D-88 回执落卷 | 审批链留痕 |

### CTO 面（5 条）

| 条号 | 改进项 | 验收形 |
|---|---|---|
| cto-2 | close_contract=false 时禁发 notify/禁写 run_state=ok | 门禁代码+测试 |
| cto-5 | 测试执行证据入 run-dir 并挂 runId/hash | 证据挂载 |
| cto-6 | COS 过载与 15 项 backfill 未定责入风险台账 | 风险台账条目 |
| cto-7 | 回滚演练从假 io 升为 run-dir 生产形演练锚 | 生产形演练记录 |
| cto-13 | 任务书 e0dfa6481 三绑入卷并落 D-88 派工回执 | 三绑+回执 |

### CHO 面（5 条）

| 条号 | 改进项 | 验收形 |
|---|---|---|
| cho-3 | digest/closure/upgrade 三轴被混算 | 三轴分算 |
| cho-4 | form_review 与 plan 生成同刻同席自证 | 时序分离 |
| cho-5 | seat_load 缺 CFO 且混入执行席 | 采集件修正 |
| cho-6 | close 自哈希与 composite 不可复算 | 复算可行化 |
| cho-7 | prev-borrow 七席被置 ok=true 的假绿 | 假绿修复 |

## 三、分流注（A/B/C 按一页意见 `18ffc53d7` ③）

- **A 随 IPD 回收口收**（影响下一轮点火质量）：cpo-9／cho-3／cho-7／cpo-1 等
- **B 各席常设改进**：cao-1/2/4／cpo-2 等（面大量）
- **C 不进代码树**：coo-2／cto-6 等（流程制度面·对应席治理件修）

—— CAO 小行（m-cao）·落款=2026-12-06T11:14:16+0800（现查原值粘贴）
