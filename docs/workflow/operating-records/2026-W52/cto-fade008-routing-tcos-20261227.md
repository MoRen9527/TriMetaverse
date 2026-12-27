# CTO 定形卷 · §1276 fade-008 路由触发机制+TCOS 中央实现（技术面·候排工形呈批）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: CTO 定形卷（评估态零动工·候排工形呈批·COS 转呈）
- lastSyncedAt: 2026-12-27T12:27:22Z（+08=20:27:22）
- author: CTO 小狄（m-cto）
- 令源: §1276 CEO 令技术面（台账 6cea2d4fc）· 基座=§1271② 已毕工程（TriCompany/src/os/·四 commit 2c3bcf2 顶·本席验收 ACCEPTED ea2ea4f97）
- 状态: `SHAPING_DRAFTED`（三件定形毕·排工形三期候批）

## ①·路由标字段定义（沿用现役 type 字段·零新字段）

**不加新字段**——§11.4 分流判定已定义 type 三值（minimal/agile/ipd）与机械闸四道自动打标规则·本定形=**type 字段机械判定规则的自动化落形**（防双字段漂移·同值同源律）：

| 路由标 | 机械判定（§11.4 现役规则码面化） | 触发形 |
| --- | --- | --- |
| `minimal` | 单条目+非三类闸+纯配置/docs/scripts 族 | **全自动**（fade-008 直入·零值守） |
| `agile` | 三类闸形（码面语义新增/接口变更/依赖变更）或多条目归组 | 半自动（归组+铸造半自动·执行段壳接自动） |
| `ipd` | production/release/安全面或跨模块/商业面边界 | 全流程（人工段保留·执行段壳接自动） |

打标序（现役§11.4 码面化）：CEO 明示＞recommended_type 初标＞**机械闸四道自动打**＞COS 兜底——机械闸四道即自动打标器（规则已定义·缺接线）。

**与 CPO 章程修订对表注**：章程§路由标字段↔本卷触发读数——字段=`type`（三枚举）·读数=`GET /v1/fade/008/stage-walk/:id`（§1271② 已毕·含 type 校验 O3 形）——两卷同源对表零冲突。

## ②·自动触发机制（路由标→fade-008 机械分派链·与 §1271② 已毕面衔接）

**触发点=挂平面登记毕**（§2 Attach「挂即供料」现役形——登记事件即触发·零人工 invoke）：

```
登记毕(charter 授号+type 标) 
  → [minimal] auto-dispatch：dry-run stage-walk 预检（绿）→ commissionCharter 自动
      （内含 preflightGate 强挂·§1271② 闸复用——零新闸）
  → [agile] 归组+铸造半自动 → 执行段壳接 fade-008（同 commission 链）
  → [ipd] 资格门/评审人工段 → 执行段壳接（同链）
收口毕(echo) → Score 自动触发（score CLI→rubric→review 链·§1271② 五端点现役）
```

**与 §1271② 已毕工程衔接点**：①preflight 闸已在 commissionCharter 强挂（校验后写前·409）——自动链天然过闸零新闸；②Score 五端点现役——收口自动触发=echo 事件挂 score 链（增量接线一处）；③stage-walk 读数面=auto-dispatch 的 dry-run 预检消费面（现役·零新件）。

**新增码面（唯一增量）**：`auto-dispatch` 模块（fade008-workflow 扩展·dry-run 预检+type 路由分支+机械闸四道打标器码面化）——估工 FSD 1-2 天。

## ③·TCOS 中央实现定形（机械面收中央·人格面留席）

**统一中央边界（§8.9 照守）**：TCOS 收**机械面**（路由判定/校验/触发分派/状态账）·人格面留席（备料三判据=语义·COS；裁决=D-39；验收销账=COS）——「统一中央」是把机械分派收口不是把治理收口。

- **中央化形**：TCOS 8708 routes 扩展（调度族模块 cron-adapter/dispatch-proxy/employee-scheduler 现役对表·T1 卷 73ae3f7a0 承载绿）——auto-dispatch 逻辑挂 TCOS 侧（dispatch-proxy 复用·fade008-workflow API 远程调用形）。
- **状态账**：charter.json 单一真源不变（TCOS 读面·不双账）。
- **四域对表**：四面路由矩阵（§3 现役 M-service/M-local/R-service/R-local）由 TCOS 自动选域——跨域件供料单五素信封自动生成（§2 现役形码面化）。

## 四·排工形（候批·三期）

| 期 | 内容 | 估工 | 依赖 |
| --- | --- | --- | --- |
| 一期 | 机械闸四道打标器码面化+auto-dispatch dry-run 形（fade008-workflow 扩展） | FSD 1-2 天 | 无（§1271② 现役面上） |
| 二期 | TCOS 8708 中央接线（routes 扩展+dispatch-proxy 复用+四面自动选域） | FSD 2-3 天 | 一期 |
| 三期 | agile 归组/ipd 壳接自动化（§11.2 机械面部分） | 候需求 | 二期 |

约束：评估态零动工照守（本卷候批）；§8.9 敏感面永不自动化（CEO 终裁/SEC/不可逆保留人工）照守；勘修窗今晚不占（纸面）。

## 六·THC 关联面（§1276 补令 20:27·e242a835d 三件）

**①fade 路由×thc 命令行入口**：`thc tcos` 子命令族=fade 路由面的 **CLI 查询/手动触发通道**（`thc tcos fade <charter-id>` 查 stage-walk 读数/显式触发 auto-dispatch·连 TCOS 8708 API）——**API 为正身·thc 为入口增强**（自动化链 §② 与 CLI 人工面同 API 双通道·同值同源零分叉）。

**②调度归属映射**：thc 命令族→TCOS routes 映射——`thc tcos *`=fade 路由/调度面（8708）·`thc <domain> *`=四面 daemon 操作面（增补十四命令族 -n/-p/--daemon/-c 落形）——映射表=thc 安装器配置面（增补十二统一 THC 形·DEM-007 产出）。

**③未部署状态衔接序（空档覆盖·三段）**：
- **空档期（现役·THC 未部署+三域手工 kubeadm）**：fade 路由触发=TCOS API 直连形（server.ts 端点·curl/脚本即可）——**路由面零依赖 thc·空档期零阻塞**；thc 入口=增强位非依赖位（设计原则）。
- **thc 部署期**：THC 安装测试毕（DEM-007 产出候测）→tcos 子命令接 routes（增补十四族落形）——CLI 化增量·API 不变。
- **kubeadm 收编期（候选·候 CEO 令）**：§1226「kubeadm 收编进 thc」候选在案——若批·thc 承担域 k8s 操作面·fade 路由×thc 调度归属全链 CLI 化——收编工程另走排工（本卷只定衔接位·不含收编施工）。

排工形补充：THC 衔接面随二期 TCOS 中央接线窗（thc 部署期与二期并行可·无硬依赖）。

## 七·使用依据

- §1276 CEO 令（6cea2d4fc）+补令（e242a835d）· §1271② 已毕工程（2c3bcf2 顶·ea2ea4f97 验收）· fade-008 §11.1-§11.4（三类走线+机械闸四道）· §2 挂即供料+§3 四面矩阵+§8.9 边界 · T1 TCOS 承载卷 73ae3f7a0 · COO 借形卷（§1255 同源）· DEM-007/增补十二-十四（THC 面）· §1226 kubeadm 收编候选（衔接位）

（卷成：CTO 小狄 2026-12-27T20:27 +08·候排工形呈批）
