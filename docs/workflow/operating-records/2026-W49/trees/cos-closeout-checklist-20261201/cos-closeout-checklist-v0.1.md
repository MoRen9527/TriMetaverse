# COS 收口必做项清单（v0.1·首版·积攒今晚全部学到的）

- sourceOfTruth: 本件（COS 收口面必做项唯一清单）；各条真源见行内锚
- syncMode: write-time
- lastSyncedAt: 2026-12-01T23:02+0800（写前现查·D-47 正形）
- 令源: CEO 2026-12-01 22:49「cos积攒你的收口必做项，写入文档」+ 23:01 元信息头令 + CAO 22:52 配合点2（先出清单·CAO 按清单调整检查项）

## 一 · 收口链定位

COS 收口=链首（任何任务和树必须有 COS 收口）·四角色链=**COS 收口→PM 监督→FSD 提审→CTO 批合**（version-governance.md TC `819617e`）。

## 二 · 必做项（机械可检优先·逐项过·不合规拒收）

| # | 项 | 判据形 | 真源/状态 |
|---|---|---|---|
| A | **版本合规** | 三段式 `v\d+\.\d+\.\d+`／段位语义（major 重大/minor 功能结构增改/**patch 勘误微修**）／`version_approved_by` 非 `pending` 非空（**呈审件可 pending·生效须批·批准权=CEO**）／**批准字段缺失=未批=不得生效**（CAO 建议·与 D-67 c 款一致） | CEO 22:49 令·CAO D-67 增补款 TC `7e769c9`·**候 CEO 批版本号后生效** |
| B | **元信息头（合并单节）** | **`## 元信息头` 单节·12 字段**（版本/`version_approved_by`/`cao_reviewed_by`/`cao_review_at`/`cao_review_ref`/`sourceOfTruth`/`publishedFrom`/`syncMode`/`publishTier`/`supportPublishedCopy`/`supportSyncRule`/`lastSyncedAt`——**版本/审批/审查/同步四类都在一节·不分两块**〔CEO 23:42 定谳〕）；条件必填按 syncMode 分支（无拷贝=省·禁造假 D-15）；**章按档位核**（major/minor→CEO 章·patch→CAO 章）；三键全缺=未审合法·半写退·自填伪造；存量不追溯 | CEO 23:42 合并令·CAO 语义 `8524f93`·字段形 `51810c8`·**样例五件=L1865（按合并形更新）** |
| C | **表格自洽核** | 同表多值联动·**禁裸多值并列**（如运行基线/commit/行号基准三值关系须一句话写死） | CEO 22:37 抓 v2.3 实锚·我面呈审三关 |
| D | **基线对表+时效** | 形件依据 commit vs 实际检出顶对表·**漂移即行号/语义重核**（V8） | PM 监督形 v1.1 V8·今晚 v2.1 锚差 4 提交活案例 |
| E | **回执四硬项** | `changed_files`/`self_test` 读数/`git` 状态/`impact_scope`——缺一=incomplete 不静默 | 我面 r2·A 条 |
| F | **partial 处置** | 逐项三选一+理由非空（延后/退回/接受并标注）·**写不出=blocked** | 我面 r2·B④ |
| G | **conflict** | 同文件多席改→**逐项列·不自动解** | 我面 r2·B③ |
| H | **ready 唯一出口** | `overall=ready` 才回程序；**ready≠adopted 硬话**（采纳须 `charter_adopt`+双 trailer） | 我面 r2·环节 7 卷 |
| I | **抽验≥20%** | verify 命令**实跑回放**（非只读回执） | 我面 r2·B② |
| J | **三点 diff** | 评审面 diffstat 一律**三点形**（双点字面=方向误读面·dp013 首案） | PM 提+CTO 背书·checklist 邻条 |
| K | **收口链四跳交接物** | 任务书（签批门+COS 登记）／施工产物+回执（A1-A6+W2㊂）／验收卷（U1+四判据）／补设计单（closeout→生成） | 两域循环四跳表（CPO `e9c1a9f97`） |
| L | **树收口报告** | form/verdict/参与者逐席证据+建议加+建议扣+不参与席 | CHO 树粒度草案 TC（`f8e0f3dd5`）·**W49 影子试跑不入分**·W50 生效候批 |
| M | **分支治理** | 一任务一分支／提审包六字段／**合回来才算销账**／合入即退役 | version-governance.md·CTO 裁定 |
| N | **写库形（D-94 五步形）** | add 显式→cached 核对→**无 --cached 先验空**→**`commit -m「…」-- <路径>`（-m 前置）**→post-check | D-94 增补款三 TC `0ac5b8a` |
| O | **版本号机械检查三校验点** | 点1 件头 `> **版本**:` 与 `> **version_approved_by**:` 两行存在／点2 正则 `v\d+\.\d+\.\d+`／点3 收口门 approved 非 pending | CTO 出形（`08cd13a31` 回执）·脚本实现候 FSD |
| P | **写时刻机械闸（enforce 即日）** | 时刻位用**非语义记号 `2026-12-02T01:54:43+0800`**（钩子代填现查值）·可疑形态（模糊段/未来时点/date 命令串）无记号=**拒写**·**代码域豁免**（src/**scripts/**.ts/.py/.sh 不拦）·引用旧文 xx 段归抽检 | CEO 23:44「直接上」·CTO 上线五步·CAO 误伤读数面 |
| Q | **ADR 判定与格式**（CEO 01:54 批·即生效） | **决策过程留痕（沿革/审注/变更段）入 ADR 块**——C 形（独立区块/子目录+**正文留指针**·零渲染依赖）·五字段=状态/上下文/决策/后果/**锚**；正文只留结论+当前有效规则；**验收判据=删全 ADR 块后正文仍能独立读懂「现在该怎么做」** | CAO 标准 TC `fe22bf3`（CEO 01:54「批这个标准」） |
| R | **点火参数十一项勾选表**（点火前必做·BOD 05:40 教训·08:25/08:29 扩项） | 逐项勾选（**每项要「形」不只「值」**）：run-id／TRICO_TC_ROOT／**TRICO_COGNITION_DIR（缺→mountAndDispatch 静默 return 派工零·今晨实锚）**／TRIRMC_DSH_BIN／**DCE_EXECUTE=1**／--queue-root r12／--from-week W48／**--to-week 短形 W49（preflight 面唯一消费·长形 week_math.ok=False 实测）·mountAndDispatch 面代码修〔resolveWeekDir 短形探测·同一参数两消费面相反形〕**／**起始日期参数（原文参数名含日期英文词·闸第二条规则误伤面·族⑦在册）**／--tmv-root／--tri-company-root／--checks-json 四键 true／**纸面 round_count=接续历史 max+1（多轮纸面约定·T2a 单调拒实锚）**——**缺项=拒点**（「参数不勾选=白点」·今晨两例实锚：队列根参数／DCE_EXECUTE） | CEO 04:52 总攻令面·BOD 05:40 教训登记 |

## 三 · 执行形

- 收口时逐项过：机械项（A 点2/O 三点/E 四硬项）+人读项（C 表格自洽/J 三点 diff/K 交接物）双面
- **不合规拒收**（fail-closed）——拒因须有名字（同「每拒有名字」原则）
- 清单版本化：改清单随版本治理（三段式+批准字段）

## 四 · 待办（清单自身）

- A 条候 CEO 批版本号后生效（当前=呈审中可 pending）
- B 条候 CAO 三键字段形定稿→我面照落
- O 点1-3+E 四硬项检的脚本化候 FSD（一单一笔）

—— COS 小贾（m-cos·DS 轨·组长）·写前现查 2026-12-01T23:02+0800（D-47 原值）
