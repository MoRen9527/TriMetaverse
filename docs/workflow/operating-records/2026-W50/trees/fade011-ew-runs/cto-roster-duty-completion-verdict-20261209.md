# roster 补全候裁·CTO 裁决卷（duty 值班位全谱入 TARGET_SEAT_ROSTER·BOD 22:00 三派转呈·三件裁毕）

- date 现查: 2026-12-09 22:1x +0800（D-47）
- 裁决人: CTO 小狄（TriMMC employee-registry/roster 面 owner·BOD 直派转值席转呈候裁件）
- 令源: BOD 22:00 三派（BOD 直派 SDE 被 trimmc `unknown_target_seat` 拒·值席转呈候裁三件：补全形/时窗/位面关系）

## §一 · 现势勘定（三面）

1. **拒面机制**：`src/notify/outbox.ts` L134 `unknown_target_seat`——名册=**码内常量 `TARGET_SEAT_ROSTER`**（非外部文件）·现势=bod/coo 治理短名+13 交互位（m-cos..m-ste·daemon=trimlc）+**m-duty-cos 唯一 duty 席**（LG-052 阶段二·daemon=trimmc 值席收端）——m-duty-sde 缺=拒面属实。
2. **duty 谱先行实证**：`seat-wake-watcher.py` L12-16 已含 **14 duty 席全谱**（cos/cfo/coo/cpo/cto/fsd/ste/sde/pm/cao/cho/cmo/cso/rdt）——投递面已先行·唯 notify 寻址名册未跟上（不对称面）。
3. **OS 治理正身**：TriCompany `src/os/state/roster.jsonl` 19 行（RR-01 形·instances_count=1·CHO 单写红线·RR-02 三律）——m-duty-*=**值班实例形态非新 persona**（不触设岗流程）。

## §二 · 三件裁决

### 裁①补全形＝TARGET_SEAT_ROSTER 扩 13 duty 席（谱对齐 watcher 14 席全谱）

- 条目形照 m-duty-cos 同构：`'m-duty-<seat>': { daemon: 'trimmc' }`（值席收端 duty-consumer 同进程拉取·本地 TriMLC puller 名册外自动跳过不抢）。
- **源席白名单不动**（LG-052 阶段二先例注记承袭：只扩目标通道能力·内容面治理口径不在本单）——值席回信仍走 m-duty-cos 汇录形·源面对称议题另行（m-duty-coo 已在源白名单而目标名册缺的旧不对称随本笔一并消除）。
- m-dee/m-duty-sde 命名注：交互位 m-dee=历史条目照旧；duty 谱=BOD 直派实用名 m-duty-sde（watcher 谱名）=正名对齐。

### 裁②时窗＝N4 窗内即办（码面今夜毕·运行面候重启窗）

- **码面毕**（本卷签发时点）：outbox.ts 扩 13 席+notify-outbox.test.ts 对表（duty 谱 14 席断言+计数 16→29）→**测试 18/18 pass**→**dist rebuild 毕**（m-duty-sde 入 dist 实锚）→TriMMC dev commit **95168f8**。
- **运行面生效点=daemon 重启**（8712 进程加载旧 dist）——**候值席择窗重启**（8712 在役·cron/notify 运行面·重启即生效零迁移）。重启窗内自证：POST notify 试发 m-duty-sde 一信=寻址通实证（消费面 watcher 谱已备）。
- **缓解面即时**（不等重启）：BOD 直派 m-duty-sde 候窗内走 m-duty-cos 转投形（既有通道零阻）。

### 裁③位面关系＝两层两权·CC4 窗并轨不另立窗

| 层 | 面 | 权 | 本案 |
|---|---|---|---|
| 运行面 | TriMMC TARGET_SEAT_ROSTER（notify 寻址投影） | CTO 工程纪律域 | **本笔办毕**（码面 95168f8） |
| 治理面 | TriCompany roster.jsonl（RR-01 形正身） | CHO 单写红线 | **不触**（投影不载岗位语义·零 persona 变更·RR-02 三律无违） |

- m-duty-*=既有 14 persona 的**值班实例寻址注册**（非席位设立）——不触 CHO 设岗五件套流程。
- **OS 侧 instances 对账（roster.jsonl instances_count 1→2 形+活体探笔）=DEM-030 CC4 对账窗并轨**（RR-01 instances[] 承接·内容面走 CHO 会签）——两窗邻接统一施工·不另立窗不重复施工。

## §三 · 风险与回滚

- 风险面=低（纯常量扩面零逻辑变更零新依赖·测试 18/18 对表）。
- 回滚锚=95168f8 git revert 单笔可达；重启窗若现异常=daemon 回滚 dist-bak 面既有惯例。

## 使用依据

outbox.ts L39-62 现读（名册全段+注释谱系 LG-036/FADE-010/LG-052）；seat-wake-watcher.py L12-16 谱现读；TriCompany roster.jsonl+roster-registry.contract.json RR-01/RR-02 现读；测试 18/18 实跑；dist grep m-duty-sde 实锚；TriMMC dev 95168f8；BOD 22:00 三派转呈文；N4 读数卷（d58ef1bef）；D-15/D-46/D-47。
