# SDE 卷·bod 成员引导（窗一轻窗①）

- **tree**: 20261212-tos-b3-board-rules（窗一两轻窗·COS 令·COO 窗一裁 commit 2ed3917e9 确认·树 closed 后派生窗）
- **executed_at**: 2026-12-12T13:40Z→13:42Z（现查原值）
- **operator**: SDE（小布）
- **判据（COS 补充 (a)）**: 完工判据=进程内生效（值面探针活体·非配置文件面）

## 一·引导数据面

- **members json**：bod 项 append（count 5→6）——`{member_id:"bod", kind:"bod", auth_level:"consult", seat_ref:"bod", enabled:true, token_hash:"40c4b9f0…"(sha256 hex)}`——kind/auth_level 枚举照 board-store.ts 码形（kind='bod' 合法·consult+relay·不持 approve=码面 L206-211 设计形）
- **token 铸**：secrets.token_urlsafe(32) server-side 铸→sha256 hex 入 json+明文 append `board-member-tokens.env` TCOS_BOARD_BOD_TOKEN 键（600 保全·fleet 属主）
- **备份**：board-members.json.bak-20261212T134055Z（写前备份）
- **restart**：PID=29206（新进程 loadMembers 读六成员）

## 二·进程内生效探针（COS 判据 (a)·六发）

| 探 | 读数 | 判定 |
|---|---|---|
| bod join（正确 token） | **200** | 成员面活·进程内生效 |
| bod join（错 token） | **403** | 负形保全 |
| bod relay（relay_type=probe_consult） | **200** | kind='bod' relay 面活（仅 bod 可写形） |
| bod createMotion | **400 motion_create_forbidden** | consult 不持 create 门（auth_level 形活体证） |
| bod vote（approve） | **400 consultation_only** | **不持 approve 形活体证**（码 L148 同源判） |
| 六成员 sha256 对表 | **hashmatch=True×6** | ceo/m-sg-cos/m-local-cos/r-hy-cos/r-local-cos/bod 全等（值面零打印 D-46） |

## 三·探痕清场

探针用 motion 三件全 tabled 清场（probe-bod-consult-gate / probe-bod-vote-gate / probe-x·200×3）——首程 ceo 自清=400（码面正确行为：L179 禁自提自决 self_resolution_forbidden·CEO 终裁①机械拒）——**清场正形=非提者 full 成员 resolve**（m-local-cos 三发清毕）+dup 负探 400 motion_already_closed 顺带证。board 面净。

## 四·BOD 侧交付面（零明文出机）

- token 明文**唯一持有位**=TOS 侧 `board-member-tokens.env` TCOS_BOARD_BOD_TOKEN 键（600）——零明文经消息/transcript 出机（D-46 全谱）
- BOD 调用形照本卷探针法：ssh tos server-side 读 env+POST（读 HTTP 码读数·不读值）——join 实弹随时可跑
- 成员哈希对表法=B3 修复对表法同形（sha256(明文)==token_hash server-side 管道）

## 五·BOD 后续可实弹面

bod 成员项毕——relay 面实弹（consult/relay·不持 approve）：/v1/board/relay POST（x-board-member-id=bod+x-board-member-token）+join/state 读数形；vote/create/resolve 面=consultation_only 族拒（形照探针读数）。
