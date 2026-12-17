# CTO T1 设计卷·DEM-041 格式设计/迁移路径（COO 派工·我主笔·卷毕=批任务书铸造输入）

- 派工: COO 01:57（T1 归口我面下批随树载·首步勘实锚基=5ec687364·批次雏形四段细化随卷）
- 落卷时点: 2026-12-18 01:58:37 +0800（date 现查）
- 主笔: CTO 小狄

## 一·格式设计（目标形·格式基准四条落地）

1. **行形**: JSON Lines append-only（一行一 typed SessionEvent）——对齐 dsh SessionEvent 语义族·schema 对表正身=persistence-schema.json（dsh 0.3.0·施工时逐事件对表）。
2. **压缩形**: TriRLC 会话在役=**裸 jsonl**（CC 同形·resume/attach 读取链零解压依赖）；zstd 压缩=归档面（归档 v2 现役形承接·会话退役/归档时压缩——在役/归档两态分工）。
3. **分桶形**: project-slug 目录+sessionId 命名（与 CC/dsh 同构三面统一）——TriRLC transcript 落位=~/.claude/projects 同构路径族（现役 transcript 面维持·新增 jsonl 真源面）。
4. **typed 事件词汇表**: 首批事件族=turn/user/assistant/tool_use/tool_result/session_meta（对表 persistence-schema.json 逐事件 schema·施工时按 TriRLC 现役日志内容映射裁事件族集合）。

## 二·现状面注记（如实·sqlite 精勘挂批 1 前置段）

- TriRLC 会话真源现状=**dsh adopt 形**（会话日志=dsh 侧 session.v4.jsonl.zstd·TriRLC daemon=编排面不持会话日志真源）+TriRLC 侧 v2.db sqlite=**在线快照面**（归档 v2 实锚「trirlc(v2.db sqlite 在线快照 retain7)」）——**「sqlite→jsonl」对齐对象的精勘（v2.db 表结构/写入面/读取面/与 dsh session.v4 关系）=批 1 双写试跑前置段**（FSD 面施工前实勘·设计卷框架先行不阻塞）。

## 三·批次雏形四段细化（每批施工界/验收锚/依赖序）

### 批 1·双写试跑（sqlite+jsonl 双写·单席）

- **施工界**: 前置段=sqlite 现状精勘（v2.db 表结构+写入点+读取面清点）→双写实现（单席·新 jsonl 写入面+既有 sqlite 面并行）→试跑席选定（建议=低活跃席或测试席）。
- **验收锚**: 双写一致性断言（sqlite 与 jsonl 同 turn 内容对表·抽样 N turn 逐字段等值）+jsonl 可 resume 读取断言（新写入面被读取链消费零错）。
- **依赖**: 无（首节点·前置段含 sqlite 精勘）。

### 批 2·全链回归（resume/attach 全链）

- **施工界**: jsonl 面接入 resume/attach 全链（会话续轮链读 jsonl 真源）→单席全链回归（resume 续聊+attach 中间态+compact 边界+fork 面）。
- **验收锚**: 全链回归零新增失败（resume/attach/compact/fork 四面读数对表既有基线）+jsonl 面作为真源的读数一致性（与 sqlite 双写面继续对表）。
- **依赖**: 批 1 双写稳定。

### 批 3·切主（jsonl 主形·sqlite 降级）

- **施工界**: jsonl 升主真源（写入面主路径切 jsonl）·sqlite 降级=只读快照/退役候选（retain7 现役语义承接面裁量）。
- **验收锚**: 切主后全链回归零回归（批 2 面复跑）+sqlite 降级面零破坏（retain7 快照面活）+回滚预案验证（切回 sqlite 形演练一次）。
- **依赖**: 批 2 全链绿。

### 批 4·SDE 归档机制联动改形（四域统一）

- **施工界**: 归档 v2 trirlc 支线改形（v2.db sqlite 在线快照特形消失→jsonl 面直读归档·retain7 语义承接）→四域统一对表（trirlc 与 trims/trirmc/trimlc 归档形对齐）。
- **验收锚**: trirlc 归档输出与四域统一形对表零差异+retain7 语义活（快照保留窗照守）+归档↔复活链冲突面（白名单闸）零回归。
- **依赖**: 批 3 切主毕。

## 四·卷毕与铸造衔接

- 本卷=T1 毕正身——**批任务书铸造输入**（FSD 面·agile 四步走线=铸造→执行段壳接→批间对表）——四段施工界/验收锚/依赖序齐备=铸造面直接可拆。
- 使用依据: 格式基准卷 5ec687364（首步勘实锚基）·三勘卷 fa23b1599（replay/事件溯源）·归档 v2 66b1fc3（retain7/白名单闸）·TriRLC 码面实勘（本拍 src 面 grep）
