# DEM-055 增补十六「域管理进程 ↔ 14 席 TriModel 模型信息同步」· 四方意见汇合卷

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/dem055-amend16-four-party-model-sync-joint-opinion-20261222.md
- syncMode: 待审期意见汇合卷（池条附件位·D-116·批前零动工）
- lastSyncedAt: 2026-12-22T12:24:27Z（+08=20:24·date 现查原值）
- 组织: COS · 四方=CPO/COS/COO/CTO · 依据: CEO 2026-12-22 20:20 口谕（BOD 转办·DEM-055 增补十六 449b86132·BOD §1075）
- 四意见卷（同附件位）: COS 7093eff65／COO d471f2153／CPO c7489abe0／CTO 61d4f0688

## 〇 · 结论先行（四方一致）

**单一真源接 TriModel（唯一真源）；域管理进程（thc trirlc）= 本域配置读面/分发中介（非第二写面）；同步形 = 席每轮拉取（per-turn pull）+ 版本比对 + 轮界快照（CTO 提案）；生效语义分层（热/温/冷三档）；可观测=每席当前生效模型+配置版本+生效时点可读；变更排程归 COO。**
- 附加收益（已记入 055）：thc -n xx --daemon 下模型切换打到 daemon 内·下一轮丝滑切——**在此边界内成立**（不承诺任意时刻任意席热换默认模型）。

## 一 · 共识五条

1. **单一真源**：TriModel 配置层（模型/协议/端点/key/策略）为唯一真源；域 daemon 不做第二写面（本域配置读面/分发中介）；14 席=消费端；**不得两套配置真源**。
2. **同步形（CTO 提案）**：席每轮拉取 + 版本比对 + 轮界快照：
   - 每轮起手 `GET /internal/v1/domain/model-config?since=<ver>`（loopback + seat token）；同版本小响应；变→换快照→`createModelClient(partialConfig)`（TriModel index.ts:42 partial merge）；**轮内不变**（同轮不混两模型）。
   - 沿用现役 key-cache（tier1 卡面 pull→tier2 config-cache.json→15min stagger→24h）+ 补 `configVersion`（sha256 非密字段·不含 key）；域 daemon 不可达→上轮快照→env 兜底（tier3）；优先级 snapshot > env。
3. **字段三档（照增补四两段·四方同表）**：

| 档 | 字段 | 生效 |
|---|---|---|
| **热档**（每轮） | key／端点／协议／策略 | 下一轮现读即生效（增补四①不变） |
| **温档**（thc daemon 席） | 模型默认值 | 下一轮丝滑切（增补四②在 daemon 形的放宽·**候 CEO 定**·技术面意见可行·条件=轮界快照） |
| **冷档**（非 daemon 形 dsh 等） | 模型默认值 | 新会话生效（既有会话显式切） |
| 显式 model 覆写 | — | 该轮/该会话 |

   - 三域对照（COO）：TriRLC=温档｜TOS/TriRMC=冷档。配置三层（CPO）：全局（TriModel）／席级（DEM-058 席位卡）／会话级（钉模型）。
4. **可审计三性（COS 面要项·CTO 落法）**：
   - 可审计 = `config-journal {version, prevVersion, changedFields, source}` + 席 `config-applied` journal；
   - 可回滚 = 卡面 backups/rollback 现成；
   - 可探 = `GET …/model-config/status {domainVersion, seats:{seat:version}, drifted}`；
   - **D-46 值面零印**：journal 只字段名+版本·key 值零入日志零入卷。
5. **归口与排程**：技术裁决=CTO 面；变更排程=COO（常规窗公告+知会 CFO/COO+避让锚点拍（CFO 锚/周拍 23:50）｜应急即时照位面二翻先例｜**切换前核在途链**｜留痕+回滚口径）；每席配置 DEM-058 待审（不预裁·验收不互绑）；016 通道须原生支持 058 per-seat 字段（CPO）。

## 二 · 技术面细节（CTO 卷要点）

- 现状实锚：TriModel `readConfig()` 每次读 process.env（config.ts:65）· `createModelClient` 每次 readConfig（index.ts:42-45）· card v4 + local_config（trimmc-card.ts:148）· pull 载荷（config-cards.ts）· TriRLC key-cache.ts:446 `applyKeyCacheToEnvironment` 只作用域 daemon 自己 env→常驻席拿不到（spawn childEnv 快照 seat-sessions.ts:468）· chat-headless.ts:126 模型启动定死。
- 工作量 ≈0.5–1 人日（并入公共件）。
- 风险增量：R25 版本漂移·R26 双源残留（env 只 tier3 兜底）·R27 跨协议热切走 COO 排程核在途·R28 key 传输面（loopback+seat token）。

## 三 · 四方要点

- **COS（制度流转面）**：单一真源·两段三态逐字段·可审计三性（不选型）·变更归口 CTO + DEM-058 待审 + D-46 值面零印·风险（协议错配·热切历史兼容边界）。
- **COO（经营执行面）**：三档生效·三域对照·域管理进程=读面/监督面非第二写面·变更排程（常规窗/应急/核在途/留痕回滚）·风险候裁四条。
- **CPO（产品面）**：单一真源→域管理进程分发中介→席消费；生效语义分层为体验承诺；可观测=产品要求（每席 当前生效模型+配置版本+生效时点·可读）；与 DEM-058 关系；配置三层。
- **CTO（技术面）**：per-turn pull + 版本比对 + 轮界快照；三性落法；字段三档；工作量 0.5–1 人日；风险 R25–R28；候确认 3 点。

## 四 · 候确认（四方提案·供 CEO 阅/裁）

1. **温档放宽**（thc daemon 形下模型默认值下一轮生效）：COO/CTO 同提，**候 CEO 定**（技术面：可行·条件=轮界快照）。
2. **接口命名**：`GET /internal/v1/domain/model-config`（·`/status`）等（CTO 提案）。
3. **协议维入载**：卡 local_config.items 或 TriModel pull 载荷补字段（小改候窗·CTO 提案）。
4. COO 风险候裁点四条照卷。

## 五 · 卷链

- 增补十六 449b86132（BOD §1075 3b3ee3368）；台账 cf727b15c → 7093eff65
- COS `cos-dem055-amend16-model-info-sync-opinion-20261222.md`（7093eff65）
- COO `coo-dem055-amend16-trimodel-config-sync-opinion-20261222.md`（d471f2153）
- CPO `cpo-dem055-amend16-model-info-sync-opinion-20261222.md`（c7489abe0）
- CTO `cto-dem055-amend16-model-info-sync-tech-opinion-20261222.md`（61d4f0688·104 行）

## 六 · 状态

待审期意见汇合卷（D-116 批前零动工）· 呈 BOD 承录转呈 CEO 阅。
