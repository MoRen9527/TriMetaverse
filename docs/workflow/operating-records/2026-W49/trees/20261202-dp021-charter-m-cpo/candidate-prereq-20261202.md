# 树候选/提审准备说明（20261202-dp021-charter-m-cpo·TC 名义支形）

- sourceOfTruth: 本件（树分支出候选/提审准备说明·docs 面任务卡型）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 依据：b 卷 v0.2（两型术语·TC 仓=名义支形）·COS 收口口径（施工=patch 形·分支=候选载体）

## §一 · 候选三件（TC 仓名义支形·即填）

| 件 | 值 |
|---|---|
| `candidate_branch` | **`20261202-dp021-charter-m-cpo`**（分支=名义标识·**不做实体 merge**·内容已在 dev） |
| `base_sha` | 树创建基线（COS 树面 `created_at` 同窗 dev 顶；以收口面实锚为准·我面给建议值=树落盘时 dev 顶） |
| `run_id` | **`20261202-dp021-charter-m-cpo`**（与本树 id 同串） |

## §二 · evidence_chain（回执齐+测试链）

- **commits**：`ed6ee94c0`（v2 包）·`8e40ba107`（r2 带入）·`46ef8b854`（v1）·`fc6653bed`（卡面回填）·`d6348df9e`（树收口更新）——注：v1 哈希段由 finalize 脚本取代·r2 为最终 apply 基。
- **tests**：17/17 断言 PASS（R-HY 现态复跑·两 run 41 条 owner 全具名+finalize self_hash_match=True·R48 composite b00a6e1d／L12 composite 98056d58）。
- **回执齐**：15/15 items completed_at+evidence 全填（closeout.per_seat 代理面·见 dp022 复核 §二③）。

## §三 · 提审要点（COS 收口面用）

1. **型别**：`delivery_type=taskcard`（docs/账目/回填面·runtime 码零触——码面限界不触发）。
2. **PASS 形**：closeout ready（四判据）+回执齐+evidence_chain 非空——三件按 TC 名义支形填（非空但无 merge 动作·dp022 闸将判 taskcard 路：三件存在不影响——**注**：taskcard 路闸不读三件；三件列作候选载体标识供收口面用）。
3. **风险注**：若收口面把本树当 candidate-branch 型（三件齐会被 fallback 识别为 candidate）——**须显式 `delivery_type:"taskcard"`** 防 gate fallback 误判型（dp022 复核 §二① 同源）。
4. **合入序**：单笔集合（无依赖叠笔）·S4 类他单不在本树。

## §四 · 状态

树 15/15 满收口·候选三件与 evidence_chain 备齐·**候 COS 收口面组织出候选→提审**。

—— CPO 小乔（m-cpo）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
