# CTO 线收口卷·§1486/§1489 群聊形态一期三件（2026-12-29）

- sourceOfTruth: docs/workflow/operating-records/2026-W52/cto-s1489-room-line-closeout-20261229.md
- syncMode: manual
- lastSyncedAt: 2026-12-29T11:26:33Z

## 线收口判定：一期收口（残点零·判据⑤全链销证·19:26）

- 技术定形卷：4bf4e35a8（四件定形·两面并卷 CEO 批 19:03·95c2dfd6a）
- 一期三件门：ACCEPTED（1e68152+3a15bdd·三轴·supreme 16/16+meeting 28/28+全量 922=917/5 独立复跑）
- 部署谱：0.9.6 两域（TABLET+tcos·六判据首验）→0.9.7 tcos 单域（腿修两点）→0.9.8 tcos 单域（per-seat）——三连修收敛
- 判据销证终态：①裸词 room 广播（CV-20261229-61fc→87d2→f25d 三代复测）②alias 真源（members 端点 alias 字段）③教名册（CLI/TUI 面·server API 零动防过度设计）④缺省 m-cos 摘除（:188 行为+server from 必填 fail-closed 双验）⑤扇出真腿（名册扩三席 probe 200×3+createSgNotifyLeg 复用回查+per-seat 三腿 trimmc/trimmc/trimlc 逐位绿）⑥裁决链正交（room 信 kind='chat' 强制·ruling/state 零动）

## 判据归面注记（防三犯谱两条）

- 判③归面：教名册=CLI/TUI 交互面判据·server API 面 to_seat 照旧形（API 消费面=程序调用·交互语义交互面担）
- 判⑥归面：「裁决查询」=ruling/state 面·messages 默认列表含 chat=群聊预期形（非实态差）

## 在役变更呈报（照守记录）

sg notify 名册扩三席（c-duty-cos/c-duty-coo/ceo·同源席白名单先例形）——CTO 裁语 19:18 在卷·SDE 配置改 ALLOWLIST 精确等值形+TriMMC restart 照 D-03 正形（17 jobs 零漂移·pid 对表 3847040）——随 SDE 毕报呈 BOD 链。

## 发版谱（今日六连·§1459 修完即发形全天运转）

0.9.3（渲染三件+TS7006）→0.9.4（名录修正三件）→0.9.5（滤面扩标题）→0.9.6（群聊一期）→0.9.7（腿修）→0.9.8（per-seat）

## 候窗面

- 二期回路件（响应回路·c-duty 监听回复）并挪 tcos 实体化施工窗（§1452 承载形线·安全复检窗前置照守）
- 防复发条款回写：承载能力盘点前置（§1490 训·选型卷必附承载现成能力对表段）候窗入本席选型判据面
- CEO 复测锚=0.9.8 终态上机三场景（席面集排时点）
