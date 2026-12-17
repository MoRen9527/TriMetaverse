# 批任务书·DEM-041 B1 双写试跑批（agile 正形·P 段 FSD 铸造）

> charter type: agile | source: ceo-order（CEO 01:52:44 批分流·COS 交单 COO 派工链）| owner_seat: m-fsd
> source_ref: 格式基准卷 5ec687364（cto-dem041-format-baseline-20261218.md·首步勘实锚基）| entry_ref: T1 设计卷 **f26b0798f**（cto-dem041-t1-format-migration-design-20261218.md·格式设计四条+批次四段细化=施工界/验收锚/依赖序齐——本任务书=直接承接拆卷非重设计）
> 铸造: FSD 小全·date 现查见 commit | 铸造链: 本卷→CPO 会签→交单 COS→COO 终裁→登记→树执行（rc1 首例九环正形照走）

## 目标形一句

TriRLC 自研 cli 会话全量日志 sqlite→jsonl 对齐——批 1 双写试跑（单席·sqlite+jsonl 并行）起步，四批走线至四域归档统一（T1 卷 §三四段=施工正身）。

## 批 1·双写试跑（前置段 gate 形）

### 批 1 前置段=sqlite 现状精勘（**勘毕=批 1 施工门·gate 形**）

- **精勘单**（T1 卷 §二如实注承接）：
  1. v2.db 表结构全清点（schema/索引/表间关系）
  2. 写入面清点（写入点代码位/写时机/事务形）
  3. 读取面清点（消费方/读取链/归档 v2 retain7 消费形）
  4. 与 dsh session.v4.jsonl.zstd 关系勘定（两源分工边界/重叠面/权威面判定）
- **精勘产出**：读数卷（落本树目录）——精勘毕=批 1 施工门开（门禁照守·未勘不施工）。
- 精勘归口：FSD（P 段施工前实勘·设计卷框架先行不阻塞本段）。

### 批 1 施工界（T1 卷 §三·批 1 直拆）

- 双写实现（单席）：新 jsonl 写入面+既有 sqlite 面并行——格式照格式基准四条（裸 jsonl 在役/分桶同构/typed 事件族首批 turn/user/assistant/tool_use/tool_result/session_meta·对表 persistence-schema.json 逐事件施工时映射裁集合）。
- 试跑席选定：低活跃席或测试席（建议形·施工时定谳）。

### 批 1 验收锚

1. 双写一致性断言：sqlite 与 jsonl 同 turn 内容对表（抽样 N turn 逐字段等值）
2. jsonl 可 resume 读取断言：新写入面被读取链消费零错

### 批 1 依赖

无（首节点·前置段含 sqlite 精勘）。

## 批 2·全链回归（依赖=批 1 双写稳定）

- 施工界：jsonl 面接入 resume/attach 全链→单席全链回归（resume 续聊+attach 中间态+compact 边界+fork 面）。
- 验收锚：全链回归零新增失败（四面读数对表既有基线）+jsonl 真源读数一致性（与 sqlite 双写面续对表）。

## 批 3·切主（依赖=批 2 全链绿）

- 施工界：jsonl 升主真源（写入面主路径切 jsonl）·sqlite 降级=只读快照/退役候选（retain7 语义承接面裁量）。
- 验收锚：切主后全链回归零回归（批 2 面复跑）+sqlite 降级面零破坏（retain7 快照面活）+回滚预案验证（切回 sqlite 形演练一次）。

## 批 4·SDE 归档机制联动改形（依赖=批 3 切主毕·SDE 面节点）

- 施工界：归档 v2 trirlc 支线改形（v2.db 快照特形消失→jsonl 面直读归档·retain7 语义承接）→四域统一对表（trirlc 与 trims/trirmc/trimlc 归档形对齐）。
- 验收锚：trirlc 归档输出四域统一形对表零差异+retain7 语义活+归档↔复活链冲突面（白名单闸）零回归。
- 执行面注：批 4=SDE 归口节点（本席=配合对表面·届时经派工衔接）。

## 走线约束（agile 正形）

- 批间依赖序硬：批 1→2→3→4 串行（依赖序照 T1 卷·不跳批）。
- 每批毕=批间对表点（验收锚读数卷落树·下批施工门=上批验收锚全绿）。
- 回滚形：批 1/2=git revert 单 commit+sqlite 主面零触（双写面可摘）；批 3=切主演练回滚预案（任务书内置）；批 4=SDE 归档面回滚照归档 v2 现役形。
- 窗界：本任务书节点窗界随树 brief 逐节点载（暂缓令面照守——CEO 02:01:19 暂缓枚举不含本任务书〔COO 02:03 勘缓知会〕）。

## 铸造依据

- entry_ref=T1 设计卷 f26b0798f（四段施工界/验收锚/依赖序=直接承接）
- source_ref=格式基准卷 5ec687364（格式四条/schema 正身 persistence-schema.json）
- 三勘卷 fa23b1599（replay/事件溯源）·归档 v2 66b1fc3（retain7/白名单闸）
- COO 派工 02:00（B1 双写试跑批铸造→FSD·agile 第 2 步）·勘缓知会 02:03（不在暂缓枚举照走）
