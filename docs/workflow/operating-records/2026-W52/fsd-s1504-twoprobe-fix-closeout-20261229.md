# FSD 毕报卷·§1504+§1506+§1508 五件并批（0.9.10 节拍）

- sourceOfTruth: 本件=FSD 席 0.9.10 五件并批毕报（§1504 三件 14c1c50+§1506 第四件+§1508 第五件 d55ec47）——域标注：本件涉 TriRLC（thc CLI/TUI 面·主域）+TriMetaverse（毕报卷落位）两域
- syncMode: 落卷即毕报（推 dev 随录随呈 COS/CTO）
- lastSyncedAt: 2026-12-29T12:23:21Z（date 现查原值整串粘贴·五件并批扩段时点照录）
- 状态条：水位=中；末次活动时刻=本件签发时刻（transcript mtime 不可得，标注代之）
- 令文锚：§1504（CEO 复测两问实勘毕·CTO 派工令三件）+§1506（房间准入双维复合滤·派工补第四件）+§1508（渲染架构修正 append-only·派工补第五件）·前线锚 §1501/0.9.9（54adc8d ACCEPTED+c32204c SDE bump）

## 一、干了什么（实现方案）

五件修正形并批落形 TriRLC 单仓（§1504=4 文件 150+/44-·§1506+§1508=3 文件 125+/23-）：

1. **件一·群聊语义滤面（问②病灶主因）**：`filterGroupView(rows, caller)` 纯函数——`to∈{room, caller} ∪ from=caller` 三并在视野（room 广播信+发给我的信+我发的信），发给他席的信件信零出视野（信件时代误发信观感销）；draw() 接线 caller=`deps.fromSeat ?? 'ceo'` 参数化零硬编码；私信面（to=其他席信件视图）候窗零过度设计照令。
2. **件二·日界分层（问②判据语义差）**：24h 窗→**自然日界**（本地日历日 toDateString 比较）——今日=活跃段·昨日及更早=往期段折叠置底计数形 `── 往期（昨日及更早·N 件）──`；昨日 22:0x 信（<24h 窗但跨日历日）入往期段=CEO 直觉「昨天的=老」对齐（白盒跨日界实锚案）；renderMessages+fetchJournalTail 同判据（journal 面事件行计「条」如实）；**无时戳信=活跃面零误判照守**（NaN 分支实勘自修——首落刀版 `isFinite &&` 与判断曾把 NaN 误入往期段·白盒 TT-A2 拦截·改三元形 `isFinite ? 比日 : true`）。
3. **件三·色彩语义表（问①质感全链）**：①per-seat 色分 `seatColor(seat)`=djb2 稳定散取模六色池（同 seat 恒同色·零 seat 名字面语义硬编码·色值=r-ink-tui theme 对表位+ANSI 标准位扩展）②正文主色 white（CC text token）③dim 元数据全链④信间空行排版节奏（`\n\n` 分隔·CC 对表）——新色族 C_CYAN/C_BLUE/C_MAGENTA/C_WHITE 四枚入 C_* 定义位（theme 单源照守·TUI 面零 ANSI 字面 TT-C3 扫描照役）。
4. **件四·房间准入双维复合滤（§1506）**：`filterGroupView` 扩形 `to∈{room, caller} ∧ from∈名录`（knownSeats 名录参数=council-members.json 运行时缓存零硬编码·缺省 DEFAULT_KNOWN_SEATS 兜底三律）——非成员席信结构性零入（m-cos 自测信形白盒实锚 r5/r6 案）；kind 滤扩 `isTestKind`∈{smoke,test}（施工自测信封面标注惯例·**新立条款随卷注**·renderMessages+renderJournalEvent 双滤位）。
5. **件五·渲染架构修正 append-only（§1508）**：poll 5000ms 全量重绘废除→事件驱动 append-only——`renderNewRows` 增量拆形（seen diff 新行渲染·旧行零触·空新到=零打印）+入会首绘一次全量（历史段+活跃段+状态条一次成形）+发送回显一行后 msg_id 预 seen（下拍 poll 零流内追加·回显即显形·旧屏零重绘）+历史段首绘后零重绘+状态条更新走流内系统行（§1501 memberChangeLines 线引照守）——CEO 实锚「每次发消息历史消息打一遍」观感根除。

**实勘自修两则（白盒拦真雷）**：
- head 拼接丢 kindFace 消费（首落刀版发言人行零 kind 灰注——探针实渲 wire 对照定谳·补拼+reset 夹层照现役惯例）
- NaN 无时戳分层误判（上记）——两则均为白盒先拦零出仓

## 二、关键代码路径

- `TriRLC/src/cli/thc-meeting.ts`：C_* 四枚新色族+SEAT_COLOR_POOL+seatColor（djb2）+renderMessages（日界+per-seat 色染+正文主色+空行节奏+kind 双滤）+renderNewRows（§1508 增量拆形）+isTestKind+fetchJournalTail（日界同判据+计数段头）
- `TriRLC/src/cli/thc-meeting-tui.ts`：filterGroupView（双维复合扩形）+draw()（滤面接线+首绘一次全量/增量追加改铸）+line handler（发送 msg_id 预 seen）
- `TriRLC/test/thc-meeting-tui.test.ts`：TT-E1 双维复合改铸（r1-r7 七案+名录注入缝）/TT-E1b kind 滤/TT-E2 稳定映射/TT-F1 增量形/TT-F2 门①②/TT-F3 门③/TT-A2 跨日界实锚
- `TriRLC/test/thc-meeting.test.ts`：MT-SJ1 journal 计数段头/MT-SJ2 出口集成/J5·J6 随形

## 三、自测结果（selftest）

- meeting 面=**44/44 pass**·tsc --noEmit RC 0
- 全量守门=**938 tests·933 pass/5 fail**——5 fail 逐字对既有族五名（LOCALAPPDATA env×2/postHeartbeat obs①/init-sync/P0 真 HTTP 门）零新增红；938=930 基线+8 净增案（TT-E1 改铸/E1b/E2/F1/F2/F3·MT-SJ1/SJ2）对账合
- append-only 四门断言族：①发送回显一行+预 seen 零追加（TT-F2）②两拍零重复（TT-F2）③历史段首绘一次零重出（TT-F3）④状态条流内系统行（TT-C2 照役引）全绿
- 探针实渲定谳法：首版断言失败→`.tmp-probe-render.mts` 仓内探针实渲 wire 真形→kindFace 缺失定谳→修源件→探针清场（验收产物零进生产位照守）

## 四、门判据对表（真链路活体第一轴+域标注照守）

- 滤面三案白盒 ✓（room 在/caller 收信在/caller 发信在/他席信件信出——TT-E1 双 caller 参数化）
- 跨日界断言 ✓（昨日 22:0x 入往期/今日活跃/折叠计数 N 件形——TT-A2+MT-SJ1）
- seat 色稳定映射 ✓（同 seat 恒同色/分散性≥3 色/零硬编码——TT-E2）+零 ANSI 字面扫描 ✓（TT-C3 照役）
- 域标注：本件头部 TriRLC 主域+TriMetaverse 落位 ✓

## 五、技术债务标记

- **私信面零做**（候窗·CTO 令「零过度设计」照守）——信件视图候产品面定形
- **成员变更轮询 diff 过渡形照守**（ws 二期候窗·§1501 债录零动）
- **正文主色 white=dark 主题定位**（r-ink-tui darkTheme 唯一——浅底终端白字可读性候窗如实注）
- **kind=test 滤=新立条款**（施工自测信封面标注惯例——治理面随卷注·非本席单面定语义）
- **增量形过渡态**：append-only 为轮询过渡架构（ws 二期真事件推送候窗——现形=poll 拍内增量·事件驱动语义已立）
- **既有族 5 fail 照录**（SDE 清单在录·零新增）

## 六、使用依据

- §1504 CTO 派工令（CEO 复测两问实勘三锚·三件+白盒判据）+§1506/§1508 派工补两令（第四件双维复合滤+第五件 append-only·门判据四条）
- §1501/0.9.9 线（54adc8d ACCEPTED+c32204c SDE bump version 线对齐——并行件溯源零冲突）
- IA 对表卷 c73d7f44d（线性文本流/禁列照守）·r-ink-tui theme.ts（token 词表真源）
- 全量守门读数（938 面）·git 锚 TriRLC dev **d55ec47**（批链=14c1c50 三件+d55ec47 四五件·54adc8d is-ancestor 在链）

## 七、next_agent 判断

候 CTO 门审（五件并批·append-only 四门断言族）→ACCEPTED 后照 §1459 修完即发形出 0.9.10 发版令（SDE bump 两域推装）·CEO 复测锚=五件修正形上机（群聊视野净+日界分层+CC 质感+准入滤+增量追加零重绘）。
