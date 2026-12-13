# W2 收口 brief·五行全毕（FSD·中继写面/仲裁库/租约/回执状态机/回填扇出）

- sourceOfTruth: 本卷（B10 W2 段施工收口正身·COS 开工令 17:16 融合定谳承·单席串行窗切分承·自理序未自启节律缺口自领后即纠即跑）
- syncMode: write-time
- lastSyncedAt: 卷面时戳锚=git commit 时戳（零手打·D-47 正形）
- 卷锚: TriMLC 91987d7+TriCompany e2993b8/fa1e941/1f8deb7/cb924da（双腿双验·origin 网窗三探两挂账后全链齐推）+TriCode fde8cb2+TriRLC 973552c（W2-0 前报承）

## 一 · 五行毕报

| 行 | 面 | 锚 |
|---|---|---|
| W2-0 | TriCode git 锚补齐（勘源实锚=11-04 锚定形现役·接手快照差如实承·双腿 fde8cb2·契约套 13/13=P1-A 硬门）+TriRLC 7 败清单 code-state 固化（737/744 基线·防误判注） | TriCode fde8cb2/TriRLC 973552c |
| W2-2 | 仲裁库基座：ArbiterQueue<T>（优先级/去重 results-only 原形/生命周期 waiter+interrupt/迁移 drain+ingest·H-1 教训 timer 全路径清内化）+TurnRunner/ArbiterJournalSink 双注入缝——M-6「共用一套」裁承·**现役 resident-dispatch 零动=热区保护**（迁移切形候 M-6 合包窗激活段）——白盒 7/7 | TriMLC 91987d7 |
| W2-1 | relay 写面主体骨架：B1 反查镜像（W1-5① 形·ceo=L0 判据 seat==ceo）+RelayArbiterQueue（接口镜像形·跨仓包依赖拓扑候 CTO 裁）+HolderTurnRunner（**M-1 终形 headless adopt 串行形·ACP resume 不回放铁律零 resume 面**·dsh22 锁版位 env 供值·interrupt=进程级终止 C1 勘正形）+createRelayServer（127.0.0.1 零外露+401/403 二相）——白盒 6/6 | TriCompany e2993b8 |
| W2-3 | 租约接线：LeaseManager 四态机（free/held/relinquishing/transferred·两层不混用铁律）+acquire/renew/release J7 同套 API 族+**CEO 抢笔硬门**（即夺+relinquish-notify+transferred 落痕）+**只读试用分级 env 形**（trial 零租约资格=零越权一票否决机械先决·TCOS_RELAY_TRIAL_DAYS/FASTTRACK_H env·非法=拒启兜底三律·7 日 TTL+72h 加速三联机械判据·产品语义候 CPO 注）——白盒 8/8 | TriCompany fa1e941 |
| W2-4 | 回执状态机+两级队列语义面+M-8 白名单：TurnStateMachine（E2 入队回执投影+M-7 409 contentConflict+打断重入队 interruptedRetry 零丢 Q-2）+M-8 唯一权限形白名单 env（未设=全拒·清单外 hold-ceo 挂起队列非静默拒·坏 JSON=拒启）——白盒 5/5 | TriCompany 1f8deb7 |
| W2-5 | 服务端回填+扇出：TurnRingBuffer（**按轮计** N=200 env 可配·v1.0 裁③·非法=拒启·拷贝投影）+BackfillFanoutService（backfill→subscribe **先回填后 live** UX6+**扇出同流铁律**租约面与只读面同帧零差异化+journal 记挂接方 M-3 细则 5+detach）——客户端对表 W1-2 形零漂——白盒 5/5 | TriCompany cb924da |

## 二 · 自测读数（全量）

- 白盒全谱：仲裁库 7/7+relay 核心 6/6+租约 8/8+turns 5/5+backfill 5/5=**31/31 全绿**（TriCompany tsc/build 全绿·TriMLC tsc 绿）
- 现役回归判读：TriMLC resident-dispatch+keeper force-exit 形 8/8+5/5 零破（handle 泄漏=测试收尾 timer 债非码病·标记候随手窗）
- 推达读数：四仓双腿全绿（TriCompany origin 网窗三探两挂账后全链齐推 cb924da 双验·挂账清）

## 三 · 债标记（识别即标记·承前谱）

1. 跨仓包依赖拓扑（TriMLC 库→TriCompany relay 接口镜像过渡）——**候 CTO 裁**（COO 已登记呈）
2. unit 命名形（tcos 附属默认注）——**候 CTO 一句裁**
3. resident-dispatch.test 收尾 timer 泄漏（handle 债）——候随手窗
4. 试用转正产品语义面（三条件语义）——候 CPO 对齐注
5. WS 升级面+E2 帧通道接线（客户端 ACP_RELAY_QUEUED_UPDATE 已锚·relay WS 通道=激活面）——**候 W2 段续窗或验收段**（本行骨架+语义层全落·接线=unit 激活窗 SDE 线并形）
6. E2E 真链路案（UX 渲染门家族·真传输实测）——验收段单列（v1.1 §四承·CEO 正常工时窗）

## 四 · 零触现役承

三仓 commit 全码面零部署·TOS 面零窗操作（走 SDE 线）·relay/holder unit 激活候 M-6 合包窗五步序·现役 43fef7c 零动照守。

## 使用依据

- COO W2 派工令（五行+三钉）+COS 开工令 17:16+B10-1 设计卷 §二+B10-2 v1.1（M-3/M-5/M-6/M-7/M-8）+M-1 终形 39aa0c7d6+m5-lease 补节+W1 客户端契约形（ACP_RELAY_QUEUED_UPDATE/ACP_RELAY_METHODS 对表）
- 自测读数=本卷 §二（零转抄）
