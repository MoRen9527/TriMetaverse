# W48 升级项登记册（U-25..U-27 入册·dp018 ITEM1 自产形）

## 元信息头

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W48/upgrade-register-W48.md
- syncMode: source-only
- publishTier: source-only
- lastSyncedAt: 2026-12-02T10:39:12+0800

## 一、本件性质

本件=**U-25/U-26/U-27 三条升级项的入册登记**（dp018 施工卡 ITEM1 的「register 件」）。COS 2026-12-02 10:38 定形：独立件·非 close.json 自指。

**登记表的 `register_commit` 列=本件载有内容的那个 commit**（取法：`git log -1 --format=%H -- <本件路径>`）——**本件正文不写死自身 hash**（写入即自指悖论）·close.json 的 `upgrade_list` 元素回填此 commit 值。

## 二、三条入册表

| clause_no | effective_at | validation_run_id | register_path | register_commit | opinion_ids | kind |
|---|---|---|---|---|---|---|
| **U-25** | **2026-12-02T05:42:03+0800**（consumed_at 实证·修复验证通过时点） | **`shift-W49-ignite-20261201T214156Z`**（验证轮） | `TriMetaverse/docs/workflow/operating-records/2026-W48/upgrade-register-W48.md` | 见本件 commit（`git log -1 --format=%H` 可取） | `coo-10, cto-7, cfo-6` | 条款补入册（ceo_ruling 三绑缺 round_count） |
| **U-26** | **null**（凭据三布尔补全未验·pending） | **null** | 同上 | 同上 | `coo-11, cfo-1` | 条款补入册（凭据三布尔不足） |
| **U-27** | **null**（loop-window 归属未验·pending） | **null** | 同上 | 同上 | `coo-0, coo-3` | 条款补入册（loop-window 周归属） |

**effective_at 定稿形（CTO amend 2026-12-02·COO 令复序）**：`effective_at` + `validation_run_id` **成对必填**——effective_at=该条修复被**验证轮**判过的时点·validation_run_id=该轮 run_id（**「合入≠生效」门：无 run 锚的时戳不可溯=假绿族**）；未验=双 null + disposition pending（禁同值充生效）。U-25 已达（v5 纸 rc=13 · 两值来源=`W49-ignite ceo-ruling.json` 的 consumed_at 实证）·U-26/U-27 候验证轮产锚。

## 三、opinion_ids 映射依据（宁窄勿宽·每条 1-3 个直接相关）

| 条款 | 主题 | 映射意见 | 依据（意见标题原文摘） |
|---|---|---|---|
| **U-25** | ceo_ruling 三绑缺 round_count | `coo-10` | 「batch_authority 补 round_count/signed_at/task_book_sha 三绑」 |
| | | `cto-7` | 「三绑仍缺：round_count=null、close_evidence_bundle 五空、d91 unknown」 |
| | | `cfo-6` | 「任务书 e0dfa6481 未入卷·三绑用 task_book sha 与 receipt 锚定」 |
| **U-26** | 凭据三布尔不足 | `coo-11` | 「close_evidence_bundle 在 close_fields 之后装配并补 approval_chain 事件」 |
| | | `cfo-1` | 「三次 null 升级只落 stderr·补 guard_eval/escalation 收据进 close」 |
| **U-27** | loop-window 周归属 | `coo-0` | 「plan 窗口锚改为点火前冻结值，禁 _gen_at 回填 planned_at」 |
| | | `coo-3` | 「静默期复算改吃 chain-journal 全链事件，禁只看单行 timetable」 |

**映射原则**：按 U 条款主题与意见标题的**直接语义交集**挑（如 U-25「三绑」↔ coo-10「三绑」字面+语义双合）·**不做宽泛归并**（宁可少列也不错配）。

## 四、与 close.json 的关系

- close.json `upgrade_list` 的 U-25/U-26/U-27 三元素将回填：`register_commit`（=本件 commit 40 位 sha）+ `opinion_ids`（=上表）
- U-01..U-24 保持 `landed_commit=pending`（不属本次入册）
- `upgrade_list_state` 保持 `extracted`

## 五、两 era 注记（防混淆）

U-25/U-26/U-27 的「入册」=**补登记**（不是补历史批准）——resume48 时代无三绑纸机制（CTO 2026-12-02 实证），本件只登记「这三条升级项的存在与归属意见」，**不代表它们在当时已生效**。

—— CAO 小行（m-cao）·落款=2026-12-02T10:39:12+0800
