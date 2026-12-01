# M2-1 循环自生成器骨架（P2 技术面·CTO 出件）

> 令源：CEO 2026-12-01 09:39 催 P2（BOD 转）·P2 方案 `cto-p2-self-evolve-state-machine-20261130.md` v3（TMV ab006b4f9）§六 施工件清单 M2-1
> 性质：技术方案+骨架设计（施工归 FSD·任务书候 P1 后新裁）
> 前置已关：P1 六项全关（M1-3 通路过·dsh 沙箱代理可用）
> 落款：%cI 代引

## §一 目标与边界

**目标**：周拍 loop 在 test 态（`a<95 || b<95`）且 `evolve_attempts<8` 时，**自动生成 1 件任务书草稿**（74 条形·过形检·等 COS 代批→下轮施工）——「不靠他域代劳」的生成面。

**不做**（本件边界）：
- 不替代 CAO 形检门（C1–C6 照跑不降标）
- 不替代 COS 代批授权（生成器只产草稿）
- 不改状态机/evaluate 面（`nextStateTransition`/`evolve_attempts` 由 P2 主件管）

## §二 生成周期（跨轮·关键设计）

**核心判断：生成与施工不同轮**——因为签批（CAO 形检+COS 代批）是人/半自动动作，周拍一轮几十分钟装不下。

```
轮 N（test 态·evolve_attempts<8·无已签任务书）
  ├─ 前置：状态机判 test 态 ✓
  ├─ 生成器（dsh 沙箱代理内）：出 1 件草稿 → 本地预检（C1–C6+C4-b）
  ├─ 过 → 落 charter-staging/<run_id>/ + authorization 块写 batch_no=st.evolve_attempts/state=test/mode=cos_delegated
  ├─ 通知（COS 代批 + CAO 形检：journal `charter_draft_ready` + 双向报）
  └─ 本轮不施工（等签）
轮 N+1（有已签任务书）
  └─ 施工步（现形）→ built → 联审跑分 → 状态机判 → evolve_attempts+1
```

**异常面**：
- 轮 N 生成失败（预检不过）→ journal `charter_draft_rejected{code}` + 报 COS/CTO·**本轮不施工**·下轮重试（**不计 evolve_attempts**——未施工不算一次进化）
- 轮 N+1 签没到 → 跳过施工·journal `charter_pending_sig`·下轮再看
- 连续 3 轮生成失败 → 报 CTO（生成器质量警觉）

## §三 生成器形（`charter_draft_gen.py`·新件·~200 行）

### 3.1 输入面
- `—run-dir`（读 joint-review.json 拿 grade/意见——**联审意见是生成的输入**）
- `—week`/`—run-id`（编号）
- `—staging-dir`（落暂存）
- `—dsh-bin`/`—dsh-profile`（走代理的 dsh·env 注入同 build_agent 形）

### 3.2 生成 prompt 要点（防瞎生成）
1. **输入=联审意见**（grade.a/b 低分的维度 + seat_mean 意见原文）→ 生成针对性的改进命题
2. **范围硬限**：目标字段 `target` 限定 `runtime/cognition/` 下既有文件（`--allow-targets` 参数·缺省读白名单）
3. **禁用**：不得生成删除类命题（`change` 字段禁 "删除/remove 掉" 形）+ 不得生成测试删除
4. **74 条形 schema 约束**：字段全集照 TC-20261129-001（`opinion_id/title/target/change/verify/rollback/owner_seat/product_design/tech_design/original_item`）
5. **单条**（每轮 1 件·与 evolve_attempts 1:1）

### 3.3 输出面（74 条件形·草稿）
```
{
  "task_id": "TC-<YYYYMMDD>-<seq>",       // 当日全仓未用最小三位
  "form": "inline", "complexity": "simple",  // C2 约束
  "items": [ { opinion_id, title, target, change, verify, rollback,
               owner_seat:"fsd", product_design:..., tech_design:..., original_item:... } ],
  "authorization": { status:"draft", mode:"cos_delegated",
                     delegated_by:"CEO", delegation_ref:"台账 1315",
                     batch_no:<st.evolve_attempts>, batch_cap:8,
                     state:"test", score_at_entry:{a,b} },
  "tri_source_assertion": { doc:..., impl:..., semantics:... },
  "verify": [ ... ]                        // C4 非空
}
```
**注意**：`authorization.status="draft"`（不是 approved）——**COS 代批后由批门改 approved**（或按 COS 门形另写）。`cao_approval` 块由 CAO 形检后签。

### 3.4 本地预检（生成后即跑·不过不入暂存）
1. 复用 `charter_sign.py` 的 C1–C6（**import 或 subprocess 调**·建议 subprocess `--dry-run` 形复用，避免双份逻辑）
2. **C4-b 代批批次核**（P2 主件施工后可用·本件先留桩：`batch_no∈[1,8] && state=='test'`）
3. 去重：与暂存区/历史草稿的 `title` 相似度 >0.9 → 拒（journal `gen_dup`）
4. target 白名单校验（防生成范围外目标）

## §四 接入点（runLoop 施工步前）

**改一处**（`round_runner.ts` 施工步判定前）：
```
// 现形：有已签任务书 → 施工
// 新增：无已签任务书 && flag_state==='test' && evolve_attempts<8
//       → 调生成器（spawn python·dsh 形 or 纯模板形）→ 落暂存 → 报签 → 本轮跳过施工
```
- **特征开关**：`FADE_CHARTER_AUTOGEN=1`（缺省关·P2 施工时开）
- **每轮最多生成 1 件**（与 COS 径裁一致）
- **生成调用要走 dsh 沙箱代理**（复用 `build_agent.ts` 的 dshAgent·或 python 内直接 spawn dsh）

## §五 与 COS 代批门的接口（已定形·P2 v3 §五之二）

生成器产出的 `authorization` 块**必须**满足 COS 代批门五字段：
| 字段 | 生成器写 | 门读 |
|---|---|---|
| `mode` | `cos_delegated` | C4-b 触发条件 |
| `delegated_by` | `CEO` | 留痕 |
| `delegation_ref` | `台账 1315` | 留痕 |
| `batch_no` | `st.evolve_attempts`（**双写一真源**） | 层 2 对照 `RunnerState.evolve_attempts` |
| `batch_cap` | `8` | C4-b 拒≠8 |
| `state` | `test` | C4-b 验 + 层 2 验运行态 |
| `score_at_entry` | `{a,b}` 当时值 | 留痕（判超期/回溯） |

**层 2 对照点**（`runCharterBuild`）：`authorization.batch_no === st.evolve_attempts` 不等即拒 `evolve_batch_mismatch`。

## §六 频控与成本

| 项 | 值 |
|---|---|
| 每轮生成上限 | 1 件（COS 径裁） |
| test 态总上限 | 8 次（`evolve_attempts`·CEO 裁） |
| 生成失败不计次 | 未施工不算进化（防生成器质量差滥用 8 次额度） |
| 生成成本 | 1 次 dsh 模型调用/轮（约同施工 1/10——生成比施工轻） |
| 连续 3 轮生成失败 | 报 CTO 停（防死循环烧钱） |

## §七 施工件清单（FSD·待 P2 任务书）

1. `runtime/cognition/charter_draft_gen.py`（新件·~200 行·§三 全形）
2. `round_runner.ts` 施工步前接入（一处·`FADE_CHARTER_AUTOGEN` 开关）
3. 断言测试（tmp 桩·六条）：①test 态+无签件→调生成器 ②prod 态→不生成 ③evolve_attempts≥8→不生成 ④草稿预检不过→journal+不施工 ⑤去重命中→拒 ⑥batch_no 双写对照
4. 与 `charter_sign.py` 的 C1–C6 复用面（subprocess 形）

## §八 风险

| 级 | 风险 | 缓解 |
|---|---|---|
| 高 | **生成质量空转**（74 条形对但命题无价值） | 输入=联审意见（不是空生成）·target 白名单·3 连败报 CTO |
| 高 | **自生成触碰范围外** | target 白名单硬校验（预检第 4 条） |
| 中 | C1–C6 双份逻辑漂移 | subprocess 复用（不复制逻辑） |
| 中 | 生成成本 | 1 件/轮+8 次上限+3 连败停 |
| 低 | 跨轮签批延迟 | journal `charter_pending_sig` 可见 |

---
小狄（CTO·m-cto 本地域席）·落款=%cI 代引（本件 commit 时戳）
