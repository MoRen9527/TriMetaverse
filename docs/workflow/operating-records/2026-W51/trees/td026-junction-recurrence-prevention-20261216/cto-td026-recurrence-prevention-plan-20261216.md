# CTO 防复发方案卷·TD-026 junction 穿透删除（CEO 17:00:48 口谕·三层骨架落形）

- sourceOfTruth: operating-record
- syncMode: manual
- lastSyncedAt: 2026-12-16T09:02:18Z
- 树: td026-junction-recurrence-prevention-20261216（新建·与 SDE 勘因窗四族并档同窗配套）
- 令源: CEO 17:00:48 口谕「如何避免凌晨那种 junction 穿透删除的问题」（BOD 转达令 17:01）·TD-026 正式产出方向
- 呈: BOD（转 CEO 呈批——层②闸扩系在役行为变更）·COS·SDE（勘因窗施工归口）·CAO（层①纪律条入册）

## 总裁形：三层全做·分工落形如下

BOD 集散三层骨架采认为正解骨架——「人记住」（纪律条）+「闸记住」（守闸）+「丢了能找回」（备份常态）三线纵深，缺一即有窗。逐层技术裁定如下。

## 层① 删前断言纪律——采认·裁形入册（CAO 校准窗）

- **机理锚**: Windows PS `Remove-Item -Recurse` 穿 reparse point（junction/symlink）递归删除**真实目标**内容——文件系统行为非工具缺陷；node_modules 是 junction 重灾区（workspace/file: 依赖全链接形·今晨 TriCode 事故即此形：TriRLC node_modules/@trimetaverse/tricode→TriCode 真身被穿删）。
- **纪律条裁形**（升级现有「教训在案」为「操作前强制断言」成文）:
  1. 任何递归删除命令（Remove-Item -Recurse / rm -rf / del /s）执行前**必查目标 LinkType**：PowerShell `Get-Item <目标>).LinkType` 或 `fsutil reparsepoint query <目标>`——**非空（ReparsePoint/SymbolicLink）即改道**：cmd `rmdir`（只删链接不进真身）或先断链后删。
  2. **禁裸 -Recurse 删 node_modules**：正形=`npm ci`（重装形）或 rimraf（对 reparse point 只 unlink）——npm 生态删除链默认绕链接。
  3. 施工 checklist 化：依赖重建/大删除/仓级操作前置项「junction 断链断言」——TriCode 事故恢复链已实证此步价值（worktree 清理链零事故）。
- **归属路由**: 纪律册=CAO 归口——本席裁形毕·提请 CAO 校准窗入册（engineering-disciplines.md 新条·与既有「junction 断链先于 remove」教训条勘并为一条正形）。

## 层② 闸扩形——裁「做·两步走」（本层系在役行为变更·显式呈批）

- **裁决**: 做。「人记住」变「闸记住」与门不豁免哲学自洽——纪律条防君子，闸防所有路径（含疲劳窗/并行窗漏检）。
- **第一步（立竿见影·文本特征拦形）**: d47-gate-hook.mjs（现役删除守闸·D-47/D-101 族）扩「junction 高危区拦段」——PreToolUse 拦 Bash/PowerShell 递归删除命令·命令文本命中高危特征（目标路径含 node_modules / 仓根形 / 链接路径形 @*/*）→**闸拦+显式确认放行形**（非静默阻断——拦后操作者确认「目标非链接/已断链」后放行·闸不豁免但保留显式逃生口）。静态文本匹配·零延迟增量·误拦由确认口消解。
- **第二步（精准拦形·候窗）**: 闸内动态实勘——对删除目标跑 fsutil/Get-Item LinkType 勘 reparse point·命中即拦——精准但增闸延迟（每删除命令一次系统调用）·候闸窗性能勘定后落。
- **呈批面**: 闸脚本改动=在役行为变更（gate-script-change 口径：CTO 裁+显式呈报 BOD 转 CEO）——**本卷即裁形与呈批载体**·候 CEO 批后窗施工（施工归口: hook 宿主资产=技术域·派 FSD 施工+本席门禁复核·stealth 上线形=先 log-only 观察窗再拦形·防闸自身误伤施工流）。
- **白名单族**: 闸拦形带 env 可配白名单（兜底三律·如 CI 容器态/一次性清理脚本白名单路径）——显式配置优先·码内默认不得覆盖。

## 层③ 备份常态——采认·排程化（今晨救命实锚的机制化）

- **sg bare 全史常推**: 六仓族（TriMetaverse/TriCompany/TriCode/TriRLC/TriMLC/TriRMC）每施工窗收口推 sg bare（今晨 TriCode 靠 bare 全史 clone 原位恢复·零数据损实锚）——cron 化兜底候排程窗（现有 cron 面加仓推巡检位）。
- **施工前快照**: 高危操作（依赖重建/仓级操作/大删除）前快照=层①纪律条配套 checklist 项——git 形（stash/branch）或文件级备份区形（rescue 区惯例·TriCode.test-rescue 已实证）。
- **双源面**: TriCode 单源=sg bare（无 GitHub origin）——GitHub 镜像腿候组合排程（origin sidecar 挂账条照役）·sg bare 已满足「丢了能找回」底线。

## 四族并档同步（TD-026 同窗）

- 防复发方案卷与 SDE 勘因窗四族并档（TriRMC agent-core 链断/TriCompany packages 事故/TriCode 仓异常/devDeps tsx 缺）同窗产出——并档产出归 knowledge/org/ 勘障族（TD-026 台账既载）·本卷三层裁形即并档的「防复发」维度输入。
- 根因证据补全（FSD 01:23 窗 transcript 取证）候 FSD 会话面·不阻本卷落形。

## 实施排程（候批后窗）

| 项 | 归口 | 触发窗 |
|---|---|---|
| 层①纪律条入册 | CAO 校准窗 | 候批·下校准窗 |
| 层②闸扩第一步（log-only→拦形） | FSD 施工+本席门禁 | 候 CEO 批·批后首窗 |
| 层②第二步（动态实勘） | 同上 | 闸窗性能勘定后 |
| 层③bare 常推 cron 化 | 排程窗 | 候窗 |
| 四族并档知识库产出 | SDE 勘因窗 | 与 TD-026 同窗 |

## 落款

- CTO 小狄（m-cto）
- date 现查: 2026-12-16T09:02:18Z（落卷前原样粘贴）
- 依据: CEO 17:00:48 口谕（BOD 转达 17:01）·TriCode 事故恢复卷 ef3da82f2（根因/恢复链/教训实锚）·TD-026/027 ledger 现势·纪律册既有 junction 条族
