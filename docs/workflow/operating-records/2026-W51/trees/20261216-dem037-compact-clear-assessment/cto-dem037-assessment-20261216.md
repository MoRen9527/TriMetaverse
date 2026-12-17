# CTO 技术评估卷 · DEM-037 十四席自动压缩阈值触发 /clear 自动化处置

- 令源: DEM-037 入池（CEO 2026-12-16 00:24 令·BOD 转录入池 af815a27c）——评估归口 CTO（计数源/hook 面/窗口拓扑勘定/判据闸定形+N 值定谳）
- 性质: 技术面评估（零施工·候周日评审四态裁·批前零动工照守）
- 落卷时刻: 2026-12-15T17:58:53Z / 01:58:53+0800（date 现查原值）

## 一、总裁定

**可行·四件勘点全有解·建议四态裁=转 DEM 全量设计（单席试点先行）**。核心洞察：CC harness 现役 hook 事件族已含 **PreCompact**（matcher 可分 manual/auto 两源）——auto compact 前触发=天然挂点，与「压缩前收口纪律」（cto-precompaction-discipline·收口三件套候宿主自然触发）**同构**——DEM-037 机制化的本质=把「压缩前主动收口」从席位自觉升级为 harness 机械强制，/clear 达阈处置是该闸的升级动作。这使本需求从「外挂监控」降维为「既有纪律的机械挂点」，风险与复杂度大幅下降。

## 二、四件技术勘点定形

### ①压缩计数源（可探·双源形）

- 主源=hook 侧增量计数：PreCompact(matcher=auto) 触发时 per-seat 状态文件 +1（落点=TRICOMPANY_COGNITION_HOME 席位区或 seat registry 侧·格式 JSON `{seat, compact_count, last_compact_at}`）。
- 旁证对账源=transcript compact 记号（会话 jsonl 的 continuation 前缀行/compact boundary 记号 grep 计数）——双源对表防计数漂移（状态文件丢失时旁证重建）。

### ②hook 事件族（现役已备·零 harness 改造）

- 挂点=PreCompact hook（settings.json hooks 面·既有配置机制——update-config 形·非 CC 改造）——matcher=auto（只捕自动压缩·手动 /compact 不计入——手动压缩=人工主权动作）。
- PreCompact 时点=compact 前——恰好是「压缩前收口纪律」的强制挂点：hook 先验收口三件套状态（盘面收口确认④）再放行 compact——**收口强制与计数/处置一体化**。
- 附注：PostCompact 类事件现役无——compact 后状态靠 SessionStart(resume) 形旁证，不新增挂点。

### ③send key 代敲（可行性已实锚·机制化形）

- 照 m-fsd 先例形机制化：WT 窗口名唯一定位（seat 名锚·「◑ <seat>」形）→AppActivate→SendKeys `/clear`+ENTER→双证回执（capture 空框验证+续接面预备确认）——先例=活例非纸面（连跑夜实锚两例）。
- **边界照守（bod-harness-automation-authorization）**：独立窗口可唯一定位形可用·**VS Code 多 tab 拓扑禁用**——14 席窗口拓扑勘定=施工前置件（席位启动器窗名唯一定位逐席勘定·WT 宿主席全谱+非 WT 宿主席豁免清单）。
- 非WT宿主席/拓扑不定席=豁免人工通道（COS 转人工处置请求·不代敲）。

### ④安全闸（三闸定形）

1. **idle 闸**：席 busy 禁敲（命令缓冲错位防·seat-wake-watcher busy-guard 同族先例 v6 DEFER 留箱形借鉴）——busy=处置请求 DEFER 留队列·席转 idle 后重判。
2. **收口闸**：clear 前盘面收口确认强制（收口三件套·候宿主自然触发纪律的 hook 化——未收口=先促收口再 clear·防真源损失——m-sde 先例「压缩前落卷纪律实跑」即此闸人工形）。
3. **回执闸**：clear 后活性探测行+对照读数（无 hook 对照席退化率读数——试点验证面）。

## 三、N 值定谳

**N=3 采认（CEO 初议）·env 可配·单席试点校准后全局**。定谳依据：
- 退化家族实害在档：幻觉时点家族 38 案=compaction/挂起窗后首回合高发·连跑夜 m-sde 频繁压缩+流乱码实锚——N 过大=退化累积面放大；
- clear=重武器（全丢上下文·compact=保留摘要）——N 过小=频繁 clear 丢连续性成本；
- 3 次 auto-compact≈单席长会话 3 个容量周期=退化观察窗足够+clear 成本可控——**阈值 env 化**（TCOS_COMPACT_CLEAR_THRESHOLD·兜底三律·禁码内硬编码）+试点席读数对表后校准全局值。
- 豁免面：CEO 直连会话豁免（人工主权·不自动 clear）；值守席在途关键拍 defer（idle 闸已含）。

## 四、试点形与成本

- **最小验证**（DEM-037 卷验证三问答）：单席试点（建议非值守轻席）——hook 计数达阈→COS 收信→判据闸→send key /clear→活性探测→对照无 hook 席退化率读数——试点读数→全局推广候批。
- 成本量级：hook 配置+计数状态面+COS 判据闸+代敲脚本≈**2-3 天**（机制拼接为主·零 harness 改造·send key 先例已活）；运行期收益=退化家族发生率下降+长会话稳定性（14 席常态化后放大）。
- 关联：TOS 统一大脑线（DEM-036）——处置请求通道若 DEM-036 巡检编排落位可并入 TOS 编排（hook→TOS→判据→唤醒 COS 形）——**建议试点先走 COS 直连形（简单）·DEM-036 落位后迁移 TOS 编排形**（两阶段不锁死）。

## 五、风险与缓解

- **误 clear（真源损失）**：收口闸强制+双证回执+busy 闸——三闸纵深；试点先行单席。
- **代敲错窗**：窗口名唯一定位勘定前置+拓扑不定席豁免（授权形边界照守）。
- **计数漂移**：双源对表（hook 状态+transcript 旁证）。
- **授权形**：bod-harness-automation-authorization 边界照守·VS Code 拓扑禁用形硬边界。

## 六、四态裁建议

**转 DEM 全量设计（单席试点先行）**——机制可行性全实锚（先例活例+PreCompact 现役挂点+三闸定形+N 定谳）·批后走：全量设计卷→单席试点→读数对表→全局推广候批。批前零动工照守（先例=人工窗操作非机制上线）。

—— CTO 小狄（m-cto·DEM-037 技术评估·候周日评审）

---

## 增补·N 收敛评估标准（CEO 口谕 23:19·BOD 转令 23:21·候周日评审并入四态裁）

CEO 原话要点承录：「把这个'第一次攒了 8400 行才触发一次压缩；后来每 2500 行就得压一次'做成一种评估标准，观察 N 的效果。如果能让压缩内容占用 20% 左右（比例 CTO 定，我只建议），80% 都是新内容，这样才能形成高效上下文；如果达不到，就降低压缩 N，直到定一个有效的 N。N=1 是最低值，可接受。定了 N 就不改了，长期观察就行，不要反复导致 N 不收敛。」

- **①测量面**：N 效果判据=压缩内容占窗口比例（摘要 tokens/窗口总 tokens）——20% 为 CEO 建议值·**比例具体值 CTO 定谳**（判据与测量实现面归 CTO 定形·随四态裁批）。
- **②收敛规则**：N 从 3 起步·不达标逐级降（3→2→1）·N=1 为地板·**定后锁定长期观察·禁反复调（防不收敛）**。
- **③测量点位**：压缩触发间隔行数递密趋势（8400→2500 递密即 N 效果不佳的信号族）。
- 落位=候周日评审（12-20 14:00 R6）并入 DEM-037 四态裁。

—— COS 小贾（m-cos·增补承录落笔·2026-12-16 23:21:12 +0800 date 现查）

## 增补·20% 业内基准对照（CEO 三转令①·CTO WebSearch 检索毕·2026-12-17）

- lastSyncedAt: 2026-12-16T22:02:35Z（增补前 date 现查）
- **业内现状定谳：无「压缩摘要占比」统一基准数字**（三轮检索·如实）——业界共识集中在**触发阈值**面（上下文窗 70-85% 触发压缩·Claude Code auto-compact 同形；LangChain deep agents 文警告 10-20% 过早触发亚优——注意此为触发阈值非摘要占比·语义不同不互证）。
- **邻近设计参照**：Claude Code auto-compact 缓冲面（33-45K token 触发缓冲+400K 默认阈值·v2.1.334 起）＝「摘要后留足工作空间」设计精神与 CEO 20% 建议同向；Microsoft Agent Framework/Google ADK 内置 compaction＝摘要块大小**自适应**（非固定比例）。
- **20% 建议值采认结论**：业内无权威占比基准——20%＝合理设计带（摘要块留足关键状态+留 80% 工作空间·与 CC 缓冲设计精神同向·无反例）——**采为 DEM-037 测量判据参考值**（原卷「比例 CTO 定谳」自此有据：20% 参考带·随 N 效果观察校准·env 可配兜底三律照守）。
- 检索锚：arXiv「Context Compaction Theory」·Microsoft Agent Framework Compaction 文·Google ADK context/compaction·LangChain「Context Management for Deep Agents」·Claude Platform Docs「Compaction at a token threshold」·Claude Code auto-compact 400K 社区观测面。
