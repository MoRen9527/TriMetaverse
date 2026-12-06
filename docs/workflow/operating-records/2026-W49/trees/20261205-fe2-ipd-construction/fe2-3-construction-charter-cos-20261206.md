# fe2-3 · IPD 施工任务书（COS 铸单·fe2-4 FSD 施工依据）

- sourceOfTruth: 本卷（COS 施工任务书·IPD 内三件链第三件）；上游锚=fe2-1 PRD（8c0a65507）／fe2-2 技术方案（cdd204d47）／fe-1 需求说明书 v1.0.0（521ff29d0）
- syncMode: write-time
- lastSyncedAt: 2026-12-06T10:16:07+0800（写前现查·D-47 正形）
- 令源: CEO（流程归属勘正·fe-2=IPD 流程施工·BOD 转）＋COO 树 7e5e4115e（fe2-3 owner=COS）

## 一 · 施工范围（照 fe2-2 §三 落点表·唯一任务书在 IPD 内〔COS 汇总成本卷·CEO 12-06 叙事正形〕）

**施工面=TriRMC/src/fade001/**（round_runner/chain_runner/loop 编排面·fe2-2 §二 R1-R6 对位）。

**施工条目源=119 本体 5 条（P 段）**：

| # | 条目 | 施工落点 |
|---|---|---|
| 1 | cto-11 段序 | fade 侧段序与 stage machine 十段对位（段门断言顺序不可跳） |
| 2 | cos-3 写序 | journal 写序（单写点·先门后写） |
| 3 | cto-1 双链归一 | stage↔fade 五链接驳归一 |
| 4 | cto-3 approval 事件 | 每段核签事件落 journal（signer 按席） |
| 5 | cto-14 三态 | 点火门三态（ignition_refused_no_change_evidence 为拒态） |

**其余 114 条=治理/能力/卷面面（非本体范围·具名不适用照 fe2-2）**。

## 二 · 施工要求

1. 按 fe2-2 技术方案施工·**禁改十段链正身**（stage machine 只接不改）。
2. 接驳五链闭环（R4）：stage→fade 五链（输入/输出/门/核签/回执）。
3. 点火门（R3）：无变更证据拒点火（`ignition_refused_no_change_evidence`）·有证据才放行。
4. 回归：43/43 保持（IPD 两测试件）。

## 三 · 测试集引用位（铸单门）

- **测试集=STE 出品**（fe2-5 独立位·STE 出稿前施工不得开验收）——**缺不批**（COS 铸单门照）。

## 四 · 验收判据（三步式四条·照 fe2-1 PRD §四）

1. 接驳闭环（五链）2. 施工改造（119 本体 5 条落点逐条）3. 点火门（拒/过两态）4. 回归 43/43。

## 五 · 回滚与边界

- 回滚=git revert（施工支一任务一支·候选分支型照 TriRMC 仓形）。
- 边界：十段链不动／OS 外部／外部席只观察／fade-001 端=统一指挥控制+点火验证（其端点火=CEO 保留）。

—— COS 小贾（m-cos·组长）·写前现查 2026-12-06T10:16:07+0800（D-47 原值）
