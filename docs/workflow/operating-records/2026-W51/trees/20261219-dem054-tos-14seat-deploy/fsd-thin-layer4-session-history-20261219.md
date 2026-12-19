# FSD 施工卷·③显示面薄层④——dsh replay 通道协议帧面定形+display 链接线（CEO 17:24 接线令）

- 签发时点：2026-12-19T09:39:33Z（17:39:33 北京·date 现查）
- 令源：CEO 17:24:23 接线令（D-109 已裁可直接执行）→COS 开工令 09:24:45Z
- 执行席：FSD 小全（m-fsd）·承接定谳卷 bd1e8c8d3+勘验卷 c83e828d4

## 一、帧面定形（协议帧源实勘链）

| 实勘点 | 读数 |
|---|---|
| dsh-acp 方法面（rc.4） | initialize/authenticate/session.new/list/resume/close/setConfigOption/prompt——**零 load/replay/history** |
| resumeSession 返回形 | `{configOptions}`——零历史零 messages（体感面根因实锚） |
| 帧源读取通道 | `persistence.open(id,'read')`→`handle.read(offset,length,{signal})`→`{events: SessionEvent[]}`（分页·另一进程持写时仍可读） |
| SDK 自定义方法正形 | `onRequest(method, paramsParser, handler)` 三参形——零白名单限制（L785-794 实锚） |
| live 同源投影 | dsh-acp updates.ts 三函数（assistant/toolCall/toolResult）——但 ctx/session 依赖；patch 投影=自含轻量（零依赖·升级重放稳形） |

**定形决断**：新增 `session/history` 扩展方法（一问一答返回数组形=T3 设计卷 b7e3258b0 T4b 原意——fetchReplay 数组形）。响应 `{updates: [session/update params 判别族], nextOffset?}`（缺省 4096 事件页分页）。**零铁律违背**：resume 方法不动（铁律「resume 不自动回放」面）——load/history=显式拉取新面。

## 二、投影映射（patch 内自含）

| dsh 事件 | 投影 update | 实锚 |
|---|---|---|
| `user/message` | `user_message_chunk`（content.text=块拼接） | UserMessage=MessageBase{content: ContentBlock[]} |
| `assistant/message` | `agent_thought_chunk`（reasoning 块）+`agent_message_chunk`（text 块） | assistantUpdates 同构（零 ctx 依赖形） |
| `tool/call` | `tool_call{toolCallId: callId, title: name, rawInput: arguments, status:'in_progress'}` | data 形 {turn,step,callId,name,arguments} |
| `tool/result` | `tool_call_update{toolCallId, status: completed/failed, contentText}` | ToolResultMessage{toolCallId,isError?,content} |
| 其余族 | 零触 | usage/attachment=live 专有（ctx 依赖跳过） |

## 三、客户端接线（TriCode·tsc RC=0+白盒 12/12 绿）

| 文件 | 变更 |
|---|---|
| `acp-client.ts` | `ACP_METHODS.sessionHistory='session/history'`+`sessionHistory(sessionId, cwd?, offset?)` 方法 |
| `session-mapping.ts` | `replayHistoryUpdates(updates): {messages, inputTokens, outputTokens, appliedCount}` 纯函数——user_message_chunk=轮边界（settle 前轮+push user 行+新 streaming 容器）·其余走 applySessionUpdate 复用（**历史与 live 渲染同源同形**）·末尾统一 settle+空容器滤除 |
| `hooks/useAcpSession.ts` | `replayHistory` helper+boot 链 resume 后接线+loadSession 接线（原 setMessages([]) 候面替换）——**服务端未 patch 面（-32601）降级零历史零触**（boot 链零炸·零伪造） |

白盒三新案：多轮折叠（轮边界/tool 链/settle）+thought 与空轮滤除+usage 末值/未知判别/空输入。

## 四、服务端 patch（TriCompany scripts/ops/patches/dsh-session-history-patch.py）

- 薄层① 正形照：resolve_dsh_acp 动态解析（readlink→dirname→node_modules+版本断言 0.3.0-rc.4）+PATCHES 六段（src 3+lib 3 同构）+apply/verify/rollback+备份 `.bak-dem054-history`
- 投影自含双段（零包内函数依赖）+preflight fail-fast（old 恰一次+new 零次）+apply 后 node --check 兜底
- **verify 干跑 PASS**（2026-12-19T09:40:14Z 读数毕·六锚唯一且未应用 @ dsh-locked-0.3.0-rc.4）
- 生效面：ssh 直跑形态=连接级新 serve 进程——**apply 后下一次 CEO 实连自动生效零重启编排**

## 五、display-history.ts 处置（如实注）

- 本窗接线形=**reducer 直投**（applySessionUpdate 同源折叠）——display-history.ts（DisplayHistory/rebuildFromReplay·bec4f92 gated 码）**未进主链**：理由①渲染保真（toolCalls/blocks 形历史 live 同构·薄层 DisplayTurn 形糙）②薄层判别形（裸 text 四族）与服务端真形（content 嵌套族）错位——适配面候窗 ③RejoinController=崩溃自愈态机（fetchReplay 配合面）——**候 rejoin 窗接线**。T4b 薄层码保留不撤。
- 三态分立：**毕**=resume 主链历史渲染接上；**候面**=display-history 薄层类接线（rejoin 窗）+agent_thought_chunk 渲染面（reducer 已认·TUI 渲染组件面候验）。

## 六、请裁与门（在役行为变更·薄层① 先例形）

- patch dsh-acp 生产位=在役行为变更——**apply 候 CTO 审形放行**（本卷+脚本 verify 干跑 PASS 已齐）
- apply 后验收链：实连探针（session/history 真链路读数）→**硬门=非作者手测（CEO 实连终验历史渲染接续）**

## 使用依据

- CEO 17:24 接线令（D-109）/COS 开工令 09:24:45Z
- 定谳卷 bd1e8c8d3（boot 链已工作·显示面候接线）+勘验卷 c83e828d4（runtime=新码面）
- 实勘：dsh-acp src/index.ts+session.ts+updates.ts / dsh-session-persistence index.ts+handle.ts / dsh-session types.ts / dsh-llm message.ts / SDK acp.js L785-794（TOS rc.4 活体）
- TriCode：acp-client.ts/session-mapping.ts/useAcpSession.ts/tui-acp.test.ts（build RC=0·12/12 绿）
