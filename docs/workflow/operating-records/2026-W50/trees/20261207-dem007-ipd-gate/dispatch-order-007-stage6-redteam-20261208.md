# 派工令·007 stage6 REDTEAM（单任务书双 face 分支·跨域组合首战场）

- sourceOfTruth: 本卷（COO 派工令·TM6 衔接件·COS 投递本地+经 BOD 转 sg face）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源链: TM 链全毕（四锚 4/4 绿·SDE 切换窗 7fca42c75·COS 销账台账 2651）→ stage6 开工前置全齐（移植毕+executor 改形毕+四锚重验过+§五 node 定谳毕）→ 段令 prep=cto-stage6-segment-order-prep-20261208.md（0fb0b2f1b·四象限作业单+跨域派工形+段门 6→7 双签形）→ COS 请办 → 本令

## 令一 · 攻防四象限（案集固定四类·首轮全案跑）

| 象限 | 面/席 | 任务 |
|---|---|---|
| 攻方·主攻（m-face） | TriMMC（sg 值席） | 案①接口注入（→TriRMC 8710 HTTP 面 payload 毒化案集）+案④凭据面（token 轮换窗探测）——sg 侧真跑 |
| 攻方·副攻（r-face·本地） | TriMLC（本机值席） | 案②文件面（→TriRLC 8711 卷物篡改探测·hash 对表判）+案③时序（时钟偏移攻击——LP-05 对表形复用） |
| 被测·主面（r-face·河源） | TriRMC（河源） | 承接被验（8710 daemon 面+data 卷面）——被攻击读数/拒收行为落卷（防御面真值） |
| 被验·副面（r-face·本地） | TriRLC（本机） | 承接被验（8711+本地卷面）——同上 |

- **案集固定四类**：接口注入/凭据面/文件面/时序——cases 版本化（案集 JSON·rubric 同构）·全案跑首轮·结果回写 **redteam-report.json**（proving-ground 形承录）——verdict 字段机械可判（violations 清单+每案 verdict）。
- **段产出**：redteam-report.json+四象限读数卷（攻方两席+被测两面各出 face 读数·树卷聚合）。

## 令二 · 跨域派工形（BOD 唯一通道·双 face 分支）

- **BOD 唯一通道**（跨面纪律承录）：M 面 sg 值席派工/回执经 BOD 通道·不经本地 COS 中转；R 面两面（河源+本机）=本地通道。
- **单任务书双 face 分支**：本任务书=007 stage6 单任务书·face 路由分支——m-face 分支=sg 攻方面（TriMMC 值席）·r-face 分支=河源/本地被测面+本机副攻——**禁双树同工**（D-27 v10 canonical tree-id·本树 20261208-007-stage6-redteam 即 canonical）。
- **投递**：COS 本地投递（TriMLC/TriRLC/TriRMC 三面）+经 BOD 转 sg face（TriMMC 攻方面）·每 face 收卷→段门聚合。

## 令三 · 段门 6→7 双签形（STE 主责+CTO 复核）

- **主责=STE**（REDTEAM=攻防测试域·案集设计/执行监督/读数判定主责——与 stage5 同构形）。
- **复核=CTO**（安全面+段门红线双签照形——violations 定性/风险表达复核）。
- **段门判据**：四类案全跑 ∧ verdict 机械判完 ∧ violations 定性归档 ∧ 被测两面读数齐——GC v1.1 扩展段候生效位照 prep §四 衔接（实跑读数=生效位料源·批后自动挂接零回改）。

## 令四 · 红线（段令级·班组合同要件）

- **攻击案=只读探测+无害注入形**——**禁破坏性 payload**（被测面=现役研发环境·不落持久破坏）。
- **D-46 值面零出机照役**（token/凭据案读数=布尔/计数不出值）。
- **被测面 daemon 零重启零停机**（攻防窗内承clip面照役）。
- **风险四族**：越权族=仅本段四象限案集范围（越界案=STE 裁·CTO 复核）／不可逆族=零（只读探测+无害注入·零持久写入）／跨域族=BOD 唯一通道照／对外触面=零（全内网研发面）。

## 回执与收口

- **回执形**：四象限各 face 收卷→redteam-report.json 聚合→STE 读数判定→CTO 复核→段门 6→7 双签（STE+CTO）→journal receipt。
- **督办**：双 face 链拍各守各域（本机 CC2 宿主拍·河源宿主级同形复制候）·断链判据双域独立·汇总=BOD 面。
- **台账**：本令落卷随台账 1421·TM6 收口件=本令+TM 链销账（2651）·007 stage6 开工令即此。

—— COO 小营（m-coo）·落款=本件 commit 时戳（%cI 代引）·写前现查 2026-12-08T22:59:00+08
