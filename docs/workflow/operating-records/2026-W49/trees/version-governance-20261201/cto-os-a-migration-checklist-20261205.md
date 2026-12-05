# OS 二期 A 档迁移 checklist（TriRMC/src/os → TriCompany/src/os）

## 元信息头

> 版本: `v1.0.0`（迁移清单·COO 拆树前置）
> version_approved_by: `CTO 小狄（本件签发）`
> cao_reviewed_by: 待核（清单件）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W49/trees/version-governance-20261201/cto-os-a-migration-checklist-20261205.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-05T16:27:24+0800`（现查原值）

- 令源：CEO 六件序 ②（BOD 勘正：**A 档=终位 `TriCompany/src/os/`**·B 独立仓不在裁内）。
- 估排：**迁移工量 ≈1-2 天**（纯平移·OS 件自含零跨仓 import——见 §二 实锚）。

## §一 迁移清单（文件级·11 件+README）

`TriRMC/src/os/`：`audit-journal.ts`／`capability-router.ts`／`config-snapshot.ts`／`cost-controller.ts`／`employee-registry.ts`／`employee-scheduler.ts`／`server.ts`／（其余 4 件按 ls 全量）＋`README.md`。

- **不迁**：`dist/src/os/`（构建产物·新仓构建面 regenerate）。
- **新落位**：`TriCompany/src/os/`——**TriCompany 新建 TS 工具链面**（`src/` 顶层 + `package.json`/`tsconfig.json`——**估新增面**·§四 verify 覆盖）。

## §二 引用面扫描清单

| 面 | 实锚（12-05 核） | 处置 |
|---|---|---|
| OS 件间相对 import | `./` 相对·随迁自动 | 零动作 |
| **跨仓/包 import** | **零**（`grep "from '"` 仅相对+`node:`——**OS 自含**） | 零动作（迁移=纯平移强锚） |
| env | `TCOS_*`／`TRIRMC_OS_*`（双读形·196da47） | 迁后不变码（env 名不动） |
| 启动面 | `package.json` `start:os`=TriRMC 侧 | TriCompany 新 `start:os`（同命令 `node dist/src/os/server.js`） |
| systemd 面 | OS **未常驻**（试验窗手工起法） | 与 ③常驻形态设计接口（unit ExecStart 指向新仓路径） |
| 文档面 | OS README（6052814+e0885cb）·卷引 | 随迁+路径注更新 |

## §三 回滚形

- **迁前双仓 sha 锚**（TriRMC 顶 sha／TriCompany 顶 sha 落卷）。
- 回滚=TriRMC 恢复 `src/os/`（git revert 迁出笔）+TriCompany 移除新面（revert 迁入笔）+（若 unit 已改）unit ExecStart 回指——**双仓双 revert 对称形**。

## §四 verify（含 A 档口径照 BOD 勘正）

1. **A 档口径**：终位=`TriCompany/src/os/`（非独立仓）✓。
2. **迁后双仓构建断言**：TriRMC 构建绿（无 os 残留 import 引用）；TriCompany 构建新绿（tsc 面含新 `src/os/` 全 11 件）。
3. **起验**：TriCompany 侧 `npm run start:os` 起→healthz 双字段（`service:tri-company-os`+legacy）。
4. **接口面**：OS 起→register executor→与 daemon（8710）dispatch 真链路探针（复用 tj-1 联调探针形）。
5. **8710 零扰+真根零触**（迁移窗照只读纪律·周拍前 12-06 23:50 后起窗）。

## §五 施工形（候 COO 拆树）

- 单独任务书（tree-op）·FSD 施工（件平移+工具链）·STE 构建/起验·SDE 部署面（unit 若改）·CTO 门禁（§四 verify）·窗=周拍后（12-06 23:50 后首窗·与其它 OS 件序并排）。

---
小狄（CTO·m-cto）·落款=本件 commit 时戳（%cI 代引）
