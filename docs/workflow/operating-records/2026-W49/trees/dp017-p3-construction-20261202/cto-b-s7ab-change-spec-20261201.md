# b + S7-ab + retry 改件卷（CTO 出形·FSD 施工·CEO 18:22 令）

> 令源：CEO 2026-12-01 18:22「现在就修 b+S7-ab 一起改（一次改一处验）·改完今晚 loop-12 重跑」
> 三处写死（BOD 18:24:48 三风险 + COS 本级裁）
> 落款：%cI 代引

## §一 三件形

### 1.1 b：施工步可达（round_runner L455-474 区）

**新字段**：`st.pending_state_transition: {from,to,rule,basis}|null`

**改**：
1. `runJointReviewHook` 内的 `nextStateTransition`（L585）**只存 pending 不立即 setFlag**（当前 `setFlag(io,_tr.to,...)` 调用改为 `st.pending_state_transition=_tr`）
2. **下一轮起始**（L380 `for(;;)` 开头·链前）**应用 pending**：读 `st.pending_state_transition`→`setFlag`→清 pending→journal `state_transition_applied{from,to,rule}`
3. **本轮效果**：grade 45/44 → 状态机判转 debug → **存 pending**（不立即切）→ **本轮 flag 仍 test → L474 施工步可达** → 下一轮应用 pending 转 debug

**验收**：白盒造 grade 45 级→**本轮施工步跑到**（`charter_build` journal 有记录）+`state_transition_applied` 出现**在下一轮**。

### 1.2 S7-ab：新规则（nextStateTransition L89-110）

**删**：旧 `S7-test-to-debug`（`failStreak >= n` 面）——注释「DP-017 废用」

**增**：
```ts
if (current === 'test' && !(a !== null && b !== null && a > 95 && b > 95)
    && (s.testNoHighStreak ?? 0) >= (s.abN ?? 8)) {
  return { from: 'test', to: 'debug', rule: 'S7-test-to-debug-ab', basis: [a, b] };
}
```

**新字段**：`st.test_no_high_streak: number`（a/b 直取 joint-review·不跨层）

**计数器逻辑**：每轮联审后：若 `!(a>95 && b>95)` → `test_no_high_streak+1`；否则重置 0

**N**：`FADE_STATE_AB_N ?? 8`（**测试期临时 2**·注释写明）

**验收**：①a=45/b=44 连续 2 轮→debug（临时 N=2）②a=96/b=96 重置 streak ③旧规则不触发

### 1.3 retry 判据（score_cli + round_runner）

**score_cli 新字段**：`migration_verdict: "pass"|"retry"`——`total_score<=90 → "retry"`

**round_runner 判据**：**retry 动作只在 `a>95 && b>95` 时触发**（a/b 未双>95 → 进化优先·不 retry）

**今晚只落判据不落动作**（`retry 触发件`=P3-v2 债）

**验收**：89.5→retry 标记 + a/b 45/44→不 retry（进化优先）

## §二 三处写死（BOD 18:24:48 三风险 + COS 裁）

### 2.1 风险 A = 裁 (a)：loop-12 按 debug 态出 CEO 手动批 ruling

**若 loop-11 已转 debug**（新规则未生效前槽）→ **loop-12 按 debug 态跑**（awaitCeoRuling 路径）：
- **不人造复位 flag=test**（弃 (b) 留尾巴）
- **出 CEO 手动批 ruling**（COS/CEO 落 `ceo-ruling.json`）
- **理由**：正好验 debug 链（「debug=手动进化·CEO 参与评审批复」首次真跑）

### 2.2 风险 B = 准：loop-12 点火前先单跑 preflight

- **点火前**：**单跑 preflight 验必过**（四字段 run_id/round_count/signed_at+authority_ref·正确 prev-run 目录·round_count 取链上值）
- **再全链**（上午 rc=4 三连教训）

### 2.3 风险 C = 裁：test_no_high_streak 不回填 loop-11

- **不回填 loop-11**（旧码旧规则面）
- **N=2 从 loop-12 起算**（新规则首轮·卷上明示）

## §三 分步验序（CEO「一次改一处验」）

1. **改 b** → 白盒验（施工步可达）→ commit → 报 CTO 复核
2. **改 S7-ab** → 验（旧规则废用+新规则 N 轮）→ commit → 报 CTO 复核
3. **改 retry 判据** → 验 → commit → 报 CTO 复核

**每步 commit 单独**·我复核窗逐步开。

## §四 ETA

- 改件：FSD **60-75 分钟**
- 我复核：**15 分钟**
- loop-12 重跑：**25-40 分钟**
- **总：18:23+75+15+40=20:00-20:15 全面读数**

---
小狄（CTO）·落款=%cI 代引（本件 commit 时戳）
