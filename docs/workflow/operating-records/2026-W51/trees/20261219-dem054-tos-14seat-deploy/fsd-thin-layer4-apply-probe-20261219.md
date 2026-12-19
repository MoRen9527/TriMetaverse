# FSD 验收卷·③显示面薄层④ apply+实连探针毕（CTO 放行三附带读数）

- 签发时点：2026-12-19T09:43:35Z（17:43:35 北京·date 现查）
- 令源：CTO 快审形 apply 放行（17:41:58+08 达·五点勘毕·三附带随裁）
- 执行席：FSD 小全（m-fsd）

## apply 记录

- apply 真写：2026-12-19T09:42:03Z 起——六段全毕（[0]..[5] src 3+lib 3）+备份两件（.bak-dem054-history）
- 兜底补跑：apply 内嵌 node --check 因 fleet 非交互 PATH 零 node 炸（FileNotFoundError）——**node 真身勘定**=/opt/node22/bin/node（dsh22 shebang 实锚）——`/opt/node22/bin/node --check lib/index.js`→**SYNTAX_OK**
- 六锚应用形断言（附带一）：六 new 各 count=1+两 old 链消失反断言（src helper 形+lib 注册链形）→**APPLIED-ASSERT PASS**

## 实连探针读数（附带二·TOS 本机 dsh22 --profile acp-board 直连）

| 步 | 读数 |
|---|---|
| initialize | OK |
| session/list | 9 sessions（薄层① createdAt 面现役✓） |
| resume 最新 | sid=57e75f32..0d57 cwd=/srv/fleet OK |
| **session/history** | **updates=207** kinds={user_message_chunk:6, agent_message_chunk:3, agent_thought_chunk:52, tool_call:73, tool_call_update:73} nextOffset=None（单页收齐） |
| 投影形面 | chunk 族 content={type:text}嵌套形断言过（客户端 reducer 消费形✓） |

→ **PROBE-PASS**（四族投影全活·真会话历史形状合理）

## 客户端生效链（dist 陈旧陷阱族照勘）

- TriCode rebuild：RC=0·dist mtime=Dec 19 17:43
- 新码面冒烟：dist/r-ink-tui/acp/session-mapping.js 含 replayHistoryUpdates=1+acp-client.js 含 session/history=2+useAcpSession.js 含 sessionHistory=2——**运行时 junction 链（TriRLC→TriCode dist）即取新面**

## 三附带状态

1. verify 复跑读数（六锚应用形）——**毕**（APPLIED-ASSERT PASS 本卷）
2. 实连探针读数（历史投影真跑面）——**毕**（PROBE-PASS 本卷）
3. CEO 终验硬门（非作者手测）——**候面**：CEO 实连形=TUI boot 链（自动 resume 最新）即见历史渲染接上（207 updates 折叠进聊天区）——或 /session 切换面任选会话同验

## 落卷链

- TriCode `tui-acp-ssh-relay` 198feb0（客户端四文件）
- TriCompany dev d3c64d1（patch 脚本）+探针脚本随本卷同路径提交
- TMV 施工卷 b63178cd8+本验收卷

## 使用依据

- CTO 审形放行令文（三附带随裁原文）
- 探针真跑输出（TOS /tmp/dsh-session-history-probe.py·验收产物探针面不进生产位）
