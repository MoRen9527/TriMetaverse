# TriMLC trilc chat TUI 入口清除评估·产品面（CPO 面联署件·候 CTO 技术面合签）

- sourceOfTruth: 本件（产品视角联署评估卷·新树 20261213-trimlc-chat-clear-rename·B6 后施工树评估先行）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）
- 令源: CEO 09:39 直令（BOD 双段施工令·清除前置「请示 CPO 和 CTO」·BOD 转 COS 09:4x）；M 面=claude code 厂商吸收路线·chat 入口不合清除前置
- 联署形: CPO 产品面（本件）+CTO 技术面（候合签）——产出=可删范围清单+不可删面+施工步骤

## §一 · trilc chat 现役使用者/场景面勘（实勘 2026-12-13）

**代码面勘（TriMLC src+registry 现勘）**：
- **cli.ts L1379 `case 'chat'`**：TUI 聊天入口（auto-starts daemon·`--port 8713 --agent <id> --resume <id>`）——**两职能合体**：①交互式 TUI 聊天会话（POST /internal/v1/sessions 保存·app.ts L3619「Saves a TUI chat session」）②**开业初始化链承载**（init-cli-flow.ts 全链 entry='trilc-chat'·L287/360/456/584 四处——assemble/confirm/sync 三端点全走 trilc-chat entry 形）。
- **双入口对偶**：TriPilot（chat webview）与 trilc chat（TUI）=同一 daemon 状态机两种投影（code-state.md L256/263「两入口渲染·零执行增量」）——entry 枚举 `'tripilot' | 'trilc-chat'`（init-assemble.ts L42/108/109·init-chain.ts L35·init-sync.ts L71·app.ts L2254/2457/2521 三处路由）。
- **会话体系分野**：trilc chat TUI 会话走 `/internal/v1/sessions` 自有存储；**M 面 13 席值班会话走 claude 桥**（app.ts L2707+/internal/v1/agents/{id}/message·L2782 listClaudeAgents——COS 席信面接线已经 claude code 桥不走 chat TUI）——**两套会话体系零共享**（08-16 session-management-design 曾登记「两入口 session id 各自为政」缺口·后续未合流）。

**使用面勘（operating-records 实锚）**：
- **近期（W45-W50）trilc chat 实际调用记录=零**（operating-records W48-W51 四周目录 grep 零命中——无值班席/无 CEO 日常用 chat TUI 的记录）。
- 历史用例全集中在 **8 月开业期**（CEO 手动 E2E 实测/开业初始化/onboarding 解冻链——W33-W34 records）——**chat TUI 的现役职能=开业初始化链的文本入口**（非日常聊天面）。
- M 面席位现役接线=claude 桥（值班形）+TriPilot（IDE 面）——chat TUI 在两条现役链上都零位。

**产品面结论**：trilc chat 的**历史产品定位**=本地人机协作主入口的文本投影（product-state.md L5-6「TriLC=本地人机协作主入口」·TriPilot=chat webview 双入口）；**现役实态**=开业初始化链的文本承载+一段零日常使用的 TUI 聊天——M 面转向 claude code 厂商吸收路线后，TUI 聊天面与 13 席值班链**已解耦**（桥不走 chat）。

## §二 · 清除后产品面影响判定

| 面 | 影响判定 | 依据 |
|---|---|---|
| **13 席值班链** | **零影响**（桥不走 chat·两套会话零共享） | app.ts L2707 claude 桥端点+operating-records 零 chat 使用 |
| **TriPilot IDE 入口** | **零影响**（tripilot entry 独立枚举·daemon 状态机不动） | init-assemble L42 枚举分立·code-state L256 两入口对偶 |
| **开业初始化链** | **有依赖·不可整链清除**（init-cli-flow 全链 entry='trilc-chat' 字面值+init-assemble/init-chain/init-sync 三件类型定义+app.ts 三处路由枚举）——**清除 TUI 聊天面≠清除 entry 标识**（标识可改名单开 entry 字段值——这是命名勘正不是功能清除） | L287/360/456/584 四处+类型枚举三件 |
| **CEO 开业场景（未来重开业/重置）** | **有缺口候选**：debug/reset 双入口（TriPilot+trilc chat）曾为 CEO 08-15 需求登记——若 TUI 清除·重开业只剩 TriPilot 单入口——**M 面吸收路线下 TriPilot 是否保留候另勘**（本卷不裁·如实挂观察） | dp018 patch 内 08-15 CEO 需求登记 |
| **TUI 聊天面**（零日常使用段） | **可删**（现役零使用实锚+桥解耦+TriPilot 对偶面独立存活） | §一 使用面勘 |
| **product-state.md「本地人机协作主入口」表述** | **须随勘**（chat 清除后 TriLC 主入口表述中的 chat 投影面退役·TriPilot+IDE 宿主链表述更新——产品真源随施工批同步勘正） | product-state.md L5-15 |

## §三 · 可删范围清单+不可删面（产品面判·候 CTO 技术面对表）

**可删面（产品面同意清除）**：
1. cli.ts `case 'chat'` TUI 交互聊天分支（零日常使用的聊天面）。
2. POST /internal/v1/sessions TUI 会话存储端点（chat TUI 专用·桥/值班零依赖）。
3. chat TUI 渲染层（文本流程 UI 中属「聊天交互」部分）。

**不可删面（产品面依赖在）**：
1. **开业初始化链全件**（init-cli-flow/init-assemble/init-chain/init-sync/init-confirm——entry='trilc-chat' 字面值与类型枚举随链）——**处置=entry 标识改名**（如 `trilc-init`·重命名非删除——CEO 令题面「清除+改名」双段即此意：TUI 聊天清除+entry 标识勘正）。
2. app.ts L2254/2457/2521 三处路由枚举（同步改名·零功能删）。
3. TriPilot 双入口对偶面（零动）。

**施工步骤建议（产品面序·技术面细化）**：
1. 第一段（本评估后）：TUI 聊天面删除（cli.ts chat 分支+sessions 端点+渲染层）——回归锚=TriPilot 入口开业链全通+值班桥链全通（两链零断言）。
2. 第二段（改名段）：entry 'trilc-chat'→新标识全仓勘正（cli.ts+四 init 件+app.ts 三路由+registry 文档）——**改名须带兼容读窗**（旧值读入=映射新值·一个版本窗后退役——TriRLC cron 转发壳退役时点纪律同形）。
3. product-state.md 随批勘正（主入口表述+chat 投影退役注）——CPO 面随施工批执行。

## §四 · 使用依据

- CEO 09:39 直令（BOD 双段施工令转）
- 实勘：TriMLC src/cli.ts L1379/L40/L542-563/src/company/init-*.ts 四件/src/server/app.ts L2254/2457/2521/3619/2707+docs/registry/code-state.md L170/230/256/263+product-state.md L5-15
- operating-records W48-W51 chat 使用零实锚+dp018 内 8 月开业期用例
- dp018 内 08-15/08-16 CEO 需求登记（debug/reset 双入口+session id 分野缺口）

—— CPO 小乔（m-cpo·trimlc chat 清除评估产品面）·卷面时戳锚=git commit 时戳（零手打·D-47 增补款正形）·写前现查 2026-12-13T09:41:48+0800
