# 环节 4 · 拾取（charter pickup）检查卷 — CPO 主查

- sourceOfTruth: 本件（环节 4 设计/实现/分工三判+问题清单+改造单）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 20:56 大令→COS 工作组派（21:03·「功能空缺确认卷+改造单主体=charter_pickup 实现面」）
- 取证面（本席实证）：`charter_pickup.py`/`cos_closeout.py` ls 不存在（TriCompany/runtime/cognition/）·全仓 `fade001-evolve-` 零读取（环节 3 卷实锚）·COO 审计表「4 拾取现缺（名义 owner≠实现 owner）」·新时序形 §三.3 `charter_pickup.py` 骨架（120 行估）+§六 风险「投递通道待核（M-004 SendMessage vs daemon API）」

## §一 · 功能空缺确认（硬实证·三件）

1. **代码零存在**：`charter_pickup.py` 不存在——拾取器从未实现（非 bug·是空缺）。
2. **消费面零存在**：即使有挂载产物（`trees/<week>/trees/fade001-evolve-*`），全仓零读取；反之施工读的 `charter-staging` 是另一条路（环节 3 卷 §二③）。
3. **owner 空缺**：COO 审计明确「名义 owner≠实现 owner」——**无任何席被指定实现拾取**。

**判：功能空缺确认成立**——环节 4 不是「做错了」，是「**没做**」。这与环节 3 的「做了但没消费者」互为镜像：**挂载=有产无消；拾取=无产无消也无主**。

## §二 · 设计判（拾取在产品流程里是什么）

**一句话语义：拾取=把「批准」翻译成「有人开始干」的转换点。** 它是整条进化链上**唯一把人拉进来的关节**——之前全是机器（链/联审/挂载），之后才是席位施工。因此它的设计判据不是「能不能搬文件」，是**四个「谁」**：

| # | 判据 | 现在 |
|---|---|---|
| D1 | **谁拾**：拾取器归属席（实现 owner） | **无主**（空缺实锚） |
| D2 | **拾什么**：输入=已签任务书实体（挂载产物 or staging·**R2 合一待 CTO 裁**）+交接物（**R1 mount-manifest 未定形**） | 两输入面并存·交接物缺 |
| D3 | **投给谁**：按 `owner_seat` 拆条目→各席任务卡→**投递通道**（M-004 SendMessage / daemon API 两选·CTO 风险表已标「待核」） | 通道未定 |
| D4 | **拾完怎么证明**：拾取留痕（journal）+任务书状态标记（防重复拾取）+各席回执起点 | 全无 |

**设计判：不成立（无法判定——设计面为空白）**。新时序形给了骨架（读已签任务书→group_by_owner_seat→render_task_card→deliver→journal），但 **D1/D2/D3/D4 四问全未定**——骨架是伪码，不是设计。

## §三 · 实现判（零实现·连带六缺环）

| # | 缺环 | 说明 | 级 |
|---|---|---|---|
| ① | **零实现** | `charter_pickup.py` 不存在 | **红线**（环节空缺） |
| ② | **输入面二选一未裁** | mount 产物 vs staging（R2）——拾取实现前必须定 | **高**（阻施工·候 CTO） |
| ③ | **交接物缺** | 无 mount-manifest（task_id/items/owner_seat/target_week）——拾取只能靠猜 charter json 结构 | **高**（与 R1 咬合） |
| ④ | **投递通道未核** | M-004 SendMessage（CC 宿主能力）vs daemon API（8712/8713 内部端点）——若走 SendMessage·拾取器须在 CC 会话内跑？若走 daemon·须端点鉴权 | **高**（技术面 CTO 核） |
| ⑤ | **幂等/状态机缺** | 同一任务书被拾两次=重复派工（各席重复施工）——须「任务书状态：pending→dispatched→closed」+ 拾取前校验 | **中高** |
| ⑥ | **失败面缺** | 某席通道不可达/无响应——拾取器报什么、谁看、是否阻塞整批 | **中**（产品面：不得静默=用环节 3 R5 同款 `pickup_absent` 精神） |

## §四 · 分工判

- **根因=拾取无 owner**：挂载有主（CTO）、施工执行有席（任务书 owner_seat），**中间拾取段无人认领**——于是「批准→干」之间断了一节。
- **定案（COO 节奏表裁定 2026-12-01T21:04·卷内按此定方向）**：**拾取归属=COS 收口面**（拾取=派工动作·与下游派工单/通知同链·与收口同属「一端进一端出」）；**CTO 底座面留代码实现**（`TriCompany/runtime/cognition/charter_pickup.py` 落点不变）。我面原「二选一」建议作废，以 COO 裁定为准。

## §五 · 改造单（P1-P5·与 R1/R2 咬合）

| 单 | 内容 | 验收判据 | 依赖 |
|---|---|---|---|
| **P1** | **拾取器最小实现**（`charter_pickup.py`）：读已签任务书→group_by_owner_seat→任务卡（条目+target+verify）→投递→journal `charter_dispatched` | 一次拾取：N 席卡投出·journal 每席一条·零遗漏（按 owner_seat 去重全覆盖） | R1 交接物 + R2 裁向 |
| **P2** | **任务书状态机**：pending→dispatched→closed·拾取前校验（非 pending=拒·幂等） | 重复拾取=拒+留痕·状态转换 journal 可查 | 无 |
| **P3** | **投递通道选型**（技术面 CTO）：M-004 / daemon API 二选一·含失败重试与不可达留痕 | 选定通道后：投递成功可证（回执或日志）·不可达=journal+不静默 | CTO |
| **P4** | **拾取回执起点**：任务卡到达各席=回执链起点（对齐 COS 收口三硬项：回执须含 task_id+item_ids） | 各席回执与卡对表·缺卡=发现渠道断 | COS 收口形 |
| **P5** | **失败面**：某席不可达→批次标 `partial_dispatch`+逐席列·不阻塞其他人；全不可达→`dispatch_failed`+报 COS | 失败留痕可查·不静默 | P3 |

**owner（按 COO 21:04 裁定）**：P1/COS 收口面（设计+调用）+CTO（代码实现）／P2=CTO／P3=CTO／P4=COS／P5=COS。
**优先级**：**P2（状态机·与 R2 无关可先行）＞P1（最小拾取·候 R1 交接物定形）＞P3（通道·CTO）＞P4/P5**。
**落点建议（候 R2 裁向）**：
- 若 R2 取 a（拾取扫 trees 弃 staging）→ P1 读 `mount-manifest`（R1）+ `trees/<week>/trees/fade001-evolve-*/charter-*.json`；
- 若取 b（mount 复制到 staging）→ P1 读 staging 目录；
- **两向共同**：拾取器落 `TriCompany/runtime/cognition/charter_pickup.py`（COS 已定）+ 输出任务卡 schema 由我面与 COS 收口形对齐（P4）。

## §六 · 一句话结论

**环节 4 = 功能空缺确认成立（代码零存在/消费面零存在/owner 空缺）；设计判无法判定（四问全空）；红线=零实现。** 拾取是「批准→干」的唯一人机转换关节——P2 状态机可即刻先行止损幂等风险，P1 候 R1 交接物与 R2 裁向，P3 通道 CTO 定。

## 使用依据

- ls 实证（charter_pickup/cos_closeout 不存在）·全仓 fade001-evolve 零读取（环节 3 卷）·COO 审计表（拾取现缺·名义≠实现 owner）·新时序形（§三.3 骨架/§六 通道待核/§五之二 COS 收口三硬项）·R1/R2（环节 3 卷改造单）

—— CPO 小乔（m-cpo·环节 4 主查）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
