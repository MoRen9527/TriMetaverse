# CTO 排程卷·FADE 化工作流 runtime 实施排程（FADE-014 并窗形）

- **sourceOfTruth**: docs/workflow/operating-records/2026-W53/cto-fade-runtime-schedule-20261230.md
- **syncMode**: 事后留痕（D-15 派工枢纽留痕形·§1572 卷承诺兑现）
- **lastSyncedAt**: 2026-12-30T21:39:23+08（现查粘贴）
- **令源**: §1572 CEO 勘定令承责+FADE-014 注册（d0a0cb6·纸面预备态·「§1572 卷承诺照役」）+§1581 board 并窗令
- **裁域**: CTO（技术实施排程=本席裁域）

## 一、排程触发条件核（§1572 卷承诺「正身毕后出适配排程」）

- spec 正身=FADE v2.0.8 六相十段（勘正链 ff9b53f→d3fc183 收口·21:05）
- 机器可读形=fade-protocol.json v1.0.0（5c8747b 铸毕·CTO 程序消费形会签毕 c2b011e·JSON 全量单形采认）
- FADE-014 注册毕（d0a0cb6·014 空位无碰撞·十一态×六相对表供料齐=8d642e395）
- **四条件齐——适配排程本卷出**

## 二、实施范围（十一态×六相 runtime 适配·四码面）

1. **TriCompany server 面（TCOS）**：§1564 四实体（议题单/方案单/试点单/经验报回）十一态状态机（captured→tabled→deliberating→approved→researching→proposed→pilot-approved→piloting→reviewing→finalized→promoted·回炉分支 archived）API 面——照 fade-protocol.json v1.0.0 六相骨架驱动（phases 数组序逐相遍历·§1573 会签②定谳形）。run journal=JSONL 逐事件 append（§1573 会签②流式真落点·消息流落法零新系统）。
2. **TriRLC daemon 面**：FADE 管线 tick——六相时序控制消费（机械相先通：register/qualify 机械面→CLI 段确定性执行面→智能相挂接：Plan/Score/Close Skill 调用形）。
3. **CLI 面**：faclc 提交/查询入口（各席议题单提交→状态查→报回收）——命名候定（faclc/thc-fade 二选一·实现窗定）。
4. **TUI 面**：十一态状态条渲染（呈现细节候 CPO 定形·零自拟）。
5. **board 构件并窗**（§1581·FSD 施工中）——同窗一件·零冲突。

## 三、实现顺序（依赖序·board 毕后接续）

- **段一**（FSD board 构件毕报后接续）：server 四实体+状态机 API（核心环·迁移合法校验 fail-closed 照 council 五态先例）→run journal 事件流→CLI 提交/查询入口。
- **段二**：daemon 六相时序驱动（机械相→CLI 段→智能相挂接序）。
- **段三**：TUI 呈现+全链冒烟+影子拍观察窗（真实使用一周锚形·照 board 验收锚族）。

## 四、验收门禁（必过）

1. 状态机迁移合法校验 fail-closed（非法迁移拒·回炉分支 archived 只进不出）
2. run journal append-only 断言+事件重放一致
3. 六相骨架零语义变更断言（驱动序=fade-protocol.json phases 数组序逐字）
4. 现役 council 四链零回归（消息/名册/journal/chunk）+board 构件链零回归
5. 全量读数回报（含既有失败逐族归因）+门禁读数 git SHA

## 五、回滚姿态

- 四实体 API=新增构件面（照 board 构件隔离先例·弃用零影响现役链）；run journal=独立 JSONL 文件；daemon 六相 tick=独立链（council poll/ws 链零动）。

## 六、派工形态

- FSD board 构件毕报后 FADE runtime 段一令随达（单线收口·不并行抢窗）；SDE 部署面候令（零代派照守）；TUI 呈现候 CPO 定形补料。
