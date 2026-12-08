# 派工令·007 stage7 QA（单任务书双 face 分支·跨域组合推广续段·CI/CD+E2E 接线面首次落地）

- sourceOfTruth: 本卷（COO 派工令·COS 投递本地+经 BOD 转 sg face）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源链: stage6 REDTEAM 段已闭（redteam-report 四案全 PASS violations 零·STE+CTO 双签·advance 721d759af）→ stage7 QA 段令 prep=cto-stage7-segment-order-prep-20261208.md（5becd9945·跨域组合推广+M 面执行 R 面承接+CI/CD/E2E 承载面）→ COS 请办 → 本令

## 令一 · QA 四象限（跨域组合推广形·M 面执行验证·R 面承接被验）

| 象限 | 面/席 | 任务 |
|---|---|---|
| 验证·主面（m-face） | TriMMC（sg 值席） | QA 执行面：回归测试集跑（stage1-6 全量读数面+既有失败独立验）·GitHub CI/CD 触发（build-tricade.yml 先例形·push tag→MSI/ZIP+Release）·CI 绿读数回收 |
| 验证·副面（r-face·本机） | TriMLC（本机值席） | QA 副面：本机回归（agent-core 族既有测试面）+线上端到端案（部署后真链路验证——UI 交付渲染验证门同族·真 reload boot 链第四型案含） |
| 承接·主面（r-face·河源） | TriRMC（河源） | QA 被验面：daemon 健康读数（healthz+heartbeat+state 面）+部署后真链路承接（deploy 段前置探活） |
| 承接·副面（r-face·本机） | TriRLC（本机） | QA 被验面：本机 daemon 读数+回归承接 |

## 令二 · QA 段判据（四件全过=段门绿）

1. **全量读数回收**：stage1-6 全量读数面（IPD 十段前 6 段全过门·redteam-report 四案 PASS 在案）——QA 段=全量回归面·非新案（复用既有测试集）。
2. **既有失败独立验**：dsh 回归 6/10（4 fail=既有 mock 形 Windows 态·TM4 改形前同值非本笔引入）——QA 段独立复验既有失败面（mock 形 POSIX-only skip 如实标不假绿）。
3. **GitHub CI/CD 承载面**：build-tricade.yml 触发（push v* tag→MSI/ZIP+Release）——CI 绿读数回收（Release 产物在位+install 脚本可执行）。
4. **线上端到端案**：部署后真链路验证（真 reload boot 链——第四型跨刷新持久案含）——E2E 读数回写 qa-report.json。

## 令三 · 跨域派工形（BOD 唯一通道·双 face 分支）

- **BOD 唯一通道**（跨面纪律承录）：M 面 sg 值席派工/回执经 BOD 通道·不经本地 COS 中转；R 面两面（河源+本机）=本地通道。
- **单任务书双 face 分支**：本任务书=007 stage7 单任务书·face 路由分支——m-face 分支=sg 验证主面（TriMMC 值席）·r-face 分支=河源/本地承接面+本机副面——**禁双树同工**（D-27 v10 canonical tree-id·本树 20261208-007-stage7-qa 即 canonical）。
- **投递**：COS 本地投递（TriMLC/TriRLC/TriRMC 三面）+经 BOD 转 sg face（TriMMC 验证主面）·每 face 收卷→段门聚合。

## 令四 · 段门 7→8 双签形（STE 主责+CTO 复核）

- **主责=STE**（QA=测试域·回归测试集设计/执行监督/读数判定主责——与 stage5/6 同构形）。
- **复核=CTO**（质量面+段门红线双签照形——CI/CD 接线质量/E2E 案设计强度复核）。
- **段门判据**：四件判据全过（全量回归回收+既有失败独立验+CI/CD 承载+线上 E2E）——段门双签毕。
- **段产出**：qa-report.json（四件判据读数+violations 清单+段门判定）+四象限读数卷（验证两面+承接两面各出 face 读数·树卷聚合）。

## 令五 · 红线（段令级·班组合同要件）

- **只读验证**：QA 段=验证面·被测面零写（daemon 零重启零停机·部署后探活=只读读数）。
- **D-46 值面零出机**（CI 产物/install 脚本读数=布尔/计数不出值·凭据面零回显）。
- **跨面纪律**：BOD 唯一通道照（M 面 sg 经 BOD 不经本地 COS 中转）。
- **D-39 不随迁**：段门判定=STE+CTO 双签（OS 层零代裁·机械读数只出值不出结论）。
- **风险四族**：越权族=仅 QA 四象限判据范围（新案集=STE 裁·CTO 复核）／不可逆族=零（只读验证）／跨域族=BOD 唯一通道照／对外触面=GitHub CI 触发（push tag·CEO 保留面·SDE 裁窗·非本令自动触发）。

## 回执与收口

- **回执形**：四象限各 face 收卷→qa-report.json 聚合→STE 读数判定→CTO 复核→段门 7→8 双签（STE+CTO）→journal receipt。
- **督办**：双 face 链拍各守各域·断链判据双域独立·汇总=BOD 面。
- **台账**：本令落卷随台账 1422·007 stage7 QA 开工令即此。

—— COO 小营（m-coo）·落款=本件 commit 时戳（%cI 代引）·写前现查 2026-12-08T23:22:01+08
