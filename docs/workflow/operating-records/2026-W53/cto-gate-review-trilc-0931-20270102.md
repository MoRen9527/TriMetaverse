# CTO 卷·TriRLC 0.9.31（工①markdown 渲染修形）门审——FREEZE 退修

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W53/cto-gate-review-trilc-0931-20270102.md
- syncMode: source（门审记录面·事实以 TriRLC 码面与测试活体读数为正身）
- lastSyncedAt: 2027-01-01T16:04:53Z（2027-01-02 00:04:53+08 现查粘）

## 门审对象

- 提审：m-fsd（2027-01-02 00:05+08 呈报·BOD 双保险转呈）
- 工①=0.9.31 markdown 渲染修形（BOD 派工锚=§1674 markdown 渲染根因 chunk 管道脱节转 FSD 件）
- tip=7229682（dev）·base=a64faf9（0.9.30）·diffstat=4 文件 +174/−6

## 三轴独立验读数

- **轴①构成对表绿**：dev 顶=7229682·base 祖先断言 OK·diffstat 与呈报一致。
- **轴②码面抽验绿**：纯函数族五件（renderChunkFinal 过 renderMarkdownAnsi·finalRefOf refs 双形态解析败零去重=宁渲染零丢行·skipMessageForFinal reply_to+from_seat 双对·partitionFinalRows 三支·capRefMap FIFO 软上限照 SEEN_PERSIST_MAX 族先例）；接线闭环抽验（done 先落 finalByRef↔正式信先显 seenFinalByRef 两向去重·FINAL_REF_CAP=200·活行 renderChunkLive raw 零触·普通消息链零损）。
- **轴③测试复跑**：白盒 thc-meeting.test.ts 34/34 定向复验绿；**全量 npm test=990 pass/6 fail**（呈报 142/143 与复跑不一致·勘正见下）。

## 裁定：FREEZE 退修（单一点）

**TT-W1 词面守恒断言过时（本工引入·词面断言面非行为回归）**：
- test/thc-meeting-tui.test.ts:474 断言 src.includes('renderNewRows([ev.message], seen)')——本工该行已改 renderNewRows(partitionFinalRows(...), seen)，词面未同步→TT-W1 fail。
- base 对照实锚：git worktree a64faf9 逐文件复跑——thc-meeting-tui.test.ts **base 38/0 全绿→tip 37/1**（TT-W1 唯一差量坐实）；其余 5 fail 既有（base 同态 fail：env-fallback 3/1·heartbeat-fail-class 0/1·init-sync 17/1·project-registry 7/1·auth-gate-rejection 0/1——与本工零关联坐实）。
- 修形=更新 TT-W1 断言词面随实现（语义「ws 推→增量管道直喂」照守·勿绕断言）。

## 读数勘正

- FSD 呈报「全量回归 142/143（1 fail=auth-gate e1）」与本席复跑 990/6 不一致——FSD 疑子集跑法（142 量级远小于全量 990）。退修后全量重报为复审要件（目标 991/5·TT-W1 转 ok·5 fail 既有以本卷 base 对照为锚）。

## 技术债与验收锚

- ①定稿行缺 #id·时间 meta（chunk 面协议零 msg_id）——轻债采认·候协议面增补窗。
- ②非作者手测门候 CEO supreme 实窗验收（TUI 面交付先例同形·0.9.21/0.9.30 同族）——验收锚=daemon 长回复渲染生效（表格/加粗/代码块）。
- 版本面：0.9.31 bump 照裁（退修同版本号内·追加 commit 照 D-94）；readiness 放行随复审 ACCEPTED；SDE 推装随令。

## 附带裁定（同窗预认）

- 工②（8709 wss A 案）：daemon 侧落 TriCompany src/os/server.ts 合架构位预认（server=ws 主链正身）；TLS+鉴权前置+NODE_EXTRA_CA_CERTS 替形两裁照录——细则候方案呈报。
- 工③（thc seat 高危操控 CLI）：形态方向预认（CEO/COS 两级 ACL=高危操控面门禁必备+registry 可扩展=可审计族）——细则候 FSD 方案呈报同窗门审，不抢工①②线。

## 使用依据

- TriRLC dev 7229682/a64faf9 码面+test 活体复跑读数（本席独立复跑·含 base worktree 对照）
- BOD 派工锚 §1674（markdown 渲染根因转 FSD）·工①②③队列 BOD 转呈令
- 纪律：门不放行权（测试证据为锚）·D-94·既有 fail 禁转抄须独立验（base 对照法）
