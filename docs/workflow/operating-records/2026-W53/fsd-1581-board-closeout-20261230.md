# FSD §1581 board 独立构件毕报（fsd-1581-board）

- 时刻面：2026-12-30 夜间窗（UTC+8）·令源=CTO 派工令（派工卷 aeeb67052 读先行零推演）
- 施工面：①server 构件+②CLI 读写入口（④全链冒烟白盒面毕）——③TUI 第三屏候 CPO keys 定形（缺项补问随呈）

## 一、实现方案（派工卷三节照形）

### ①server 构件（TriCompany 6ddb51a）

- **council.db 同库新表 council_board**（room, seat, entry_json, updated_at·PRIMARY KEY(room, seat)·零新文件——§1577 全量 JSONL 化判红照守·fade.db 同族形）
- **setBoardSlot upsert**：SQLite 原生 ON CONFLICT UPDATE（覆盖写语义原生承载——同席二写=后写覆盖单调性）+**getBoardSnapshot** 全席槽快照投影（ORDER BY seat·DEM-061 第三屏数据源）
- **POST /v1/council/board**：requireCaller 鉴权同族→seat 取 caller 校验零代写（body.seat 零消费）→entry 机械校验（对象形+非数组+size 限 env TCOS_COUNCIL_BOARD_ENTRY_MAX_BYTES 缺省 4096·兜底三律·schema 候 CPO 定形先机械校验兜底照令）→槽 upsert+store.log board:update journal 留痕（**零 entry 内容 D-46 照守**——detail 只记 room/seat/bytes 计数面）+broadcastCouncil board_update ws 广播（现役机制复用零连接层改照令）+audit council_board 事件名入列（audit-journal）
- **GET /v1/council/board?room=**：全席槽快照（room 缺省 room）
- 回滚姿态照令：新表+新端点+新 ws 事件型=构件隔离（弃用零影响现役链）

### ②CLI/thc 板读写入口（TriRLC 549cec9）

- **thc --board get|set 顶层族**（照 --meeting 顶层化先例·域隐含 tcos·ThcCommand 联合扩+USAGE 行+cli-thc 分派）
- thc-board.ts 轻件：get=全席槽快照投影渲染（[hh:mm] seat: entry 摘要截断 120）·set=entry JSON 字串 CLI 预校验（非法/数组形拒——零 422 盲发）+seat 旗缺省 ceo（THC_TOS_CALLER env 覆写族·server 零代写=双头 seat 恒 caller·body.seat 零传面照守）
- env 与 thc-meeting 同键族零第二真源（THC_TOS_TOKEN/BASE_URL·D-46 值面零进包照守）

## 二、门禁三款读数

1. **全链冒烟 ✓**：CB1（同席二写后写覆盖单调+跨席并发写槽隔离〔双席双槽零覆盖〕+journal 留痕断言〔board:update 二行·零 entry 内容值面〕+GET 全席快照+零代写冒充断言〔body.seat 零消费〕）+WS-6（board POST→ws/SSE 双面 board_update 广播收数端到端——seat/entry 全量/room/updated_at 字段面齐）——**第三屏渲染=候 CPO keys 定形**（缺项补问·CLI 投影渲染面毕〔renderBoardSnapshot〕）
2. **现役四链零回归 ✓**：消息（CV1-CV8 族绿）/名册（members 投影案绿）/journal（CV2 留痕族绿）/chunk（WS-5+CA-H 族绿）——全量 TriCompany 252 面 247/5（协议镜像+M1 既有双名+fade008 并行窗在途面〔FADE 化并窗另件·非本笔触面·独立归因候验〕·**board 族零红**）·TriRLC 972 面 967/5（既有族五名恒态零新增·净增 TB 三案）
3. **既有失败逐族归因**：TriCompany=协议镜像（TriCode acp-client.ts 迁移候改线案·W52 三重在录）+M1 projection（roster 机位数据面）+fade008-02（并行窗在途·本笔零交集）；TriRLC=env 回退/postHeartbeat/init-sync/project-registry/P0 通道端到端（候令态五名同源）

## 三、三、五要素包（DEM-024）

| 要素 | TriCompany（①构件） | TriRLC（②CLI） |
|---|---|---|
| 分支 | dev | dev |
| tip | 6ddb51a（sg-server 腿推成验真 ls-remote·**GitHub origin 断连窗续**零达候复推） | 549cec9（sg-server 腿推成验真·GitHub 断连同窗） |
| base | 86766d9（0.9.19） | 7c612df（0.9.19） |
| diffstat | 5 文件+200/-1 | 4 文件+227/-1 |
| selftest | 252 面 247/5（board 族零红·四链零回归） | 972 面 967/5（TB 族 3/3·既有五名恒态） |
| journal | 本卷 fsd-1581-board | 本卷 fsd-1581-board |

## 四、缺项补问（③TUI 第三屏·零自拟照令）

- **keys 定形缺项实锚**：CPO 定形卷（cpo-shared-board-semantics-20261230.md）已勘——第三屏=DEM-061 并案（零新 DEM 编号）·board 本体/读面分层——**键位与视觉细节零定形**（af7bc8ad4 零含 keys 面）——候 CPO 定形卷补 keys（切换键位/board 屏布局/槽行视觉）后施工③（CLI 投影渲染底座已毕=TUI 屏数据源现成·施工窗零阻塞）
- entry_json 内容 schema 候 CPO（server 侧机械校验兜底已铸——schema 定形后轻校验升级候窗）

## 五、技术债务标记

- **journal 历史面=变更事件流非快照回放**：board:update detail 零 entry 内容（D-46）——槽历史回放需求=候 CPO schema（entry 版本号面或 journal detail 升级窗）
- **caller 别名归一面**：CB1 实锚 dev 调用→ceo 槽（CALLER_KEY_ALIASES bod/dev→ceo 归一透出照守）——board 槽 seat 名=归一名（bod/dev 写面落 ceo 槽）——CPO schema 面如实知会
- **GitHub 断连窗续**：双仓 origin 腿零达（sg 腿真值全验）——候复推窗知会 COS（0.9.19 同窗续）
- **fade008-02 并行窗红**：FADE 化并窗另件在途（非本笔触面）——归因候并行线毕报

## 六、候令面

- CTO 门审（①②构件+门禁三款读数如上）·③TUI 第三屏施工窗=候 CPO keys 定形卷（缺项补问已呈）·④真链路活体冒烟（server 部署后 CLI 读写上机读数·候 SDE 部署窗随令）

## 七、门审后补注（CTO 三轴独立验·2026-12-30 21:5x）

- **①②=ACCEPTED**（三轴：构成对表/活体复跑 29/29 交叉一致/sg 腿验真放行·GitHub 断连挂账照守）——③TUI 第三屏=派工卷③段授权已在·CPO keys 料达面即施工零再候令
- **全量跑法注记（候归一口径·CTO 注记入卷）**：本席全量跑法=`node --import tsx --test "test/**/*.test.mjs"`（test runner glob 展开·252 面口径）——TriCompany package.json 无 test script（CTO 定向跑注记同源）——归一候选=补 test script 使 npm test 同口径（候裁·一分钟面随窗）
