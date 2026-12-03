# DEM-027 技术方案输入包（fade-008 标准化·CTO 用·一页半）

- sourceOfTruth: 本件（v0.4 设计定稿面+盘点读数+待判清单+接口/数据形约束·供 CTO 出技术方案）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 设计真源：同树 `cpo-fade008-program-design-draft-20261202.md`（v0.4·CEO 四轮定形）

## A · 设计定稿面（v0.4 摘要·CEO 定形四条）

1. **单链十段＝fade 协议本体＝框架·一套**：任何可实例化工作流（含执行他人任务书与 fade-008 自身进化任务书 target=自身）都走同一套十段。
2. **a/b 评分＝外围观察者**：七席联审+主客观分评「走得好不好」·低分/缺陷触发进化任务书·裁判非第二链。
3. **进化任务书回同一入口**：收敛闭环（任务书→十段→外围评分→不达标→进化任务书→同入口）。
4. **生产版自执行+版本滚动（fade-008 特有）**：生产版 N 执行自身改进→N+1→外围评审→**生产版切换门**（评审门禁+留痕+可回滚）→N+1 接续。fade-001 对照：始终由生产版 fade-008 执行·自己不改自己。
5. **时序=点火前**（v2.4.0：施工 loop 外→COS 收口信号→信号进 runLoop 点火·无轮末任务书）。
6. **承载体**：`governance_loop` 执行器（树状态机七态 drafted→mounted→picked→dispatched→executing→echoed→closed·超时 urged/缺节点 blocked；拆树按条目不按人；node-status.jsonl 每节点一行=审计链）。
7. **四门禁 fail-closed**：入口三锚（任务书+登记行+台账挂行）/六节点缺任一拒收口告警/runtime 码限界（候选型）/空证不 closed。

## B · 盘点读数（如实标·完整版见设计 §一）

| 面 | 现状 | 判定 |
|---|---|---|
| P 生成 | charter_generator/draft_gen/merge/sign 有码 | 半程序（备料三路/G0 未码） |
| A 挂载 | tryCharterMount 复制 trees·环节 3 实锚**有产无消** | 缺口 |
| C 拾取 | charter_pickup 三形+state 四键（纯状态机·未接 daemon） | 半程序 |
| E 收口 | 树目录人工约定+cos_closeout 半 | 主要纸面 |
| 六节点 | **`node-status.jsonl` 全仓零命中** | 纯纸面（根本缺口） |

## C · CTO 待判清单（五项·出方案时逐项回）

1. `governance_loop` 落点仓/面（TC cognition vs TriRMC vs TriMMC daemon）与部署形态。
2. `node-status.jsonl` 树目录位置与**并发写安全**（多 node 并行）。
3. 自动拾取 trigger（轮询/事件）与 daemon 归属（v0.2 分野：服务域自动/本地域值守）。
4. 与 **dp022 闸/closeout/charter_pickup/chain_runner（十段）/mountAndDispatch** 五现役件的接口签名。
5. **自进化实现形**：十段链复用 fade-001 管线（单链）＋外围观察者接口（ab 分/联审接法）＋**生产版切换门**实现（版本记录形/回滚机制/切换原子性）。

## D · 接口/数据形约束（硬约束·方案须满足）

- **输入**：`charter-*.json`（五字段+指纹+C1-C6 可过·生成零批准效力）/ 人工铸单同形。
- **数据形**：`node-status.jsonl` 每行 `{ts, tree_id, node ∈{铸单,流转,拆派,执行回报,汇录,验收销账}, from_state, to_state, actor, evidence_ref}`（evidence_ref 非空=门禁④）；树状态七态；账分存 `execution.<tree>`/`evolution.<iter>`（**仅审计便利·引擎/协议/链路唯一**）。
- **复用接口**：charter_pickup（`charter_key` 解析=task_id→fingerprint→文件名；三形 dup/out_of_order/missing_retry）/ cos_closeout（四判据+ready+三件）/ dp022 闸（`delivery_type`/`evidence_chain`）/ chain_runner 十段 / notify 传送（唤醒跟发）。
- **硬约束**：幂等键=charter-id；SLA 拾取≤1h；fail-closed 四门禁；runtime 改=候选型；生产版切换门三要件（评审门禁/留痕/可回滚）；**禁混装**（进化任务书不进执行树账·但链一套）；不改 fade-001 现有十段契约（消费面兼容）。

—— CPO 小乔（m-cpo·DEM-027 输入包）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
