# R5/R3 施工单 + R2 裁（CTO 定判·FSD 施工·BOD 每步复核）

> 令源：COO 核件过·COS 21:04 转派
> 代码锚：`TriRMC dp009@2e3e0ce0b`（行号实算·同 v2.1 §零）
> 落款：%cI 代引

## R5：消费方在位断言（今晚可做止损）

### 问题
`tryCharterMount`（L991·调用 L506）把已批件复制到 `trees/`（L1010）——**但全仓无任何代码读 `trees/`**（v2.1 §零锚：trees 面消费唯一 L1009=写）→ **挂了没人取**。

### 判据（FSD 施工）
**挂载前断言「消费方在位」**：`trees/` 读取面存在且可执行 → 才挂；否则**不挂**+journal 留痕。

### 落点与形
`src/fade001/round_runner.ts` `tryCharterMount`（L991）内·**L1010 复制前**加：

```ts
// R5（CTO 21:04 裁·今晚止损）：消费方在位断言——拾取器不在=不挂（防"挂了没人取"）
const consumer = path.join(String(process.env.TRICO_COGNITION_DIR ?? ''), 'charter_pickup.py');
if (!existsSync(consumer)) {
  appendStateJournal(String(params.runDir ?? ''), { event: 'mount_skipped_no_consumer', detail: `consumer absent: ${consumer}` });
  console.error('[fade001:charter-mount] no consumer (charter_pickup.py absent)——不挂（fail-closed）');
  return;
}
```

### 验据
①消费者不存在→`mount_skipped_no_consumer` journal+不挂（trees 面无新目录）
②消费者存在→照常挂（回归）

### 为何「今晚可做」
**只加 6 行断言**·不改既有路径·**把"挂了没人取"从静默变显式**——今晚 r51/r30 类事故的止血。

## R3：周基准修正（统一长格式+取 toWeek+存量迁移）

### 问题（两处叠加）
1. **周格式**：挂载（L1010）与施工（L1356-1377）都用 `params.fromWeek`（**短格式 `W48`**）→ 落 `.../W48/...`——**签批面在 `2026-W48/`**→**两格式并存**（20:39 实锚）
2. **周语义**：`fromWeek` = **源周**·但挂载/施工的件**是下一轮的**（迁移后=**toWeek**）→ **应取 toWeek**

### 判据（FSD 施工）
- **格式**：`week` 统一为 **`2026-W48` 长格式**（`<year>-W<nn>`）
- **取值**：挂载/施工的「周面」取 **`params.toWeek`**（**下一轮生效周**）
- **存量**：`W48/` 短目录 → `2026-W48/`（**R6 迁移器·CTO+SDE**）

### 落点与形
`src/fade001/round_runner.ts`：
- **L1010**（`tryCharterMount`）：`const week = ... fromWeek ...` → **改为规范化 `toWeek` 为 `YYYY-Wnn`**
- **L1356 区**（`runCharterBuild` 的 `week`）：同上

```ts
// R3（CTO 21:04 裁·周基准修正）：统一长格式 + 取 toWeek
function normWeek(w: string): string {
  const s = String(w ?? '').trim();
  if (/^\d{4}-W\d{2}$/.test(s)) return s;
  const m = /^W(\d{2})$/.exec(s);
  if (m) return `${new Date().getUTCFullYear()}-W${m[1]}`;  // 短格式补年（跨年边界须调用方传长格式·此处防御形）
  return s;  // 不合规原样（下游断言拒）
}
// 挂载/施工的 week=normWeek(String(params.toWeek ?? params.fromWeek ?? ''))
```

### 验据
①`toWeek=2026-W49` → 挂载落 `2026-W49/trees/...`（长格式）
②`fromWeek=W48, toWeek=2026-W49` → 取 toWeek（不是 W48）
③存量 `W48/` 迁移后（R6）按长格式可达

## R2 裁：双路合一（拾取改扫 trees·弃 staging 直读）

**裁：取**（CPO 卷内建议·本席核准）

**形**：**单路链**=`生成草稿→staging/`（**生成面保留**）→**签批**→**挂载到 `trees/<toWeek>/trees/fade001-evolve-<ts>/`**→**拾取（charter_pickup）读 `trees/`**→**施工（由拾取调 `runCharterBuild`）**。

**不废 staging**（生成草稿仍落 staging·签批后挂到 trees）·**只是"施工不直接读 staging"**。

**理由**：①双路=CEO 20:39 批评根源（"挂载→拾取只写一半"）②合一后"挂了必有人取"（R5 断言保）③staging 仍作生成面（职责清晰）。

## 环节 4 代码锚（COS 收口面·COO 裁后）

【代码锚】**仓=TriCompany·分支=dev·文件=`runtime/cognition/charter_pickup.py`**（新件·PM B2 落仓已认）
【读取面】**`trees/<toWeek>/trees/fade001-evolve-<ts>/`**（挂载实体·R3 长格式后）
【归属】**COS 收口面**（COO 裁·下游派工单/通知同链）
【形骨架】
```python
# charter_pickup.py：扫 trees/ 挂载实体 → 按 owner_seat 拆 → 投各席（PM B3：notify 后必跟唤醒）
import glob, json, sys
def main(run_id, week):
    mounts = sorted(glob.glob(f"docs/workflow/operating-records/{week}/trees/fade001-evolve-*/"))
    for m in mounts:
        charter = json.load(open(m + "charter-*.json"))   # 挂载写入的件
        seats = group_by_owner_seat(charter)
        for seat, items in seats.items():
            deliver(seat, render_card(items))
            wake(seat)                                     # PM B3 唤醒层
```

---
小狄（CTO）·落款=%cI 代引（本件 commit 时戳）
