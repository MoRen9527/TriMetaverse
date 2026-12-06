# STE assurance 报告 · fe2-5（TriRMC fe2-4 支 8519ab5·独立读数）

- sourceOfTruth: 本卷（fe2-5 assurance 独立位）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=commit 时戳（零手打）
- 对象: TriRMC 支 fe2-4-ipd-construction 顶 **8519ab5**（984ae8d 施工 3 件+本席独立件）
- 前置: CTO 二批核过（984ae8d·95/95）

## §一 · 独立读数

| 面 | 读数 | 判 |
|---|---|---|
| fade001 全量 | **182/182 OK rc=0**（9 测试件·含 ipd_bridge 5 案+我独立件 7 案） | ✓ |
| IPD 两测试件回归 | **Ran 43 OK**（17+26·TC 侧） | ✓ |
| ipd_bridge 合并跑 | **12/12 OK**（FSD 5+STE 7） | ✓ |
| 五链/点火门/单源三面 | STE 独立件 **7/7**（五链逐环缺全谱 5 案+点火门四缺逐案 5 案+单源两缺 2 案·全绿） | ✓ |

## §二 · 红即停处置一笔（如实档）

- 首跑 182 案 1 fail：`stage_order_parity.test.ts` 案 ENOENT `.../TriCompany/docs/registry/stage-dual-form.json`——**根因=worktree 布局面假红**（测试读 sibling TriCompany 跨仓件·worktree 置 /tmp 时无 sibling）→ 移 worktree 至正确 sibling 位（/d/Code/ai/ 下）重跑 **182/182 全绿**。**非施工缺陷**·归「worktree 布局≠真机位」族（checkout 前后须核路径解析面）。

## §三 · 施工面 diff 对表（五条落点）

| 条 | 落点 | 实测 |
|---|---|---|
| cto-3 approval 事件 | chain_runner approval_chain_seen | 984ae8d +12（journal 读 approval_chain 事件·落 _apSeen2） |
| R4 五链接驳 | ipd_bridge.bridgeFiveChain+bridgeSig2 组装 | 64ea211（66 行）+984ae8d（信号组装） |
| R3 点火门 | ipd_bridge.ignitionGate | 64ea211·四缺同码拒实锚 |
| R6 单源 | assertSingleJournalSource | 64ea211 |
| 禁改十段链正身 | diff 面 | **3 件全涉 fade001 侧·stage machine 零触** ✓ |

## §四 · 判定与待面

- **代码面 assurance=PASS**（182/182+43/43+12/12+7/7 全绿·假红处置已档）。
- **部署面候 SDE**（fe2-5=部署+assurance：码变→部署窗→我补 TC-fe2-A8B8-01 端到端探针读数）。
- 测试集=同目录 ste-fe2-5-testcase-set-20261206.md（铸单门引用件·缺不批门面兑现）。

## 使用依据

- fe2-1/2/3 三卷+fe2-4 支 diff（3 件）+CTO 984ae8d 核过
- 独立复跑 log（/tmp/fe2-full2.log 182·/tmp/fe2-both.log 12·TC Ran 43）
- 零转抄纪律

—— STE 小柯（m-ste·fe2-5 assurance 位）·落款=commit 对象时戳
