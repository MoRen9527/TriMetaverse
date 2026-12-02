# dp018 item#5 · 意见消费三计数同源 + who/how/when 强制 —— CLI 接入契约

- sourceOfTruth: 本件（CFO 出契约·TS 侧改动归 CTO/SDE 面）
- 令源：dp018 施工卡 m-cfo item#5；COS 2026-12-02 10:35:28 径裁「你出接入约定（CLI 契约）→ TS 侧改动转 CTO/SDE」
- 实现底座：`scripts/charter-truncation-guard.py`（本席 2026-11-24 建·**selftest 4/4**）
- 落款：见卷末

## 一 · 契约目标

在 charter 生成链（`TriRMC/src/fade001/charter_generator.ts`）产出 charter 后、落盘/交棒前，**机械校验三计数同源与丢弃处置三要素**——防「改进意见被截断后无处置就入册」（CEO 2026-11-24 21:2x 令「7席联审所有改进意见都该进charter·成本才不白花」）。

## 二 · 调用契约（exact CLI）

```bash
python <repo>/scripts/charter-truncation-guard.py <charter.json> --json
```

- **入参**：charter JSON 文件绝对路径（生成器刚写出的产物）
- **`--json`**：输出机器可读 JSON（TS 侧解析用）
- **退出码**：`0`=PASS（可放行）／`1`=FAIL（拦）／`2`=输入错误

### 输出形（`--json`）

```json
{
  "path": "<charter.json>",
  "pass": true,
  "checks": [
    {"id": "G1", "pass": true, "detail": "items_included=51 / len(items)=51 一致"},
    {"id": "G2", "pass": true, "detail": "source.opinion_ids=64 / qualified=64 一致"},
    {"id": "G3", "pass": true, "detail": "aggregation.dropped 非空→dispositions 配对 13/13"},
    {"id": "G4", "pass": true, "detail": "每条 disposition 具 who/how/when 三要素"}
  ]
}
```

## 三 · 四条判据（与 charter 字段的对应）

| ID | 判据 | 对应 charter 字段 |
|---|---|---|
| **G1** | `items_included` == `len(items)` | 顶层 `items_included` / `items[]` |
| **G2** | `source.opinion_ids` 计数 == 合格意见总数 | `source.opinion_ids[]` |
| **G3** | `aggregation.dropped` 非空时，`aggregation.dispositions[]` 须与 dropped 逐条配对 | `aggregation.dropped[]` / `aggregation.dispositions[]` |
| **G4** | 每条 disposition 具 `who` / `how` / `when` 三要素（**非空且非占位符**） | `dispositions[].who/how/when` |

## 四 · TS 侧接入建议（三步·CTO/SDE 落）

1. **调用点**：`charter_generator.ts` 写盘 `out.json` 之后、返回成功之前
2. **调用方式**（任选）：
   - **A（推荐·零 TS 依赖）**：`child_process.execFileSync('python', [guardPath, outPath, '--json'])`——`exitCode!==0` 即取 stdout 的 `checks` 失败项，写入 charter 的 `guard_result` 字段并拒绝落盘（或落盘但标 `status=guard_failed`）
   - **B**：把四条判据移植为 TS（无跨语言调用·但双份实现有漂移风险）
3. **失败处置**：**fail-closed**——`guard_failed` 的 charter 不得进 `charter-staging/<rid>/` 交棒面（与 CAO 09:31「卡无授权字段 fail-closed」同精神）

## 五 · 边界与局限（如实标）

1. **本契约只验「意见消费同源 + 丢弃处置齐」**——不验意见质量（质量是各席评审面）
2. **G2 的「合格意见总数」定义**依赖 opinions 输入面口径；若上游口径变，须同步改 guard
3. **占位符判定**：G4 拒空串/`null`/`"TBD"`/`"待定"` 等（清单见脚本常量）——**新增占位符须同步**
4. **TS 侧若选 A**：需保证部署面有 `python` 可执行（现有 spawn 面已依赖 Python·应无新增依赖）

## 六 · 交付状态

- **本席面已就绪**：`scripts/charter-truncation-guard.py`（selftest 4/4）+ 本契约
- **待 CTO/SDE**：按 §四 选 A 或 B 接入 `charter_generator.ts`
- **验收锚**：接入后跑一次真实 charter 生成·断言 `guard_result.pass==true` 且失败件被拦

—— CFO 小财（m-cfo·item#5 CLI 契约）
〔落款 2026-12-02T12:33:10+0800 现查〕
