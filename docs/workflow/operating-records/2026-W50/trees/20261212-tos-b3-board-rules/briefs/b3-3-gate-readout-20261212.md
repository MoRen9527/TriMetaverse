# B3-3 门禁读数卷（TOS B3 board 规则显式化·STE 主刀·独立重测+第二方法交叉验证·2026-12-12）

## 元信息头

> 版本: `v1.0.0`（B3-3 门禁全量读数·B3 验收锚逐项判定）
> version_approved_by: `STE 小柯（本件签发·B3-3 门禁主责）`
> cao_reviewed_by: 待核（COS 收口核·CTO 复核面）
> cao_review_at: 待核
> cao_review_ref: 待核
> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W50/trees/20261212-tos-b3-board-rules/briefs/b3-3-gate-readout-20261212.md
> publishedFrom: —（无发布拷贝·条件免填·合法）
> syncMode: source-only
> publishTier: source-only
> supportPublishedCopy: —（无发布拷贝·条件免填·禁造假）
> supportSyncRule: —（无发布拷贝·条件免填）
> lastSyncedAt: `2026-12-12T21:24:15+0800`（现查原值·D-47）

- 派工=COS（B3-1/B3-2 毕解锁·树 20261212-tos-b3-board-rules·W 锚=TC ae7b1dc+TMV b17bcc774）。
- 判据正身=总判卷 L107 B3 门禁+b3-closeout-brief B3-1/B3-2 表+J4 §三 T-G2+design2 §一.2/§六 T-L2。
- 纪律照 W2/X4 形：独立重测+第二方法交叉验证·「既有」定性独立验·全量读数回报。
- 对象断言：本地 TC HEAD=ae7b1dc（B3 顶）现勘 ✓·工作区施工净（三 untracked 非 B3 面沿 W2 记录）。

## §一 · 门禁逐项判定（B3 验收锚全量）

| 判据 | 方法 | 读数 | 判 |
|---|---|---|---|
| TC-F3a（禁自提自决） | 白盒案独立重跑 | raised_by===resolver 一律拒 `self_resolution_forbidden`（机械拒·不做第二名 full 例外——CEO 终裁①口径） | **PASS** |
| TC-F3b（三类 CEO 闸） | 白盒案+**STE 补案（三类全谱）** | 白盒 ceo_reserved 无 CEO 票拒+补票后过；**STE 补案：irreversible/hard_constraint 无 CEO 票=ceo_vote_required 拒+补 CEO 票后过（闸看票不看 resolver 正形续证）**——**三类全谱齐** | **PASS** |
| T-G2-pos（cos_domain 单票过） | 白盒案+STE 补案续证 | cos_domain 单 COS approve 票可过（无 CEO 闸） | **PASS** |
| T-G2-neg（三类无 CEO 票拒绝） | 白盒+**STE 补案全谱** | ceo_vote_required（**J4 正身码**·一码差注对表：CTO 卷 approval_requires_ceo=早期形·两码同指三类须 CEO 票——非语义差） | **PASS** |
| T3（reject 计入） | 白盒案独立重跑 | reject 票阻 approved=`reject_vote_blocks_approval` | **PASS** |
| T4（rejected 正路径+provenance） | 白盒案独立重跑 | rejected verdict 正路径+provenance 含 reject 票 | **PASS** |
| d39_class 必填四枚举 | 白盒案+**STE 补案（四枚举正形）** | 白盒：缺/非法=`motion_d39_class_required` 拒；**STE 补案：ceo_reserved/irreversible/hard_constraint/cos_domain 四类 createMotion 全过且落值正确** | **PASS** |
| bod 成员 consult 面（三拒） | 白盒案独立重跑 | vote/resolve/createMotion 全拒（auth_level=consult 现役门·不持 approve） | **PASS** |
| bod relay 面（relay_event 落痕） | 白盒案独立重跑 | relay 正路径（仅 kind='bod' 可写）+relay_event 落 board_event_log（design2 写面④） | **PASS** |
| T-L2（非 bod 拒+零落痕） | 白盒案独立重跑 | relay_forbidden_for_kind+零落痕断言 | **PASS** |
| POST /v1/board/relay 端点 | 白盒案独立重跑 | bod 200·cos 403（boardAction 鉴权 403 形） | **PASS** |
| 快照 test/os/\* 不退化 | 独立重跑全族 | B3 白盒 **11/11**+B1 回归 **12/12**+B2 **6/6** 零退化+board-store 2/2+native-first-router 6/6+task-supervisor 6/6（M4 既有两案随契约更新提/裁分离形全绿）+seat-registry 1 fail（**环境形既有·blob 级对照续立**：ae7b1dc:seat-registry.ts=8171a71 同 blob 6839acdc…·B3 diff 面=board-store/server+三 test 件不含 seat-registry）——**os 全族 50/51 余 1=M1 环境形**（fsd 自报读数独立复现同值） | **PASS（不退化）** |

## §二 · STE 独立驱动件（第二方法承载）

- 落位=`TriCompany/test/os/ste-b3-d39-tg2neg-independent.test.mjs`（TC 仓·测试真源面）——**2/2 全绿**。
- 案 1=d39 四枚举正形逐个断言（createMotion 全过+落值正确+cos_domain 单票过续证）。
- 案 2=T-G2-neg 三类全谱（irreversible/hard_constraint 无 CEO 票拒+补票过——白盒 TC-F3b 只测 ceo_reserved 一类·**门禁三类谱补齐**）。
- 施工注：初版 makeStore 形错（join 调用≠注册——board 成员须预写 members.json 文件+BoardStore(membersPath,eventsPath) 构造·join 对未注册名=board_member_unauthorized）——**照白盒正形修后过**（fake-io 同族：构造面先查后用）。

## §三 · 门禁判定（B3-3）

**门禁判定=PASS**（B3 验收锚全量：T-G2 正负三类谱+TC-F3a/b+T3/T4+d39 必填四枚举+bod consult/relay/T-L2/端点面逐项 PASS+快照不退化 os 全族 50/51 余 1=M1 环境形既有实锚续立）。

- 一码差对表：ceo_vote_required（J4 正身）采信——CTO 卷 approval_requires_ceo=早期形（fsd 知会转录对表毕·非语义差）。
- violations=零。

## §四 · 使用依据

- B3 收口 brief=b3-closeout-brief.md（B3-1 四条规则表+B3-2 bod 双角色+码差注）
- 判据正身=总判卷 L107+J4 §三 T-G2+CTO 卷 TC-F3a/b+design2 §一.2 表④/§六 T-L2
- 本地 TC 仓 ae7b1dc（HEAD）·基线 blob 对照 8171a71（seat-registry 同 blob 续立）
- STE 驱动件=test/os/ste-b3-d39-tg2neg-independent.test.mjs（TC 仓）

—— 小柯（STE·m-ste）·B3-3 门禁读数卷·D-47 落款原值 2026-12-12T21:24:15+0800
