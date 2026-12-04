# DEM-028 STE 用例面预置卷（五 Q 裁定形·随 FSD checkpoint 对表）

- **席名**: m-duty-ste（STE 小柯）
- **令源**: CEO 11:1x 直令窗废止即刻开工（CTO 转达）；裁定基线=cto-dem028-technical-rulings-20261204.md（ac7a51890 五 Q 定谳）
- **性质**: 用例面预置（测试面锚先行——FSD 每条 checkpoint 即起步对表·零等全量）
- 现查: 2026-12-04T03:07Z / 11:07+08（D-47 现查原值）
- 环境实锚（写前现勘）: TriRMC origin/dev=521a7fb（TRIRMC_PORT 缺省 8710 勘正笔）·87xx 端口全零监听·session-bridge T2 dsh CLI 形已在 dev（8252d9f 谱系）

## §一 用例矩阵（按五 Q 裁定逐条→用例 ID/断言面/预期）

### U-Q1 切分结构门（7 件对表）

- **U1-1** OS 包 7 件在位：capability-router/cost-controller/dispatch-proxy/employee-registry/employee-scheduler/trilc-executor+types（件名集逐件断言）。
- **U1-2** index 新写形：OS 包 index 最小导出面（**禁搬原 index**——re-export 面不得引 session-bridge 依赖；AST/import 断言：OS index 的依赖闭包 ∩ {session-bridge} = ∅）。
- **U1-3** session-bridge 留 daemon：OS 包内**零 session-bridge 件**+daemon 侧 session-bridge **零改**（diff 断言：daemon 侧 git diff 本批对该件零 hunk）。
- **U1-4** 语义照抄：7 件与 daemon 侧同名件对照测试锚（行为对表——同输入同输出形·如 registry 13 席装载/dispatch 六步 trace/cost 三 cap）。

### U-Q2 三端点契约

- **U2-1** 执行端注册：daemon→OS·能力声明字段形（register 端点契约：必需键面+幂等注册同 id）。
- **U2-2** 任务派发：OS→daemon·`internal/v1` 族载体形沿用（请求/回执形对表现役 tasks 面）。
- **U2-3** 快照端点：`GET /v1/config/snapshot` 回执=sink_version+snapshot_sha256+config_hash 三值+配置体（三值类型/形断言）。
- **U2-4** notify 端点：`POST /notify` 仅「立即拉」通知**不带配置体**（负断言：payload 中无配置键面——payload 单一真源永走 pull）。

### U-Q3 三值对表拒载 fail-closed（**核心重点·多案**）

- **U3-1 三值全匹配=apply 原子落盘**：正形 happy path——拉取后三值齐且一致→配置原子落盘（落盘后值面读回断言；原子性=中途无半写态可观测面）。
- **U3-2 任一值不齐=拒用+告警+保留现值**：三案分测（sink_version 差/snapshot_sha256 差/config_hash 差）——①拒用（不落盘）②告警面可观测（告警行/事件）③**现值保留**（前值读回逐字不变）。
- **U3-3 零清空零重启**：拒载后 daemon 零重启（进程 pid 不变断言）·零配置清空（现值文件非空且逐字等前值）。
- **U3-4 D-46 值面零回显**：snapshot/告警/日志面 grep 凭据值形态零命中（键名可见、值零回显）。
- **U3-5 周期拉形**：boot 拉一次+周期拉（与 key-cache 15min pull 同族形）——周期触发面断言（定时器存在/间隔常量值面）。
- **U3-6 notify 触发立即拉**：POST /notify→触发一次 pull（时序断言：notify 后 pull 发生·单次不风暴）。

### U-Q5 dsh 单链

- **U5-1** OS 不直调 dsh：OS 源码 grep `dsh` 直调面零命中（或仅字符串常量非 spawn 调用位）——调用链断言：OS→dispatch→(HTTP)→daemon session-bridge→dsh。**禁改 session-bridge 承 U1-3**。
- **U5-2** trilc-executor=executor 抽象接口：OS 侧 trilc-executor 实现=proxy 至 daemon 派发端点（接口形断言：execute(plan)→HTTP 派发回执映射·本地零进程序 spawn）。

### U-V 验收六件映射（STE 验证面切分）

| charter 验收件 | STE 验证面 |
|---|---|
| ①OS 独立起停（断网照动） | 起停冒烟：8714 起/停/断网（网面隔离模拟）仍可服务本地面 |
| ②配置下沉闭环 | U3 全案（核心） |
| ③dsh 全链通 | U5 链断言+SDE 实弹面协作 |
| ④审计链 OS 侧可读 | journal/审计卷读面断言 |
| ⑤回归不破 | **基线对比门协作**（SDE 基线实例）+daemon 侧全量只增不减门 |
| ⑥跨域施工实证 | 过程面（COS 汇录·非测试断言） |

### U-P1 影子运行零触断言（CTO 补案·评审面）

- **P1-1** 施工分支 diff 面零触现役源：本批施工分支相对 charter 树基线 commit 的 diff 路径集 ∩ TriRMC **现役源路径**（src/ 在役面）= **∅**（机判形：`git diff --name-only <基线>...<施工分支> | grep '^src/'` 零命中，或命中面全部经 CTO 裁定的例外清单显式豁免）。
- **P1-2** 8710 进程对表（CTO 勘1 正形）：**基线实例首起后至施工毕 pid 恒等**+healthz 响应逐次同形（意图=在役编排不停·非「本就有进程」——现势 8710 零监听基线由 SDE 起）。

### U-P2 端口矩阵断言（CTO 补案·评审面）

- **P2-1** OS 起停案内硬断言：OS 进程 **LISTEN=8714 ∧ 非 {8710/8711/8712/8713}**（CTO 勘2 测法：**禁依赖 ss**（本机 sg shell 无该命令·实测踩）——主法=python3 socket.create_connection 逐端口探（8710-8713 拒=非占·8714 connect 成功=listen），辅法=/proc/net/tcp LISTEN state 0A hex 端口解析；两法交叉一致为准。断占 8710-8713 即红——矩阵锁死机判化·防顺延误占）。

## §二 门禁框架（照前令·python3.11/Node 按仓·白盒+只增不减）

- **Node 面（TriRMC）**：`node --import /srv/fleet/.tsx-tool/node_modules/tsx/dist/loader.mjs --test <files>`（loader 直引形同前门禁口径）；全量 `npm test` node22 形。
- **python3.11 面（TriCompany 侧如涉）**：pytest 形。
- **只增不减门**：测试数只增不减+既有失败逐族归因（「既有」独立验禁转抄——前笔对照跑+env 注入对照法承 DP-014 先例）；新增红=阻断停手。
- **禁删断言凑绿**：期望校正双件套教义承（字面校准留痕+happy path 证例）。
- **环境先核**（CTO 三次同形教训）：跑前核 loop/进程在途+工作树净+端口矩阵零占用+跑面对表 commit 锚。

## §三 checkpoint 对表节奏（随 FSD 件并进）

- FSD 每落一条 checkpoint（OS 骨架/下沉接口/端点件等）→本席即取该 checkpoint commit 锚跑对应用例组（U1/U2/U3/U5 分组随件）——**不等全量汇总**；红即报（早拦截）。
- 每 checkpoint 读数短报值席（notice-212 形承）·全件毕出终读数卷（本树）候 CTO 门禁→BOD 验收。

## §四 使用依据

CHARTER（dem028 树·三件收窄+六验收件+四硬约束）；cto-dem028-technical-rulings-20261204.md（五 Q 定谳 ac7a51890）；cpo 产品定义卷 4fcb9a6cd；FSD 预勘卷（fsd-window-preflight-20261204）；TriRMC 521a7fb 现勘（§头环境实锚）。

—— STE 小柯（m-ste·测试席）·2026-12-04T03:07Z
