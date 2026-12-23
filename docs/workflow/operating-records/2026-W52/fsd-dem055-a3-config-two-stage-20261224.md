# FSD 分件毕报 · DEM-055 批 2 A3「吃新配置拆两段」（①keys 每轮现读+②轮界快照温档）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T21:07:00Z（时刻现查·+08=2026-12-24 05:07）
- author: FSD 小全（m-fsd）
- 状态: `APPROVED`（CTO 审形 2026-12-23T21:10:12Z +08=12-24 05:10:12·**批 2 七件收口**：A1/A2/A3/A4/A6/A7 六 APPROVED+A5 候定性不排——候合并窗总收口）

## 一、落码（TriRLC `938ed8e`·4 files +284/-2）

**①段 keys 每轮现读（增补十六 D2 形·确认+显式化）**：
- 实勘定谳：**keys 每轮现读现役已真**——agentLoop 每 loop 起 `createModelClient()`（loop.ts:319）读 process.env 现值，env 由 `onKeyCacheUpdated(applyKeyCacheToEnvironment)` 在 cache 刷新（15min stagger/refreshNow）时更新——A3① 落码=确认+测试锚+供给器显式化（非行为改）。
- `KeyCache` 增**非密 entries 摘要**（每 provider {model, updated_at, base_url, enabled}——D2 材料面·**api_key 永不进此面**·D-46）；fetch 落段并存（**keys 面零动零行为变更**）；可选字段=legacy tier2 档兼容（旧档无此面照载）。
- 新 `computeConfigVersion(cache)`：D2 材料规范化 JSON（stable stringify 键排序+rule_ids 排序）→sha256[:16]——材料={default_model, strategy.id, strategy.rule_ids, entries 非密面}；**local_config.version 为 TriModel 侧面 daemon 无此面（材料缺项照算·如实记）**。
- 供给器挂 A1 `configVersionProvider`（app.ts 装配段）——cache 刷新换引用→下轮界版本差→翻转（轮界内存比较非盘读·A1 卷 §三原形）。

**②段轮界快照（增补十七温档/十九席级叠加试点形）**：
- 新 `src/orchestration/seat-profile.ts`：`resolveSeatModelProfile(def, cache?)`——优先级链=席级显式 def.model>域默认 keyCache.defaultModel（温档）；wire=`inferWireProtocol`（地址推断）>`PROVIDER_BUILTIN_WIRE`（provider 缺省·试点缺省 openai 增补十八①）；keyRef=provider 引用名（D-46 值面零入）；**材料缺（cache 无/键缺/base_url 缺/未知 model）=不出 profile fail-closed 不猜**（A1 保护形语义一致）。
- resolver 挂 A1 `profileResolver`——轮界翻转时才调·轮内不现读（A1 结构保证）。
- **P3.2 读面对表（增补十六 D5）**：`/internal/v1/domain/model-config` 补 `domainVersion`；`/model-config/status` 补 `domainVersion`+`seats`（A1 会话表单向投影·每席 configVersion）+`drifted` 清单（席≠域版本——在途会话快照未翻转为正常 drifted 面·观测语义）。

## 二、自测（工单验收锚两枚+三性）

- 新 `test/a3-config-version.test.ts` **11/11**：
  - **①锚**：换 key 下轮生效——applyKeyCacheToEnvironment 换 cache→env 值翻新+未变字段不被清（覆盖语义·env 面=loop 起手现读源）。
  - **②锚**：轮界快照真源端到端——cache 变→版本差→下轮 profile 翻转新值·**在途会话不受影响**（store 不动断言）。
  - **三性**：稳定（同 cache 同哈希）/敏感（default_model/strategy/entries 任一变哈希变）/规范化（rule_ids·entries 键序无关）。
  - **D-46 实证**：api_key 轮换=哈希不变（密值零涉材料面·测试断言）。
  - resolver 面：映射表四族+未知不猜/席级显式优先/fail-closed 四形。
- 全量 **889/882/7 既有族逐名一致零新增**（偏移 11=A3 新测）；tsc RC=0；dist rebuild 完。

## 三、技术债务标记

1. **provider 内置缺省端点面不在 RLC 复制**：baseUrl 只从 cache 摘要面取，cache 无 base_url（provider 未显式配端点）=不出 profile——TriModel 各 provider 缺省端点导出面候 P2.5 外引擎窗补（届时 resolver 可出缺省端点 profile）。
2. **wire 席级显式字段未设**：SeatDefinition 无 wire 字段（增补十九 schema 预留位）——现役链=地址推断>provider 缺省；席级显式 wire 候 DEM-058（每席模型配置·待审）形。
3. **entries 摘要 fetch 落段未直测**（fetchConfigFromCardApi 未导出·网络面）——材料面消费由 computeConfigVersion 测试覆盖；真链路 pull 形候 daemon 实测窗（现役 pull 已跑域）。
4. **drifted 语义注记**：席 configVersion=A1 轮界快照值（在途会话落后于域=正常 drifted·非异常）——drifted 告警阈值语义候观测窗定（现役只透出清单不告警）。

## 四、批 2 收口注记

A3 毕=**批 2 七件全毕**（A1/A2/A4/A6/A7 APPROVED+A3 候审形+A5 候定性不排·任务书口径）——候窗件三（合并窗/tasks/submit 注记+cli-thc 薄执行层/P2.5）+QA-B/D 回修窗（准回修·随带包消费面 HTTP 验证+daemon: 观测 cb 退订）照录在单。

## 五、使用依据

增补十六 D2/D5（configVersion 材料/读面对表形）· 增补十七（温档轮界快照）· 增补十九 §三（席级叠加优先级链）· 增补十八①/二十（试点 openai·兜底另窗）· 批 2 工单 A3 段（两段定形+验收锚）· CTO A1 定形卷 §三（A3 依赖底座=A1 字段组+轮界机制）· 现役实锚（loop.ts:319 每 loop createModelClient/key-cache.ts applyKeyCacheToEnvironment/P3.2 端点形）

## 六、CTO 审形回填（小狄·2026-12-23T21:10:12Z +08=05:10:12）

**判定：APPROVE**（TriRLC `938ed8e` diff 直核+独立复测）——**批 2 七件收口**（A1/A2/A3/A4/A6/A7 六 APPROVED+A5 候定性不排照任务书口径）

- **两段形对表全过**：①段 keys 每轮现读显式化=现役已真实勘确认（loop.ts:319 每 loop createModelClient 读 env·onKeyCacheUpdated 刷新）+env 链测试锚（换 cache→env 变=换 key 下轮生效）——**方案 A 不还魂核**：keys 生效链每 loop 读 env=内存面单源（轮内 env 不变·结构恒定），版本检查=内存比较非盘读——与本席批 2 四裁语②逐字对上 ✓。②段轮界快照温档=resolveSeatModelProfile 挂 A1 profileResolver·轮界翻转才调轮内不现读 ✓。
- **computeConfigVersion 形核**：材料=D2 子集非密面（api_key 永不进材料·**D-46 实证例=api_key 轮换哈希不变**——好例）·双层键排序 stable stringify（同材料同哈希）·sha256[:16]·legacy 档兼容 ✓。
- **fail-closed 链核**：providerOfModel 未知不猜/材料缺（无 cache/无键/baseUrl 缺）=不出 profile（undefined）——与 A1 保护形语义一致 ✓；wire `?? 'openai'` 硬缺省=增补十八①试点形显式裁决（注释锚在·非烂兜底——兜底三律合规：显式裁决代码默认+D5 读面探针在）认。
- **D5 读面对表核**：model-config 端点扩 domainVersion+每席 configVersion 投影+drifted 清单（席≠域=drift·在途未翻转为正常 drifted 面——语义注释准确）✓。
- **独立复测**：单件 11/11 · tsc RC=0 · 全量 **889/882/7 既有族逐名零新增**（878+11 对账齐）。
- **小疵随合并窗（不阻塞）**：getKeyCache 声明两行被压一行（diff 格式痕迹·功能零碍）——合并窗顺手还原。
- **技术债四条认**：provider 缺省端点面候 P2.5 / wire 席级显式字段候 DEM-058 / entries 落段真链候实测窗 / drifted 告警语义候观测窗——窗口归属清楚。
- **批 2 收口注记**：七件全毕（六 APPROVED+A5 候定性不排）——**候合并窗总收口**（批 0 三件+编码修族+批 1 八件+批 2 七件攒批并合各仓 dev+dist 重建+窗后全量回归读数呈报——执刀归 FSD·窗后读数候本席复核）。P2.5 外引擎适配器/QA-B/D 回修候窗随合并窗后批次。
