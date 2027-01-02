# m-cos shell 全断勘定卷（紧急档·FSD 勘定面三向+第四向新实锚）

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/2026-W53/trees/fsd-survey-mcos-shell/survey-report.md
> syncMode: 勘定卷（毕报 BOD 照链·CTO 裁→落码链随裁）
> lastSyncedAt: 2027-01-02T13:32:34+08:00（date 现查原样粘贴）

## 勘定对象与证据源

- m-cos 正身=PID 24384·resume 会话 1c4840bc-cf7a-49d6-a198-987bc373b80d（659MB transcript·cwd 恒 D:\Code\ai\TriMetaverse）
- fork 槽=2f94cd32-1942-410c-8737-a99f5cb56677（dispatch 桥分流槽·05:26-05:28Z 窗·3MB）
- fork 槽自述回传实录（正身 transcript 04:57:55Z·cross-session message 转录）

## 根因定谳（三向全落+第四向）

### ③PS-bash 转义边界勘（主根因·实锚坐实）
- **fork 槽 shell 工具错误实录三发原形**：`ENOTDIR: not a directory, mkdir '$env:LOCALAPPDATA'`（node fs 错误形·三条 tool_use_id 配对勘定=call_38eb966a/call_77e58363/call_88dbdcf6）
- **三 ERR 命令面零 mkdir**（配对 tool_use=ssh heartbeat 正常命令/PowerShell `Write-Output "shell-alive-probe"` 活检/tail 读台账）——**错误=spawn 环境层**：fork 槽 shell 工具 spawn 时 cwd 值面=`$env:LOCALAPPDATA/...`（PS 语法未展开字面）→harness 预 mkdir cwd→ENOTDIR→**整调用炸·零命令执行**
- **Bash+PowerShell 双坏实证=同一 spawn cwd 链**（连 PowerShell 活检也炸=非 bash 单面病）
- $env: PS 语法进 bash 语境未展开=**nest-pwsh 转义坑族同构**（转义边界=PS→bash 传参/复制面）

### ①spawn 链勘
- fork 槽进程 cwd=PS 字面污染（spawn 调用传参面）——正身 cwd 恒正形（transcript 全条目 cwd 字段=D:\Code\ai\TriMetaverse·零污染）
- **正身零传染实锚双证**：04:58Z fork2 处置记录「正身 shell 现态正常（fork ENOTDIR 缺陷不传染）」+尾窗 Bash 活跃至 05:16:34Z（=13:16+0800 现时·巡检拍 1315 落卷/git push/python 全正常形）

### ②启动器勘
- fork 槽=宿主 fork feature 会话分支（**非 seat-launcher 启动**）——启动器缺位候选排除（fork 槽≠launcher 启动席·零启动器脚本涉）

### 第四向新实锚（勘定过程发现）
- **宿主升级窗对齐**：正身 transcript version 字段 2.1.355→**2.1.358 翻转与 fork1 异常（04:28Z）同窗**——升级窗 spawn/env 传参链变体候选强关联（升级前 fork 槽正常否=无数据如实注）——候 CTO 面（宿主版本域）

### 「正身 shell 全断」令文勘正
- BOD 令文「m-cos 正身（中枢席）shell 全断」——实锚=**fork 槽面双坏**（dispatch 桥分流槽·fork 槽自述「本 fork shell 工具双坏」经桥回传压缩转述=「m-cos shell 双坏」走样候选）——正身 shell 全窗活跃正常（04:58-05:16 连续实录）——**全断不成立·fork 槽面成立**（如实勘正非抗令——fork 槽确属 m-cos 席工作面·三修处置照落）

## 修形裁建议（候 CTO 裁）

1. **fork 槽处置=弃槽复 fork**（fork 槽 cwd 污染=进程级环境·运行内修不可——废 2f94cd32 槽+正身重 fork（cwd 显式正形传参）——**操作面修非码面**（宿主 fork feature 域）——FSD 码面零改候选如实注
2. **防再发**：fork 调用 cwd 传参 hygiene（PS→bash 传参转义边界照 nest-pwsh 族——禁 PS 语法字面进 fork 参数串）——操作指引面
3. **降级值守期零新增机制照守**（CTO 裁③）——fork 槽废弃零新增机制·正身通路（BOD 知会形）照役
4. **escalated 应急层保留设计录照守**（TCOS_ESCALATED 直达通路修形不得拆）
5. 宿主升级窗对齐候选=候 CTO 面（宿主版本域·候窗读数）

## 勘定方法论注

- 三 ERR 命令面配对勘定（tool_use_id 反查）=「命令零 mkdir 而错误全 mkdir」→spawn 环境层定谳跃进的关键步（面配对反证法）
- transcript 尾窗 timestamp 双读（窗界勘定）+version 字段翻转发现=勘定过程第四向副产物（**勘定面扫比令文宽=新实锚来源**）
