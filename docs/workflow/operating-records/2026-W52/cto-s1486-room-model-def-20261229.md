# CTO 技术定形卷·§1486 群聊形态四件（2026-12-29）

- sourceOfTruth: docs/workflow/operating-records/2026-W52/cto-s1486-room-model-def-20261229.md
- syncMode: manual
- lastSyncedAt: 2026-12-29T09:06:48Z

> 基=CEO §1486 复测判（council 单发信件模型→房间群聊模型·替代 BOD 核心交互面）·与挪 tcos 拆解卷并卷·CPO 语义定形并行（36927536）。

## 实勘基线（现役形态）

- 默认路由废除标的实锚：thc-meeting.ts:182 `toSeat: toSeat ?? 'm-cos'`（「输入即流转信」缺省单发 m-cos 形）——CEO 令废除。
- @提及形现役已在：:81 §1426 件①「@前缀=点名承办（单 @ MVP·to_seat 指定）」——②件扩形=alias 面+裸词语义反转。
- journal 全员读现役零动（:82「消息仍房间可见」注释在）——广播读面现役已通·差在投递扇出面。

## 四件技术定形

**①房间广播形**：to_seat 新合法值 'room'——POST messages（to=room）→server 写 journal（现役零动）+**扇出 notify 腿**（收件人集=council-members.json 名录减 from·一期 3 席=每广播 2 腿·量级可控）——读面=journal 全员读现役已通零改。

**②@提及单发路由**：TUI 输入解析三态——①@alias 单发（@cos→c-duty-cos·@coo→c-duty-coo·映射真源=council-members.json 加 alias 字段·零第二事实源照守）②裸词=**进房广播**（to='room'·替代「缺省 m-cos」——发言即进房人人可见·不单发误投）③@未知名=报错教名册（现役形照守）。废除形：:182 缺省 'm-cos' 摘除·--to 显式旗保留（点名单发照用）。

**③响应回路**（依赖实体化线·并卷挪 tcos §1452）：c-duty-* 实体化后监听形=轮询 GET messages（to∈{room,自己} 新到信）→LLM 处理→回复 POST 进房（from=c-duty-xxx·to='room'·@原发言者可选）——轮询 MVP 过渡（THC_MEETING_POLL_MS 同族 env·兜底三律）·ws 在会/离线两态二期候窗（§1408 并卷）——「死在这里」根因修=实体化+监听+回复三链齐（缺一则死）。

**④API 形**：to_seat 枚举扩（seat 名/'room'·SEAT_RE 校验加 room 特例白名单）——journal 行结构零动（原文字段面照守）——**裁决链正交**：room 信 kind='chat' 面·不进裁决状态机（ruling/state 端点零动·裁决查询滤面 kind 照现役）——GET messages 一期零滤全显照现役（成员视图滤二期候）。

## 分阶段（零过度设计·与并卷线对表）

- **一期（随 0.9.x 下一发·不依赖实体化）**：①②④三件——to='room' 广播+扇出 notify+TUI 三态解析+API 枚举扩——server 小改+CLI 小改·CPO 语义面（发言可见性/alias 词汇）并行候认。
- **二期（并卷挪 tcos 实体化施工窗）**：③响应回路——前置=c-duty-* 实体化（§1452 承载形线·tmux 独立会话形径裁在案·安全复检窗前置照守）——无实体化则回路空转·排程随实体化线节奏。

## 风险/边界如实注

1. 扇出成本：广播=每信 N-1 腿——成员扩容时量级线性升（候窗量级护栏·一期 3 席可控）。
2. room 信与裁决流隔离面：kind='chat' 不进裁决状态机——防房间闲聊挤占裁决查询面（滤面二期完善·一期 kind 照现役标注形）。
3. alias 词汇面=CPO 语义域（@cos/@coo 词汇表候选认）——技术面只落映射机制·词汇内容候 CPO。

## 使用依据

CEO §1486 复测判（fc6cb7ada）·thc-meeting.ts 实勘（:17/:81/:182/:396/:457）·council-members.json 真源裁（§1475 验收卷·316d140d3）·§1426 件①@形·§1408 ws 两态·§1452 承载形径裁卷。

（卷成：CTO 小狄·技术定形卷·随录随呈 COS 候两面并卷呈 CEO·修完发版节拍照 §1459）
