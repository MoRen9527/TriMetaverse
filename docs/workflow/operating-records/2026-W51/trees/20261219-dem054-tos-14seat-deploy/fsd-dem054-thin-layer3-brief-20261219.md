# DEM-054 T-A 三薄层小件毕报（①②③并窗）·FSD

> 开工令: COS 15:44（CTO 分工定谳——①兼执+CTO 审形·②③主执·顺序①→②③）| 卷签: 现查见 commit
> 交付锚: TriCompany `patches/acp-session-list-profile-key-patch.py`（①面铸形·候 CTO 审形窗）+TriCode `tui-acp-ssh-relay` 顶 **e7fdbe4**（②面）——dist 同步毕

## 一、①面·dsh profile 过滤键（铸形毕·候 CTO 审形窗）

- **面形定谳**（TOS 树面实勘·CTO 约束② schema 正身面）：dsh-acp 包 src+lib 双面（sessionList 实现段 listSessions L293-322）——**内部面已有 createdAt 排序现役**（right.createdAt-left.createdAt desc）——**result 面剥 createdAt**（{sessionId, cwd} 两键面=「最近」判据缺面）。
- **轻笔 patch**（单脚本等效形·CTO ①「或等效」形照）：`patches/acp-session-list-profile-key-patch.py`——**createdAt 回填面**（additive 键增零破坏·src 正身+lib 运行面双段）+apply/verify/bak/rollback 一体+**REPLAY_NOTE 升级重放挂账**（对 0.3.0-rc.4 lib/src 定版·升级须重放验证——CTO 约束③照）。
- **profile 键=persistence header 面二**（中件面候窗·面形如实裁录）：档 header 零 profile 维度键（探针实锚）——serve 回填形=跨 serve 错标禁——**正形=persistence-jsonl header 写/读/schema 三面 patch**（面预算中件+候窗面——本笔 createdAt 面=「最近」判据面解·错配真解面=面二候窗）。
- **CTO 审形面**：patch 落位后勘形（apply 面=TOS fleet 位·审形后 SDE 落位排）——本窗=铸形落卷（apply 未跑·候审形）。

## 二、②面·TUI /session 手动切换面（e7fdbe4·dist 同步毕）

- **loadSession 零实现占位形实锚+实装**：旧形 `_sid 忽略→null`（切换面真身零——「没接上」体感双根因同形实锚）——**实装=同 serve sessionResume 帧切**（零旧退新起·per-seat 边界照守——resume 接上=新轮续·历史渲染=③薄层候面**零伪造注**）。
- **listSessions 接口出**（host 侧 session/list·createdAt 面=patch 后判据面）。
- **app.tsx /session 命令**：无参=列本席会话族（host 侧形+createdAt 判据面·patch 后）；有参=切换（/session <sessionId>）——daemon 面拒形注。
- 终读数：tsc 0+白盒回归绿+build OK（dist 同步毕）。

## 三、③面·显示面薄层（候面实锚注）

- display-history **已落码待命**（bec4f92 rebuildFromReplay 形·events 流到即渲染——解封批令已达）。
- **dsh replay 通道面勘定=候面实锚**：resume result=configOptions（零历史消息面）+session.md=re-derivation 内部机制面（客户端拉帧零）——**通道面=dsh 面能力候**（session/getMessages 类帧零/dsh 档读形候——面勘候窗（display-history 消费面接线=通道面定后）。
- 候面注：boot 自动接最近（排序面 createdAt 判据面=①面 patch 后全解）+显示面=薄层窗面（接上语义面已达成形·CEO 重连验收双面照）。

## 四、走线

- ①面 patch 铸形落卷→**CTO 审形窗**（勘形后 SDE 落位排·apply 执行=TOS 落位面）→②③面已毕（e7fdbe4）。
- **CEO 重连验收面照**（-32602 修/shift+enter/自动接续——三面验形承）。

## 使用依据

- 开工令 COS 15:44（CTO 三约束录）·TOS 树面实勘（dsh-acp src/index.ts listSessions 段+lib 编译段·值面零出机照守）·config-catalog AcpConfig schema·0.3.0-rc.4 拉取包面

next_agent: CTO（①patch 审形窗）+SDE（落位排·审形后）+COS（双达转呈）。
