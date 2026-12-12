# G2 门禁读数卷（TOS ghost-a-fix 修复批·STE 主刀·独立重测+第二方法交叉验证·2026-12-12）

## 元信息头

> 版本: `v1.0.0`（G2 门禁全量读数·BOD 两验收判据逐项判定）
> version_approved_by: `STE 小柯（本件签发·G2 门禁主责）`
> cao_reviewed_by: 待核（COS 收口核·CTO 复核面）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261212-ghost-a-fix/briefs/g2-gate-readout-20261212.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-12T21:48:03+0800`（现查原值·D-47）

- 派工=COS（G1 毕解锁·小树 20261212-ghost-a-fix·W 锚=TC 276592c+TMV 53e1a5a46）。
- 判据正身=BOD 两验收判据（§三四五·ghost 定级卷 3ab8da7d0 修复向 A 落地）+g1-closeout-brief 实现形。
- 纪律照 W2/X4/B3-3 形：独立重测+第二方法交叉验证·「既有」定性独立验·全量读数回报。
- 对象断言：本地 TC HEAD=276592c（G1 顶）现勘 ✓。

## §一 · 门禁逐项判定（BOD 两验收判据全量）

| 判据 | 方法 | 读数 | 判 |
|---|---|---|---|
| **判据一·ghost dispatch 注入形显式拒** | G1 白盒案①+**STE 端点级补案** | 白盒：SEAT_NOT_FOUND+journal 零落痕（6/6 内）；STE 补案（案 1）：注入 directory 端点 dispatch ghost→**400 SEAT_NOT_FOUND:r-ghost-probe 具名+journal 零落痕双面验（count=0+文件零建零含）+refresh 恰一次不循环**（refreshes=1 断言） | **PASS** |
| **判据二·新席首投不误拒** | G1 白盒案②+**STE 端点级补案** | 白盒：refresh-then-recheck 恰一次放行（案②调试实录自捕断言初值）；STE 补案（案 2）：**新席首投 refresh 恰一次放行（refreshes+1 断言·不循环）+已知席 r-cos 零 refresh direct COS 200 直通（对照面）** | **PASS** |
| **复证件对照面** | e7311d7 零改重跑 | ste-ghost-target-probe.test.mjs **2/2 零改照绿**——案①无注入形 delivered_native 复现照绿（校验=注入形·无注入兼容路径零变）+案②合法席 r-cos 对照——**复证件对照面成立**（fsd 建议照采） | **PASS** |
| 快照 os 全族不退化 | 独立重跑全族 | G1 白盒 **6/6**+b1 12/12+b2 6/6+b3 11/11+board-store 2/2+native-first-router 6/6+task-supervisor 6/6+seat-registry 1 fail——**os 全族 58/59 余 1=M1**（fsd 自报读数独立复现同值） | **PASS（不退化）** |
| **兼容形零变断言** | 白盒案④+**STE 案 3** | 白盒：无 directory 注入 ghost 照走（向后兼容）；STE 补案（案 3）：routeDispatch 直调无 directory deps→**旧形零变 delivered_native 照走**（库级独立文·复证件案①同判据）——OsServerOptions 缝形=不注入=旧形 | **PASS（双证）** |

## §二 · M1 环境形既有独立验（blob 变批·真因面复验形）

- seat-registry.ts **本笔有改**（+29 行 createSeatDirectory 工厂·blob 6839acdc→123b51d6 变）——blob 对表法本批不可直用（blob 已变）——**实锚形升级=真因面复验**：M1 案 fail error=`ENOENT D:\srv\fleet\...employee-roster.json` **与 B2/B3 基线同真因**（buildDesiredRegistry 读 roster 路径——G1 +29 行=纯新增工厂函数·不触 M1 读路径）——环境形既有实锚续立（sg Linux 窗真验候·非阻塞）。

## §三 · STE 独立驱动件（第二方法承载）

- 落位=`TriCompany/test/os/ste-g2-ghost-guard-independent.test.mjs`（TC 仓·测试真源面）——**3/3 全绿**。
- 案 1=判据一端点级（400 具名+零落痕双面验+refresh 恰一次断言）；案 2=判据二端点级（新席恰一次放行+已知席零 refresh）；案 3=兼容形零变（routeDispatch 直调库级独立文）。
- 施工注两处勘（fake-io 同族·照实断言）：①前置拒=journal.create 前拒——journal 文件可零建（readFileSync ENOENT=零落痕更强证形·容错读改形）②direct COS dispatch=同步 200 形（初版误断 202 async 形——照实改）。

## §四 · 门禁判定（G2）

**门禁判定=PASS**（BOD 两验收判据全过+复证件对照面全绿+快照不退化 58/59 余 1=M1 真因面复验续立+兼容形零变双证——零 violations 判据四项全满足）。

- 零 violations ✓·候窗项：M1 sg Linux 窗真验（非阻塞沿 W2 形）。

## §五 · 使用依据

- G1 收口 brief=g1-closeout-brief.md（实现形+兼容形注记+技术债三条）
- 判据正身=BOD 两验收判据（§三四五）+ghost 定级卷 3ab8da7d0（修复向 A）
- 本地 TC 仓 276592c（HEAD·ls-remote 验真 276592c2356 对表）
- STE 驱动件=test/os/ste-g2-ghost-guard-independent.test.mjs（TC 仓）·复证件=e7311d7（零改照绿）

—— 小柯（STE·m-ste）·G2 门禁读数卷·D-47 落款原值 2026-12-12T21:48:03+0800
