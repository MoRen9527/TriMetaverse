# COO 面·补审卷（REDTEAM 跨域联合测试+IPD 实例 ID 体系·CEO 20:34 两条增补·执行面）

- sourceOfTruth: 本卷（COO 补审卷·交 COS 合流·候卷 2026-12-09 10:00+08·承主卷 coo-ipd-fade008-review-20261208.md）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 令源链: CEO 20:34 两条增补意见（BOD 转）→ COS 补审请办 → 本卷
- 定位声明: 全部建议形态·裁归 COS 合流+BOD 转 CEO

## §A · REDTEAM 跨域联合测试执行面

### A-1 · 跨域派工形（TriRMC 河源 + TriRLC 本机联合 redteam）

- **指挥链**：M↔R 跨域流转唯一通道=经 BOD（组织流向·1BOD+4COS·「R←M 经 BOD 各 COS 流转」照）——联合 redteam 双域指挥面=BOD 汇总·**域内派工各归各 COS**（M 面=值班 COS·R 面=R 面 COS·不经本地 COS 中转）。
- **派工形**：联审表双域分列（红队靶面/攻面/读数面双域各配）→BOD 汇总裁定→双域 COS 各自域内拆派（D-27 树协议 face=双域双树或单树双 face——建议**单任务书双 face 分支**（同一 redteam 任务·两域各拆子节点·face 字段=r-hy/local 双值）·禁双任务书同工〔同工禁双树·D-27 v10 照〕）。
- **督办形**：双域链拍各守各域（CC2 宿主拍=本机·R 面拍=河源宿主级同形复制候）·断链判据双域独立·汇总读数=BOD 面。
- **收口形**：STE 双域各出读数卷→COS 验收销账（销账唯 COS 照·跨域收口单 COS 终销防双销）。

### A-2 · QA/DEPLOYMENT/ASSURANCE 段 CI/CD 承载面

- **现役 GitHub CI 位形实勘**：TMV `.github/workflows/`=README.md+build-tricade.yml（构建类·非测试门禁类）；TriCompany 零 workflow——**测试门禁 CI 现役零承载**（如实）。
- **承载位建议**：①GitHub Actions=正形位（push 触发·与在役通道同源）·**风险面=GitHub 网络不稳史**（443 断连族·CI 触发断=门盲）——宿主级拍（CC2 形已挂役）作备援拍面（CI 绿+拍绿双读数·单腿断不致门盲）；②DEPLOYMENT 段=现役 SDE 部署面（BOD-Chain-Watch/宿主 keeper 在役形照）·CI 只作 QA/ASSURANCE 门面。
- **归批建议（量级直觉）**：REDTEAM 联合=独立小批（跨域派工形 0.5-1 天+CI 门面 1-2 天·总 1.5-3 天）·批序=随 N3 后（链段驱动上移后段原语齐·外壳形先立）——候 COS 编排合流。

## §B · IPD 实例 ID 体系执行面

### B-1 · id 链与台账/树销账耦合形

- **现状**：ipd 实例 id=`ipd-state.json` project 字段（现役形 DEM-007-naming-rules·007 复建实测）；任务书 id 与树 id=**合一**（树协议一任务书一树·tree_id 即两者）。
- **三面挂账建议**：树 op 增 `ipd_instance_id` 元数据键（与 parent_charter 并列·指向 ipd-state project 值）——**台账行 schema 不扩**（现役 charter_ref/tree_ref 字段已承载任务书/树两面·ipd 实例 id 从树 op 投影可查——台账只读投影照 LS-04 边界·加字段=加写面违投影边界）。
- **销账耦合**：007 类 IPD 内嵌施工的树销账=节点全 done+COS 验收（现役形照）·ipd 实例 id 只是索引键不新增销账条件——段门收口与树收口两形并存（段门=IPD 内·树收口=树协议）·同一施工两账不双销（销账唯 COS 一主账·段门 receipt 作树销账 evidence 引）。

### B-2 · 回滑计数与催办锚耦合（对 2617 线回滑时点重置形对表）

- **对表**：2617=巡检 tick 行（非回滑语境·本席主卷 §三「催办锚回滑时点重置」形与 CEO 五点④同源）——回滑计数形：`ipd-journal` 增 `slide_count` 字段（每回滑+1·事件行含 slide_from/slide_to/令源锚）——**催办锚=journal 回滑事件时戳起算**（宿主拍在途链判据「最后落卷时距」自然承接·回滑即新落卷点·零新规则）。
- **树状态承接**（承主卷 §三）：回滑目标段节点回 in_progress·后继回 pending（evidence 注回滑锚）·同树禁双树。
- **量级直觉**：id 链耦合=树 op 一键+journal 一字段（0.5 天内·随 N2 契约条目批同窗）；回滑计数随回滑原语同批（N2）。

—— COO 小营（m-coo）·落款=本件 commit 时戳（%cI 代引）·写前现查 2026-12-08T20:36:03+08
