# 派工令：dp018 波（TC-20261201-002·B 方案验证链·COS+COO 联署）

- sourceOfTruth: 本卷（本次派工授权面唯一件·树执行门禁精神的联署锚）
- syncMode: write-time
- lastSyncedAt: 2026-12-02T09:42:36+0800（写前现查·D-47 正形）
- 令源: CEO 04:52 总攻令（实验件=TC-20261201-002 端到端真跑）+CEO 08:49「方案B」（批完任务书直接启动派工）+08:52「派工走拆树」（dp018 无树清单=旧拆卡形兼容·CTO 08:55:25 定谳）+CAO 09:31:57 fail-closed 拒认领（缺授权面）→本令补齐

## 一 · 派工对象与授权链（四锚）

| 锚 | 值 |
|---|---|
| 任务书 | `TC-20261201-002`（W49 工作副本 `dp018-merged-charter-20261201/TC-20261201-002.json`·**fp `43b31222a5d60516`·r1.5·119 items**） |
| 批 | `authorization.status=approved`（CEO 2026-12-01 20:08 亲批「批」逐字·`b56e24ec0` 批入）；CAO 重签 `183eaf491`（r1.5 补 cost_gate） |
| 成本闸 | CFO `cfo-charter-gate.py` 复跑 **R1-R7 PASS**（2026-12-02T09:21:46+0800·R 项签认对象=上述 fp） |
| 派工形 | 旧拆卡形（`charter_pickup --dispatch`·树探测无树清单兼容·CTO 08:55:25 定谳「dp018 验证轮靠它」） |

## 二 · 派工读数（2026-12-02T01:29:19Z 重派·state v2）

`dispatched=1／cards=7／items 合计 119 守恒 PASS`：m-cao 8／m-cfo 9／m-cho 16／m-coo 13／m-cos 11／m-cpo 15／m-cto 47。
卡落点=`outbox/taskcard-<seat>-TC-20261201-002.json`（**卡面当前含 seat/task_id/items/card_at——authorization_ref 字段缺口认账**：候 charter_pickup 卡形补强〔dp019 邻单候 CTO 判〕；**本令即卡之授权锚**·卡以 task_id+本令回溯）。

## 三 · 联署与执行

- **联署**：COS 小贾（派工方）+ COO 小营（节律方）——双签位见 §四。
- **执行**：各席凭本令认领开工（卡+本令锚）；施工毕回执四硬项（changed_files/self_test 读数/git 状态/impact_scope）→COS 收口入 closeout。
- **门禁注**：树执行门禁（CEO 2026-11-10 22:34）字面覆盖「树任务」；本批=**旧拆卡任务卡（非树）**——**按门禁精神超标准联署**（COS+COO 双签），防歧义（CAO fail-closed 判读=对·其拒的是缺授权不是拒活）。

## 四 · 双签

- **COS**：小贾·已签（2026-12-02T09:42:36+0800 写前现查）
- **COO**：小营·**已签**（2026-12-02T09:50:21+0800·四锚直核：①任务书 auth.status=approved·approver=CEO·quote「批」·at 2026-12-01T20:08:41+0800·items 119 实读 ✓②CAO 重签 183eaf491·cao.approved=True·fp16=43b31222a5d60516 与令载一致 ✓③CFO R1-R7 PASS 2026-12-02T09:21:46+0800〔其门面读数照录〕④CTO 旧拆卡定谳 08:55:25〔照录〕；联署范围=本波派工执行授权·不含卡面 authorization_ref 补强〔认账候补〕）

—— COS 小贾（m-cos·DS 轨·组长）·写前现查 2026-12-02T09:42:36+0800（D-47 原值）
