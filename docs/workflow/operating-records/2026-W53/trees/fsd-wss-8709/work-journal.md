# FSD 三工工作日志（工①/工②/工③·2027-01-01/02 值守窗）

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W53/trees/fsd-wss-8709/work-journal.md
> syncMode: 工作留痕（毕报已发 BOD/CTO·本件=仓内留痕）
> lastSyncedAt: 2027-01-01T16:15:25Z（2027-01-02 00:15:25 +0800·date 现查原样粘贴）

## 工① markdown 渲染修形（0.9.31）·代码收口毕候复审

- **勘察闭环**（先于码·关键事实链）：
  1. 半成品快照 blob 级复验=TriRLC 工作区同 hash（0fd08f6..f5c130f）零漂移
  2. renderMarkdownAnsi 真身活体（TCOS council.db 真实信 CV-20270101-16fc 喂函数）=加粗 ANSI bold+表格列对齐+raw ** 零残余全绿——渲染函数零洞
  3. 时序实锚（TriRLC council-acp/daemon.ts feedAndCollect）：正式信 POST:215→done 收口:227——**done 后于正式信广播**→盲接定稿行=双行坐实
  4. 配对实锚（council.db from_seat 分布零 daemon）：chunk 唯一生产者=council-acp feed 腿·席位回复 chunk+正式信并存；daemon 直答零信面
- **实现**：renderChunkFinal 过渲染（半成品形保留）+tui done 分支接线（0.9.19 零调用设计意图补全·先取 buffer 后删）+**双向去重对** finalByRef/seenFinalByRef（refs.reply_to+from_seat 结构化对应·两 map 各防一向：done 先落/正式信先显 poll 窄窗）+partitionFinalRows ws/poll 两入口统一滤+capRefMap 软上限 FIFO；活行 renderChunkLive 零动（raw 照守）
- **白盒**：thc-meeting.test.ts +7 案（MD1-7）34/34 绿
- **门审**：CTO 轴①②+白盒质量认·退修单一件 TT-W1（词面断言未随实现同步·本工引入）已追加 commit 45abe8b 销·npm test 全量 991/5=目标读数精确吻合·复审候 ACCEPTED
- **教训录**：全量读数须 npm test 正形跑（子集跑法漏步实锚·142/143 vs 990/6）——自测门禁自此照 package.json test script 正形

## 工② A 案 wss 8709 ·代码收口毕候裁

- **勘定**：daemon 真身=TCOS 机（本机 8708=SSH 隧道实锚·PID 2719285 `node dist/src/os/server.js`·cwd /srv/fleet/TriCompany）；TUI 原生 WebSocket（undici）零自定义头能力→token 走 query；现役 ws 握手零 token 校验（8708 隧道内 localhost 假设——照役零动）
- **实现**：opts.wss 注入缝（path/pem 二选一·T-16 同构）+upgrade handler 工厂化 acceptWs（8708 gate=open 照役/wss gate=query-token 对 callerTokens 表值集·callerAuthOn=false fail-closed）+token 值面零出 log（D-46）+证书装配败抛错拒启+listen/close/state wss 扩展+main-guard env 组装（TCOS_WSS_CERT/KEY 双配=起·TCOS_WSS_PORT 缺省 8709）
- **白盒**：wss-gate.test.mjs 7 案（W1-7）全绿；os 全量 206/211（M1=既有 stash 实锚·FADE008-08=并发 flaky 单文件 7/7·改动域零交）
- **物料**：TCOS 证书已落（/srv/fleet/TriCompany/tls/·SAN IP 39.108.232.105·365 天）——SDE 随件=deploy-handoff.md（同树）
- 版本形裁定案：TriCompany 无 version 惯例·daemon 版本锚=commit hash·候 CTO 裁

## 工③ thc seat 高危操控 CLI（registry 形）·落码毕提审（0.9.32）

- 设计段呈 CTO→方向全认+门审预注两点（--token 应急指引入 usage·token 值面禁入审计卷 D-46）→落码 TriRLC **f7f0a2b**（0.9.32 独立 bump 照裁）
- registry 形（初始 clear/stop+registerSeatAction 扩展缝·CLI 骨架零改）+windows driver 实实现（powershell EncodedCommand 零转义面·§1681 两保险）+mac/linux 显式 stub（exit 3）+ACL 两级 fail-closed+审计 JSONL 五要素（token 零入卷 A6 实锚）
- 白盒 15/15+npm test 全量 1006/5（=基线 991+新 15）——门审在链
- 新债：TD-F5 stop 令文词面候 CEO/BOD 确认·TD-F6 真机窗标题映射值面候部署实测调形

## 时刻线补记（00:15 现查后轮）

- 工①CTO 复审 **ACCEPTED**（45abe8b·991/5 精确吻合）→SDE 推装交接（TABLET 位 thc 0.9.31）
- 工②CTO 复审退修单一件（host 架构级：wss listen 继承主服 loopback→公网不可达+log 写死 0.0.0.0 谎报）→三件修形落码（TCOS_WSS_HOST 缺省 0.0.0.0/主服照役零动禁同切/state wss_host 如实同源）+W8/W9 两案→**复审 ACCEPTED**（tip=7e5f243·gate 9/9）→SDE 推装交接
- flaky 族判读（CTO 三轮复跑 fail 漂移坐实）=并发竞争族·挂账候 STE 治理窗（TD-F4 面）

## 工③门审 ACCEPTED+三工全放行补记（2027-01-02 00:27+08 date 现查）

- 工③ CTO 三轴复审 **ACCEPTED**（335 行全读绿·1006/5 独立复核精确吻合）——0.9.32 readiness 放行
- 裁点收口：TD-F5 stop 词面确认转 BOD/CEO（已转呈·不阻推装）；TD-F6 窗标题映射随测随调；ACL env 配置归 SDE 链部署段（env file 正形·值面零经会话面·TCOS_CALLER_TOKENS 先例同构）
- 推装目标升级：TABLET 位 thc **0.9.32 一次到位**（含 0.9.31 线）——SDE 已接单
- 三工终态=代码面全 ACCEPTED·真机验收三窗候 SDE 推装毕（CEO supreme 渲染终验/wss 直连实测/thc seat 真机全链）

## SDE 推装收口回执采录（2027-01-02 00:41+08 回执·三件一窗全绿·sde-0929·e3519565b）

- **工①**：TABLET thc 0.9.32 在装（升级令覆盖·0.9.31 单作废）——探针 --version+renderChunkFinal 接线（tui=2/meeting=1）+seat --list 动作集全绿
- **工②**：TCOS wss 8709 全链毕·三确认已呈 BOD（绑址 0.0.0.0:8709 进程内实锚/TLS Verify=0+SAN 生产 IP/token 101-destroy 双面/8708 零回归）
- **工③**：TABLET ACL 已配（registry User env 双 token 程序化生成+审计卷单点正形）·token 档=D:\Code\ai\.thc-seat\seat-tokens.json（值面零经会话面）·真机探针全绿（错 token 拒/零 ACL 拒/真凭据过闸至激活闸中止零盲发 exit4/审计 3 行 token 零入卷双向/stub 双错）
- **SDE 三勘误采录**：①TCOS_CALLER_TOKENS 表无 tui 键（现键族 10 席）——「表值任一」实证可通 101 ②证书 SAN 仅含生产 IP——直连零障碍（回环探测才需 checkServerIdentity 覆写）③fleet 通道 systemctl restart 被 polkit 拒→**root（star-city-root）通道重启成功=后续 wss 运维窗正形**
- **真机终验三窗转呈 BOD**（msg d13c6238·00:41:50+08 date 现查落款）：①CEO supreme 渲染终验 ②CEO 新窗 wss 直连（env 全形随信）③thc seat 真机全链（新壳 User env+token 档·非作者门）

## 工④⑤落码毕提审补记（2027-01-02 01:34:01 +0800·date 现查原样粘贴）

- **工④**（0.9.33·TriRLC 7d274e8）：undici 6.29.2 锁定+createMeetingWebSocket 工厂（wss+THC_TUI_WSS_CA=undici 显式 dispatcher 校验照开——根因=内建全局 WebSocket 零 dispatcher 透传·BOD 探针链实锚）·ws:// 零动·CA 败 WssCaLoadError fail-closed 停腿——白盒 WS1-5 5/5+全量 1011/5——CTO 主案 APPROVE 照守·提审在链
- **工⑤**（0.9.34·TriRLC e140e73·独立 bump 照裁）：● 三态符号（活行 dim/定稿 green/∴ activity·ToolCallLine+ThinkingLine 对表）+renderMarkdownAnsi v2 块符号（code cyan/table yellow·两空格缩进卡非 Box）——readline 直出对表移植（§1544 照守）——白盒 MD8-11+现役 4 件形状断言随 v2 同步（语义照守勿绕）+全量 1015/5——提审在链
- 新债 TD-F7：「每段前符号」落形=结构块段读（正文段零符号）——CEO 实窗观感随调（v2 符号映射面一行调）
- CEO 三窗实测回流转达采录：渲染 raw 消失=工①修形生效✓；wss 1006=BOD 根因实锚（工④修）；thc seat token 缺=操作面（已补全）

## 工④⑤双 ACCEPTED 补记（2027-01-02 01:35:19 +0800·date 现查原样粘贴）

- 工④（7d274e8）+工⑤（e140e73）CTO 双 ACCEPTED·0.9.34 readiness 放行
- 推装形裁：SDE **一次装 0.9.34**（同包含 0.9.31→0.9.34 全线·TABLET 位 npm 装最新即达·阶梯装无必要）——SDE 已交接
- 并行窗读数面变体实录：CTO 复审一/二轮撞工⑤落码窗（1009/7=工作区在途态撞读）→三轮零命中+四轮 1015/5 坐实——**并行窗门审读数=多轮+定向单文件锚定形**（教训录）
- 双终验锚候推装：wss 真机 101（1006 应转·BOD 探针链复测）+CEO 卡片观感实窗（TD-F7）
- 五工（①渲染/②wss daemon/③thc seat/④wss 工厂/⑤卡形）FSD 交付面全收口

## SDE 0.9.34 装毕回执采录（2027-01-02 01:42+08 回执·sde-0930·debb60a6f）

- **wss 直连 101 双锚绿**：真公网直连 OPENED（undici dispatcher 分支）→断线止 code=1000 wasClean——**A 案全线通**（工② daemon+工④ TUI 面）；零 CA 面=一次性可读注+自签必拒 ✓
- 三工艺反馈采录：①工厂 env 形=TUI 层读 env 传参（工厂纯面·直调须显式 opts.caPath——零 CA 静默分支候选债 TD-F8）②overlay 推装形自此须**依赖漂移对表步**（undici 落位·sde-0929/0930 判据入档）③cert 副本 BOD 预置位 sha256 对表逐字节等+「0.9.33+ 推装序 undici 先行」工艺注（overlay 后顶层 import 砖化数分钟窗如实段）
- 候 CEO 三窗复测：wss 直连 101 观感+工⑤卡片观感 TD-F7+seat 全链调用侧

## 渲染五条 bug 清单轮（2027-01-02 09:56:40 +0800 接单·CEO 三窗终验反馈）

- **①④回修**（0.9.35·TriRLC 7da5455）：①● 块符号纯视觉化（`● table` 类型名漏出实锚销——色分保留）④表格列宽 EAW 显示宽修正（padEnd 按 length=中文全角宽差——get-east-asian-width 现役依赖·pad 补显示宽=终端列对齐真目标·显示列度量实锚断言）——白盒 76/0+全量 1015/5——提审 CTO 在链
- **②③⑤方案面呈裁**（设计面候 CTO）：②输入回显重复（预 seen 链实勘照役·真形候选=回执行+正文行观感/❯ 旧文——候 CEO 截图实勘·两候选方案随信）③活行渲染（对标=CC 流式纯文本/ink 流式渲染零抖动——readline 直出逐 chunk 重渲染=抖动+闪烁·三候选 raw/轻渲染/全渲染候裁）⑤卡形首行分行（AgentPanel 头行+正文块对标·密度 vs 卡片纯度权衡候裁）
- 拿来主义纪律照守：②③⑤全部先对标（CC/r-ink-tui/AgentPanel）再呈方案

## ①④ ACCEPTED+②③⑤三案裁补记（2027-01-02 10:06:05 +0800 Hook 现查）

- ①④回修（7da5455·0.9.35）CTO 复审 **ACCEPTED**·readiness 放行——SDE 推装交接（TABLET 位 0.9.35 升级·msg ed07b650）
- 三案裁形：**③活行保持 raw**（CC 同形·零码面照守——b 轻渲染=半成品感/c 全渲染=抖动闪烁性能·a 唯一零负收益）·**⑤暂不改候 CEO 实窗**（密度优先·现役同行形照守）·**②候实勘后定**（预 seen 链照役实勘）——「统一实勘一次采齐」裁形（②⑤同属观感面·一次采集优于逐案猜）
- 实勘采集清单四项随推装单（SDE 面·CEO 三窗复测时采齐→BOD→CTO 一次裁两案）
- 债号如实注：⑤分行挂账=CFO 台账序下轮用 **TD-F9**（CTO 信面写 TD-F8=序笔误如实注·TD-F8=工④工厂直调债在卷）

## 0.9.35 装毕回执采录（2027-01-02 10:10+08 回执·sde-0931·d0dda8456）

- 三探针全绿：--version=0.9.35+● 纯视觉（类型名词面 0/0·纯 ●×3）+**EAW 列齐双向实证**（新公式 39/39/39 列齐·旧 padEnd 46/44/49 错位复现——装后依赖语境双向实锚=bug④ 根因+修形双证）
- 推装流水（夜至晨四窗全绿）：0.9.32→8709 wss→0.9.34→0.9.35·TABLET 位零陈旧进程·回滚锚族 0.9.30/0.9.32/0.9.34 三代在位
- 实勘采集四项归属=CEO 三窗复测面（SDE 推装毕即具备采集条件·BOD 知会窗随毕报）——②本地配合面（a1/a2 证据）候派工

## 0.9.36 回修轮补记（2027-01-02 10:36:18 +0800·date 现查原样粘贴·CEO 实窗拍板随动）

- CTO 裁改两件（CEO 实勘拍板·优先权终）：⑤卡形分行（renderOne 主/re:+renderChunkFinal 三面同构头行+正文全缩进·AgentPanel 对标——TD-F9 原案照落）+● 孤行回修（块符号并块首行行首——`●  表首行`/`●  首行代码`·ToolCallLine 同行语境形——零孤行·类型名零回加·色分保留）
- TriRLC **b751c1c**（0.9.36）——形状断言族全动 13 件随形（语义照守勿绕·[新] 标注头行位随形）——渲染族 76/0+全量 1015/5 精确——提审 CTO 在链
- ②候窗②复测证据照守（后管照 CEO 序）

## 0.9.36 ACCEPTED 补记（2027-01-02 10:39:01 +0800 Hook 现查）

- CTO 三轴全过 **ACCEPTED**·readiness 放行——SDE 推装交接（TABLET 位 0.9.36·msg 823bff17）
- CTO 知情采认注：thc-meeting.ts:311 残留旧 inCode 分支一行=unreachable 死代码——**TD-F10 挂账随下窗清理**（单行删·零功能差·卫生档非缺陷档不阻装）
- 债号注：CTO 信面写「TD-F9 挂账」=序笔误（TD-F9=⑤分行债已随 0.9.36 落码销）——死代码清理=TD-F10 号正形

## 0.9.36 装毕回执采录（2027-01-02 10:42+08 回执·sde-0932·e4cd7dca7）

- 五词面探针全绿：--version=0.9.36+● 零孤行（独立 push 旧形=0）+● 同行语境（dim 双色接首行=2·黄表/青码）+卡形分行（from> 头行 3 处+正文块全缩进 5 处）
- SDE 读数勘一处如实录：dist 312 行 head 模板内零直连 \n（换行由拼接组入·分行语义同一·观感无碍）——非缺陷如实档
- 依赖零漂移 DEPS-IDENTICAL 判据式直出（overlay 一步装）·TD-F10 死代码候下窗清理单
- **今夜至晨流水终账：五窗全绿**（0.9.32→8709 wss→0.9.34→0.9.35→0.9.36）·回滚锚族四代在位（0.9.30/0.9.32/0.9.34/0.9.35）候封窗统一清理
- CEO 复验窗①采集条件就绪（BOD 知会面随 SDE 毕报）

## 工⑥ seat-halt 入池（2027-01-02 10:48:07 +0800 接单·CEO 裁·低优先候窗）

- seat-halt 组合动作（stop＋clear 链式）——registry 首个新增动作实锚件·`thc seat halt <seat>`·权限与 clear/stop 同级·审计三段留痕（stop 发/clear 发/验证结果）
- 设计预研三要点（候排窗展开）：①schema v2 候选=链式数组形 {keys,gapMs}[]（现役单段 buildKeys 扩展·门审面）②**时序安全语义核心**：clear=丢上下文高危——即发 clear=收尾丢失风险——候选 a 固定间隔（不推荐）/b 两步人工闸 halt-confirm（最硬）/c 即发——候 CTO 裁 ③版本形 0.9.37 沿 bump 候裁（封窗后新件归架构窗 0.9.4x 候裁）
- 排期建议：候 CEO 复验窗①读数+②⑤终裁窗后+TD-F10 死代码清理并窗（同文件卫生面）

## ● 语义归位回修轮（2027-01-02 10:58:53 +0800·date 现查原样粘贴·CEO 10:51 语义实锚批）

- **D-127 对标教训深化实锚**：● 在 CC/r-ink-tui=工具动作行标记（agent loop UI·● Bash(...) 形）非 markdown 块装饰符——工⑤形式模仿未读语义层（形式好看就搬=对标走样）
- 裁 a+b 组合照落（TriRLC **0395446**·0.9.37）：a 消息流 ● 全撤（块符号/定稿前缀/活行三面·缩进卡/EAW/分行三过项照守不回退）+b ● 归位=activity 相位分符（thinking=∴/tool_use=●·两相位两符号一一对表）——白盒七件随形（渲染族 76/0+全量 1015/5）——提审 CTO 在链
- 回修过程质量注：EAW 显示列断言一度字符选错（「量」=列内第二字符非列首——列首字符度量修正）+表格行数算术修正（● 行撤≠行数减）——度量随真目标纪律两犯两修

## 0.9.37 ACCEPTED 补记（2027-01-02 11:03:58 +0800·date 现查原样粘贴）

- CTO 三轴全过 **ACCEPTED**（撤归位正形+语义论据采信+一轮撞读族/二轮纯 5 既有零回归坐实）——SDE 推装交接（TABLET 位 0.9.37·msg a5325d03）
- **止血线七连**：0.9.31→0.9.37（渲染修形/thc seat/wss 工厂/卡形/两轮回修+语义归位）——复验收口后封窗序照守·TD-F10 清理单候选随封窗
- CEO 复验窗①采集五观感点（● 语义观感新入：消息流零 ●+activity 相位分符）

## 0.9.37 装毕回执采录（2027-01-02 11:07:03 +0800·date 现查原样粘贴·sde-0933·e28370d66）

- 四面探针全绿：消息流零 ●（表格黄/代码青/定稿绿三色形 0/0/0+流式 `·` 回形）+activity 相位分符源在
- **journal ● 残面裁定（CTO 三判据·照役留）**：3 处活串不随封窗清——①语义面=动作完成标记实（agent loop UI 语义族适用域内·恰是 ● 正用非走样）②面域=CLI 日志读形非 TUI 渲染面（不在撤形射程）③一致性=清正用当走样清=新走样——17 注释面照役零动·TD-F10 照挂随下窗
- 止血线七连终窗毕·回滚锚族五代在位（0.9.30/0.9.32/0.9.34/0.9.35/0.9.36）·TD-F10 候封窗清理单

## 0.9.38 三修+白名单落码双线轮（2027-01-02 11:52:08 +0800·date 现查原样粘贴）

- **0.9.38 工⑤三修**（TriRLC `029f1e4`·CEO 实窗设计令）：bug③ 双文回修（发信侧 objective 空=零 body 双文根因销+渲染侧旧信剥首行双向修）+①activity 内容展开（thinking 带摘要）+②activity 落屏留痕（out 一行分行分层·零 journal 零 seen 照守）——白盒 BG1-4+TT-Yb 随形+全量 1019/5 精确——提审 CTO 在链
- **sg 白名单落码**（TriMMC `446b1b3`·CTO 裁③并做）：env TRIMC_SOURCE_SEAT_WHITELIST 逗号分隔+十席全表硬缺省+env 覆盖非合并+403 来源标注（两消费点）——白盒 W1-6+全量 675/8/35（echo 件 stash 实锚既有零新增）——交接单发 SDE（msg 5e0a27eb）
- **sg 通道阻塞如实**：本机→sg 22 直连超时——脏差勘定协作请求 SDE（其通道已勘工作区·diff 原样转我码面判定）——硬门照守（脏差不明禁 rebuild·SDE HOLD 照守）
- **裁令序采录**：「20 处 ● 随封窗清」CEO 令 vs CTO journal ● 照役留裁——CEO 优先权终照守（封窗清理单更新 20 处全清·CTO 知会随毕报）

## 0.9.38 ACCEPTED 补记（2027-01-02 11:54:07 +0800·date 现查原样粘贴）

- CTO 三轴全过 **ACCEPTED**·readiness 放行——SDE 推装交接（TABLET 位 0.9.38·msg e0ae49fd）
- **止血线八连**：0.9.31→0.9.38（…→语义归位→三修）——复验收口后封窗序照守
- CEO 复验窗①采集+三修观感（bug③ 单文销/落屏分层/摘要展开）

## sg 脏差判定回执轮（2027-01-02 11:55:28 +0800·date 现查原样粘贴·SDE 通道回执 diff 全量转）

- **判定 a**（outbox.ts roster 三席 c-duty-cos/c-duty-coo/ceo）=§1489 已裁未落卷码**收口进 commit**（sg 侧 fleet commit 分立件·注记三要素齐：CTO 裁+BOD 呈报语+形同构·ceo→trimlc 本地域值席寻址形合理）——毕报义务随件（「呈报 BOD 随毕报」未毕——名册探针读数随部署窗毕报呈 BOD）
- **判定 b**（package-lock）=既有已裁变更（本机 HEAD e812485 同款在案）——**rebuild 自然收照验**（零 stash 零 commit·BOD 随件②正形）
- 硬门解禁：两件判定明→SDE 推装单出（五步+四探针+名册探针分立·env 零配=十席缺省形先役·env file 配置候选 BOD/CTO 面候）——12-29 untracked ledger 文件不在收口面照录
- 判定方法论注：码面判定三要素（裁令注记+形同构+耦合正交分析）——lock 判据=本机 HEAD 同款对表（跨机变更收敛判定形）

## 白名单窗三态采录+lineage 裁形轮（2027-01-02 11:59:18 +0800·date 现查原样粘贴）

- SDE 三态采录：①patch apply 可贴已验（blob 同源判据红=直拷禁·覆 18213ea 风险实锚）②通道抖动窗 HOLD（20 分钟两断·重启成验证失=最劣态判准）③lineage 债呈报（本机 446b1b3 基于 e812485 11-20 旧基·sg 线至 18213ea 12-17 分叉）
- **lineage 裁形（码面主裁）**：本窗 patch apply 照役·整窗收敛=**446b1b3 rebase 到 sg 线**（sg 线名册/收端拓扑业务事实先进·白名单段与 roster 零重叠实证=rebase 预期零冲突）——整窗候排池（与工⑥并池·封窗后）——过渡期纪律=**patch apply 窗形唯一同步通道**（零文件拷贝零直 push·blob 双读入档）
- 新债候选注：两仓 git 收敛=整窗独立债（候排·TD-F11 候号随正式挂账令）

## cron degraded 判读轮（2027-01-02 12:29:06 +0800·date 现查原样粘贴·TCOS 备援通道活体取数）

- SDE 播报采录：整窗脚本铸毕本地在案（230 行断线免疫 nohup 形·七连上传败=连接层长断相 12:20 起）+**备援监控面新发现**（trimmc-tos-register 反向隧道=TCOS:8712→sg:8712·越 ssh 抖动持续可见）+哨 v2 12:43 起周期续试
- **cron degraded 判读**（TriMC cron/service.ts 码面勘+TCOS:8712 活体取数）：degraded=true=聚合判据（max over jobs consecutiveErrors≥THRESHOLD）——≥1 job 连败 3 拍实锚·根因候选=通道抖动连带或既有（**判别窗=通道恢复后读数**：归零=通道因果/仍涨=job 本面病）——零紧急零行动面（daemon 主面 ok·白名单窗零涉 cron）——观测在案候勘
- **活体优先诊断法实战**：TCOS:8712 反向隧道=越 ssh 抖动独立取数形（我侧不经 sg 通道直接判读）——判读回 SDE（msg d672789e）

## 白名单窗三件复核轮（2027-01-02 13:03:18 +0800·date 现查原样粘贴·BOD 复核请领）

- SDE 白名单窗全绿收针采录（sde-0935·sg 分立双 commit 05a2eeb+927ef02·patch blob 链 70e6a0c→716bc9c→**f1b597d7**·NEWPID=1642039·env 十键 KEYS+VALUES 双 IDENTICAL 值面零出）
- **三件复核结论**：①EACCES=属主面非功能面（lock 零变）——follow-up 候窗挂账（与 TD-F10 封窗清并·低）②tsc 双错=**sg 环境面类型漂移实锚**（本机 tsc 实测仅 session-bridge 一错·cron/routes 错本机零现+行号差=两机源码不同态实锚——发射等价成立：源码未变+类型面编译时错+运行时零新增错实证）——挂账随 lineage 整窗收敛 ③cron 判别窗=文件态持久实锚（重启零清零·判别窗干净）——通道恢复后 job 执行拍两向候勘
- 复核毕报 BOD（msg bc0c96eb）——挂账两项随 lineage 整窗债并池

## 0.9.39 P0 红检急修轮（2027-01-02 18:30:36 +0800·date 现查原样粘贴·body_required 回归）

- **根因双实锚**：①supreme-council.ts:301,333-334 `checkStr(b.body,'body',8000)` 强校验 body 必填非空——0.9.38 dispatchAction 省略 body 违约致自然语言发信被拒 body_required（CEO 18:25 实测红检）②BG1 mock fetch 200 掩盖 server 校验=**stub 协议不匹配家族再犯**（CTO 门审自领漏核 server 契约一笔）
- **勘定盲区副产物**：grep `body_required` 全仓零命中=错误串动态拼 `${field}_required`——grep 静态字面漏动态拼串族（教训录）
- **0.9.39 四件裁形全落**（TriRLC **57371e7**·P0 独占 0.9.39·IPD 骨架顺延 0.9.40·TCOS 零动）：①dispatchAction 恒发非空 body（body→objective→title 三级回落）②renderOne re: 分支补同文首行剥重（与普通分支同构）③acp-client.ts:99 body.trim()===subject.trim() 去重（防 daemon 单行信拼两遍喂模型）④白盒 BG1 协议对表真校验 mock+BG5 三路径契约（含 CEO 原句复现）+BG6 双分支零双文+CA-I3 acp 四态去重——定向 72/0+全量 1022/5 精确
- 提审 CTO 快审（msg d313edec）+毕报 BOD（msg fed8b675）——候放行→SDE 推装 TABLET 位 0.9.39

## 0.9.39 ACCEPTED 补记（2027-01-02 18:32:28 +0800 Hook 现查）

- CTO 快审三轴全过 **ACCEPTED**（构成绿+生产码面零瑕疵+定向 72/0+全量 1022/5 独立复核精确·BG1 真校验 mock 认好形）——readiness 放行
- 推装交接 SDE（TABLET 位 0.9.39·msg a1e89cd8·CTO 已同步 BOD 转）→CEO 窗①自然语言发信复测
- **IPD 骨架窗预告接续 `0.9.40`**（§1731 勘正：三路由平行可选分支·路由内逐阶段完善——候 BOD/CTO 派工令开工）

## 0.9.39 装毕回执采录（2027-01-02 18:34+08 回执·sde-0936·5f1d345f4）

- 三探针全绿：--version=0.9.39+发信面恒非空 body 回落形（objective→title 双点位·旧省略形零残）+渲染面单文零双文（re: 剥重同构×4）+acp 去重在装
- 依赖零漂移 DEPS-IDENTICAL（overlay 一步装）·0.9.38 回滚锚在位
- 止血线九连（0.9.31→0.9.39）全装毕——CEO 窗①自然语言发信复测条件就绪（BOD 知会面随 SDE）·**IPD 骨架窗 0.9.40 候令**

## TriMLC 双闸 ACCEPTED + TriRLC 0.9.40 呈现窗 + activity 全链勘定轮（2027-01-02 19:21+08）

- **TriMLC 防御闸双件（`TriMLC dev cc9fa7e`·base `59ca47d`·3 文件 +706/−6）→ CTO 门审 ACCEPTED 放行**：
  - 闸 A（`session-bridge.ts`）：`isPoisonedTempPath` / `sanitizeSpawnEnv` + `sendMessage()` fail-closed 消毒 TEMP/TMP（含清除 `/^te?mp$/i` 防 Windows 大小写覆盖，零 execFile 拒启 `spawn_env_poisoned`）
  - 闸 B（`app.ts`）：`evaluateInteractiveForkGate` + `POST /internal/v1/agents/:id/message` 默认 HTTP 409 `interactive_seat_fork_denied` 禁静默 `--fork-session`（仅严格布尔 `allowFork:true` 放行）；D-125 红线零触碰 `seats-mresidents.json`
  - 并入件② 闭合：`/tasks/:id/close` 404 根因=TCOS 唯一正形路由为 `POST /v1/tasks/:id/close`（CTO 勘正行号 L422·board 鉴权），无 `/v1` 必 404；`TCOS_ESCALATED` 真正直达正身通道（`SendMessage`/`seat-wake-watcher`）零触碰完整保留
  - 自测：定向 12/12 + build 绿 + 全量 845t（838/7，7 fail 经 stash 基线 `59ca47d` 逐文件独立实锚全既有）；勘定卷修正记录已提交 `761a575c2`；交接 SDE 与修 `trimlc-daemon-channel.ps1` 单引号+重启 8713 协同闭环
- **TriRLC `0.9.40` 呈现窗并走（`TriRLC dev bf97877`·base `57371e7`·5 文件 +263/−37·顺占 `0.9.40`·IPD 顺延 `0.9.41`）**：
  - DEM-039 自回显 b 形+预览兜底（CPO `ae8ef01d0` 四判据+CTO 四预注）：导出 `truncateDisplayWidth`（复用 EAW `displayWidth` 40 全角列精准截断）+ `formatSelfMessageReceipt`（`✓ 已发送→<to>·#<id>·<HH:MM>·<首行预览>`）；`dispatchAction` 与 `renderOne`（`from===caller`）全入口同构单行回执；ws 入口补传 `selfViewOpts()`；wire payload 100% 零动（守 0.9.39 `body` 必填契约与数据面全文）；他席卡零变
  - activity `❯` 前缀 bug 修形（CEO §1756 实锚：`❯ ● c-duty-cos bash`）：导出 `formatPromptClearPrefix(promptVisible)`，`startMeetingTui` 追踪 `promptVisible`、所有异步写屏经 `emitLine` 先清行首 `❯ ` 再输出并 `rl.prompt(true)` 重绘；`alreadyStyled` 用 `C_DIM`/`C_GRAY` 守 TT-C3 零 ANSI 字面铁律
  - 白盒：同步 7 条既有断言+新增 SR-1~5 覆全 CPO 四判据+CTO 四预注——定向 **87/0** + build 绿 + `npm test` 正形全量 **1027/5 精确**（1022+5·5 fail 照卷锚）
- **activity 思考/工具内容全链勘定（独立勘定卷 `trees/fsd-activity-content-survey/survey-and-plan.md`）**：
  - 实锚：`dsh 0.3.0-rc.4`（`dsh-acp/lib/index.js`）已完整下发 `agent_thought_chunk.content.text` 与 `tool_call.rawInput`（完整参数）；主丢弃点在 TCOS `/srv/fleet/council-acp-tos`（`acp-client.ts:118-130` 扔掉 `content.text` 硬编码 `'思考中'`、扔掉 `rawInput` 仅取 `title` 工具名、同相位节流吞掉第 2 个起所有工具调用）+ 两处 80 字硬截断
  - 涉跨机跨仓三端（TCOS `council-acp-tos` + TCOS `TriCompany/server.ts` + TABLET `TriRLC` TUI）——依 CTO 排程不并入 0.9.40 单仓窗，方案已呈 CTO 候裁另窗落码（含 TD-F14 独立部署目录核 lineage + TD-F15 `rawInput` D-46 敏感值脱敏红线）

## TriMLC 双闸窗装毕回执采录（2027-01-02 19:25+08 回执·sde-0938·09c314273·NEWPID=17088）

- TriMLC 防御闸双件 `cc9fa7e`（闸 A TEMP/TMP 消毒 + 闸 B interactive 409 禁静默 fork）已推装重启 8713 全绿收针
- 协同闭环全部落位：运维面 §1755（ps1 L15/46/47 单引号修）+ 码面纵深 `cc9fa7e` rebuild rc=0 + D-125 红线 `seats-mresidents.json`（878B）只读复核 m-cos 非 resident 零触碰
- 增补双探针全绿：进程内 TEMP 展开 ✓ + `POST /internal/v1/agents/m-cos/message` 返 409 `interactive_seat_fork_denied`（`state=interactive`/`allowForkRequired=true`/`hint` 全）✓ + `claude agents --json` 15 席 **`m-cos-fork-*` 实例=0** ✓
- 下窗 `TriRLC 0.9.40` 呈现窗（`bf97877`）候 CTO ACCEPTED 即接推 TABLET

## 0.9.40 ACCEPTED + activity 跨仓方案 APPROVE 补记（2027-01-02 19:25:44 +0800·date 现查原样粘贴）

- **TriRLC `0.9.40` 呈现窗（`bf97877`）→ CTO 门审 ACCEPTED 放行**：三轴全过（wire payload 100% 零动 / EAW 40 全角列截断 / 四入口同构+ws caller 补全 / 他席卡零变 / `formatPromptClearPrefix`+`emitLine`+`rl.prompt(true)` / 定向 87/0 + 全量 1027/5 精确）——已交接 SDE 推装 TABLET 位 `0.9.40`
- **activity 跨仓方案（`ce34e27b9`）→ CTO 三点裁定 APPROVE（另开跨机协同窗）**：
  - 裁① 数据提取+格式化（`summarizeThoughtText` 120 字 + `summarizeToolCall` `Bash(cmd)`/`Read(path)`）+ **D-46 一票否决硬门**（两函数出口全族脱敏，正/负向白盒必覆）
  - 裁② 节流精化（`tool_call` 按 `toolCallId` 去重；`agent_thought_chunk` 首句或满 60 字 emit，每次 `tool_call` 重置 `thoughtBuf`，每轮思考上限 4 次；`tool_call_update` 仅 `failed` 补发）
  - 裁③ `server.ts:960` + `thc-meeting-tui.ts:372` 仅放宽 80→180 字；**TD-F14 硬前置**已发 SDE 核明 TCOS `/srv/fleet/council-acp-tos` git lineage + 实抓一帧 `dsh 0.3.0-rc.4` 真 wire 验证 `rawInput`
- IPD 骨架窗（`0.9.41` 候选·§1731 三路由平行分支）候 BOD/CTO 正式派工任务书开工（不抢令）

## 0.9.40 装毕 + activity 跨仓窗双仓落码提审轮（2027-01-02 19:31+08）

- **0.9.40 呈现窗装毕回执采录**（`sde-0939`·`d3168ad85`）：TABLET 位 `thc 0.9.40` 全词面探针绿+依赖零漂移+CEO 实窗验收就绪
- **TD-F14 双前置 100% 闭合（本席+SDE 双通道互证）**：①TCOS `/srv/fleet/council-acp-tos` 勘明非 git 仓（overlay 目录，systemd 双 unit `council-acp-{cos,coo}.service`），逐文件 sha256 比对 `daemon.js`/`main.js` 与本机逐字节一致，`acp-client.js` 唯一差=0.9.39 的 6 行同文去重（零现场私改）②多帧 zstd 解压 36 个 `dsh 0.3.0-rc.4` 会话实抓 958 条真实 `tool/call`（bash 876/read 34/grep 15/list_agents 13/job_* 13/glob 7）与 `reasoning` 块键形——TD-F14 销项
- **activity 跨仓窗双仓落码提交（CTO 三点裁全落）**：
  - `TriRLC dev e54068a`（暂占 `0.9.41`·IPD 顺延 `0.9.42` 候裁）：`redactSensitiveText`（D-46 全族先脱敏后截断硬门·TD-F15 落码）+ `summarizeThoughtText`(120 字) + `summarizeToolCall` + 裁②精细节流（`toolCallId` 去重/思考首句或 60 字 emit/`tool_call` 重置/上限 4 次/`tool_call_update` 仅 `failed` 补发）+ TUI 180 字对齐与 `activityLabel` 卫生——定向 **119/0** + build 绿 + `npm test` **1031/5 精确**
  - `TriCompany dev efc7215`（base `814b4ed`）：`/v1/council/activity` 截断放宽 80→180 + `WS-7b`——build 绿 + `ws.test` **9/9** + `os` 全量 **213/1**（唯 M1 既有）

## activity 跨仓窗双仓 ACCEPTED + 正式推装交接轮（2027-01-02 19:39:14 +0800·date 现查原样粘贴）

- CTO 双仓三轴全过 **ACCEPTED·readiness 放行**：
  - `TriRLC dev e54068a`（`0.9.41`）：`redactSensitiveText` 红队审计通过（附记轻注：未登记自定义头 `-H "X-Custom-Token:..."` 候下窗随扩不阻门）；定向 119/0 + 全量 1031/5 精确
  - `TriCompany dev efc7215`：`server.ts:980` 仅 80→180 零增删 wire 字段；`ws.test` 9/9 + `os` 全量复核零回归
- 版本号 CTO 照裁占 **`0.9.41`**，**IPD 骨架窗顺延 `0.9.42`**（§1731 三路由平行分支形）
- 正式三端协同推装交接单已发 SDE（TCOS `council-acp-tos` overlay + 双 unit root 重启 / TCOS `TriCompany` 防覆 wss 双判据+重启 / TABLET `thc 0.9.41` 升级）——候装毕 CEO 实窗终验与 IPD `0.9.42` 正式派工令

## activity 跨仓窗三端装毕全绿回执采录（2027-01-02 19:43+08 回执·sde-0940·68b041892）

- **端① TCOS `/srv/fleet/council-acp-tos`**：旧 sha `6246ab12` 零漂移实锚 → `e54068a` overlay 三件落位 + 双 unit `council-acp-{cos,coo}.service` `active`
- **端② TCOS `/srv/fleet/TriCompany`**：wss 双判据过（活读 `f540a11a` 零漂）→ `efc7215` 落位重启 → **8709 wss 绑址防回退在役 + ws 101/拒复测全过**
- **端③ TABLET `thc 0.9.41`**：在装（`.slice(0, 180)` 词面 + 滤旧占位族 + 旧直出形零）
- **D-46 部署件自检**：部署件 `summarizeToolCall` 四敏感值 → `[REDACTED]`，`ZERO-LEAK-PASS` ✓
- TD-F14 + TD-F15 全线入役闭合——**CEO 实窗终验面就绪**（BOD 知会中）·下窗 `0.9.42` IPD 骨架候正式派工令

## §1771 两件轮（0.9.41 验收过 + 自回显双行急修 0.9.42 + 回合终态设计候选）（2027-01-02 20:01:56 +0800·date 现查原样粘贴）

- **0.9.41 主体验收全过采录**：CEO 实窗确认 activity 真实内容全出✓、无 `❯` 前缀✓、D-46 脱敏✓
- **件① 自回显同文暗色双行 bug 急修（`TriRLC dev 9efa919`·暂占 `0.9.42` 候 CTO 裁·IPD 顺延 `0.9.43`）**：
  - 根因铁证：TCOS `council.db` 实查 `#CV-20270102-29cb` 仅 1 条（数据面零双落）；`TriCompany/src/os/server.ts:811` 在返回 HTTP POST 响应前先同步 `broadcastCouncil` + `roomFanoutTargets`，低延迟 wss 推送先达 TUI 渲染第 1 行暗色回执并 `seen.add(id)`，数毫秒后 `.then()` 未检 `seen.has(mid)` 无条件再 `emitLine` 渲染第 2 行同文暗色回执（poll 先到同理）
  - 修形（单仓 TriRLC·零改 wire payload·零改 server）：导出 `claimSendReceipt(seen, msgId)` 原子认领，`.then()` 以 `if (claimSendReceipt(seen, mid))` 守卫 `emitLine`，堵死 ws 先到与 poll 先到双竞态；无 mid 动作（失败/ruling/state）恒放行
  - 白盒：新增 SE-1（五路径竞态复现）+ SE-2（源级先认领后输出守卫）——定向 **89/0** + build 绿 + `npm test` **1033/5 精确**（1031+2·5 fail 照卷锚）
- **件② 回合终态指示设计候选卷落卷呈 CTO/CPO 联裁**（`trees/fsd-turn-end-indicator/design-proposal.md`）：
  - 实读 `r-ink-tui`（`AgentPanel.tsx:38-39` `⟳/✓/✗/○` + `ToolCallLine.tsx` + `app.tsx` `hasStreaming` + `StatusLine.tsx`），辨明单 agent 会话 vs 多席并发聊天室语义差（D-127）
  - 呈三候选：A（推荐一期·单仓 TriRLC 零改协议：per-seat 状态机 + 流内 `✓/⚠/○/✗` 收束行 + 30s/120s 静默看门狗，零光标争抢）/ B（极简并入回复卡 meta 行·缺进行中与空应答态）/ C（跨仓三端显式 `stopReason` 终态事件·二期升级）

## 0.9.42 ACCEPTED + 回合终态双签到位 + TriMMC 补 ceo 预裁轮（2027-01-02 20:05:44 +0800·date 现查原样粘贴）

- **TriRLC `0.9.42`（`9efa919`·自回显双行急修）→ CTO 门审 ACCEPTED 放行**：三轴全过（`claimSendReceipt` 零动 wire/数据面，定向 89/0，全量 1033/5 精确）——已交接 SDE 推装 TABLET 位 `thc 0.9.42`；版本号 `0.9.42` 归本急修独占，IPD 骨架窗顺延 `0.9.43`
- **件② 回合终态指示（`44c998645`）→ CTO + CPO 双签全到位（候 BOD 正式排窗令落码）**：
  - CPO 产品裁形卷 `45f30e106`：采 A 一期（含 A2 收敛）+ C 二期数据源升级，B 不采；`activityCount>=1` 显收束行 + 正交例外「无回复必显 ○」（含 0 activity 静默止链）；看门狗 30s `⚠` / 120s `✗`（判据=静默时长非总时长；同静默段最多两记；新活动即消；`✗` 带末活动锚）；与自回显回执对表统一流内单行状态语言；§三 四判据
  - CTO 技术面预裁=先 A 后 C + 四条硬约束：①独立纯函数模块 `thc-turn-state.ts` ②看门狗 `.unref()` + `rl.on('close')` 与收束时必 `clearTimeout` ③全部输出经 `emitLine(..., true)` ④色码严守 TT-N3 两档亮度白名单
- **新增独立仓小件预裁（TriMMC 缺口 B·候 BOD 排窗落码）**：TCOS `canonicalCallerKey` 将 `bod→ceo` 而 `TriMMC/src/notify/outbox.ts` 缺 `ceo` 致 CEO room 扇出 403——裁形两处对称补 `'ceo'`：①`SOURCE_SEAT_WHITELIST_DEFAULT` 补 `'ceo'`（留 `'bod'` 兼容，同步 W1/W4 测试十一席）②`TARGET_SEAT_ROSTER` 补 `'ceo': { daemon: 'trimlc' }` + 白盒单测（候 BOD 排窗令落码）

## 双件派工落码轮（缺口 B TriMMC ACCEPTED + 回合终态 A 一期 TriRLC 0.9.43 6f26b28 提审）（2027-01-02 20:21+08）

- **件① TriMMC 缺口 B（`TriMMC dev 6d42fcf`·base `446b1b3`）→ CTO 门审 ACCEPTED + 已放行 SDE 开窗**：
  - `outbox.ts` 两处对称补 `'ceo'`（`SOURCE_SEAT_WHITELIST_DEFAULT` 十→十一席 + `TARGET_SEAT_ROSTER` 补 `'ceo':{daemon:'trimlc'}`，留 `'bod'` 兼容）
  - 白盒：`notify-outbox.test.ts` **25/25 绿**（同步 W1/W4 十一席、名册 17 席 + 新增 W7 单投/广播双通 + 顺修 W5/W6/W7 `pathOverride` 传参，cwd 零污染）+ 全量 676/8/35 零新增失败
  - SDE 三核就绪（零 env 覆写→十一席缺省自动生效，blob `f1b597d7` 吻合走 patch apply），CTO §1780 确认缺口 B 保留不撤，已放行 SDE 开窗；`0.9.42` 同期 SDE 已装毕全绿（sde-0941）
- **件② 回合终态指示 A 一期（`TriRLC dev 6f26b28`·`0.9.43`·CTO 确认占 `0.9.43`·IPD 骨架顺延 `0.9.44`）**：
  - 新建独立纯模块 `src/cli/thc-turn-state.ts`（CTO 硬约束①）+ 极简接线 `thc-meeting-tui.ts`（全经 `emitLine(..., true)` 保 `❯` 缓冲、看门狗 `.unref()` + 收束/close `dispose()` 清定时器、TT-N3 白名单色码零复合码、TUI 零新增 ANSI 字面）
  - 全覆 CPO `45f30e106` 三裁定与四判据：四形（`✓`/`⚠`完成、`○`无回复、`⚠`30s、`✗`120s 带末活动锚）+ 正交例外「无回复必显 `○`（含 0 activity 静默止链）」+ 0 activity 快回复免行 + 静默判据非总时长（205s 长活跃零误报）+ 同静默段 ≤2 记/新活动即消 + Windows `setTimeout` 早醒自补排 + 延迟越过 120s 直升不连吐 + C 二期 `onExplicitTurnEnd` 无缝换源预留缝
  - 白盒：`test/thc-turn-state.test.ts` TS-1~6 + 定向 **95/0** + build 绿 + `npm test` 正形全量 **1044t（1039 pass / 5 fail 精确=1033+6·5 fail 照卷锚）**

## TriRLC 0.9.43 ACCEPTED + 正式推装交接轮（2027-01-02 20:26:31 +0800·date 现查原样粘贴）

- CTO 三轴全过 **ACCEPTED·readiness 放行**：`TriRLC dev 6f26b28`（`0.9.43`·回合终态指示 A 一期·定向 46/0 + 全量 1039/5 精确，四硬约束+CPO 四判据+C 二期换源缝+双到达序幂等全认）
- 版本号确认：IPD 骨架窗顺延 **`0.9.44`**（§1731 三路由平行分支形）；CTO §1783 四域正形拓扑（`r-cos→trirlc`、`r-duty-cos→trirmc` 一律先到 daemon）采录候独立勘定窗
- 正式推装交接单已发 SDE（TABLET 位 `thc 0.9.43`·含新模块 `dist/cli/thc-turn-state.js` overlay 与四项完工探针）——候装毕 CEO 实窗终验与下窗派工令

## 缺口 B 窗 + 0.9.43 双装毕全绿回执采录（2027-01-02 20:32+08 回执·sde-0942/0943）

- **缺口 B 窗（`TriMMC 6d42fcf`）sg 8712 全毕**（`sde-0942`·sg commit `10d1141`·blob `f1b597d7→67370623`·NEWPID=`3190019`）：DEFAULT 补 `ceo` 十→十一席（`+1/−1` 精确）+ roster `ceo` 核对零重复 + **双探针 200**（`ceo` source 翻转 + `ceo` target roster 面）；SDE 工艺注记采录：**跨世系 patch 恒用 `git` 本尊拆 hunk 程序化形**（免手铸 context 空格/尾行烂 patch）；test 文件跳过随 TD-F11 整窗收敛
- **TABLET `thc 0.9.43` 回合终态指示 A 一期全绿装毕**（`sde-0943`）：`--version=0.9.43` + `dist/cli/thc-turn-state.js` sha256 对表 + 四形/看门狗词面族 + tui 接线全在装 + `0.9.42` 回滚锚落位
- 缺口 A（16→2）收敛窗补录、§1783 四域拓扑勘定候排窗、**`0.9.44` IPD 骨架窗候正式派工令**——CEO 实窗终验条件就绪

## 技术债标记单
| # | 面 | 债 | 级 | 偿还计划 |
|---|---|---|---|---|
| TD-F1 | 工① | 定稿行缺 #id·时间 meta（chunk 协议零 msg_id） | 轻 | 候 chunk 协议面增补窗（CTO 卷同源） |
| TD-F2 | 工① | 非作者手测门未过（CEO supreme 实窗） | 交付门 | 候推装+CEO 实窗（0.9.21/0.9.30 同族） |
| TD-F3 | 工③ | ACL=静态 token 对表起步·HMAC 签名链候窗 | 中 | 候鉴权升级窗（CTO 域内排） |
| TD-F4 | 工② | FADE008-08 全量并发 flaky（非本工引入） | 观察 | 候 STE 面 flaky 治理窗 |
| TD-F8 | 工④ | 工厂直调绕 TUI 零 caPath=静默落零 CA 分支（一次性注面） | 低 | 候消费面扩窗（真件 TUI 面为主·SDE 反馈①） |
| TD-F9 | 工⑤ | 卡形首行分行排版（`from>\n  正文`）候 CEO 实窗采集后裁 | 观察 | **已销**（0.9.36 CEO 拍板照落·b751c1c） |
| TD-F10 | 工④线 | thc-meeting.ts:311 残留旧 inCode 分支一行=unreachable 死代码 | 卫生 | 随下窗清理（单行删·CTO 知情采认注 0.9.36 门审卷） |
| TD-F11 | sg 白名单窗 | 两仓 lineage 分叉（本机 e812485 基·sg 18213ea 线）——整窗收敛=446b1b3 rebase 到 sg 线 | 中 | 候排池（与工⑥并池·封窗后·双向 fetch+双推 ls-remote 双验·patch apply 窗形过渡期唯一同步通道） |
| TD-F12 | sg 白名单窗 | tsc 类型漂移双错（sg 环境面 file: deps 活链 sibling 版本差·发射等价成立） | 低 | 随 TD-F11 整窗收敛自然收（基座对齐类型面齐） |
| TD-F13 | sg 白名单窗 | npm EACCES 属主墙（部分 node_modules 非 fleet·lock 零变功能零损） | 低 | 候窗属主清点+install 复跑（与 TD-F10 封窗清并） |
| TD-F14 | activity 跨仓勘 | TCOS `/srv/fleet/council-acp-tos`（pid 2726272/2726273）独立部署目录非 `/srv/fleet/TriRLC` | 中 | **已销**（overlay 零现场私改·双通道互证+36 会话真 wire 实测闭合·全回流 TriRLC 源仓构建） |
| TD-F15 | activity 跨仓勘 | `tool_call.rawInput` 可能含 token/密码等敏感参数 | 硬门 D-46 | **已销**（`redactSensitiveText` 红队审计通过·TriRLC `e54068a` CTO ACCEPTED；附轻注：未登记自定义头 `-H "X-Custom-Token:..."` 候下窗随扩） |
