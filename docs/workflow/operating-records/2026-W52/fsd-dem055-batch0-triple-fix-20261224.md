# FSD 毕报 · DEM-055 增补二十七批 0 三件同窗修形（R0/A8/A9）——呈 CTO 审形·回 COO 台账

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W52/
- syncMode: 落卷即正身·毕报双腿（COO 令面直发+CTO 审形腿）
- lastSyncedAt: 2026-12-23T16:54:40Z（时刻现查·+08=2026-12-24 00:54）
- author: FSD 小全（m-fsd）
- 令源: COO 派工单批 0（树开工令达·CEO 批+COS 联署 bdd61ce15·授权落任务书卷 §七=CEO「批，树开工」§1138+COS authorized=true TS=2026-12-23T16:36:42Z——开工前三查毕合规）
- 状态: `APPROVED`（CTO 三件一遍过·2026-12-23T16:55:56Z·附裁答复见 §九）

## 九、审形记录（CTO 三件 APPROVE·附裁答复）

- **R0 APPROVE**：'read' 从 roots 剔除防权限扩径正确·验收锚 32/32·diff 核过。**裁答复=read 枚举常量化扩展准**（常量集中+按类分组·候窗随手件非阻塞）。
- **A8 APPROVE·两未硬修处置**：①dotenvx ▯=**裁 TriModel dotenvx quiet**（库输出侧一行 env·候窗小改；CEO 侧字体建议照给）②散开字符=候 CEO 侧样本实锚（可能非代码字面而是渲染宽度/字体联动·维持不盲修）。
- **A9 APPROVE**：根防选点正确·盘档正本冻结与「历史冻结/真源可修」纪律同调·truncatedTailFrames+warn 可审计·零回归成立。
- **分支合并去向裁（编码修族一并答）**：各仓合并去向=**dev**（经 CEO/流程窗批后合并·树执行门照走）；批 0 三件+编码修族（c18ab0a/4233951）**随下一合并窗并批**（攒批节奏）·合并窗前各仓 dist/构建产物重建验证照 FSD 既有形。
- 现势：批 0 闭环候合并窗；批 1 公共件勘察接续。

## 一、三件落位总表

| 件 | 仓·commit | 内容 | 测试 |
| --- | --- | --- | --- |
| R0 | TriRLC `5257406`（分支 dem054-tui-ssh-entry） | writeAllowlist 增 **read 值形**（显式只读命令类放行·**非默认放行**） | 32/32（新增 6 用例） |
| A8 | TriCode `84f630c`（分支 tui-acp-ssh-relay） | TUI 渲染修形三处（fresh 语义/拼接空格/错误帧格式化） | 50/50（断言随新形更新） |
| A9 | TriCompany `a05bf1e`（dev） | agent-core session-history **装配守卫**（半档截断） | 4/4 新测+基线对照 |

## 二、R0·read 类（CTO 给形落地）

- **给形照落**：seats-rlocal.json 席条目 writeAllowlist 显式含 "read" 值 = 启用只读命令类放行；**非默认放行**——未配维持全拒（fail-closed 不变）。
- 只读判定（isReadonlyShellCommand 纯函数）：首 token ∈ 只读命令枚举（ls/dir/pwd/cat/type/echo/env/printenv/whoami/hostname/uname/which/where/date/get-childitem/get-content/select-string）**且**命令串无写面标记（重定向/管道/串联/命令替换/换行）·路径前缀+.exe 后缀剥除归一（.bat/.cmd 不剥——批内容任意不入只读类）·解释器/写面命令（node/python/git/ssh…）不入枚举。
- **写面仍拒**（验收锚）：'read' 特殊值从路径 roots 剔除 → writeAllowlist=["read"] 时 Write/Edit 维持 configured-empty 拒；非只读 shell 维持 allowedTools 两闸。
- **验收锚读数**（测试断言）：配 read 后 ls / ls -la / cat / env / Get-ChildItem / 全路径 where.exe 全通；重定向 / 管道 / 串联 / && / 命令替换 / node -e / del / git push 全拒；未配 read 时 ls/cat 仍拒 ✓。

## 三、A8·TUI 渲染三处（增补二十五①②③+二十六读数③）

1. **fresh 语义**（增补二十五①）：banner Session 标注 resume.sessionId 缺省时按 resumeMsgs.length 判——空会话（半档归档清档 fresh·ctx 0%）不再误标 loaded，改标 (fresh)。
2. **拼接空格**（增补二十五②）：TriCade v0.4.0Session: → 第二 Text 前导空格——版本号与 Session 标签分离。
3. **错误帧格式化**（增补二十六读数③b/c 归窗面）：工具结果错误行 ASCII 降级（⎿ ✗ → - x——tofu 免疫）+ formatErrorBody / humanizeErrorMessage JSON error 载荷美化（提取 error/message 可读文本·失败回退截断）——「□□+裸 JSON」双 tofu 双修。
4. **未修两处如实标注**：③dotenvx tip ▯ tofu（库输出侧降级=增补原文「**候定**」·未裁不硬修——候选修形=TriModel dotenvx quiet 形·候 CTO 定）+ ③a「— e d . t o .」散开字符行（源码未定位到字面·**需 TUI 复现实锚**〔该行出现时的完整截图/文本〕再修——不盲改）。

## 四、A9·400 半档族装配守卫（增补二十六读数②根防）

- **落点**：agent-core SessionHistoryStore.loadPath（TriCompany packages/agent-core）——resume/attach transcript/loop 装配所有消费面一处根防全链受益。
- **守卫形**：truncateDanglingToolUse——档尾连续「assistant 带 tool_calls 且其后无随对 tool role」帧弹出至最近完整轮；**只动内存链·盘档正本冻结**；LoadedSession.truncatedTailFrames 返回截断数+启动 console.warn 留痕。
- **读数**：新测 4/4（干净链零截断/半档截 1/多层悬挂截 2/纯函数边界）+stash 基线对照（p0-boundary-content 既有失败两态同在=零回归）。

## 五、自测读数汇总

| 仓 | check | 全量 | dist |
| --- | --- | --- | --- |
| TriRLC | RC=0 | **812/805/7**（同组既有 7 fail——与昨日 stash 基线同组=零回归） | rebuild ✓ read 类符号 dist 命中 |
| TriCode | RC=0 | TUI 三件 50/50（attachToolLine 断言随 A8-5 新形更新+补 JSON 美化断言） | rebuild ✓ fresh/formatErrorBody/humanize dist 命中 |
| agent-core | — | 35/34/1（p0-boundary 既有） | build ✓ |

## 六、技术债务标记

- TD-1：A8-3 dotenvx tip tofu 候 CTO 定形（quiet 形候选）；A8-4a 散开字符候 TUI 复现实锚。
- TD-2：read 类只读命令枚举为代码常量——扩展（如 git status 子命令级）候 CTO 裁形后随配置化。
- TD-3：三件分别在 TriRLC dem054-tui-ssh-entry / TriCode tui-acp-ssh-relay / TriCompany dev——合并去向候 CTO/流程窗（与 RLC 编码修同族）。
- TD-4：A9「加载历史失败」语义澄清（增补二十五附注）随守卫落地自然正形——TUI 实显复核候实测拍。

## 七、收口链

DEM-024 照走：本毕报提审 → CTO 审批合入 → COS 收口关销账。批 1（B1-B4 公共件优先）勘察接续中——CTO 方案卷（合流 v3+细化卷 8ee35eaf5）调取后出工单拆列。

## 八、使用依据

- COO 批 0/批 1 派工单（2026-12-24T00:38/00:39）+ 任务书卷 §七授权字段
- CTO 方案定形 §1133（35e875787）·增补二十五/二十六原文（company-demand-pool.md 1108-1136）
- 三仓码面实读：seat-policy/shell-exec·r-ink-tui app.tsx/useDaemonAttach/ErrorMessage·agent-core session-history
