# FSD 毕报卷·§1501 呈现层重做（类 claude code 风格聊天 TUI·0.9.9 节拍）

- sourceOfTruth: 本件=FSD 席 §1501 施工毕报（CEO 19:38 令 7f3203d50·即排不等·TriRLC 面 54adc8d）——域标注：本件涉 TriRLC（thc CLI/TUI 面·主域）+TriMetaverse（毕报卷落位）两域
- syncMode: 落卷即毕报（推 dev 随录随呈 COS/CTO）
- lastSyncedAt: 2026-12-29T11:50:52Z（date 现查原值整串粘贴）
- 状态条：水位=中；末次活动时刻=本件签发时刻（transcript mtime 不可得，标注代之）
- 令文锚：§1501（BOD 19:38·7f3203d50）·IA 对表卷 c73d7f44d（四栏对号正身）·CTO 派工令三要点+门判据五条

## 一、干了什么（实现方案）

CEO 19:38 令即排——TUI 呈现层重做到 CC 风格基准，IA 对表卷五元素四栏逐字对号落形，TriRLC 单仓 4 文件 245+/65-。

**三要点落形**（CTO 派工令对表）：

1. **老信分层不混排（令①）**：`renderMessages` 增 24h 界时间分层——`created_at ≥24h` 前归往期段（`── 往期（24h 前·老信分层不混排）──` dim 分隔头），活跃段在前往期段在后，老信零混入活跃流（白盒 TT-A2 顺序断言 `newIdx < pastIdx < oldIdx`）；照 §1476 journal 形同构（fetchJournalTail 已 §1476 铸照守零动）；`now` 注入参数=测试缝（缺省 Date.now()）；无时戳信=活跃面（NaN 零误判·如实注）。
2. **消息流线性文本流（令②）**：`renderMessages` 重铸 CC 聊天流三层线性——发言人行（`● from→to·HH:MM`·●色 state 语义照守 pending 黄/推进绿·非 chat kind 灰注保留·chat 词面摘除=聊天流主体冗余·[新] seen diff 行尾照守）+正文行（两空格缩进 `subject #id·state` 元数据灰注——裁决引用位保留次要面）+body 续行（dim 缩进·若有）；零卡片零盒子零表格（白盒 TT-A3 十二框字符+竖线零出断言）；TUI 消息流头行改系统行形 `〔消息流〕poll …ms·/list 刷新·/quit 退出`（CC 系统行前缀标记·灰注）。
3. **成员单行状态条（令③）**：`renderRoster` IA 对表卷正形逐字——`成员: ceo● c-duty-cos● c-duty-coo○候命`（●在会正色/○候命 dim 灰标·名录驱动 council-members.json 真源零回退）；「在册 N 席」旧形+role 括注退役（白盒零旧形断言）；推导降级形 `renderMembers` 形对齐+**room 摘除顺修**（to=room 原被当席位收入推导集——§1489 from=room 同训·广播目标非席位身份）；成员变更流内系统行 `memberChangeLines`（`[成员] X 加入/退出` 增量 diff·IA §二三处同源一拍·首拍初始化零报 memberInit 拦·prevSeats 每拍无条件更新防次拍空集全量误报）；斜杠治理占位 `handleSlashCommand`（/add /kick /leave 词面识别+教学回 `〔候排〕TriMEM 面 T2 候排`·零进广播流·\b 词界防 /adddd 误拦·/list /quit 照役零拦）；输入面 prompt `meeting> `→`❯ `（`MEETING_PROMPT` export·CC 同构）。

**theme 单源收敛（门判据①）**：`C_*` ANSI token 六枚自 thc-meeting.ts export（唯一 ANSI 字面定义位·r-ink-tui theme.ts token 对表映射注释随位），TUI 面一律 import 消费零第二色源——白盒 TT-C3 文件扫描断言（`thc-meeting-tui.ts` 零 `\x1b[` 字面）。

## 二、关键代码路径

- `TriRLC/src/cli/thc-meeting.ts`：C_* export 块（theme 单源锚）+renderMessages 重铸（聊天流三层+24h 分层+now 注入缝）——renderJournalEvent receive msgCard 分支复用零改（journal 合并信同形随变）
- `TriRLC/src/cli/thc-meeting-tui.ts`：renderRoster/renderMembers 重铸+handleSlashCommand/memberChangeLines 新增+MEETING_PROMPT export+startMeetingTui 壳（❯ prompt/系统行头/成员 diff 接线/斜杠拦位）
- `TriRLC/test/thc-meeting-tui.test.ts`：TT 族重铸 14 案（A1/A1b/A2/A3/B1/B2/C1/C2/C3/D1/D2/D3——聊天流形/分层顺序/框字符零出/状态条逐字/room 摘除/斜杠占位/成员变更增量/❯+theme 扫描/轮询/兜底三律/名录端点）
- `TriRLC/test/thc-meeting.test.ts`：MT-J5/J6 断言随聊天流形（journal 合并信同形）·MT-SM1 宽断言兼容零改

## 三、自测结果（selftest）

- 定向：`thc-meeting-tui.test.ts`+`thc-meeting.test.ts` = **36/36 pass**
- args+domain 侧拍 = 20/20 pass
- 全量守门（`test/**/*.test.ts`+`test/*.test.ts` 全树两拍）= **930 tests·925 pass/5 fail**——5 fail 逐字对既有族五名（LOCALAPPDATA env×2/postHeartbeat obs①/init-sync/P0 真 HTTP 门）**零新增红恒态对齐**；930 vs 前恒态 921 差=TT 族 9 净增案（27→36）对账合
- tsc 定向门 `--noEmit` = RC 0

## 四、门判据五条对表（CTO 派工令）

| # | 判据 | 落形 | 白盒 |
|---|---|---|---|
| ① | theme 零第二色源 | C_* export 单源+TUI import | TT-C3 文件扫描 |
| ② | 老信分层读数 | renderMessages 24h 界往期段显式分隔 | TT-A2 顺序断言 |
| ③ | 线性文本流形 | 三层线性聊天流·零框字符零表格 | TT-A3 |
| ④ | 成员单行状态条 | IA 正形逐字+名录驱动+○候命灰标 | TT-B1 逐字断言 |
| ⑤ | 域标注呈报语 | 本件头部域标注段（TriRLC 主域+TriMetaverse 落位） | — |

## 五、技术债务标记

- **推导降级形保留**：renderMembers=members 端点拉败兜底（推导面定性如实注「消息流推导降级」字样照守）——ws 二期+实体化后候退役（§1452 并卷零动）
- **成员变更=轮询 diff 过渡形**：增删检测零在线态区分（●/○ 照名录 status 字段·非心跳活性）——ws 二期在线语义候窗
- **斜杠治理词面占位**：/add /kick /leave 零实作（TriMEM 面 T2 候排·教学回防误报照 IA 卷「确需双审」条款）
- **既有族 5 fail**：LOCALAPPDATA env×2/postHeartbeat obs①/init-sync/P0 真 HTTP 门——SDE 清单在录·零新增（照实勘注）

## 六、使用依据

- §1501 施工令（CEO 19:38·TriMetaverse 7f3203d50）+COS 投递 b2796db4
- IA 对表卷 c73d7f44d（五元素×形/语义/数据源/禁四栏正身·members 三态落位·防再错位三条款）
- CTO 派工令（三要点+门判据五条+「IA 总表四栏对号施工前先读」令）
- r-ink-tui theme.ts（TriCode/src/r-ink-tui/design-system/theme.ts·CC-compatible token 词表真源——warning=yellow/success=green/error=red/info=cyan/dimText=gray 对表）
- §1476/§1475/§1489/§1458 现役线（● 行流/smoke 滤/名录驱动/@三态——零回退零重构）
- 全量守门读数（930 面）·git 锚 TriRLC dev 54adc8d（base=1682d1d 0.9.6 bump）

## 七、next_agent 判断

候 CTO 门审（技术形三轴+门判据五条对表）→ ACCEPTED 后照 §1459 修完即发形出 0.9.9 发版令（SDE bump 两域推装）·CEO 复测锚=聊天 TUI 呈现面上机+老信分层视觉面。
