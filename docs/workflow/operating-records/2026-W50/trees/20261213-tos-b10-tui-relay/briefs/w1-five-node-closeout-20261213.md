# W1 收口 brief·五行全毕（FSD·客户端含只读试用+M-3 反查件·W1 冒烟绿=W2 门料）

- sourceOfTruth: 本卷（B10-3 W1 段施工收口正身·COO 拆派五行+COS 开工令 16:23 承）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 卷锚: TriCompany 49ca234+TriRLC 2291760（各双腿·ls-remote 双验）+TriCode 文件锚（零 git）+本仓 §七 补节/node-status

## 一 · 五件毕报

| 件 | 面 | 锚 |
|---|---|---|
| W1-1 | TriCode C1 勘正形（abort=进程级终止 abortSession·exit=ack 等价才置 idle·**零协议 cancel 请求发送**〔-32601 死信·M-1 终形 §二 3·COO 令文勘定注一承 COO 自领〕）+C2 终态核对零重建（acp-client/useAcpSession 两文件零 permission 面 grep 实锚）+C7（TodoPanel bodMode 隐藏+StatusLine seatBadge/readOnlyFollow）+M-7 客户端面（newMsgId UUID+relayPrompt relayMsgId/interruptedRetry 字段+hook reboot 链） | TriCode 文件锚 |
| W1-2 | C5 客户端端：backfillTurns/subscribeLive 协议方法+hook bodMode boot 链（backfill→渲染→subscribe live·零 list/resume=禁种子 resume 中继形）——fixture 形对表（服务端环形缓冲=W2 面·E2E 候 W2·W1 冒烟=契约级） | 同上 |
| W1-3 | C3 Transport 抽象（接口+Stdio 现役零变+**WebSocketTransport 新形**〔内置 WebSocket 零新依赖·行缓冲跨帧拼接·B1 auth 首帧注入点〕+AcpClient 五面注入分支）+C4 --bod 分支（TriRLC cli·兜底三律 url 拒启+startChatTui bodRelay 透传）+负路径三断言 startup 形+C9 客户端骨架（queued 回执判别渲染 ACP_RELAY_QUEUED_UPDATE·abort 同形） | TriRLC 2291760 |
| W1-4 | 只读试用期设计节=holder-shape 补节 §七（同鉴权+journal 记挂接方·零租约态不混用·试用判据候 COO/CPO 面不越权） | 本仓补节 |
| W1-5 | ①TOS server authCaller **token→seat 反查形**（callerIdentity 唯一匹配=身份真源·零命中/多命中=401 fail-closed·头自报降交叉核对·不一致=403 caller_seat_mismatch 冒充面断·resume/park mismatch 403 短路）②**TCOS_CEO_TOKEN 键派**（独立键形=v1.1 M-3 细则 3 分列铁律——COO 信「CALLER_TOKENS 增 ceo 条目」勘正注：铁律=键名独立非内嵌） | TriCompany 49ca234+TOS tcos.env |

## 二 · 自测读数（全量）

- **TriCode**：tsc build 绿+现役 tui-acp 8/8 零破+**W1 契约套 7/7**（行缓冲/auth 帧/relayPrompt 帧形/C5 帧形/C1 stdio abort ack/C1 transport abort/newMsgId——零 dsh 依赖 mock 形·生产红线零涉）
- **TriRLC**：tsc 绿+负路径四发实测 exit 1 全对+**tui-acp-cli 5/5**（勘正形）+**全量 737/744**——7 败既有谱实锚（5 案单窗败且文件与本件零交集：init-sync/P0 端到端/QA-B/QA-D/env-fallback；postHeartbeat 单文件 11/11 绿=全量干扰形；L150 案名自带 test isolation=隔离债族）——**非本件引入·不装全绿如实分层**
- **TriCompany**：tsc 零错+**b1 20/20**（W0-2 四案+反查族四案）
- **W1-5② TOS 面**：tcos.env 13→14 行原子追加（备份 tcos.env.bak-w152-ceokey·600 权限 fleet 属主保持）——现役三键零动断言（CALLER 3 键 dev/trimmc/trirlc·DAEMON 4 键·ADMIN 未设）+**2/1/0 读数实锚**（caller 族键 2=CALLER_TOKENS+TCOS_CEO_TOKEN·daemon 族 1·admin 0——W2 开工门第四条料）+**零重启**（生效候重启窗合排·在役进程 env 不动）+值面零出机（openssl/编辑全程 TOS 侧·openssl rand -hex 32·本地只计数/长度面）

## 三 · 令文勘定注与债标记（识别即标记）

1. **C1 勘定注**（ACK 已报·COO 自领台账 1437）：拆派行原形表述 vs CTO 终形勘正形——按裁决链执行勘正形。
2. **CEO 键分列勘正注**：COO 信「CALLER_TOKENS 增 ceo 条目」字面 vs v1.1 M-3 细则 3「与 TCOS_CALLER_TOKENS 分列」铁律——按铁律执行**独立键 TCOS_CEO_TOKEN**（管理面分列·轮换三折独立）。消费面=候 W2 中继 L0 判据码面。
3. **河源备份面缺**：COO 令「值面=河源权威档 server-side 注入」——现势勘定河源 .dsh/.credentials.yaml=DS/GLM key 档（refs 2 键）**无 CEO 档位**+TOS→河源 publickey 拒（互信未预置）——**值面改 TOS server-side 生成形**（零出机 D-46 合规）——备份面=TOS 同机 bak（单点）——跨机备份（河源档扩位或互信预置）=**候 CTO 域裁**（门禁变更级不擅动）。
4. **冒充面债族部分收口注**：W1-5① 反查形+403 断=十树联审 C-2「dispatch 来源席可冒充」子项的码面收口——**「daemon 身份未绑任务域」「调用方键三把同值」等余项仍候 CTO 域裁**（W0-2 brief 债标记承）。
5. **UX7/M-001 注**：StatusLine 状态条=席位名+现役五项（model/git/cwd/ctx%/tokens）——M-001 五要素完整复刻候 W2 联调定形（§五 勘正行承）。

## 四 · W1 冒烟绿判定

契约级冒烟全绿（TriCode 契约套 7/7+TriRLC 负路径四发+tui-acp-cli 5/5+TriCompany b1 20/20）——**W1 冒烟绿=W2 门件之一达成**（W2 门=W0 绿✓+W1 冒烟绿✓+dsh 锁版部署毕〔TOS 面 BOD 派序·候〕+M-3 反查毕✓+ceo 键 2/1/0 读数入卷✓〔本卷 §二〕）——**W2 并行开工候 COS 产能核不抢跑**。

## 使用依据

- COO W1 拆派令（五行+C 系编号）+COS 开工令 16:23+M-1 终形卷 39aa0c7d6+v1.1 §一/§二（M-3/M-7/M-10）+W0-1 契约套帧形真谱 a0bce783f
- 自测读数=本卷 §二（命令+读数原样·零转抄）·TOS 面 server-side 断言（值面零出机 D-46）
