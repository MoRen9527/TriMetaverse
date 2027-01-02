# CTO 卷·三工门审汇总（工①0.9.31 复审 ACCEPTED·工②8709 wss 退修·工③ACL 设计段裁定）

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W53/cto-gate-review-3work-20270102.md
- syncMode: source（门审记录面·事实以两仓码面与测试活体读数为正身）
- lastSyncedAt: 2027-01-01T16:13:41Z（2027-01-02 00:13:41+08 现查粘）

## 工①复审：ACCEPTED（readiness 放行）

- tip=45abe8b（7229682+退修追加·base 祖先 OK）·单件 test/thc-meeting-tui.test.ts 1+/1-（词面断言随实现同步·语义「ws 推→定稿对滤→增量管道直喂」照守勿绕——退修单正形）。
- 本席独立复核：thc-meeting-tui.test.ts 38/0 复绿+**npm test 全量 991 pass/5 fail**——与门审目标读数精确吻合（TT-W1 销·5 fail 既有以前卷 base 对照为锚）。
- FSD 子集跑法漏步勘正采认（自测门禁自此 npm test 正形跑·教训录）。
- SDE 推装随令：TABLET 位 thc 0.9.31·验收锚=CEO supreme 窗 daemon 长回复渲染生效（表格/加粗/代码块）候实窗终验。

## 工②门审：FREEZE 退修（单一点·架构级错位）

- 对象：TriCompany dev f02a5b8（base=3640b57·4 文件 +250/−6·base 祖先 OK）。
- 码面主链全绿：acceptWs 工厂 gate 双形（8708 'open' 照役零动/8709 'query-token'）·tok 对 callerTokens 表值+callerAuthOn fail-closed·token=(redacted) D-46 照守·证书装配败抛错拒启·wss error 降级零崩·close/state 收尾齐。
- 轴③：gate 白盒 7/7 本席复跑绿·os 族 210/1（**M1=环境 ENOENT 既有**：seat-registry 读 D:\srv\fleet\TriCompany\docs\registry\employee-roster.json 本机缺=sg 侧数据面·改动域零交坐实；base worktree 对照在 workspace 仓不可靠——agent-core file: 依赖 link 缺·文件级全挂·换错误详情归因法定锚）。
- **退修点坐实**：wssServer.listen(wssPort, host) 继承主服 host（server.ts:153 缺省 '127.0.0.1'·main 零传）→wss 绑 loopback→公网不可达→工②目的（跨公网 TUI 直连）落空；log 写死「wss://0.0.0.0:」谎报绑面（假读数族：log≠实际绑面）。
- 修形三件：①TCOS_WSS_HOST env 独立绑址（缺省 '0.0.0.0'·wss 语义=公网暴露面·query-token fail-closed 兜底在链）②**8708 主服 host 照役零动禁同切**（gate=open 零鉴权面公网暴露=安全红线）③绑址 log 随实际 address() 如实打。白盒补两案：TCOS_WSS_HOST 缺省断言+绑址 log 如实断言。

## 工③设计段：方向全认·候落码

- registry 形（SeatActionDef+registerSeatAction 扩展缝）·两级 ACL（THC_SEAT_ACL_TOKENS JSON·未设=拒启全拒 fail-closed·role+token 交叉核对·拒绝面同入审计）·windows driver 两保险（AppActivate False 中止+SendKeys 探针三态）·mac/linux 显式错 exitCode 3——兜底三律全照守·认。
- 门审预注：①--token 参数形=进程列表/history 值面暴露——usage 写「常规走 env·--token 仅应急」②鉴权 token 值面禁入审计卷（keysFace=令文全文 OK·D-46 照守确认）。
- HMAC 签名链候窗债采认（本机静态 token 对表起步·loopback 面风险可控）。

## 版本形裁定

- TriCompany daemon 版本锚=commit hash——**APPROVE**（无 version 字段惯例·0.9.31 语义归 TriRLC TUI 工①·两仓两域清晰）。
- 工③=**独立 bump 0.9.32**（新功能面+ACL 新域·与 0.9.31 渲染修形不同语义域·回滚粒度独立——不并 0.9.31 窗）。

## 工②退修复审：ACCEPTED（2027-01-02 00:22:48+08 现查粘）

- tip=7e5f243（f02a5b8+退修追加·单件对 server.ts 19+/5-+wss-gate.test.mjs +23）——退修三件码面正形：TCOS_WSS_HOST 缺省 0.0.0.0（opts.wss.host 注入缝同构）·8708 主服 host 照役零动（两 server 各自 listen host）·绑址 log 随 address() 如实（state 增 wss_host 同源——谎报词面销）。
- gate 白盒 9/9 本席复跑绿（W8「不继承主服 loopback」断言=退修②语义白盒化）。
- os 族 flaky 族判读：本席三轮复跑 fail 集漂移（全量轮 #153/#202·单文件轮换 #20 游标读写）——并发竞争 flaky 族坐实·零确定性码面关联·改动域零交·不阻门。**flaky 治理挂账候窗**（并发竞争根因勘·STE 面候排·非阻塞）。
- readiness=ACCEPTED：SDE 推装链放行（证书物料 SAN IP=39.108.232.105+env 含 TCOS_WSS_HOST+推装重启进程内生效验证）→安全组 8709 开=BOD 面→CEO 新窗 wss 直连终验（锚=wss accept caller=tui 可读+渲染生效+8708 照役零回归三合一）。

## 工③门审：ACCEPTED（随记 2027-01-01T16:27:57Z 现查粘）

- 对象：TriRLC dev f7f0a2b（base=45abe8b·5 文件 +588/−2·base 祖先 OK）——thc-seat.ts 新模块 335 行+args 接线+cli-thc 分派+白盒 196 行+0.9.32 bump（独立 bump 照裁）。
- 码面 335 行全读绿：registry 形（SEAT_ACTION_REGISTRY clear/stop 两件+registerSeatAction 重复注册拒+扩展缝）·ACL 链 fail-closed 全正形（parseAclTokens 未设/空表/解析败=null 全拒·tokenIdentity 反查唯一匹配零/多命中=null·role 交叉核对 mismatch 拒·minRole CEO 恒通）·审计五要素 token 值面零入卷（门审预注②实锚）·windows driver 两保险（AppActivate False→exit 4 零盲发+SendKeys 再探 verified 三态 null 如实）·EncodedCommand UTF-16LE 零转义面·mac/linux stub 显式错 exitCode 3+未知平台 fail-closed 同族·usage 门审预注①入卷（--token 仅应急）·deps 注入缝齐·exitCode 语义 0/1/3/4 清晰。
- 轴③：seat 白盒 15/15+npm test 全量 1006/5 本席独立复核精确吻合（=0.9.31 基线 991+新 15·5 fail 照卷锚）。
- 裁点收口：TD-F5 stop 令文词面（保守收尾形结构合理·词面确认面转 BOD/CEO·不阻推装——buildKeys 词面可随调零动码面）；TD-F6 THC_SEAT_WINDOWS 真机调形=部署随件；ACL env（THC_SEAT_ACL_TOKENS）配置归部署段 SDE 链 env file 正形（值面零经会话面·TCOS_CALLER_TOKENS 先例同构）。
- 推装目标=0.9.32（含 0.9.31 线·TABLET 位 thc 一次到位）·真机验收锚=thc seat clear 全链（含鉴权拒绝面）+审计卷真机落卷。

## 工④+工⑤方案裁（随记 2027-01-01T17:20:47Z 现查粘）

- **工④（wss TLS 直连·A 案最后一块）主案 APPROVE·B 案裁否**：根因采信（内建全局 WebSocket 构造零 dispatcher 透传=NODE_EXTRA_CA_CERTS 不生效·BOD 探针链实证）·npm undici 显式 Agent connect ca 正形绕法·校验照开（rejectUnauthorized:true+链+hostname——§1659 裁否形同轴）·undici=内建同源实现 on* 面同族（0.9.28 换腿语义照守·§1654 病线不触）·B 案自管 TLS socket=回自研老病线否·LE 域名证书终极形候域名窗照录·ws:// 隧道面内建照役零动·零配错信可读化+ca 读败 fail-closed 认。版本 0.9.33·白盒三分支形（ws 零动/wss+ca 透传/ca 读败显式拒）·真机 101 锚=SDE/BOD 复测面。优先序照守工④先落（CEO 三窗候用）。
- **工⑤（渲染卡片形·r-ink-tui 能力对表移植）方向 APPROVE·版本 0.9.34 独立**：readline 直出环境组件形不适（§1544 先例）·符号态三形（●dim 流式中/●solid green 定稿/∴ activity）CC 对齐·卡片=符号+两空格缩进（非 Box 零宽度引入）·renderMarkdownAnsi v2 块级分型（代码块/表格照守·普通段补齐同构）·renderMessages 同源升级回归零损锚。验收锚预注：视觉面=CEO supreme 实窗手测（UI 交付渲染验证门·工①锚族同形）+r-ink-tui 行为对表白盒。

## 工④+工⑤门审：双 ACCEPTED（随记 2027-01-01T17:35:09Z 现查粘）

- **工④（7d274e8·0.9.33 wss 建连工厂）ACCEPTED**：工厂三分支正形（ws:// 内建零动/wss+THC_TUI_WSS_CA undici Agent connect ca rejectUnauthorized:true 校验照开/零 CA 一次性错信内建默认链照真）·WssCaLoadError fail-closed 停腿零重连（tui catch CA_LOAD_FAILED）·undici 6.29.2 package+lock 双锁定·WS 白盒 5/5 绿。
- **工⑤（e140e73·0.9.34 渲染卡片形）ACCEPTED**：● 三态齐（活行 dim●/定稿 solid green 32m●/结构块 ● code dim cyan+● table dim yellow——色码两档亮度族合规）·卡=符号+两空格续行缩进（renderOne 两分支同构）·围栏零出+代码原样保形照守·正文段零符号（刷屏防·TD-F7 候 CEO 实窗取舍认）·定向 76/0 全绿（MD8-11+现役形状断言随 v2 同步）。
- **读数勘定（并行窗撞读族）**：工④全量一/二轮 1009/7（TT-W2+MD1 fail）=工⑤落码窗工作区在途态撞读——三轮零命中+四轮 1015/5 收口后纯 5 既有坐实=工④码面零回归（单文件 38/0 独立锚）。教训注：npm test 全量读数须避开并行落码窗·撞读判据=fail 集跨拍漂移+单文件对照绿。
- **推装形裁：SDE 一次装 0.9.34**（含 0.9.31→0.9.34 全线·TABLET 位一次到位·阶梯装无必要）·部署随件三行（cert 副本+THC_TUI_WSS_CA env+TUI 重启窗）·双终验锚=真机 101（wss 直连断线止+收发实测·BOD 探针链复测对表）+工⑤视觉面 CEO 实窗手测（TD-F7 观感随调）。

## 0.9.35 回修门审+②③⑤方案裁（随记 2027-01-02T02:06:13Z 现查粘）

- **①④回修（7da5455·0.9.35）ACCEPTED**：bug① ● 块符号纯视觉化（类型名词面摘除——`● table`/`● code`→`●`·色分保留 code cyan/table yellow=类型可辨+名词零漏出·结构词汇禁入 UI 纪律正形回修）·bug④ 表格 EAW 显示宽修正（displayWidth 逐码点累加+widths/pad 双面 EAW 化——padEnd 按 length=中文全角宽差列错位实锚修·度量随真目标=终端显示列·get-east-asian-width 现役依赖零新增）。渲染族 76/0+全量 1015/5 本席复核精确吻合。SDE 推装随令（TABLET 位 0.9.35）。
- **③活行 markdown 渲染=裁活行保持 raw**（CC 同形·现役照守零新码面）——判据：b) 轻渲染=半成品感·c) 全渲染=列宽抖动+半开围栏闪烁+逐 chunk 重渲染性能——三候选唯一零负收益形=a·对标结论（CC=流式纯文本+完成后渲染）支持。
- **⑤卡形首行换行=暂不改候 CEO 实窗采集（TD-F8 挂账）**——council 流=多席并发密度敏感面·AgentPanel 对标=单 agent 面板语境非流语境·密度优先现役形照守。
- **②输入回显重复=候 CEO 三窗实勘后定**（FSD 实勘预 seen 链照役·观感真形候选 a1 回执行降噪/a2 本地信滤采证据后裁）——②⑤统一实勘采集一次定两案。

## 0.9.36 窗①修形门审：ACCEPTED（随记 2027-01-02T02:39:10Z 现查粘）

- 对象：b751c1c（base=7da5455·4 文件 +52/−36·base 祖先 OK）——⑤卡形分行+● 同行语境回修（CEO 实窗拍板·CTO 裁形照落）。
- 码面正形：● 同行语境（表首行 ri===0 形+代码块 codeFirstLine flag——零孤行·dim yellow/cyan 色分保留·类型名零回加）·卡形分行（renderOne re:/主两分支+renderChunkFinal `from>` 头行+bodyBlock 全缩进·空行零缩进正形·fresh 尾注照守）。
- 轴③：渲染族 76/0（形状断言族 13 件随形）+全量 1015/5 本席复核精确吻合。
- 知情采认注：thc-meeting.ts:311 旧 inCode 分支一行残留（新分支先命中=unreachable 死代码·功能零差零断言引用）——**TD-F9 挂账随下窗清理**（卫生档非缺陷档·不阻推装）。
- readiness=ACCEPTED：SDE 推装随令（TABLET 位 0.9.36）→CEO 复验窗①收口。止血线 0.9.31→0.9.36 六连·复验收口后封窗。

## 0.9.37 ● 语义归位门审：ACCEPTED（随记 2027-01-02T03:03:49Z 现查粘）

- 对象：0395446（base=b751c1c·5 文件 +44/−50·base 祖先 OK）——● 语义归位回修（CEO 语义实锚批·裁 a+b 组合）。
- 码面正形：消息流 ● 全撤（表格/代码块/活行 `·` 回形/定稿 green 前缀四点——缩进卡+EAW 列宽+分行形三项窗①过项照守不回退）+activity 相位分符归位（thinking=∴/tool_use=● 一一对表 r-ink-tui 两相位两符号）。
- **语义论据采信**：● 在 CC/r-ink-tui=工具动作行标记（agent loop UI·● Bash(...) 形）非 markdown 块装饰符——聊天消息流无工具循环=● 元素不适用——D-127 对标读语义层不只形式层教训正形落卷（0.9.34 实现形=对标形式层借用的语义错位实锚）。
- 轴③：渲染族 76/0（● 断言零残留+照守断言留·TT-M1 表格 3 行算术修正采）+全量一轮 1014/6（撞读族）→二轮 1015/5 纯 5 既有照卷锚=零回归坐实。
- readiness=ACCEPTED：SDE 推装随令（TABLET 位 0.9.37）→CEO 复验窗①收口候选。止血线 0.9.31→0.9.37 七连·复验收口后封窗序照守。

## 0.9.38 工⑤三修门审：ACCEPTED（随记 2027-01-02T03:54:01Z 现查粘）

- 对象：029f1e4（base=0395446·5 文件 +74/−13·base 祖先 OK）——bug③ 双文回修+①activity 内容展开+②activity 落屏留痕（CEO 实窗设计令三修）。
- 码面全正形：bug③ 双向修（发信侧 objective 空=零 body wire 面·title 落 body 双行实锚销·「——」拼接退役·refs.objective 照守；渲染侧旧信兼容剥首行 trim 对比·在库旧信双文防）+①activity 摘要（thinking 带摘要空占位照守·tool_use 直显·内容质量面=council-acp 上报侧如实注）+②落屏留痕（即时 out 一行零 \r 活行·同 seat 同 label 防重·零 journal 零 seen=屏面留痕非存储面·CEO 样例分行视觉分层照落）。
- 轴③：全量 1019/5 本席复核精确吻合（1015+BG4）+白盒 42/0。
- readiness=ACCEPTED：SDE 推装随令（TABLET 位 0.9.38）→CEO 复验窗①三修观感收口。白名单落码毕知会收（TriMMC 446b1b3·交接单 SDE=链序正形）。止血线 0.9.31→0.9.38 八连·复验收口后封窗序照守。

## 0.9.39 P0 发信回归急修门审：ACCEPTED（随记 2027-01-02T10:30:57Z / 18:30:57+08 现查粘）

- **触发红检与 CTO 门审自领**：0.9.38（029f1e4）为销 subject+body 双文，在无 --body/--objective 时省略 wire payload 的 body 字段；而 TriCompany 服务端 supreme-council.ts:301,333-334（checkStr(b.body, body, 8000)）强校验 body 必填非空，致 CEO 自然语言发信 100% 拒 400 body_required。**本席自领**：11:52 门审 0.9.38 仅审客户端 diff，漏核服务端 receiveMessage 校验契约，放行了违约改动——门审清单自此增补硬条款「凡改 wire payload 字段增删，必核服务端校验函数实锚」。
- **对象**：TriRLC dev 57371e7（base=029f1e4·5 文件 +105/−13·祖先断言 OK）。
- **生产码面全读绿**：①dispatchAction 恢复恒发非空 body（action.body ?? (action.objective ? action.objective : action.title)），严守服务端必填契约，单仓急修、TCOS 零动；②renderOne re: 分支补同文首行剥重（与非 re: 分支同构，零双文）；③acp-client.ts:101-105 补 bodyTrim===subjTrim 去重（防 daemon 重复喂模型）。
- **轴③独立复核**：定向两族（thc-meeting.test.ts + council-acp.test.ts）72/0 + npm test 全量 1022/5 精确吻合（5 fail 全为卷锚既有五项：#83/#86/#135/#199/#244，与本工零关联）。BG1 补服务端 body_required 真校验 mock（防 stub 协议不匹配族再犯）。
- **readiness=ACCEPTED·放行 SDE 推装**：TABLET 位 thc 0.9.39 升级，供 CEO 复验自然语言发信。IPD 骨架窗照裁顺延 0.9.40（§1731 勘正收讫：三路由 minimal/agile/ipd-full 为平行可选分支，路由内部逐阶段完善）。

## 0.9.40 呈现窗门审 ACCEPTED + activity 全链跨仓方案裁（2027-01-02T11:25:12Z / 19:25:12+08 现查粘）

### 一、TriRLC 0.9.40 呈现窗：ACCEPTED（readiness 放行）
- **对象**：`TriRLC` dev `bf97877`（base=`57371e7`·祖先断言 OK·5 文件 `+263/−37`），顺占 `0.9.40`（IPD 骨架窗顺延 `0.9.41`）。
- **生产码面全读绿**：
  - **DEM-039 自回显 b 形+预览兜底（CPO `ae8ef01d0` 四判据全落）**：导出 `truncateDisplayWidth(text, 40)` 复用现役 EAW `displayWidth`（绝不按 `.length` 截断中文）+ `formatSelfMessageReceipt(row)` 单行回执；**`POST /v1/council/messages` wire payload 100% 零动**（守 0.9.39 `body` 必填契约与库全文落库）；`dispatchAction`/首绘/poll/ws 四入口全同构单行回执（同步修补 ws 入口漏传 caller 盲区）；他席消息卡（`from !== caller` 或无 `caller`）100% 零变。
  - **activity `❯` 前缀 bug 修形**：导出 `formatPromptClearPrefix(promptVisible)`；`startMeetingTui` 追踪 `promptVisible`，异步写屏统一经 `emitLine` 先清行首 `❯ ` 再输出并以 `rl.prompt(true)` 重绘（保留用户未提交输入缓冲）；`council_chunk` `done` 空应答分支亦补 `showPrompt()` 零悬空；`alreadyStyled` 守 TT-C3 零双层 ANSI 字面。
- **轴③独立复核**：`npx tsc -p tsconfig.json --noEmit` 绿；定向两族（`thc-meeting.test.ts` + `thc-meeting-tui.test.ts`）**87/0 绿**；`npm test` 全量 **1027 pass / 5 fail 精确吻合**（=1022 基线 + SR-1~5 新 5；5 fail 全为卷锚既有五项 #83/#86/#135/#199/#244，零回归）。
- **readiness=ACCEPTED**：放行 SDE 推装 TABLET 位 `thc` 0.9.40 供 CEO 实窗验收。

### 二、activity 思考/工具内容全链跨仓方案（`ce34e27b9`）：三点 APPROVE（另窗跨机协同）
- **实勘采信**：上游 TCOS `dsh 0.3.0-rc.4` 已完整下发 `agent_thought_chunk.content.text` 与 `tool_call.rawInput`；主丢弃点在 `TriRLC/src/council-acp/acp-client.ts:118-130`（硬编码丢弃文本与 `rawInput`，且 `prevPhase` 同相位节流吞掉第 2 个起所有连续工具调用）；中游 `TriCompany/src/os/server.ts:960` 与 TABLET `thc-meeting-tui.ts:372` 两处硬截 80 字过窄。
- **裁①（数据提取+格式化+D-46 脱敏硬门）APPROVE**：`acp-client.ts` 补 `summarizeThoughtText`(120 字) + `summarizeToolCall`（对标 `ToolCallLine` 抽 `command`/`file_path`/`pattern`/`query`/`url` 拼 `Bash(cmd)` 形）。**D-46 一票否决硬门**：出口必过敏感参数脱敏（`token=`/`authorization:`/`x-tos-caller-token`/`x-internal-token`/`Bearer `/`sk-`/`ghp_`/`password=`/`secret=`/`api_key=`/URL userinfo 及 `-H`/`--token`/`--password` 后值整段替 `[REDACTED]`，宁过掩不放过，白盒正负向必覆）。
- **裁②（节流精化形）APPROVE**：`tool_call` 改按 `toolCallId` 去重（连续多工具逐条可见零吞并）；`agent_thought_chunk` 累积 `thoughtBuf`，首句或满 60 字 emit 一次，遇 `tool_call` 重置 `thoughtBuf` 允许下段思考再 emit（总限每轮对话思考最多 4 次防极端刷屏）；`tool_call_update` 仅 `failed` 补发。
- **裁③（跨机另窗+TD-F14 硬前置）APPROVE**：三端仅放宽 `summary` 截断 80→180 字（零增删 wire 字段，100% 向前向后兼容），独立跨机窗不混 0.9.40/0.9.41。**TD-F14 硬前置**：推装前必核 TCOS `/srv/fleet/council-acp-tos` git lineage 并实抓一帧 `dsh 0.3.0-rc.4` 真 wire 验证 `rawInput`——改动必回流 `TriRLC` 源仓构建推装，禁只改运行副本致同源分叉覆写。

## activity 跨仓窗双仓门审：ACCEPTED（2027-01-02T11:38:45Z / 19:38:45+08 现查粘）

- **TD-F14 硬前置双闭合销项（卷 `5a5b4d4b8`）**：①TCOS `/srv/fleet/council-acp-tos` overlay 目录逐文件 sha256 与本机 `TriRLC` 比对零现场私改（唯一 17 行 diff 恰为 0.9.39 刚加的 6 行同文去重）；②`dsh 0.3.0-rc.4` 36 会话 zstd 解压实抓 958 条真实 `tool/call` wire 键形（`bash` 876 键 `['description','command']`、`read` 34 `['file_path']`、`grep` 15/`glob` 7 `['pattern']`）。
- **仓① `TriRLC` dev `e54068a`（`0.9.41`·base `bf97877`·5 文件 `+384/−26`）ACCEPTED**：
  - 生产码面全读 + D-46 脱敏红队自检过：`redactSensitiveText` 覆全族（URL userinfo / 带引号与无引号敏感 KV / 系统 auth 头 / CLI flags / `Bearer`/`Basic` / `sk-`/`ghp_`/`glpat-`/`xox-`），**先脱敏再截断**防跨边界半截漏掩且二次调用幂等（轻注：未登记自定义头 `-H "X-Custom-Token:..."` 随下窗可扩，不阻本门）；`summarizeThoughtText`(120 字) + `summarizeToolCall`（`Bash(cmd)`/`Read(path)`/`Grep(pattern)` 等双形态）；节流精化形（`toolCallId` 去重零吞并 + 思考首句/60 字 emit/遇工具 flush 短思考重置缓冲/每轮 4 次封顶 + `tool_call_update` 仅 `failed` 补发）；TUI 180 字对齐+滤旧占位 `'思考中'`。
  - 轴③独立复核：`tsc --noEmit` 绿 + 定向三族 **119/0** + `npm test` 全量 **1031 pass / 5 fail 精确吻合**（=1027 基线 + AC-1~4 新 4；5 fail 全卷锚既有，零回归）。
- **仓② `TriCompany` dev `efc7215`（commit hash 锚·base `814b4ed`·2 文件 `+75/−1`）ACCEPTED**：
  - `src/os/server.ts:980` 纯 `.slice(0, 80)` → `.slice(0, 180)`，零增删 wire 字段，100% 向前向后兼容。
  - 轴③独立复核：`tsc --noEmit` 绿 + `ws.test.mjs` **9/9**（含 `WS-7b`）+ `os` 族 `210/4`（M1 卷锚既有；3 并发 flaky 单跑 `ws.test` 9/0 + `workflow-plane.test` 17/0 全绿坐实，零回归）。
- **readiness=ACCEPTED·放行 SDE 三端协同推装**：TCOS `/srv/fleet/council-acp-tos`（从 `TriRLC` 源仓构建同步+重启 `council-acp-{cos,coo}.service`）+ TCOS `TriCompany`（`efc7215` rebuild+重启 `tcos`）+ TABLET 位 `thc 0.9.41`。IPD 骨架窗顺延 `0.9.42`。

## 0.9.42 自回显双行急修门审 ACCEPTED + 回合终态指示技术预裁（2027-01-02T12:04:36Z / 20:04:36+08 现查粘）

### 一、TriRLC 0.9.42 自回显双行急修（`9efa919`）：ACCEPTED（readiness 放行）
- **对象**：`TriRLC` dev `9efa919`（base=`e54068a`·祖先断言 OK·3 文件 `+61/−8`），独占 `0.9.42`（IPD 骨架窗顺延 `0.9.43`）。
- **根因实锚**：TCOS `server.ts:811` 在写 HTTP POST 响应前先同步 `broadcastCouncil`，低延迟 wss/poll 先于 `runMeetingAction(...).then()` 到达 TUI 渲染第 1 行并 `seen.add(id)`，随后 `.then()` 未查 `seen.has(mid)` 再输出第 2 行同文暗色回执。
- **生产码面全读绿**：导出 `claimSendReceipt(seen, msgId)` 跨入口原子认领（已 seen 返 `false` 跳过，未 seen 登记 `seen.add(id)` 返 `true`，无 mid 的失败/ruling/state 恒放行）；零动 wire payload、零改 server、零损数据面。
- **轴③独立复核**：`tsc --noEmit` 绿 + 定向两族 **89/0 绿**（含 SE-1 五路径竞态 + SE-2 源级守卫）+ `npm test` 全量 **1033 pass / 5 fail 精确吻合**（=1031 基线+2；5 fail 全卷锚既有，零回归）。
- **readiness=ACCEPTED**：放行 SDE 推装 TABLET 位 `thc 0.9.42`。

### 二、回合终态指示设计候选（`44c998645`）：技术面预裁=先 A 后 C（候 CPO 会签后落码）
- 采认单 agent（CC/`r-ink-tui`）vs 多席并发聊天室（最高会议 TUI）的 D-127 语义辨析。
- **技术面路线**：采 **先 A 后 C**——一期候选 A（单仓 `TriRLC` 零改协议：per-seat 状态机 + 流内 `✓/⚠/○/✗` 收束行 + 30s/120s 静默看门狗），二期按需升候选 C（跨仓接 `council-acp` 精确 `stopReason`/`elapsedMs`/`failCount` 无缝换数据源）。
- **一期 A 四条架构硬约束**：①状态机独立纯函数模块（如 `thc-turn-state.ts`）；②看门狗定时器必 `.unref()`（防阻 `/quit`）且在 `rl.on('close')` 与席位收束时必 `clearTimeout` 防泄漏；③全部输出走 `emitLine(..., true)` 零光标争抢；④色码严守 TT-N3 两档亮度白名单。产品符号/文案/阈值待 CPO 会签定稿后落码；CPO 未签前 FSD 优先推 IPD 骨架窗 `0.9.43`。

## 0.9.43 回合终态指示 A 一期门审：ACCEPTED（2027-01-02T12:25:59Z / 20:26:00+08 现查粘）

- **对象**：`TriRLC` dev `6f26b28`（base=`9efa919`·祖先断言 OK·4 文件 `+738/−4`），占 `0.9.43`（IPD 骨架窗顺延 `0.9.44`）。
- **生产码面全读绿**：
  - 独立纯模块 `src/cli/thc-turn-state.ts`（358 行·零 stdout 副作用）+ `src/cli/thc-meeting-tui.ts`（26 行薄接线）。
  - **CTO 四硬约束全落**：①独立纯函数模块；②全部看门狗定时器强制 `.unref()` + `onMessage`/`onChunkDone`/`onExplicitTurnEnd`/`dispose()` 全清 + `rl.on('close')` 必调 `dispose()` + Windows `setTimeout` 1ms 早醒按剩余时长自补排与迟到越过 `abortMs` 直升 `✗` 封顶防连吐；③全部同步收束行与异步 `onWatchdog` 经 `emitLine(..., true)` 保 `❯ ` 缓冲，空分支补 `showPrompt()`；④色码仅 `32m/33m/31m/2m/0m` 严守 TT-N3 两档白名单 + TUI 零新增 ANSI 字面守 TT-C3。
  - **双向到达序幂等核验**：`council_message` 先到 `onMessage` 收束后，`chunk done(hasBody=true)` 返回 `null` 不双行；反向 `chunk done(hasBody=true)` 先到收束后，`council_message` `onMessage` 返回 `null` 同样不双行。
  - **CPO `45f30e106` §三四判据全对表**：四形（`✓`/`⚠`/无回复必显 `○`〔含 0-activity 静默止链正交例外〕/0-activity 快回复免行）+ 30s/120s 静默看门狗（带 `末活动 Xs 前` 锚，长活跃工具链零误报）+ 两空格单行视觉统一 + C 二期 `onExplicitTurnEnd` 无缝换源缝。
- **轴③独立复核**：`tsc --noEmit` 绿 + 定向 `thc-turn-state.test.ts`+`thc-meeting-tui.test.ts` **46/0 绿** + `npm test` 全量 **1039 pass / 5 fail 精确吻合**（=1033 基线+TS 6；5 fail 全卷锚既有，零回归）。
- **readiness=ACCEPTED**：放行 SDE 推装 TABLET 位 `thc 0.9.43` 供 CEO 实窗验收。

## 使用依据

- TriRLC dev 45abe8b+TriCompany dev f02a5b8/7e5f243 码面与测试活体读数（本席独立复跑：npm test 全量/gate 白盒/os 族/M1 错误详情归因/flaky 三轮判读）
- 前卷 cto-gate-review-trilc-0931-20270102.md（工①退修单+base 对照锚）
- §1659 线②两裁（8709 准+NODE_EXTRA_CA_CERTS 替形）·BOD 工② SDE 链随窗形
- 纪律：门不放行权·既有 fail 禁转抄须独立验·D-46/D-94·兜底三律
