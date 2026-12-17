---
name: tri-weekly-shift
description: 周工作平面迁移规划 skill — CEOChiefOfStaff（小贾）使用。标准化"读当前周 → 算 carry-over → 产出迁移计划 JSON"，作为 weekly_plane_shift CLI 的确定性输入。完整 ADE 五段闭环的第②段（agent plan skill）。
---

# Tri-Weekly-Shift

周工作平面迁移的标准规划 skill。属于完整 ADE 五段闭环：`event → agent plan skill(本 skill) → cli(weekly_plane_shift) → agent close → cli`。

## 适用场景

- 周末定时迁移（cron 触发后小贾做规划）
- 手动迁移（W32 结束 / 项目周对齐）
- 周平面异常检查（当前周状态异常、carry-over 预警）

## 使用角色

**CEOChiefOfStaff（小贾）** 专用。规划是总助职责（周平面、经营记录、协调）。

## 规划流程（严格标准化）

### Step 1: 读取当前状态

```text
输入:
  - 当前周 OP 索引（docs/workflow/operating-records/<current-week>/OP-*.json）
  - 当前周 unresolved-items.md
  - 上一周 carry_over 记录

动作:
  1. 读 OP 索引 → 确认 status / activeTrees / carry_over
  2. 读 unresolved-items → 提取 §1 活跃事项 + §2 新建事项
  3. 核对 4w/8w 预警（CARRY 项周数）
```

### Step 2: 计算 carry-over 分类

```text
分类规则（严格）:
  - done     → 关闭（移入已关闭段，不再平移）
  - active   → 平移（保留 ID，周数+1）
  - frozen   → 平移（保持冻结标记，周数+1，注明依赖）
  - 4w+      → 标 ⚠️（预警）
  - 8w+      → 标 ⚠️⚠️（CEO 升级，强制裁决：推进/冻结/关闭）

输出:
  carry_over 清单（JSON 数组）
```

### Step 3: 产出迁移计划 JSON

```json
{
  "objectType": "ADE_SHIFT_PLAN",
  "from_week": "W32",
  "to_week": "W33",
  "start_date": "2026-08-10",
  "planned_at": "<ISO 时间>",
  "carry_over": [
    { "id": "CARRY-20260728-001", "weeks": 7, "marks": "⚠️⚠️", "status": "active", "owner": "CTO→FullStack→Test" }
  ],
  "actions": [
    { "step": "create", "target": "2026-W33/OP-*.json" },
    { "step": "migrate", "from": "W32", "to": "W33" },
    { "step": "carry_over_write", "target": "2026-W33/OP-*.unresolved-items.md" },
    { "step": "validate", "target": "2026-W33" }
  ]
}
```

**产出物**：迁移计划 JSON（写至 `<operating-root>/<to-week>/.shift-plan.json` 或输出给 CLI）。

### Step 4: 交接 CLI

```text
将计划 JSON 交给 weekly_plane_shift CLI（--sync 执行）:
  python -m runtime.cognition.weekly_plane_shift --from W32 --to W33 \
    --start-date 2026-08-10 --operating-root <abs> --sync
```

CLI 执行后，进入 ADE 第④段（agent close：读 .shift-ade.json 验证）。

## 验收标准（Agent close 阶段）

```text
✅ .shift-ade.json status=pass（create/migrate/validate 全 pass）
✅ 新周 OP JSON status=active + latestActiveWeek=true
✅ 旧周 status=closed + nextWeekRef 指向新周
✅ unresolved-items carry-over 周数+1 + 4w/8w 预警标注
✅ 8w+ 事项清单提交 CEO 裁决
```

## 约束

- 规划必须基于**真实读取**（OP 索引 + unresolved-items），禁止凭空生成
- carry-over 周数计算严格（上周期数+1）
- 迁移计划 JSON 是 CLI 的唯一确定性输入（不依赖规划者记忆）
- 归属小贾：其他角色不执行此 skill（周平面是总助职责域）
