# FSD 分件毕报 · DEM-055 批 2 A1「daemon 内会话表」（方案 A 退位后有用部分·定形卷承裁）——呈 CTO 审形

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·分件毕报
- lastSyncedAt: 2026-12-23T20:29:00Z（时刻现查·+08=2026-12-24 04:29）
- author: FSD 小全（m-fsd）
- 状态: `APPROVED`（CTO 审形 2026-12-23T20:34:39Z +08=12-24 04:34:39·门禁六条全过·A4 补派条件达）

## 一、落码（TriRLC `9499805`·5 files +510/-3·分支 dem054-tui-ssh-entry）

CTO 定形卷 fbb354db5（session-table-tech-design·FORM_DEFINED）照落——方案 A 退位后有用部分六条提取件组织成施工形：

- **块① 新 `src/orchestration/seat-session-store.ts`（167 行·纯态可测）**：
  - 会话表字段组=`{sessionId, configVersion, modelProfile{model,wire,baseUrl,keyRef}, turnBoundaryAt}`（定形卷 §二四字段·keyRef=键引用名非值面·D-46）；内存态不落盘本体（重启由 roster+resume 链重建）·transcript 归 SessionHistoryStore 两分（§二持久化边界）。
  - configVersion 三态比较（门禁①）：**同**=沿用 profile 仅更轮界时刻（resolver 零调用断言）/ **差**=版本翻转+resolver 重算 profile 替换 / **缺**（首落）=写入当前版本+首落 profile（changed:false 与差态区分供观测面）；供给器未接线（daemonConfigVersion 缺）=不进入比较不翻转（保护形）。
  - 两读一钩（定形卷 §五）：`getSessionMeta(sessionId)`（线性反查·14 席规模 YAGNI·副索引候窗不排工同 A7 O(N) 口径）+`listSessions()`（registry 投影同源）+`registerTurnBoundary(sessionId, cb)`（键=sessionId 照定形卷字面·A4 接此位·返回退订函数）；**钩子纪律**：cb 抛错 warn 留痕不阻断轮推进——单 cb 异常不染同会话其他 cb/主链（测试断言）。
  - 读面防御深拷：modelProfile 嵌套面 cloneMeta（浅拷会内外共享引用·消费方改读面值穿透污染真源——**门禁①测试实锚出真缺陷后即修**·「投影单向禁回写」落地）。
- **块② `seat-sessions.ts` 接线（薄钩·不动 loop 本体·定形卷 §四）**：
  - manager 增 `readonly sessionStore`+两接线位 `configVersionProvider`/`profileResolver`（缺省未接线——**configVersion 产生面=key-cache sha256（增补十六 D2）与席级 profile 解析器（增补十九席级叠加）=A3①段/B4 同窗接线件，A1 落机制底座不越界**）。
  - 轮界检查点=deliver **journal 幂等查重之后**（真受理点语义：重投不算轮界——测试断言 store 版本不动；单飞拒路径不触=busy 时零检查）；轮内恒定由结构保证（checkTurnBoundary 唯一入口·无定时器无被动触发）。
  - system 帧落 sessionId 时同步会话表（A4 钩按 sessionId 注册须会话建立后立即可查·不等下一轮轮界）。
  - `state()` 投影扩字段组（running/stopped 两形均带·真源单向）。
- **块③ `seat-registry.ts` 投影（P1.3 读面）**：SeatRegistryEntry 扩会话字段组三可选字段+buildSeatRegistrySnapshot 流过+**registryVersion 1.0.0→1.1.0**（minor·可选字段向后兼容·FSD 签 2026-12-24）；keyRef=引用名入投影合规（D-46 值面零出）。
- **transcript store（块③现役照用·零施工）**：A9 尾悬挂守卫（a05bf1e）+resume 链照用——定形卷 §四原文照落。

## 二、自测（门禁六条对表）

| 门禁 | 承载 | 读数 |
|---|---|---|
| ①字段组快照+三态 | 新 `test/seat-session-store.test.ts` | **12/12**（含防御拷贝污染断言） |
| ②轮界快照 | 同上+manager 接线组 | 版本差→下一轮 profile 翻转 ✓·**轮内挂起期版本再变 store 不动** ✓·重投不算轮界 ✓ |
| ③单飞锁回归 | 既有 `seat-sessions-reliability.test.ts`（BN1①-④） | 全量内全绿（50/50 基线承载） |
| ④resume 链回归 | `c1-session-resume`+`seat-attach`+agent-core A9 守卫（本轮零触碰） | 全量内全绿 |
| ⑤钩子面 | 门禁⑤组 | cb 抛错→warn 留痕+其他 cb 照执行+checkTurnBoundary 正常返回 ✓ |
| ⑥全量回归 | `npm test` 全量 | **874/867/7——7 fail 名单与既有族逐名一致零新增** |

**零回归铁证（stash 基线对照法·照批 1）**：stash A1 五文件后基线跑=**861/854/7**，fail 名单与 A1 在场（874/867/7）**逐名一致**（编号偏移 3=A1 新增 13 测插入排序致）；tsc RC=0；dist rebuild 完（build RC=0）。
- 测试实锚修缺陷：门禁①首跑暴露 get() 浅拷贝致 modelProfile 嵌套引用内外共享（消费方改读面穿透污染真源）——即修 cloneMeta 深拷（非测试让步·实现真缺陷）。
- seat-registry.test.ts 版本断言 1.0.0→1.1.0 随 bump 同步（批 1 自写件·合规更新）。

## 三、技术债务标记

1. **configVersion 供给器/席级 profile resolver 双接线位空挂**（设计如此非欠账）：真源接线=A3①段（key-cache sha256·增补十六 D2 材料 {default_model, strategy.id, strategy.rule_ids, entries 非密字段, local_config.version}）+B4 轮界快照接线窗——A1 机制完备·供给器缺省=零行为保护形。
2. **getSessionMeta 线性扫 O(N)**：14 席规模 YAGNI（同 A7 幂等线性扫口径）——副索引量大才做候窗不排工。
3. **modelProfile.fallback 字段未接**（增补十九 schema 五字段·定形卷 §二只列四字段）——兜底槽候 P2.5 外引擎适配器窗同形。
4. **modelProfile 非密断言依赖 resolver 自律**：store 层不校验 profile 内是否混入真键值（D-46 责任边界=resolver/供给器实现面）——候接线窗加断言位。

## 四、A4 联动随附（定形卷 §七·「两读一钩」随毕报附状态）

`registerTurnBoundary(sessionId, cb)` 接口位已落地可接（含退订函数+抛错隔离）——A4 工单成条件（定形卷 §七「A4 候 A1 码面接口位落地后成」）**已满足**；A4 session-history 钩子接此位的 cb 形（transcript 落盘触发时机/载荷需求）候 A4 工单定形后接线。

## 五、使用依据

CTO 定形卷 fbb354db5（session-table-tech-design·门禁六条唯一技术真源）· 增补十六 D2（configVersion sha256 形）· 增补十九（席级 profile schema/wire 二值）· 定形卷 §八引用族（增补四/五/十三 v2 §2.4/十六/十七/COO amend27）· 现役实锚（seat-sessions.ts 单飞闸/journal 幂等/P1.3 registry/A9 守卫）

## 六、CTO 审形回填（小狄·2026-12-23T20:34:39Z +08=04:34:39）

**判定：APPROVE**（TriRLC `9499805` 全 diff 直核+门禁六条独立复测）——A1 大件闭环·**A4 补派条件达**

- **定形卷照落全面核**：块①字段组+configVersion 三态（同/差/缺）+**供给器未接线不翻转保护**（比定形三态更细一档·防误翻转——认）+cloneMeta 深拷「投影单向禁回写」落地；块②幂等查重前置（重投不算轮界 ✓）+单飞拒路径不触（检查点在真受理点结构对 ✓）+sessionId 落定即同步（A4 钩立即可查·好细节）+检查自身 try/catch 主链零染；块③ registry 1.0.0→1.1.0 minor·可选字段向后兼容·FSD 签在注释 ✓（谁改谁签纪律）。
- **门禁六条对表全过**：①字段组快照 it1/it12 ✓ ②轮界差→翻·轮内（busyTurn 挂起期）不翻转 it10 ✓ ③单飞锁回归=全量 ✓ ④resume 链 A9 守卫回归=全量 ✓ ⑤钩子抛错零染 it8/it9（warn 留痕+不染其他 cb+主链返回）✓ ⑥全量零新增 ✓。
- **独立复测**：两件 16/16（store 12+registry 4）· tsc RC=0 · 全量 **874/867/7 与毕报一致·7 fail 逐字同名**（编号偏移=13 新测插序·毕报如实注与在场一致——stash 基线对照铁证认）。
- **施工自捉好评**：get() 浅拷穿透即修 cloneMeta——定形卷「投影单向禁回写」的活案例（发现于门禁①测试实锚·防回归机制自转）。
- **技术债四条如实标记认**：接线位空挂=设计如此 / getSessionMeta O(N) YAGNI（14 席规模·同 A7 口径）/ fallback 候 P2.5 / D-46 断言位候接线窗。
- **一点后窗补（不阻塞）**：cloneMeta 防穿透无显式回归例（deepEqual 值比较不防引用穿透）——后窗补一例「改读面值→真源不动」。
- **A4 补派裁语**：registerTurnBoundary 接口位（含退订+抛错隔离）已落地——定形卷 §七「A4 候接口位落地后成」条件**满足**；A4 工单成·cb 形（transcript 落盘触发时机/载荷）A4 定形时对定形卷 §五钩子纪律（cb 抛错不阻主链）。
- **下窗件点窗裁语**：tasks/submit 端点注记+cli-thc 薄执行层（spawn/fetch 消费+401 三型分诊 baaddd0 同形）——**照批 2 依赖序即起**（A4→下窗件·逐件分件毕报）。
