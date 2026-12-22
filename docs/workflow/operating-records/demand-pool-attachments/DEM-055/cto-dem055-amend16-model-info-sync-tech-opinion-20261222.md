# CTO 面意见卷 · DEM-055 增补十六：域管理进程 ↔ 14 席 TriModel 模型信息同步（技术面）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/cto-dem055-amend16-model-info-sync-tech-opinion-20261222.md
- syncMode: 待审期意见卷（池条附件位·D-116·批前零动工）；CTO 技术面
- lastSyncedAt: 2026-12-22T12:23:36Z（+08=20:23·date 现查原值）
- 依据: CEO 2026-12-22 20:20 口谕（增补十六 449b86132·BOD §1075 3b3ee3368）：「thc trirlc 启用的域管理进程 与 14 席 thc -n xx --daemon 之间，怎么同步 TriModel 那里的模型信息（模型/协议/端点/key/策略等）？」；COS 流转征询
- 域界: 技术面（同步机制·接口形·与 seat contract/增补四 per-turn config 关系）
- 同批他席卷: COS 卷（cos-dem055-amend16-model-info-sync-opinion-20261222.md）· COO 卷（coo-dem055-amend16-trimodel-config-sync-opinion-20261222.md）
- 前置: 增补四（吃新配置两段）· 增补二（每回合现读配置）· 增补十二/十三/十四/十五 · 合流 v3 5f8e45e20（批暂缓）· CTO v1 §五（seat token/SendMessage）· v2 §4.2（per-turn config read 条款）· DEM-058（每席模型配置·待审）
- 确认状态: **CEO 2026-12-22 20:35 口谕「确认」（增补十七 708a8155f·BOD §1078）**——增补十六 四方汇合卷 §四 候确认 4 点全确认（本卷 §八）

## 〇 · 结论先行（三句）

1. **单一真源不变**：TriModel 配置层（卡 v4 `provider_entries` + 规则/策略 + `policy` + `TRIMODEL_*` env）为唯一真源；**域 daemon 不做第二写面**——它是「本域配置读面」：沿用现役 key-cache（LG-058 N3·tier1 卡面 pull → tier2 config-cache.json → 15min stagger → 24h 过期）已拉回的 `{keys, defaultModel, strategy}`，补一个 **configVersion** 暴露。
2. **同步形 = 席每轮拉取（per-turn pull）+ 版本比对 + 轮界快照**：席位每轮起手（agentLoop 处）调域 daemon `GET /internal/v1/domain/model-config?since=<version>`；version 同→用本地快照；变→换新快照并 `createModelClient(partialConfig)`；**轮内不变（turn-boundary snapshot）**——不可能同轮混用两模型。
3. **字段三档**（照 COS 2.2 要的三态表）：key / 端点 / 协议 / 策略 = **热档·每轮生效**；模型默认值（thc daemon 席形）= **温档·下一轮生效**（「一进程=一会话=一 daemon」把增补四②放宽到轮界）；非 daemon 形（dsh acp / dsh headless）= 照旧冷档（新会话生效）。显式切 = 请求级 `model` 覆写（仅该轮/该会话·不改默认）。

## 一 · 问题与现状实锚（as-is·2026-12-22 实查）

- 问题（照 CEO 原话）：`thc trirlc` 域管理进程（8711）↔ 14 席 `thc -n <seat> --daemon` 之间怎么同步 TriModel 的模型信息（模型/协议/端点/key/策略等）。
- **TriModel 配置读法**：`readConfig()` 每次调用读 `process.env`（src/config.ts:65）· `createModelClient(config?)` 每次调 `readConfig()` 再 merge partial（src/index.ts:42-45）→ **进程内可每轮新读**；但**进程间 env 是启动快照**（TriRLC spawnSeat childEnv 遗传 `{...process.env}`·seat-sessions.ts:468）→ 常驻席进程拿不到域 daemon 后来改的 env。
- **TriModel 配置真源**：`trimmc-card.json` schema v4（provider_entries 逐条目加密 key + base_url + model·model_sets·rules time/default/quota·strategies·active_strategy_id·default_model）；`policy.ts` 窗口策略；`config.ts` 的 `TRIMODEL_*` env（含 `TRIMODEL_<PROVIDER>_PROTOCOL` 显式协议键·中期协议路由显式化 1c261790b）。
- **TriModel 配置面 server（127.0.0.1:3333·src/server.ts:21）**：`/v1/models` · `/v1/config/keys` · `/v1/config/policy` · `/v1/config/cards/{face}?view=pull`（daemon 受控载荷：`default_model`（评估序投影）·`entries{provider,model,api_key,enabled,updated_at,base_url}`·`strategy{id,name,rule_ids}`·`local_config{version,updated_at,items}`·`refresh_interval_s`）· backups/rollback。
- **TriRLC key-cache（src/config/key-cache.ts·LG-058 N3 泛化）**：tier1 卡面 pull → tier2 config-cache.json（本机重加密落盘）→ tier3 env 兜底；15min stagger 刷新 + 24h 过期；`applyKeyCacheToEnvironment()`（:446）写回**域 daemon 自己的** process.env（含 `TRIMODEL_DEFAULT_MODEL`）——**这是域 daemon 进程内能力，不传给独立席进程**。
- **席侧**：`chat-headless.ts:126` `model = opts.model ?? process.env.TRIMODEL_DEFAULT_MODEL ?? undefined`——启动时读 env 定死（常驻席 = 快照）。
- **增补十六附加收益**：`thc -n xx --daemon` 形下模型切换直接打到 daemon 内（一进程=一会话=一 daemon）→ 下一轮丝滑切模型。

## 二 · 裁定：同步机制（域 daemon=读面 · 席每轮拉）

### 2.1 结构一句话

TriModel 配置面（真源）→ 域 daemon key-cache（本机缓存/读面·现役件）→ `GET /internal/v1/domain/model-config`（新·loopback + seat token）→ 席 per-turn resolver（agentLoop 起手）→ `createModelClient(partialConfig)`。
**不新设配置中心·不双写·不新建 push 通道**（notify/seat-wake 不做配置载体·可留作冷档提示可选）。

### 2.2 域 daemon 侧（读面·5 件）

- **D1 缓存沿用现役 key-cache（不新造）**：tier1 pull / tier2 config-cache.json / 15min stagger 刷新 / 24h 过期 / `refreshNow()` 手动立刻拉（现成函数面）。
- **D2 configVersion**：`sha256(规范化 JSON(非密字段))[:16]`——材料 = `{default_model, strategy.id, strategy.rule_ids, entries: 每 provider → {model, updated_at, base_url, enabled}, local_config.version}`；**不含 api_key 值**（哈希不涉密值·D-46）。
- **D3 新读端点** `GET /internal/v1/domain/model-config?since=<version>`：
  - 版本同 → `{version, unchanged: true}`（小响应）；
  - 版本变 → `{version, unchanged:false, changedAt, effectiveModel, defaultModelSource, protocol, endpoints, keys, strategy, policySummary, refreshIntervalS}`；
  - 鉴权：loopback-only + seat token（v1 §5.3）；**值面纪律 D-46**：key 只过响应体（传输面）·**不写 journal·不打印·不入卷**；日志只记 version 与字段名。
- **D4 变更留痕**：域 daemon `config-journal.jsonl`：`{ts, version, prevVersion, changedFields[], source:'card-pull'|'manual-refresh', actor}`——只列字段名与版本·不含值。
- **D5 一致性可探**：`GET /internal/v1/domain/model-config/status` → `{domainVersion, seats:{<seat>: configVersion}, drifted:[...]}`；seat hello/心跳带 `configVersion`（seat contract 增可选字段）→ `GET /internal/v1/seats` 可见。

### 2.3 席侧（per-turn resolver·3 件）

- **S1 每轮起手拉**：agentLoop 起手 → `GET /internal/v1/domain/model-config?since=<lastVersion>`（超时 1–2s 级·失败→用上轮内存快照·**不阻塞轮次**；域 daemon 不可达→快照 → 再不可得→env 兜底 tier3·照现役降级梯）。
- **S2 轮界快照**：每轮只解析一次，整轮（含多轮 tool-use 内部 turn）用同一快照——**同轮内不得混用两模型**（COO 2.6② 的技术保证）。
- **S3 显式切**：deliver 信封/席指令带 `model` → 该轮/该会话强制用指定 model（不改默认·回执落回默认）；**per-seat override（DEM-058 的 seats-rlocal.json model/protocol/baseUrl 字段）同轴·候审不预裁**。

### 2.4 传给 createModelClient 的形（现成口子）

- `createModelClient(config?: Partial<TriModelConfig>)`（TriModel src/index.ts:42）已支持 partial config merge → 席每轮把 snapshot 映射为 Partial<TriModelConfig>（defaultModel / 各 provider 的 apiKey/baseUrl / 各 protocol 字段 / fallbackModel 等）传入即可；不新增引擎接口。
- `resolveFallbackModel`（card.fallback_model → env → 默认）语义照旧，snapshot 一并带 fallbackModel。

## 三 · 字段三档表（照 COS 2.2 要求逐字段）

| 字段 | 热档·每轮生效 | 温档·thc 席下一轮 | 冷档·非 daemon 新会话 | 说明（数据面） |
|---|---|---|---|---|
| provider key（各 provider api_key） | ✓ | — | — | 来自 pull entries（见 §一） |
| 端点 base_url | ✓ | — | — | entries.base_url |
| 协议（TRIMODEL_*_PROTOCOL 显式键） | ✓ | — | — | **现役 pull 载荷未含协议**→ 试点首期按启动 env；入同步面走 `local_config.items`（现成字段）或 TriModel pull 载荷补字段（小改·候窗·§七-3） |
| 策略（policy 窗口 / 规则 / strategy 摘要） | ✓ | — | — | default_model 为评估序投影（窗口命中→卡 default_model→env） |
| 模型默认值（default_model / 窗口命中模型） | — | ✓ | ✓ | thc daemon 席=下一轮（增补四② 在 daemon 形放宽）；非 daemon 形照旧（新会话 + 显式切） |
| 显式 model 覆写（deliver 信封带） | ✓（该轮/该会话） | — | — | 不改默认·回执落回默认 |

- **增补四② 放宽**：「模型默认值只对新会话生效」在 thc daemon 席形下 = 下一轮生效（温档）——技术面可行·条件=轮界快照；**政策面候 CEO 定**（COO 卷 2.6 候裁点同轴）。

## 四 · 与 seat contract / 增补四 per-turn config 的关系

- seat contract 三帧不变（hello / 投递帧 / 结果帧）；**增补可选字段**：hello 与心跳 + `configVersion`（字符串）· capabilities 增 `configRead:true`；投递帧不改。
- **「per-turn config read」条款落形**（v2 §4.2 件2·自方案 A 提取）= S1 + S2：每轮起手向域读面拉版本快照，传 `createModelClient(partial)`；**不**改域 daemon 进程 env 形（applyKeyCacheToEnvironment 照旧只作用域 daemon 自身·不为席用）。
- 引擎中立：本轮只落 thc 形（TriRLC）；dsh acp（TOS）/ dsh headless（TriRMC）照现形不动；未来 dsh 席同用该 loopback 读面（契约不变）。
- 与附加收益（增补十六）的关系：温档 = 「下一轮丝滑切模型」的技术落地；轮界快照确保轮内不混。

## 五 · 审计 / 回滚 / 可探（对 COS 2.3 三性）

- **可审计**：域 daemon config-journal（version/prevVersion/changedFields/source）+ 席侧 config-applied journal `{seat, ts, turn, prevVersion→version}`；谁改=TriModel 面配置写（上游 face event/ledger 已记）· 域 daemon 记 pull 结果。
- **可回滚**：TriModel 卡面 backups/rollback 现成（`POST /v1/config/cards/{face}/rollback`）→ 回滚→拉取→新 version→席下一轮拿；亦可用 config-cache 上一版。
- **可探**：`.../model-config/status` 探针（domain version vs seats versions·drifted 清单）；`/internal/v1/metrics/domain` 可加 `configVersion` 一字段（候七）。
- **D-46**：值面（key）零出卷零入日志——journal 只列字段名+版本；configVersion 哈希不含 key 值。

## 六 · 工作量与风险（R25–R28）

- **工作量**：域 daemon model-config 端点 + version + status + 席 resolver + hello/heartbeat 字段 ≈ **0.5–1 人日**（并入公共件）；协议维入载（pull 载荷无 protocol → 走 local_config items 或 TriModel 小改）≈0.5 人日候选。
- **R25 席与域版本漂移** → status 探针 + drifted 告警（心跳带 version）。
- **R26 双源残留**：席若照旧读进程 env 的 `TRIMODEL_DEFAULT_MODEL`（chat-headless.ts:126）会与 snapshot 冲突 → 试点：per-turn resolver 生效时优先级 snapshot > env（env 仅 tier3 兜底）。
- **R27 跨协议/模型热切的历史兼容**（12-21 DS 兼容面拒 tool_calls 实锚）→ 轮界快照只保同轮一致；跨协议切换须走 COO 排程核在途（经营面口径·COO 2.4）。
- **R28 key 传输面**：loopback + seat token 鉴权；日志零值（D-46）；configVersion 哈希不涉密值。

## 七 · 候四方/CEO 确认（技术面提案·非新裁点）

1. 接口命名：`GET /internal/v1/domain/model-config` · `.../status`（loopback + seat token）。
2. 温档放宽（增补四② 在 thc 席形）候 CEO 定——技术面意见：可行·条件=轮界快照。
3. 协议维入同步面的载契：走卡面 `local_config.items`（现成字段）或 TriModel pull 载荷加 protocol 字段（小改·候窗）。

> 以上 3 点已于 2026-12-22 20:35 经 CEO「确认」（增补十七 708a8155f）——见 §八。

## 八 · CEO 确认记录（增补十七 708a8155f·2026-12-22T12:36:35Z 现查落记）

- CEO 2026-12-22 20:35 口谕「确认」（增补十七 708a8155f·BOD §1078·转 COS ef81030c）——增补十六 四方意见汇合卷 §四 候确认 4 点全确认，本卷逐点落定：
  1. **温档放宽**（thc daemon 席模型默认值下一轮丝滑切·条件=轮界快照）→ 确认：§三 表「模型默认值·温档」生效·条件照 §2.3 S2（轮界快照·同轮不混两模型）。
  2. **接口命名** `GET /internal/v1/domain/model-config`（+`/status`）→ **定谳**·照 §2.2 D3/D5。
  3. **协议维入载**（卡 `local_config.items` 或 TriModel pull 载荷补字段·小改候窗）→ 确认·照 §七-3。
  4. COO 风险候裁点四条照卷（双源硬约束 / 温档轮界 / 常规窗避让锚点候 CFO 锚形 / 增补四② 放宽照确认）。
- 状态：本卷技术面提案（§二~§六）经 CEO 确认定形为「已确认口径」；**D-116 批前零动工不变**——批后试点实施窗按此落码。

## 使用依据

- CEO 2026-12-22 20:20 口谕 增补十六 449b86132（BOD §1075 3b3ee3368）
- COS 卷 cos-dem055-amend16-model-info-sync-opinion-20261222.md · COO 卷 coo-dem055-amend16-trimodel-config-sync-opinion-20261222.md
- TriModel 实锚：src/config.ts:65（readConfig）· src/index.ts:42-45（createModelClient→readConfig）· src/trimmc-card.ts:148（local_config）· src/policy.ts（窗口策略）· src/api/config-cards.ts（view=pull 载荷）· src/api/keys.ts（keys 读面）· src/server.ts:21（3333）
- TriRLC 实锚：src/config/key-cache.ts（LG-058 N3·tier1 pull/15min stagger/24h/tier2 config-cache.json/applyKeyCacheToEnvironment:446）· src/cli/chat-headless.ts:126 · src/orchestration/seat-sessions.ts:468（childEnv 遗传）
- TriCompany 实锚：packages/agent-core/src/loop.ts:319（agentLoop 起手 createModelClient()）
- 增补四（吃新配置两段）· 增补二（每回合现读配置）· DEM-058（每席模型配置·待审）· 增补十六附加收益 · 合流 v3 · CTO v1 §5.3（seat token）· v2 §4.2（per-turn config read 条款）· 口径卷 a5fd6a380 + r1
