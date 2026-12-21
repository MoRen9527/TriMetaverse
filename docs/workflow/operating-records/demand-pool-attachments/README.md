# 需求池附件区（池条附件位·落位与挂法正身）

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/README.md
> syncMode: write-time
> lastSyncedAt: 2026-12-21T15:24:34+0800（date 现查）
> 管理权: CPO 小乔（池管主）
> 配套纪律: D-116 未批不开树（2026-12-21 CAO 铸条）｜D-115 内部资料落仓内｜D-114 审阅件双形

## 一、定位

待审期 DEM 的**评估卷 / 设计卷 / 审阅件（含 HTML）/ 图 / 证据**等「池条附件」的落位区。

- **不分周、不随周漂移**——路径不挂 `YYYY-Wnn/`，周平面迁移不搬动本区。（根因=树位带周归属时点锚：待审期入树会随周漂移，CEO 2026-12-21 原话口径「如果 10 周不审，这个树就在 10 周前，离当前周越来越远。如果是批了，就不会。」）
- **不进树位**——本区在 `trees/` 之外（D-116：任务书未批不开树）。
- **仓内**——落仓库内 operating-records 域（D-115：内部资料一律落仓库内）。

## 二、落位路径（正形）

`docs/workflow/operating-records/demand-pool-attachments/DEM-<NNN>/<文件名>`

- 一条 DEM 一个固定目录（三位编号，如 `DEM-051/`）。
- 文件名沿用原作者命名；**池管主只移件不改稿**（内容属主不变）。
- **可放**：待审期评估卷、设计卷、审阅件、图、证据。
- **不放**：施工/执行产物（批后树位产物照旧落 `docs/workflow/operating-records/<当周>/trees/<treeId>/`）。
- **批后**：照 D-116 走「需求任务书批准 → COS+COO 联署拆树派工 → 建树」；本区件留作历史附件（不随批后树位搬家）。

## 三、池条挂法（正形）

当周 `company-demand-pool.md` 该 DEM 的**详情节**必挂一行「附件位」：

```
- **附件位**（池条附件·D-116·不分周不随周漂移）: docs/workflow/operating-records/demand-pool-attachments/DEM-<NNN>/ —— <文件名清单>
```

- 池文件按周整本平移（carry-over）时该行随池条走，指针路径不动。
- 「附件位」行=池条 ↔ 附件的唯一挂点；他处引用附件走该路径。
- 入池索引不新增列、不改结构。

## 四、在册（首例）

- `DEM-051/` — DEM 评审流程时序化（待审期评估卷/设计卷/审阅件）——入位 2026-12-21（D-116 整改，自 W51 trees 两目录移出）；移件明细见 `docs/workflow/operating-records/2026-W52/cpo-dem051-pool-attachment-remediation-20261221.md`。
