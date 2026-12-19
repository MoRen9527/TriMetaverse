# CTO 方案卷 · TOS dispatch 双问（慢因分解+常驻席感知设计）·候 CEO 批

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/
- syncMode: 落卷即正身·经 COS 呈 CEO 候批
- lastSyncedAt: 2026-12-19T11:12:39Z（date 现查原值整串粘贴）

## 问 1 · 慢因分解（探针 dispatch 15s vs CEO 体感几分钟）

### 两层分解定性

| 层 | 构成 | 实测量级 |
|---|---|---|
| **dispatch 基建层** | 隧道三跳（TOS→sg→dev·SSH established 后 <1s）+daemon 队列（<0.5s）+dev 侧 claude fork 冷启+首 LLM 轮+回执链（大头 13-14s） | 15.0s（M-COS-PROBE-OK audit 实测） |
| **会话推理层** | TOS bod 自身链=LLM 轮次×N（每轮 5-20s·DS API）+工具循环×N（每工具=新 LLM 轮） | 数分钟（轮次数×单轮延迟累积·非单点慢） |

**定性**：15s=基建层正常形（跨机往返+fork 冷启+单轮推理的物理下限附近）；几分钟=会话层多轮累积（bod 接任务→思考→工具→观察→再思考循环）——**两层瓶颈不同源**：基建层可优化空间=3-5s（fork 冷启半数）·会话层=轮次数治理（非延迟治理）。

### 可优化面候选（三面）

1. **fork 形开销（-3~5s 空间）**：fork-session=全上下文加载（fork-title-pollution 前科族同形）——轻量形=**非 fork 直投常驻席（M-004 主形）**或 headless 短会话（零 fork 加载）——权衡=fork 隔离面（执行不污染常驻席）vs 冷启开销——**组合形推荐见问 2**。
2. **模型分档路由（-2~8s 空间·视配置）**：dispatch 路由/探针面用轻模型（flash 级·首 token 快）·工作面保重模型——分模型路由=配置面改动（候批后排工）。
3. **隧道形态（<1s 空间·不值得动）**：TOS→dev 直连省 sg 中转跳——但阿里云限 IP 族前科（R-HY ssh 高频连触限 IP·-J sg 绕行=现役正形）——直连=限 IP 风险换 <1s 收益·**不推荐动**。

### 治理建议

- 基建层：fork 冷启优化候池化线（acp 常驻池设计窗前置补勘三件挂账同域）——非本卷施工面。
- 会话层：bod 工具循环轮次治理=提示面/工具粒度优化（属席位运营面非 dispatch 面）——如实注不混层。

## 问 2 · 常驻席零感知设计（fork 形回执不落回·架构性差面）

### 根因确认（与 CEO 技术债注对表）

dispatch `--fork-session` 形=fork 标题 m-cos-fork-mlc-task-…·执行会话独立于 m-cos 常驻交互会话——**fork 面设计意图=执行隔离**（不污染常驻席上下文·长任务不占常驻窗口）——零感知=隔离面的自然代价·非故障。同族实锚：fork-title-pollution 教训（fork 继承 customTitle 累积→同名候选歧义）——-n 钉名纪律照役（现役已钉·如实注）。

### 方案候选（三形·与 M-004 对表）

| 形 | 机制 | 优点 | 成本/风险 |
|---|---|---|---|
| **a. 回执双写（推荐）** | dispatch 完成→回执摘要 SendMessage 直达常驻席（M-004 主形收尾）+fork 面保留全量 | 常驻席实时感知·fork 隔离保留·M-004 对表=执行（fork 例外场景）+回执（主形）两形组合正形 | 每 dispatch 一次轻量 SendMessage（<1s） |
| b. 摘要注入形 | 常驻席 boot/下轮注入 dispatch 历史摘要 | 批量省消息 | 注入通道新建（施工面）+非实时 |
| c. 回执转发形 | 完成后自动转发回执至常驻席 mailbox（notify 通道） | 解耦自动化 | mailbox 死信风险族（外网派工路由教训·notify→watcher 才活） |

**M-004 对表结论**：M-004=派工默认 SendMessage 直达常驻席·fork 仅限三残留场景——dispatch 用 fork=隔离执行正当（长任务/沙箱面）——**正解=a 形（执行 fork+回执 M-004 主形直达）**：两形各守其职（fork=干活的隔离车间·SendMessage=结果的回执通道）。

### 附带治理候注（同族如实录）

- fork 标题污染面：-n 钉名纪律照役（现役已钉 m-cos-fork-mlc-task-…形·标题累积歧义族候定期归档窗）。
- 桶会话增长治理：fork 会话累积=桶增长（与令 A 投递面同族）——候定期归档/清理窗（挂账）。
- 沙箱 PATH 无 node：/opt/node22/bin 显式形照役（技术债注已录）。

## 施工预算（候批后）

- 问 1 候选 2（模型分档）=配置面薄件（半日级内·候批后排工令走 COO）；候选 3 不动·候选 1 并入问 2 组合形。
- 问 2 形 a=executor 回执段增量（FSD·薄件族·半日级内·令 A 施工链同仓顺窗）。

## 使用依据

- CEO 19:11:14 双问令（COS 路由 19:11:56）
- M-COS-PROBE-OK 实测读数（audit 14.97s·双域 id 对账）
- M-004 派工形+fork-title-pollution 教训族+外网派工路由教训族+R-HY 限 IP 族
