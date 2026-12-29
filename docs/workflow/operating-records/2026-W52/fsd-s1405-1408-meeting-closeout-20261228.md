# FSD 毕报卷·§1405/§1408/§1409 meeting 入会面三令并铸（CEO 增补令线·双审核毕下发）

- **门裁终态**：CTO 码面门 **ACCEPTED✓**（2026-12-28 21:18·三轴快验全过：构成 6 文件 +537/−64 全同/919-914-5 逐项全同/5 fail 既有基线同名单·§1409 别名表终态四枚抽码实锚·卷 9a3f833e7 在链）——三令并铸收口毕·CEO 手测主线候（交互壳=验收主线锚照 T1 先例）·技术债四条候窗照录
- **时刻锚**：2026-12-28 21:0x-21:3x 北京窗（接令回执 91e10b84/3dc65c0e/b2d014c0 在案）
- **令链**：CEO 定形令（fcfdc7c84 §1406 流转毕）→ CTO §1405 派工（三语义形）→ CTO 补派（三点增量：顶层化/reserve 机制保留/别名挂清）→ CTO 追加 §1408（TUI 壳+轮询 MVP·两审齐增两件=ws 两态+系统消息四类）→ CTO §1409 并线改铸（词面终定 supreme·别名表终态四枚）→ CTO §1412 勘误调形（TUI=复用现役交互面扩形·非新写·视图轻件收敛）
- **交付锚**：TriRLC dev `ef13029`（ef13029885cdae5b1692ba3e2e48145b09def412·base=c4b307d·已推 sg-server·ls-remote 顶验对表 ✓）

## 五要素包（DEM-024）

| 要素 | 读数 |
|---|---|
| 分支 | TriRLC dev |
| tip | ef13029885cdae5b1692ba3e2e48145b09def412 |
| base | c4b307d（tos→tcos 文本面急改锚） |
| diffstat | 区间口径 c4b307d..ef13029=6 文件 +537/−64（thc-args/thc-meeting/cli-thc/thc-meeting-tui 新/测试×2）；随波件单列=无（纯本席六件） |
| selftest | 全量 919 面（顶层 776+子目录 143）=914 pass/5 fail **零新增红**（+15 新案全绿·既有 5=LOCALAPPDATA env×2/postHeartbeat obs①/init-sync/P0 真 HTTP 族恒态·与改面零交集） |
| journal | 本卷+会话面回执链（91e10b84/3dc65c0e/b2d014c0） |

## 施工形落卷

### §1405 三语义+补令三点
1. **--meeting 顶层化第五模式**（与 domain/named/version/help 并列）：`thc --meeting` 直入域词元零需·隐含 tcos 正形；域显式形 `thc tcos --meeting` 与旧形 tos 别名照守；非 tcos 域 meeting 族旗专属拒 exit 2 照守扩入会旗族。
2. **接入即恢复缺省内建**：入会=先吐 journal 尾段（GET /v1/council/log 现役端点直挂零后端码·tail 20 缺省边界 CLI 侧切片）+继续交互（组合形时序断言：先 log 后动作·尾段失败不阻动作降级态如实注）；**--resume 用户旗不暴露**（机制保留形）。
3. **别名表终态四枚**（§1409 并线改铸）：`--supreme` canonical／`--summit` 同义级永久／`--hightop`·`--tophigh` deprecated 容错（照通+〔提示〕降级语）——帮助文本只写 supreme 零别名词面出正；终定正形卡=`thc --meeting --supreme`。词面收编随改：--tophigh 旧 send 标注语义退役·kind:tophigh 标注走 `--type tophigh` 等价通路（refs.tophigh 附带面退役·服务端 refs 原样存零消费零涟漪·如实注）。

### §1408+§1412 调形（meeting 视图层轻件）
- 复用 node:readline 现役交互原语（非新写壳·§1412 勘误形）——`thc --supreme` join-only+交互 TTY=入交互面（journal 尾段先吐→消息流+成员两视图轮询→readline 输入发信）；管道/测试面照役零扰动。
- 两视图：`renderMessages`（seen diff [新] 标注·到达≠已读）+`renderMembers`（消息流同流推导在场面·零第二事实源·权威名册候成员端点窗）。
- 轮询过渡：5s 起步（env THC_MEETING_POLL_MS·显式恒覆盖·非法落缺省·下限 1s=兜底三律）；ws 端点二期候窗（服务端 TCOS ws 改造窗·独立窗候排）。
- 语义约束照守：六面板六视图红线禁入（两视图+输入面即止）；双模一体（自然语发信+快捷动作 /list·/quit 同 journal 无第二事实源）。
- 候窗不施工（如实标）：ws 两态+last-read 补投（复用 resume 链读史即补投语义已留注）/系统消息四类（成员变更/派单状态/门禁结果/散会·服务端回流面）/c-duty-* 接入（token 组织窗照守）/已读回执。

## 测试案族

- MT-A2 随词面收编改（kind 标注 --type 承载断言）；MT-J1..J11 扩案：顶层化域省略/supreme join-only/终态四枚全谱（降级面逐枚断言）/尾段 tail 20 边界切除断言/组合时序（先 log 后 messages）/尾段失败不阻/域显式照通+专属拒 exit2/named 零动透传/帮助只写 supreme（THC_USAGE+MEETING_USAGE 零别名词面断言）/终定正形卡。
- TT-A1..A4 视图白盒：renderMessages 空面/格式/[新] diff·renderMembers 推导排序/空面·pollMessages 端点+双头鉴权+rows 透传+降级态·resolvePollMs 兜底三律。
- **手测档如实标**：readline 交互壳零自动化（薄壳）——候 CEO 手测=验收主线照 T1 先例（UI 交付渲染验证门=非作者手测）。

## §1416 别名全摘改铸随铸（2026-12-28 21:2x·窗内余力形）

- **门裁终态**：CTO **ACCEPTED✓**（2026-12-28 21:30·轻验活体别名四路拒通全谱=三路 REJECT 教学拒形+supreme OPEN·919/914/5 恒态零新增）——别名表全摘终态落地·教学拒形落地✓收档
- **改铸**：MEETING_JOIN_FLAGS 唯 `--supreme`；tophigh/hightop/summit 输入=**教学拒**（「未知会型 <词>·正形=thc --meeting --supreme」·错误消息即教学 CPO 建议裁纳）——顶层首参/parseMeetingArgs 流经面/域模式 rest 三路教学拒齐（exit 1 无效词面·非专属门 2）
- **退役面**：deprecated 降级提示面全撤（MeetingCommand/MeetingParseOk joinDeprecated 字段+cli-thc 提示面）；kind:tophigh 标注=值面经 --type 照通不涉（词面与值域两分断言 MT-J4）
- **交付锚**：TriRLC dev `fd71011`（fd7101188433866e9c920c3417c4d68b277984f8·base=ef13029·4 文件 +63/−63·已推 sg-server ls-remote 顶验 ✓）
- **selftest**：全量 919 面=914 pass/5 fail 恒态零新增红（fail 同名单复核：LOCALAPPDATA×2/postHeartbeat obs①/init-sync/P0 真 HTTP）；MT-J3/J4/J8/J11 随铸（教学拒语+退出码+终态全谱 supreme 通·三别名两形全拒）
- **验收锚对表**：令文三锚=别名输入报错✓（非开门）/supreme 正形通✓/帮助只写 supreme✓（§1409 一致向零动）

## §1426 件①发信回执渲染修+@席名并入（2026-12-28 21:5x·CEO 复测判语「这渲染有问题吧」）

- **门裁终态**：CTO **ACCEPTED✓**（2026-12-28 21:59·轻验活体构成全同+921/916/5 恒态+msg_id 正键 tui 面 2 处实锚）——SDE 代补追认双向闭环（跨域代补机制完成档）·假 io 族两则教训候窗沉淀（mock 注入缝验链不验门+自造键名掩盖接口差）
- **视图化**：四动作回执出 raw JSON——send=一行卡片「已发送→to·kind·state·HH:MM·#msg_id」/ruling·state 同形/list=会议信箱 renderMessages 计数视图/rejected=拒行；debug 开关（THC_MEETING_DEBUG·deps 显式恒覆盖·缺省 off）=raw 仅 debug 段进面
- **@席名 MVP 单 @**（CPO 核形裁纳并入）：--to @剥前缀+自然语 `@<seat> <余文>` 点名承办+错名教学拒含名册（MEETING_ROSTER 静态教学表·权威校验在服务端 SEAT_RE·名册候成员端点窗）·房间可见零动
- **真雷随修（假 io 族实锚）**：服务端行主键=msg_id 非 id——TUI seen diff 自造 id 键=真实数据恒 undefined（TT 自造数据掩盖键名差）→renderMessages/seen 键修 msg_id（id 过渡兜底）·renderMessages 移居 thc-meeting 基元防环
- **交付锚**：TriRLC dev `147921a`（147921a7543af639d7aad114e56714128d681d63·base=fd71011·3 文件 +159/−28·已推 sg-server 顶验 ✓）
- **selftest**：全量 921 面=916 pass/5 fail 恒态零新增红；MT-H1 卡片断言+MT-H4 debug 三态+MT-AT1 @族四案
- **SDE 跨域代补复认**（同窗）：createSgNotifyLeg X-Internal-Token 门头补丁（9d9c5d3 @sde）**逐行追认 PASS**——opts notifyToken 键+legHeaders 两拍共享（POST+回查全覆）+server.ts 调用侧 env COUNCIL_NOTIFY_TOKEN 条件注入（缺省 off·显式恒覆盖·零硬编码）+值面零打印+投递/回查/verdict 语义零触；盲区根因认领=我 V1 骨架「配置注入即通」判定系 mock 注入缝（零真 POST 未暴露门头缺）——教训「mock 注入缝验链路不验门·真 POST 门头断言=真通道 smoke 面」候窗沉淀；beta-leg 案族补门头断言=一行级候窗轻件

## TS7006×13 债修销账（2026-12-29 窗·SDE 清单实锚线）

- **债修两锚**：`2c649e5`（首批 3 处·本机实锚位 SessionMessageRecord 真型注）+`a469689`（余 10 处·SDE 清单 it×9 TaskPlanItem 真型+onSSE 包接口真型 `(eventType: string, data: object)`·protocol-adapter dist d.ts 实勘）——**全真型零 unknown 兜底**；均已推 sg-server 顶验 ✓
- **根因定性互证**：protocol-adapter 依赖树新版 TaskPlan.items 型漂移（fresh-install 报出/主仓旧 lock 强型不报=两席读数差实锚）
- **门裁终态**：CTO **ACCEPTED✓**（2026-12-29 10:02·抽验一轴构成对表逐位合账·纯注形定性·逻辑体零动·定形质量认）——**TS7006×13 债销账**·随 0.9.x 下一发版窗构件清单纳发（SDE/COO 节拍面批次）·本线收口；`!!it` 冗余守卫清理零债记账·随函数面重写顺手

## §1458 渲染三件毕报（2026-12-29 窗·BOD 520f95c7f CEO 10:21 裁候窗形解除·即开干）

- **门裁终态**：CTO **ACCEPTED✓**（2026-12-29 10:38·三轴独立验全过：构成逐位/活体抽面 27+27+14 全绿/全量铁证独立复跑逐位一致）——两真雷随修认收（DESC 序坑=截断伪影×自造数据复合实锚·mock 自造家族 §1426 三犯谱+1 候窗沉淀·注释闭合炸）·**0.9.3 发版令已出**（SDE bump 1154195+两域推装 tcos+TABLET 即动·本席发版链零动作）·本线收口
- **0.9.3 上机毕**（SDE 知会 10:43）：TABLET 卡片/摘要混合形实锚+tcos members 200/closed 滤在场+cli 0.9.3——三件全验锚·**CEO 复测面开**
- **候窗沉淀卷注（SDE 坑转）**：fresh worktree 语境 @tricompany/protocol-adapter（file:packages 子包）需**子包 build 先行再主 build**（主仓语境无感·装端零影响——TS7006 定形时 dist d.ts 实勘的 protocol-adapter 依赖链同源）
- **件 a（TriRLC `8cb786b`）尾段接渲染层**：renderJournalEvent 四型一行摘要（[收件]/[裁决] CV-xxx→decision/[流转]→state/[投递] status·未知型 raw 如实注·event 值域=council_log 写入位勘定）+fetchJournalTail 方案 Z 两拍（log 尾段+messages 一拍拉全——消息型=renderMessages 卡片 subject 全文面·非消息型=摘要·messages 拉败降级全摘要不阻）；TUI 成员视图改调（pollMembers+renderRoster 在册单维·推导形降降级态·两维候 CPO）
- **件 b（TriCompany `57598ec`）members 名录端点**：listCouncilMembers（authorized-seats.json 名录真源·seat+role 投影白名单 pubkey/指纹零投影·缺文件/解析败降级空集如实注）+GET /v1/council/members 挂载（requireCaller 双头鉴权·councilSeatsPath=companyRoot 同族+TCOS_AUTHORIZED_SEATS env 恒覆盖）——CLI 侧 MEETING_ROSTER 静态表退役（零第二事实源·resolveAtSeat 形状轻校+教学指向）
- **件 c（同锚）默认滤 closed**：listMessages 无 state→`state != 'closed'`（归档不进活跃流·显式 state 照查含归档回溯·log 端点全量面零动=审计保留·include_closed 开关本期不做）
- **两真雷随修（假 io 族再实锚）**：①listLog=DESC 序（最新在前）·原 fetchJournalTail slice(-tail) 在 DESC 下取**最旧** 20 条=尾段假读数（MT-J5 自造 ASC 数据掩盖切片向）——修 slice(0,tail)+mock 改 DESC 照真实 wire ②尾段渲染注释 `advance:*/notify_leg` 词面 `*/` 提前闭合块注释=transform 炸（三连文件级红暴露）
- **selftest**：TriRLC 921 面=916 pass/5 fail 恒态零新增红（meeting 族 48/48·MT-J5/J6 DESC wire mock+三拍时序+MT-AT1/TT-A2 随改+renderJournalEvent/renderRoster/pollMembers 白盒）；TriCompany supreme-council.test.mjs **14/14 绿**（members 投影/缺文件降级/401 门反例=现役门形无头 401 实锚/closed 滤四态链——reported 步 brief 必填现役形照守）
- **发版节拍**：三件毕→候 CTO 验收毕→0.9.3 patch 即刻发不等攒批（§1459·TS7006 a469689 已随批 dev 零重复工）——**推装面认知对齐（§1461 勘正随达·COS 回执）**：两域先行（tcos+TABLET·三域暂停候窗）·毕报信「五域推装」系旧认知复述已勘正·本席不在推装链零动作
- **现役门形如实注**：members 无鉴权头反例=401（令文 403 面 vs 现役 requireCaller 实锚 401——照现役形如实注非新定门行为）

## 技术债务标记

1. `THC_TOS_TOKEN`/`x-tos-caller` 协议面词与 supreme 命名线无联动改造（机器契约面·改名候 CTO 出形）。
2. renderMembers=消息流推导轻面（非权威名册）——成员端点窗候挂；成员变更/踢席断链=服务端面二期窗。
3. 交互壳首绘/轮询异常路径=降级态如实注输出（无自动重试退避——MVP 轮询过渡形·ws 二期替换面）。
4. MT-J9 named 透传语义=--supreme 作引擎附加旗进 named 会话（THC 不解释透传面·零动照守——若 CEO 在 named 语境期望入会=另一道语义令）。

## 使用依据

CEO 定形令（§1401/§1405/§1406 线）·CTO §1405/补派/§1408/两审增/§1409/§1412 令文链·CPO 双审核卷 0e3e17040（词面三段过渡形+两句话建议章程化候）·TCOS council 端点现役形（server.ts L751/L793·supreme-council listMessages DESC LIMIT 200）·DEM-024 五要素包·UI 交付渲染验证门纪律。
