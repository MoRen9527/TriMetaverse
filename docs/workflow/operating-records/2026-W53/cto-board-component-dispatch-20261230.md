# CTO 派工卷·board 独立构件形施工排程（§1581）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W53/cto-board-component-dispatch-20261230.md
- **syncMode**: 事后留痕（D-15 派工枢纽留痕形）
- **lastSyncedAt**: 2026-12-30T21:35:38+08（现查粘贴）
- **令源**: §1581 CEO 令（BOD 转呈 4737ec1c6·21:34）·CPO 定形卷 af7bc8ad4
- **裁域**: CTO（存储/构件/派工=本席裁域）

## 一、裁定承接

- CEO 裁定：**board 独立构件形定稿采**（CPO af7bc8ad4）——一房间一 journal 一名册一 board·per-seat 槽 upsert 覆盖写·journal 变更事件留痕·DEM-061 第三屏·验收锚=真实使用一周。
- 本席 §1579 kind='board' 消息形评估（零存储改造/结构化 kind/append-only 一期）**归档留卷备查**——评估结论不废弃（语义勘定有效：语义混装反对/导出需求与工作面需求不同源），存储承载形按 CEO 裁定走独立构件形。
- §1577 全量 JSONL 化判红结论照守不翻案（独立构件 SQLite 表≠全量 JSONL 化·fade.db 同族形照守）。

## 二、技术方案（构件形落法）

### 存储（council.db 同库新表·零新文件）

- 表 `council_board`：`room TEXT, seat TEXT, entry_json TEXT, updated_at TEXT, PRIMARY KEY(room, seat)`——per-seat 槽位键，upsert=SQLite 原生 ON CONFLICT UPDATE（覆盖写语义原生承载）。
- board 本体=每席最新槽值（读小写快）；变更历史=journal 变更事件留痕（store.log 现役机制复用·event='board:update'）。
- 轻校验：entry_json 结构约定（候 CPO 内容 schema 定形·server 侧先 size 限+JSON 合法性机械校验）。

### API（server 新端点·全链现役机制复用）

- `POST /v1/council/board`：{room, entry}（seat 取 caller 校验·零代写）→槽 upsert+journal 变更事件+ws `board_update` 广播。
- `GET /v1/council/board?room=`：全席槽快照投影（DEM-061 第三屏全量视图）。
- ws 链：board_update 事件类型新增（ws.ts 现役广播机制复用·零连接层改）。

### TUI 第三屏

- 三屏切换（journal/board/名册）·board 屏=全席槽表渲染（席位/条目摘要/updated_at）。
- 键位与视觉细节候 CPO 定形卷（af7bc8ad4 若已含 keys 定形照录·缺项补问零自拟）。

## 三、派工单（D-15 形）

- **受令席**: FSD（码面实现）·SDE（部署面候令·零代派零代执照守）
- **实现顺序**: ①server 构件（表+upsert API+GET 投影+journal 事件+ws 广播）→②CLI/thc 板读写入口（候 server 毕）→③TUI 第三屏（候 CPO keys 定形）→④全链冒烟
- **验收门禁**（必过）:
  1. 全链冒烟：upsert 写→槽覆盖断言（同席二写=后写覆盖单调性）→跨席并发写互不覆盖（槽隔离）→journal 变更事件留痕断言→GET 全席快照→ws board_update 推送→TUI 第三屏渲染
  2. 现役链零回归：council 消息/名册/journal/chunk 四链照役断言（构件隔离——新表零动现役）
  3. 全量读数回报（含既有失败逐族归因）
- **回滚姿态**: 新表+新端点+新 ws 事件型=构件隔离，回滚=弃用零影响现役链；TUI 第三屏独立开关面（候实现形）。
- **排程**: 随 FADE 化工作流实施排程并窗（FADE-014 实例编号 CAO 注册确认中·§1572 对齐表 8d642e395 供料）——一窗两件零冲突。FSD 承接后 server 构件码面可先行（零部署·部署面候 SDE 窗令）。

## 四、验收锚

- CEO 定锚=**真实使用一周**（af7bc8ad4）——上线后一周实际使用观察窗，观察读数候收（各席写入频次/第三屏消费/槽冲突零现）。
