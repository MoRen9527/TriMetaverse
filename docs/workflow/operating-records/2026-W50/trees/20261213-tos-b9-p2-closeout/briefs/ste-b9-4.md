# B9-4 门禁读数卷（TOS B9 P2 收尾·STE 主刀·三断言独立验·2026-12-13）

## 元信息头

> 版本: `v1.0.0`（B9-4 门禁三断言+缩面两处转裁注）
> version_approved_by: `STE 小柯（本件签发·B9-4 门禁主责）`
> cao_reviewed_by: 待核（COS 收口核·B9-5 BOD 主测收口面）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261213-tos-b9-p2-closeout/briefs/ste-b9-4.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-13T13:53:09+0800`（现查原值·D-47）

- 派工=COS（B9-4 门禁·树 20261213-tos-b9-p2-closeout·COS-AUTH-20261213-B901+COO 联署 d10cc1c9d·deps B9-1/2/3 毕）。
- 对象断言：**四锚现勘**——TriRLC b581152 IN_HEAD（HEAD=b581152 锚顶·B9-1 后零新笔）+TriMLC 4ced109 IN_HEAD+TC ec9334b IN_HEAD+TMV 587849dd8 在——**零触现役照守**（常驻 5/13 在役·本卷零活体探面照令）。

## §一 · 断言① 构建绿双仓非作者复跑

- TriRLC `npm run build`（tsc）@HEAD=b581152——**零错 RC=0** ✓
- TriMLC `npm run build`（tsc）——**零错 RC=0** ✓

## §二 · 断言② 快照回归（既有失败逐族归因独立验）

### TriRLC：733 tests·731 pass·2 fail（33.1s）

- 2 fail=**QA-B/QA-D（dedup 族）**——真因=BN3 真因面实锚续用（DS key 401 环境链 stub+fallback 混形 422 empty·基底对照法 B4 立卷）——**既有族归因不变** ✓。
- **数差如实注**：B4 基线 740→现 733（差 7）——B9 笔 diff 面=env.ts/cli.ts/app.ts（**零 test 面**）→数差=B4 后中间批（B6 等）test 面变化——**既有族归因不受数差影响**（QA-B/D 同族同真因·跑位=b581152 锚顶实证）。

### TriMLC：810 tests·804 pass·6 fail（43.9s）

- 6 fail 案名：replay-flow（integration）/P0 通道一/二端到端/QA-B/QA-D（dedup 族）/FADE-ASSESS-005×2——**全既有族**（CR-2 谱同族·QA-B/D=BN3 实锚续用·FADE×2=隔离族 fsd 实锚形）。
- **数差如实注**：CR-2 基线 840→现 810（差 30）=**tui test 族退役+CR-3 改名面**（test/tui 2 件删·CR-2 遗漏面候选已清——CR-3 接力毕实证）+CR-2 谱 8 fail→现 6（**LG-069/notify 两案现窗绿**=隔离族时变形·单件跑双绿实锚形续——非稳态族如实注）。
- **零本笔新增 fail** ✓（B9 笔面 TriRLC 3 文件+TriMLC 运维三件——零快照退化）。

### TC os 快照

- B6-5 已跑 79/80（本批同 HEAD 链 ec9334b 前批 d8d9b9f 后零 os 面 B9 笔——**os 快照沿 B6-5 读数续立**·ec9334b=docs(registry) 面 A11 词条零码触——如实注沿读）。

## §三 · 断言③ TC 抽验（总判卷案号照行义）

| 案号 | 抽验面 | 读数 | 判 |
|---|---|---|---|
| **F4**（同 msg_id 异内容） | 分诊卷判「接线段 M-4 顺带闭合——异内容冲突面=去重已拦前置」 | **卷 0f28c4a42 对表** ✓（B8-3 桥投递接线段卷·M-2/3/4/5 四合一全绿·端到端 duplicate:true 双实锚 202→真 stdin→result E2E-OK 3.2s）+TC 码面 dup 检在 journal.create 内（native-first-router L84-91·duplicate 前置返原回执） | **本批可闭实锚 ✓** |
| **F10**（读面无鉴权） | 分诊卷判「B6 顺带闭合——admin 门 fail-closed 活体化毕」 | **码面抽验** ✓（B6-2 adminOk 永拒+config/snapshot/audit token 门·B6 白盒 5/5 本批 B6-5 已独立重跑）——**活体四探 401=B6-2 活体面·照 B6-5 门禁形=入库码面勿混判**——活体面候 BOD 主测窗（如实注） | **本批可闭实锚 ✓（码面）** |
| **S-P3**（token 双真源） | getDaemonToken() 单源函数（B9-1·COS_HANDLE 同族形） | **码面抽验** ✓：env.ts L106 export getDaemonToken+**消费面 5 处收敛**（cli×4 L574/594/900/1001+app×1 L1962）+**散直读零残留**（TRILC_INTERNAL_TOKEN 直读面零——cli L911/913=错误消息文案字面非直读）——单源化实证（真源序注=①显式进程 env 唯一权威写面②.env fallback 不覆盖已存在） | **本批可闭实锚 ✓** |

- **F4/F10/S-P3 三项=本批可闭实锚齐**（验收注照分诊卷）。

## §四 · 缩面两处转裁注（如实录不判·随 BOD 主测窗转裁）

1. **F5 缩面=可能出零**：b9-1 卷勘形——TriRLC 零 mlc- 路由面（src grep 零·L1437 分歧注记实锚=本机 8711=trirlc/8713=trimlc）——mlc- 不一致面全在**历史卷**（lg020 channel rebuild 计划）与 channel cmd 注释（TRIMC_BASE_URL→sg 8712 面）——历史叙事冻结不修·现役活文档面=channel cmd 注释（运行面配置非文档）——**缩面勘形=可能出零·候 CTO 定形**（照录不判）。
2. **A2 缩面=不适用**：B2 escalated 出口（/resume//park）毕——parked 写入点已有；submitted/failed 面候勘——**A2 缩面=不适用形·候 CTO 定形**（照录不判）。

## §五 · 门禁判定（B9-4）

**门禁判定=PASS**（三断言全过：①双仓构建绿零错②双仓快照零本笔新增 fail（既有族归因独立验·数差如实注）③TC 抽验三项本批可闭实锚齐+缩面两处转裁照录）——**毕后 B9-5 BOD 主测收口**。

- 零触现役照守 ✓（常驻 5/13 在役·本卷零活体探面）·violations=零。

## §六 · 使用依据

- 分诊卷=b9-p2-triage-20261213.md（14 项分类+本批可闭三项）+b9-1/b9-2/b9-3 三 brief（TMV 587849dd8）
- 四锚=TriRLC b581152+TriMLC 4ced109+TC ec9334b（IN_HEAD 现勘）+TMV 587849dd8
- F4 实锚卷=0f28c4a42（B8-3 接线段卷）·BN3 真因实锚卷（QA-B/D）·CR-2 谱（TriMLC 840 基线）
- 总判卷案号行义（F4/F10/S-P3+F5/A2 缩面）

—— 小柯（STE·m-ste）·B9-4 门禁读数卷·D-47 落款原值 2026-12-13T13:53:09+0800
