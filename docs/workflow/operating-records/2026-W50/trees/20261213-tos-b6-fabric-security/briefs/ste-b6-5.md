# B6-5 门禁读数卷（TOS B6 织物安全·STE 主刀·独立验四面·2026-12-13）

## 元信息头

> 版本: `v1.0.0`（B6-5 门禁全量读数·四验面逐项判定）
> version_approved_by: `STE 小柯（本件签发·B6-5 门禁主责）`
> cao_reviewed_by: 待核（COS 收口核·B6 部署段候派面）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261213-tos-b6-fabric-security/briefs/ste-b6-5.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-13T10:51:41+0800`（现查原值·D-47）

- 派工=COS（B6-5 门禁·树 20261213-tos-b6-fabric-security·deps 三件齐：B6-1 TriRLC f7e603a+TriMLC 5727671 双仓+B6-2/B6-3 TC 43fef7c）。
- 对象断言：**三仓锚全 IN_HEAD**（TriRLC f7e603a+TriMLC 5727671+TC 43fef7c 现勘 ✓）——**活体面注照办**：现役跑行=TN1 毕态旧形（无 ALERT）·**门禁面=入库码面勿混判**（活体切新件候 install 窗非本树面）——本卷零活体探面照令。

## §一 · 验面① B6-1 三件入库码面独立验（双仓）

| 断言 | 读数 | 判 |
|---|---|---|
| 三件双仓在位 | TriRLC/TriMLC scripts/ops/ 各三件（keeper.ps1+launcher.vbs+install.ps1） | ✓ |
| **双仓同件对表** | diff 三件逐一=**双仓同文零差** ✓ | ✓ |
| **ALERT 告警门断言 grep=1** | keeper.ps1 双仓各 `ALERT tunnel down` 计数=**1**（respawn 行前缀·log 守形消费面+告警一次/事件形）——**fsd/SDE 断言独立复现** | ✓ |
| 幂等守形 | install 脚本 Register-ScheduledTask -Force/Test/Get 计数≥1（Register -Force 幂等重登记） | ✓ |
| 双触发形 | minute/5+OnLogon+MultipleInstances IgnoreNew 计数≥1 | ✓ |
| 电池豁免形 | AllowStartIfOnBatteries+DontStopIfGoingOnBatteries 计数≥1（TN1 真因面：Disallow 电池态静默 skip RC0 实锚承）·**专改 keeper 任务面**（其他 schtasks 族未动=bod-dsh-tunnel 拦面族候知情承录） | ✓ |
| launcher D-29 形 | wscript //B hidden 无窗形计数≥1 | ✓ |

## §二 · 验面② B6-2 admin 门 fail-closed 断言（白盒+码面+勘正复核）

- **B6 白盒 5/5 独立重跑** ✓：F11 未设三端点全 401（adminOk 永拒·原「未设=开放」退役）+门通错 401 对 200/F10 journal caller 对称/bod 门负例 401/bod 正路径 200+journal 落痕。
- **码面**：adminOk fail-closed+构造面 unset 告警+config/snapshot·audit 双端点 token 门 401+journal caller 对称 dispatch 写面（server.ts 实读）。
- **os 全族 79/80**：15 件全谱（fsd 自报同值复现·含 STE 六案修绿后形+B6 5 案+M1 1 fail）——M1 blob 法照形续立（B6 diff 面=server/board-store/trilc-executor+白盒·seat-registry 不在）。
- **SDE 勘正复核（no-token 形·旧门禁判据有无需随勘）**：TriRLC app.ts gate 段正形（fail-closed 全拒在写面/端点族）——**旧卷判据已正形无需随勘**：B4 RT3 卷「healthz 公开 GET 200 ✓ 设计面（读数非写·健康检查公开=常规形）」+RT1 卷 internal 面 401 断言对象=internal 端点非 healthz——**SDE 勘正（8710 healthz no-token=200）与旧判据一致非矛盾**（healthz=公开读数形·gate 写面族形两卷已载）——随勘=零。

## §三 · 验面③ B6-3 G-a 入口+跨机面候令注核

- **码面**：POST /v1/bod/notify=authCaller 门（无凭据 401 unauthorized_caller·白盒负例 ✓）+entry 构造+**recordBodEvent 落痕**（DispatchJournal 同文件 append·msg_id+from_caller 断言白盒 ✓）+200 回执 routed_to:bod。
- **跨机面候令注核**：tree-op **cross_plane_note 显式标** ✓（①TriRMC 门形 fail-closed=河源独立仓候 CTO/域席排 ②G-b sg 侧 TOS 催办链=sg 值席线候令——两跨机面**不入本树施工面**显式标照令核）——「BOD 侧收到」拾取机制=S6 后半+主测窗面（技术债①承录·码面 journal 落痕已备）。

## §四 · 验面④ 活体面注（照办录）

- 现役跑行=TN1 毕态旧形（%LOCALAPPDATA% 件无 ALERT 行）——**门禁面=入库码面勿混判**照令守（本卷零活体探面）——入库版切换（活体 ALERT 行）=候 install 窗（Register -Force+keeper 幂等守自跳·install 脚本幂等形 §一 已验）。

## §五 · 门禁判定（B6-5）

**门禁判定=PASS**（四验面全过：①B6-1 三件双仓同文+ALERT=1+幂等/双触发/电池豁免/D-29 形全②B6-2 白盒 5/5+admin fail-closed 码面+os 全族 79/80+SDE 勘正复核=旧判据无需随勘③B6-3 G-a 码面+跨机候令注显式标核④活体面注照办零混判）。

- violations=零·技术债三条沿 brief 照录（BOD 侧拾取机制候 S6 后半/adminOk 告警无 metrics/GitHub 腿候网窗）。
- 毕后 B6 部署段照 tri-deploy 定稿形（台账 3104 卷）候派。

## §六 · 使用依据

- B6-1 卷=b6-1-keeper-unit-20261213.md（SDE·三件谱+完工判三面）·B6-2/3 卷=b6-2-b6-3-closeout-brief.md（FSD·四件+自测谱）
- 三仓锚=TriRLC f7e603a+TriMLC 5727671+TC 43fef7c（IN_HEAD 现勘）
- tree-op cross_plane_note（跨机面候令注显式标）·TN1 源卷 af15b5d9a
- 白盒=test/os/b6-fabric-security.test.mjs（5/5 独立重跑）

—— 小柯（STE·m-ste）·B6-5 门禁读数卷·D-47 落款原值 2026-12-13T10:51:41+0800
