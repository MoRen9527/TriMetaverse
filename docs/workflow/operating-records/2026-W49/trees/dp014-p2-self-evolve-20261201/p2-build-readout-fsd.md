# P2 四 items 施工读数卷（FSD 小全·DP-20261201-001）

- sourceOfTruth: 本件（trees/dp014-p2-self-evolve-20261201/p2-build-readout-fsd.md）
- syncMode: write-time
- lastSyncedAt: 2026-12-01T02:07:36Z（写前现查·本地 2026-12-01T10:07:36+0800）
- 令源: 派工单 dispatch-order-cos-20261201.md（CAO 签 97bf49bd9／COO 联署 09:56:28·CEO 09:39 催）
- 席: FSD 小全（m-fsd·四 items owner 全 fsd）

## 门禁核（四件全过）

(a) CAO 签 97bf49bd9 ✓ (b) 授权件 tree_hash=blob-sha1:3bde7475 ✓ (c) COO 联署 09:56:28 ✓ (d) 只读核现状锚 ✓

## 四 items 交付

| item | 内容 | commit | 读数 |
|---|---|---|---|
| DP-014-1 | evolve_attempts 计数器+状态机新规则+EXIT 双维 | TriRMC b22e80f，两件必加 6c48076 | 案 J 六断言（evolve8→debug/prod 优先/<8 不转/既有四规则零改）；EXIT 统一双维 a>95&&b>95（均分退役）+兼容 fallback（联审缺席 grade null 沿用链 verdict）+CTO 10:04 两件必加 A exit_fallback_chain_verdict journal／B joint_review_absent_in_prod 生产面守卫 |
| DP-014-2 | COS 代批机制（五字段+双层判定+双门并存） | 同笔 | 层 2 三判（test 态 ∧ batch_no===evolve_attempts 双写一真源 ∧ <8）·不符 journal evolve_batch_mismatch 拒·过 journal charter_delegated_approved 五字段·停闸独立件 runDir/stop_gate.json（journal evolve_stopped_gate）·CAO 层 1 老路径零改 |
| DP-014-3 | C4-b 批次核（charter_sign.py） | TC 3e6a874+51d5d7a | 11/11 断言（九案+bool 陷阱）·CTO/CAO 双复核过·既有件零行为（全链回归 rc=0） |
| DP-014-4 | M2-1 循环自生成器 | TC 8beb92d+TriRMC 6c48076 | charter_draft_gen.py（输入=联审意见·template 形零模型调用〔比裸跑更保守·dsh 引擎形候河源二期〕·预检 C1-C6 复用 charter_sign+C4-b+target 白名单+去重·七字段齐 smoke 实录）·maybeAutogenDraft 接入（FADE_CHARTER_AUTOGEN 门控·失败不计 evolve_attempts）·案 K 门控四形 |

## 全量读数

- TriRMC 四套：142/142 全绿（round 78+charter/chain 54+接线 10）
- TC：test_charter_sign_c4b 11/11
- 生成器 smoke：rc=0（task 出号 TC-20261201-001／target 白名单内／七字段 mode=cos_delegated/delegated_by=CEO/delegation_ref=台账 1315/batch_no=2/batch_cap=8/state=test+score_at_entry）

## 越序如实注（COS 台账 1332 已档）

DP-014-3（C4-b）= BOD 09:40 直派先于本派工链联署（09:56:28）——真施工 09:40:43 开工→3e6a874→CTO 复核→51d5d7a（09:42:12）。按 DP-058 先例记档不阻链。

## 未验面（如实）

- evidence/ck 面候 CTO 复核窗+STE 门禁（COS 述流程）
- dsh 引擎形生成器=二期（河源 P1 衔接）
- 本机 build 不可验（node_modules 缺席=既有态）——tsx 面全绿·河源 build 面验
