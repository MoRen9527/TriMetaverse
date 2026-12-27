# CTO 定形卷 · §1271② minimal 包 fade-008 规范化先行（范围勘定+任务书草案）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 定形卷（任务书草案形·D-116 线候 COS/COO 联署→排工 COO→毕后 CEO 批 DEM-060）
- lastSyncedAt: 2026-12-27T09:29:00Z 前现查（写前现查 09:28:26Z 段·front-matter 值随 commit）
- author: CTO 小狄（m-cto·主笔）
- 令源: §1271② CEO 令原文「先把 IPD 中 minimal 包的 fade-008 修成规范的 fade」（台账 2831be8c0）· 基线=十段矩阵卷 c431b264a（R 面 10/10 参照轨）· fade-008 §12.1 段序表
- 状态: `SHAPING_DRAFTED`（范围勘定毕·任务分解一期二期·候联署）

## 一·范围勘定（两说分层不对立·一体工程分两期）

令文「IPD 中 minimal 包的 fade-008 修成规范的 fade」——COS 提两说（M 面 8/10 缺段 vs IPD-minimal 6/10 子集）。**勘定：两说分层不对立**——M 面缺段（评分面+preflight CLI 闸）是「规范 fade」的底座构件·IPD-minimal 跑在其上·底座不补则子集补齐无根。**勘定范围=一体工程分两期**：

- **一期=M 面底座缺段补齐**（8/10→10/10）：段 1 preflight 独立 CLI 闸+段 7-8 评分面 minimal 级——R 面 10/10 为参照轨（fade-001 实现正身照搬形）。
- **二期=IPD-minimal 子集规范化**（6/10→10/10 对位）：minimal 走线接十段段序（§11.1 minimal=直接走 fade-008·补十段对接与 charter 状态机对表）。

## 二·任务分解（tree 形·候联署后 COO 拆派）

| 树 | 件 | 参照轨 | 验收锚 |
| --- | --- | --- | --- |
| T1 | preflight CLI 闸（M 面）·补段 1 缺口 | R 面 preflight.py（六类断言·rc=3 双址告警形照搬） | 拦截实测一例（该不该跑断言触发→rc=3→双址告警达） |
| T2 | Score CLI minimal 级（段 7） | fade-001 score_cli（S1-S7 确定性检查·M 面落形简版） | 试点任务书一例跑分输出 score JSON |
| T3 | Score Skill minimal 级（段 8） | fade-001 score_rubric（评分卷落形·智能审核轨） | rubric 评分一例+复核链通 |
| T4 | IPD-minimal 段序接线（二期） | §12.1 段序表+§11.1 minimal 走线 | minimal 任务书十段逐段对接读数（charter 状态机对表） |
| T5 | 合验（十段矩阵复测） | 十段矩阵卷 c431b264a 基线 | M 面 8/10→10/10·IPD-minimal 6/10→10/10（规范形读数复测卷） |

依赖：T2/T3 依赖 T1（先有闸后有分——评分输入需 preflight 过件）·T4 依赖 T2/T3（接十段需段齐）·T5 收口全链。

## 三·门禁与约束

- **开工门**=本定形卷转任务书 COS/COO 联署（D-116）→排工 COO（拆树·与勘修窗/R 线错窗先到先开）。
- **毕后链**：施工毕验收（本席验收门）→CEO 批 DEM-060（③挂起候此）。
- 约束：评分面 minimal 级**不重构 fade-001 评分轨**（参照照搬·M 面落形）·敏感面永不自动化边界照守（§8.9）·type 候定建议=**type=ipd·路径 IPD-minimal 规范化**（工程本体=fade-008 治理闭环件补齐·非业务面新功能——按 §11.4 机械闸四道①「码面语义新增」归 agile/agile 形亦可·终裁候 COS 打标兜底+CTO 闸复核本席倾向 ipd 形〔治理基建工程·锚深要求高〕）。
- 资源：FSD 施工+STE 测试窗+CTO 验收门·零预算·勘修窗今晚不占（施工候排工窗）。

## 四·与既有线关系

- 与 §1255 供料卷（4fa93a67f 双实现对照）衔接：本工程=M 面「纸面+散件」→「程序化十段」的补齐实施——对照卷即本卷基线。
- 与 DEM-027 关系：DEM-027（fade-008 标准化实现候选需求）与本工程同向——**建议并线**（DEM-027 的 node-status.jsonl/状态机缺口在本工程 T1-T3 中一并落形·候 COS 分诊并线裁定）。
- 与 §1255 CEO 三问/周日会关联：本工程即 CEO「fade 再规范化」关切（§1255①落地度=M 面纸面+散件）的实施承接。

## 五·使用依据

- §1271② CEO 令原文（2831be8c0）· 十段矩阵卷 c431b264a（§B① 三列基线）· fade-008 §12.1 段序表+§11.1 三类走线+§11.4 机械闸四道 · fade-001 升档史实（W35·Score 双段立法+preflight 实证）· DEM-027 需求详情（并线候选）· §1255 供料卷 4fa93a67f

（卷成：CTO 小狄 2026-12-27T17:29 +08·候联署·评估态零动工照守）
