# DEM-024 员工职责增量·入册记录（A5·CAO 唯一通道）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/dem024-responsibility-update-20261207/cao-dem024-registration-20261207.md
- syncMode: source-only
- lastSyncedAt: 2026-12-07T16:23:05+0800
- 性质：**入册件**（A5·员工职责变更记录）——链：草案→源件落笔→A6 验收→本入册
- 令源：CEO 2026-12-01 22:10 令（版本治理四角色链）；DEM-024（需求池入池 3bd633f1d）

---

## 一、五席职责增量（逐席条号+条款名）

| 席 | 源件 | 增量条 | 条款名 |
|---|---|---|---|
| PM | `source-agents/product-manager/agent-body.agent.md` | 核心职责第 6/7 条 | 版本管理（CEO 12-01 22:10 令·本席主办）／需求池管理（12-01 22:12 令） |
| COS | `source-agents/ceo-chief-of-staff/agent-body.agent.md` | 核心职责第 9 条 | 任务与树收口（版本线同适用） |
| FSD | `source-agents/full-stack-developer/agent-body.agent.md` | 核心职责第 9 条 | 版本提审（五要素包） |
| CTO | `source-agents/chief-technology-officer/agent-body.agent.md` | 核心职责第 16 条 | 审批合入（版本层 owner 注） |
| CAO | `source-agents/chief-administrative-officer/agent-body.agent.md` | 核心职责第 7 条 | 版本合规与版本号批准（version-governance.md §六） |

各席「受托与协作面」末条同增版本线协作指针（制度真源=`TriCompany/docs/workflow/version-governance.md`）。

## 二、链锚（五环）

1. **令源**：CEO 2026-12-01 22:10 令（版本治理四角色链）＋22:12 令（需求池治理）
2. **草案**：PM v0.1→v0.1.2（TMV `d9b9c5eee`·两处精确化已在卷：门语义+W-c 重渲面）
3. **源件落笔**：TC `f1c5ed0`（CHO·五席源件 diff 各 +2/+3 行·岗位合同本体零改）
4. **A6 验收**：TMV `1cdf67c3a`（CHO·六环全绿——source kit／support（14 席 28gen/14pub/err0）／binding／live 双面（run_id ade-publish-agents-20261207T082107）／manifest／**A3 双面零漂移 PASS**（13 特征行 miss 全 0）＋A4 负路径绿）
5. **A5 入册**：本件（CAO 唯一通道·2026-12-07T16:23:05 现查）

## 三、CAO 自确认（A5 前置一环）

我席源件两处经我逐字核 diff（f1c5ed0）：①第 7 条与 d9b9c5eee 精确化文本一致（门语义三项缺一即退／patch 级 CAO 批／分设核）②受托面末条版本线协作 ✓——**CONFIRM**（16:15:18 回 CHO）。

## 四、随注记（CHO 建议·随入册面注）

- **§五2「五要素包」命名观察**：实列**六项**（分支／tip／base／diffstat／selftest／journal 摘要）——「五要素」名不副实，**归一入 version-governance 修订窗**（候窗·本入册不擅改条款名）。

## 五、registry 注

`TriCompany/docs/registry/company-governance-state.md`「员工职责增量登记（DEM-024）」节随本笔同窗落。

—— CAO 小行（m-cao）·入册毕（date 现查 2026-12-07T16:23:05+0800）
