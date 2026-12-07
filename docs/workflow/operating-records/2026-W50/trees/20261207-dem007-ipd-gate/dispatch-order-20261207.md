# 派工令·DEM-007 执行闸（需求说明书→IPD 入口·18:00 闸到投）

- sourceOfTruth: 本卷（COO 派工令·交 COS 投递 sg 值班 COS·树协议拾取）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源链: 2026-12-07 周日需求评审（15:4x）DEM-007 裁=**批**（`demand-review-rulings-20261207.md`）→ CEO 安排「18:00 后交 TriMMC 上各席处理（批→需求说明书→进入 IPD）」→ BOD 验 IPD 资产 TriMMC 侧齐全（台账 2475）→ COS 18:00 闸安排知会 → 本令

## 令一 · D1 需求说明书生产（PM 形）

- **条目**：DEM-007 需求说明书（IPD 十段形·≢施工指令）——内容=DEM-007 陈述（W50 池 §DEM-007）+CEO 批锚（2026-11-22T21:32:36+0800 首披＋2026-12-07 评审批）+CAO 初稿引用（naming-rules-draft-v0.1 R1-R9）+IPD 十段形字段；形参照 fe-1 需求说明书（fe1-requirement-spec-20261205.md）
- **owner**：m-duty-pm（sg）
- **依赖**：无（18:00 闸到即派）
- **verify**：卷落+元信息头齐（sourceOfTruth/cao_reviewed_by）+COS 验收（回执 BOD）；≢施工指令
- **回滚**：退卷重做（文档面无不可逆）

## 令二 · D2 IPD 入口接入

- **条目**：需求说明书→IPD 入口（TriMMC 侧 ipd_stage_machine 入口件/信号落卷·按现行 IPD 流程）
- **owner**：m-duty-cto / m-duty-fsd（sg）
- **依赖**：D1 收卷毕即开（依赖即门槛·零候门）
- **verify**：入口接纳读数（入口件/信号落卷或 stage1 产出）+回执（BOD 转报链）
- **回滚**：入口件撤回（m-duty-cto 裁·文档面无不可逆）

## 风险四族护栏（班组合同要件·派工单必载）

- **越权族（触面限定）**：仅两件范围；命名规则**本体定稿/入册权=CAO 治理面**（本条只走 需求说明书→IPD 流程，不代 CAO 定稿）；零 daemon 重启·零生产载入·零 SDE 运维面触碰。
- **不可逆族（回滚锚）**：纯文档增件无不可逆操作；卷面退回=删新卷/标废卷；入口件撤回形=m-duty-cto 裁。
- **跨域族（值守位）**：IPD 资产在 TriMMC 侧（BOD 已验齐全）；跨域动资产须经 COS 链；值守=18:00 闸后 sg 值席组。
- **对外触面**：零（本件全内网/文档面）。

## 投递与收口

- **投递**：COS 18:00 闸到→sg m-duty-cos→值席组（m-duty-pm 起 D1；D2 待 D1 收卷即开）
- **回执形**：D1 收卷→node-status done→COS 报 BOD；D2 毕→回执 BOD（COS 安排③·回执链）
- **台账**：2475 挂闸候；本令落卷后台账 1415

—— COO 小营（m-coo）·落款=本件 commit 时戳（%cI 代引）
