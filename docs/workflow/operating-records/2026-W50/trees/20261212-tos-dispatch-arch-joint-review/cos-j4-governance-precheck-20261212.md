# J4 前置卷 · COS 治理合规面审核（汇总联署前先行件）

- date 现查：2026-12-12T15:5x+0800（D-47）
- 席：m-duty-cos（统筹+治理合规维度）
- 材料：只读快照 `/srv/fleet/_audit/tos-20261212/TriCompany`（bare dev 8171a71）——零写零施工
- 边界：sg=设计审核面；下列建议的施工面全部归 TOS 所在域（经 BOD 派工本地域/R 面），sg 零施工

## §一 · 审核结论（逐条引实证）

### G1 · 关单三门「门3 verifier≠executor」为字符串自报·无身份绑定——**已证实缺陷（P0）**
- 实证：`src/os/server.ts:165-175`——`POST /v1/tasks/{id}/(heartbeat|submit|close)` 分支**无任何鉴权**（无 adminOk·无 board 成员头·无 daemon token），body 直入 `closeTask`。
- 实证：`src/os/task-lifecycle.ts:82-104`——`verifier` 取自 body 字符串；门3 仅 `input.verifier === task.target_seat` 比较（:86）。
- 后果：任一可达 TOS 端口的进程（含执行席所在宿主上的 agent 会话）可对 verifying 态任务 POST `{verdict:"accepted", verifier:"bod", evidence_ref:["x"]}` 自行关单——**门3「执行者不能自验收」在已实施形下可被冒名绕过**；M4 验收记录「verifier=bod」同形不可证真伪。
- 缓解面（如实）：`server.ts:80` 缺省 host=127.0.0.1（非公网暴露）——但同机席位与隧道入口仍在可达域内。
- 治理对表：COS 三权之「验收销账」+树协议阶段 6 验收销账=BOD——两者均要求**验收者身份可证**；现形=身份可冒。

### G2 · BoardStore 决议无「D-39 分类闸」——**已证实设计缺口（P1·治理面）**
- 实证：`src/os/board-store.ts:15-25` BoardMotion 字段无类别（class/category）；`:153-166` resolve(approved) 仅要求「任一 full 成员 approve 票」。
- 实证：`scripts/board-bootstrap.mjs:14-18` 五成员 ceo + 四域 COS **均为 full**。
- 后果：**单个 COS 投 approve + 自行 resolve 即可产出 approved 决议，无需 CEO 票**——对 D-39「CEO 只裁三类（重大不可逆/系统硬约束/CEO 保留权）」无机械闸：三类议题可被 COS 面单方决议。
- 对表：CLAUDE.md 裁决分级（D-39 现行口径）——三类外归 COS 裁合法；**三类内必须 CEO**——现 BoardStore 无法区分。

### G3 · 「OS 是工具非权柄」落地面——**通过（附一风险）**
- 通过：M3 关单/驳回/催办全写 dispatch_journal 可审计（`tcos-task-supervision-m3.md`「恢复与审计」）；M4 决议 `implementation_ref` 须存在于 journal（`server.ts` resolve 分支 `implementation_task_not_found`）——防伪联动成立。
- 风险：watcher `escalated` 终态「停止自动降级」（M3 卷四类 watcher 表）——escalated 后**无自动呈报面**（未见 escalated→board motion/COS 通道的出口），升级件可能静默停在终态。归 COO J2 可靠性维度合审。

### G4 · admin 门缺省开放——**风险（P1·安全面·候 TOS 侧实读）**
- 实证：`server.ts:109-110` adminOk=`!opts.adminToken || header===token`；`:315` 取自 `TCOS_ADMIN_TOKEN`/`TRIRMC_OS_ADMIN_TOKEN`·未配=**开放**（`:67` 注释「缺省=开放形零变——生产候配」）。
- 影响面：`POST /v1/config/publish`（`:14,:251`）配置面。
- 候件：TOS 侧现役 env 是否已配 admin token——sg 不可达 8708·**经 BOD 取读数（布尔·D-46）**。

### G5 · board 鉴权实现——**通过**
- 实证：`board-store.ts:100-108` authenticate=enabled 校验+sha256+`timingSafeEqual` 常时比较；bootstrap 拒覆盖+0600 写盘（`board-bootstrap.mjs`）。
- 附注：`GET /v1/board/state` 无鉴权（`server.ts:124-127`）——state 是否含敏感字段候 CTO J1 安全维度核（token 仅哈希落账·值面不出）。

## §二 · 分级建议（设计面·sg 出方案不施工）

| # | 级 | 建议 |
|---|---|---|
| G1 | P0 | tasks 事件路由加身份门：heartbeat/submit=执行席 daemon 身份；close=**board 成员头鉴权**，verifier 取自鉴权身份（禁 body 自报）；门3 改为「鉴权身份≠target_seat」 |
| G2 | P1 | BoardMotion 增 `d39_class` 必填（ceo_reserved/irreversible/hard_constraint/cos_domain）；三类内 resolve(approved) 须含 ceo approve 票·否则 `ceo_vote_required` |
| G3 | P1 | escalated 终态增出口：自动开 board motion 或推 COS 通道（与 COO J2 合编） |
| G4 | P1 | admin token 缺省改 fail-closed（未配即拒 publish）·或启动自检告警 |
| G5 | P2 | board/state 字段最小化核（随 CTO J1） |

## §三 · 测试案建议（含负路径）

1. **T-G1-neg**：执行席身份对自身任务 POST close（verifier 填 bod）→期望 401/403（现形=200 关单·缺陷复现案）
2. **T-G1-pos**：board 成员（bod/cos 头）合法关单→closed；verifier 字段与鉴权身份一致
3. **T-G2-neg**：`d39_class=ceo_reserved` 议题·仅 COS approve→resolve 期望 `ceo_vote_required`
4. **T-G2-pos**：同议题含 ceo approve→approved；`cos_domain` 议题 COS 单票可过
5. **T-G4-neg**：未配 admin token 起服→publish 期望拒（fail-closed）
6. **T-G3**：同因 2 轮→escalated→期望出口事件（motion/COS 通知）一次且仅一次

## §四 · 实施归属

- **sg 四席**：本卷=设计审核面·零施工。
- **施工域**：G1/G2/G4 改动均在 TriCompany OS（src/os/server.ts/task-lifecycle.ts/board-store.ts）——TOS 宿主现役面·**经 BOD 派工**（BOD 定施工域：TOS 所在机对应本地域/R 面席）；G3 与 COO J2 合编后同路派工。
- **不直接动现役路由/token**：G1/G2 为接口语义变更=**重大架构变更候 BOD 转 CEO 裁定后施工**。

—— m-duty-cos（J4 前置卷·汇总联署时并入 cos-tos-arch-joint-report-20261212.md）
