# J1 · TOS 调度架构已实施质量联审 · CTO 卷（路由正确性 / 安全面 / 性能技术面）

- 节点：J1（树 `20261212-tos-dispatch-arch-joint-review`·任务书 §三卷格式）
- 审核席：CTO 小狄（m-duty-cto·sg·Opus 5.5）
- 材料：只读快照 `/srv/fleet/_audit/tos-20261212/TriCompany`（HEAD `8171a71`）docs/engineering/tcos-*.md 五卷+src/os；`/srv/fleet/TriRLC`、`/srv/fleet/TriRMC` 源码；sg 只读探针 18711/18713/8710/8712
- 起笔时刻 2026-12-12T15:50:27+0800；落卷时刻见文末（现查原值）
- 边界自证：零改码、零推现役仓、零动路由/token/隧道、零 daemon 重启；复现全在会话 scratchpad 临时目录里跑快照源码（fetch 打桩·零现役触面）；凭据只报布尔/计数/sha8（D-46）
- 与 COS J4 前置卷（6345f2177）、COO J2 卷（6a39f618f）互引：G1↔F1、G2↔F3、G4↔F11、G5↔S-P1；J2「监督 r-local 漏表误路由」↔F6（两席独立复现，结论一致）

---

## 一、审核结论（按维度逐条：确认缺陷 / 风险 / 通过）

### ① 路由正确性

| # | 结论 | 判定 | 证据 |
|---|---|---|---|
| R-P1 | `inferTargetDomain` 前缀序正确：duty 长前缀先于短前缀判；`r-dutyx`→r-local、`m-dutycos`→m-local（带连字符才算 duty，语义对）；`r-duty-`→r-hy | **通过** | native-first-router.ts `inferTargetDomain`；复现 R1 |
| R-P2 | 大小写/首空格/未知 handle（`R-cos`/` r-cos`/`bod`）→ `UNKNOWN_TARGET` 抛出，路由面拒绝形成立 | **通过** | 复现 R1 |
| R-P3 | 执行器路由表按最长前缀匹配，四域 URL 落位正确（r-duty-→8710 / r-→8711 / m-duty-→18712 / m-→8713 / rlc-→8711） | **通过** | trilc-executor.ts L58-64；复现 R2 |
| F5 | **`mlc-` 前缀：文档与代码不一致**。路由表口径是「m-,mlc-→8713」，但 `inferTargetDomain` 没有 `mlc-` 分支：经 `/v1/dispatch` 发给 `mlc-*` 会抛 `UNKNOWN_TARGET`（拒绝，安全）；直接调执行器时 `mlc-*` 匹配不到任何路由键，落到缺省 daemonBaseUrl 8710，带的是 RMC token（误投河源，见 F7） | **确认缺陷 P2**（路由面）/ 执行器回落面并入 F7 | 复现 R1 `mlc-cos => THROW`；R2 `exec(mlc-cos) => h:8710·tok=RMC sha8` |
| F6 | **监督器 `COS_HANDLE` 漏了 r-local**（task-supervisor.ts L27-31 只有三域；路由器那份有 `'r-local':'r-cos'`，两份常量已经分叉）。结果：所有 r-local 任务（M4.5 主路径 14 席）的 accept/verify 催办和升级，employeeId 都是 `undefined` → 投到 `<8710>/internal/v1/agents/undefined/message`，催办永远到不了 r-cos，而且把 RMC token 发去了错误的域 | **确认缺陷 P1** | task-supervisor.ts L27-31、L100-112；复现 R7 |
| F8 | **seat-registry 观测 r-hy 用的路由键是 `'r-'`**（seat-registry.ts L294 `routeFor(env,'r-',…)`，精确键查表，不是最长前缀）。M4.5 把 `TCOS_DAEMON_ROUTES['r-']` 改成了 8711（TriRLC）之后，`/v1/seats` 的 r-hy 域实际读的是 TriRLC 的 agents → M1 名册 desired/live 漂移判定失真（r-duty-* 全显 missing、r-* 显 orphan，或 r-hy 被误判 ok） | **确认缺陷 P1**（按 M4.5 文档写的路由表推定；TOS 侧 env 实值 sg 读不到=候件） | seat-registry.ts L236-243、L294；tcos-chat-headless-m45.md §2「TCOS_DAEMON_ROUTES r-duty-→8710 / r-→8711」；复现 R8：r-hy 观测 URL=`http://RLC:8711/internal/v1/agents` |

### ③ 安全面

| # | 结论 | 判定 | 证据 |
|---|---|---|---|
| F1 | **线索 a 确认，而且比预勘的更重**：TOS 写入端点**完全没有鉴权**——`/v1/dispatch`、`/v1/tasks/{id}/heartbeat\|submit\|close`、`/v1/executors/register` 都没有 token/成员校验（只有 board 路由有头鉴权）。关单的 `verifier` 就是 body 里的一个字符串（task-lifecycle.ts L82-104），三门只校验「≠ target_seat」。所以**连 daemon token 都不需要**：能连到 TOS 端口的任何进程都可以 submit 假证据，再用 verifier=bod 关单。另外 `/v1/dispatch` 不鉴权，加上 TOS 会自动给请求挂上四域 daemon token，形成「代理人混淆」（confused deputy）：无凭据的调用方能借 TOS 的 token 向任意席位投递任意内容 | **确认缺陷 P0** | server.ts L165-196、L220-236（对照 L130-133 board 有鉴权）；task-lifecycle.ts L79-105；复现 R3：`close(verifier=bod 任意串) => ["closed","bod"]`。暴露范围：缺省绑 127.0.0.1（server.ts L80），即 TOS 本机进程以及 TOS 端隧道端点 |
| F2 | **结构化回执可伪造**：`TCOS_RESULT` 取输出全文 `lastIndexOf` 后直接 JSON.parse，**不校验其中 msg_id 是否等于本任务**；输出里含目标席经 COS 转回的回复文本，所以目标席（或注入内容）只要输出一行 `TCOS_RESULT {"status":"delivered_native"}` 就能把投递状态改成「原生已送达」并跳过兜底 | **确认缺陷 P1** | native-first-router.ts resultMarker；复现 R4：`marker msg_id=OTHER => delivered_native` |
| F3 | **线索 b 确认**：`resolve` 的通过条件是 `votes.some(approve && full)`；而且**同一名成员可以自己提案、自己投票、自己决议**（复现 R6：单 COS 三步出 approved）。动议没有分类字段，也没有「须 CEO 票」的门 → D-39 CEO 保留的三类（重大不可逆／系统硬约束／CEO 保留权）**没有机器判定的闸**。注：按 D-39 11-04 收口口径，三类以外的事归 COS 裁，所以单 COS 通过普通事项与制度相容；缺口只在这三类 | **确认缺陷 P1**（治理规则缺机械执行面；规则本身的形态属 CEO/COS/CAO 设计面，见第五节 ESCALATE） | board-store.ts L117-183；复现 R6：`["approved","m-sg-cos",2]` |
| F7 | **执行器 token 回落跨域**：路由配了 `tokenEnv`、但该 env 缺失时，回落到 `opts.internalToken` / `TRIRMC_INTERNAL_TOKEN`（RMC 的 token），发往别的域；匹配不到路由的 handle 一律回落到 8710 并带 RMC token。配置一缺，就是凭据跨域泄露（不报错） | **确认缺陷 P1** | trilc-executor.ts L65、L77-81；复现 R2：`exec(r-cos)` 在 TK_RLC 未设时，发往 8711 的是 RMC token（sha8 一致 `cfe2ee5b`）；`exec(undefined)`→8710+RMC token |
| F9 | **sg 本机 8710（TriRMC 实例·pid 1110066·12-04 起运行）`/internal/*` 无门**：无 token GET `/internal/v1/agents` 返回 200（1 个 agent）；进程 env 里 `TRIRMC_INTERNAL_TOKEN` 计数为 0（未设）。TriRMC 的门是 `if (internalToken && …)`，**未设 token 就整面放开**——代码注释自己写了 cron 面＝「未认证 RCE 面」。只绑 loopback，所以暴露范围是 sg 本机任意进程。另：本席记忆里记的是「sg 8710 已退役」，现场却有监听，退役态与实况不符，需要 BOD 定性 | **确认缺陷 P1**（GET 面已实证；POST/cron 写面是按代码推定，按只读红线未实测） | TriRMC src/server/app.ts L187-197；探针：8710 agents 无 token=200，8712=401，18711/18713=403 |
| F4 | msg_id 幂等成立（重放直接返回原任务，不再投递，跨重启也成立），但**同 msg_id 不同内容**会悄悄返回旧任务，只带 `duplicate:true`，不报冲突（没有内容哈希比对） | **风险 P2** | dispatch-journal.ts L82-84；复现 R5：`[true,"m-duty-cto","hi"]` |
| F10 | 无鉴权的读面：`/v1/board/state`（动议/决议全量；token_hash 已剥）、`/v1/tasks`、`/v1/dispatch/journal`（任务正文全量）都不鉴权 | **风险 P2** | server.ts L126-129、L182-207 |
| F11 | admin 门缺省开放：`TCOS_ADMIN_TOKEN` 未设时 `/v1/config/publish` 放行（同 COS G4） | **风险 P2**（互引 G4；TOS 侧 env 实值=候件） | server.ts L67、L109-110、L250-251 |
| S-P1 | board 成员鉴权：sha256 摘要配 `timingSafeEqual`，先比长度再比内容；错 token 被拒；consult 级不能投票/决议；`state()` 剥掉 token_hash；决议的 `implementation_ref` 必须在 journal 里查得到（防伪） | **通过**（互引 G5） | board-store.ts L100-109、L137-162、L200；server.ts L154-156；复现 R6b `board_member_unauthorized` |
| S-P2 | 两个本地域 daemon 的 internal 门 fail-closed：18711（TriRLC）/18713（TriMLC）无 token 返回 403，sg 8712 返回 401；TriRLC cli 侧注释写明「P0 安全门缺省全拒」 | **通过** | 探针读数；TriRLC src/cli.ts L820-833 |
| S-P3 | 600 凭据：`tcos.env` 和 board-members 在 TOS 机上，sg 无法 stat；TriRLC 的 token 实际以 HKCU 用户级 env 为准（M4 §4.3：env 文件里的值是死配置） | **候件**（经 BOD 转 TOS 侧取权限位布尔读数）+ **风险 P2**：一个口径存在两个真源 | tcos-unified-bod-m4.md §2、§4.3 |

### ④ 性能技术面

| # | 读数 / 结论 | 判定 | 证据 |
|---|---|---|---|
| P-1 | sg 只读 healthz 五发时延：8710 ≈0.8-1.1ms；8712 ≈0.9-1.1ms；18711（dev 反向隧道→TriRLC）0.363-0.397s；18713（→TriMLC）0.365-0.391s。隧道 RTT 稳定在 ~0.37s，抖动小于 0.03s | 读数（sg 侧） | 本卷第四节 |
| P-2 | 四域端到端时延（M4 验收）：r-hy 6.8s / m-sg 59.0s / m-local 44.6s / r-local 25.4s；M4.5 r-local 21.8s，r-cto 第二席 1.8s。**文档里没有写时延目标值**，所以「实测 vs 目标」比不了——目标值=候件（需 CPO/COO 给 SLO） | **候件**（缺目标）+ 风险：m-sg 59s 是四域最慢 | tcos-unified-bod-m4.md §3；tcos-chat-headless-m45.md §1 |
| P-3 | `/v1/dispatch` 在 HTTP 请求里同步等执行：执行器超时 300s，原生失败再兜底一次，最坏阻塞约 600s；没有并发上限，也没有排队 | **风险 P2** | trilc-executor.ts L15、L67；server.ts L187-191 |
| P-4 | 常驻会话内存：dev TriRLC 常驻 trirlc chat 子进程（14 席懒拉起）的 RSS，sg 拿不到（healthz 没有内存字段，dev 主机进程面 sg 不可达）；TOS 8708 sg 连不上 | **候件**（经 BOD 转 TriRLC/TOS 侧取读数） | 18711 healthz 字段面不含 memory；8708 探针连接失败 |
| P-5 | 监督器：30s 一拍，带单飞锁防重入，催办去重窗 30min——不会出现并发催办风暴 | **通过** | tcos-task-supervision-m3.md；task-supervisor.ts L18-23 |

### 附：d101-gate「TriCompany gate 缺失放行留痕」顺判

- 现场：sg `/srv/fleet/TriCompany` **不是 git 检出**（只有 `node_modules/`+`packages/agent-core`，`git rev-parse` 报 not a git repository），所以 `scripts/ops/gate/d101-denied-retry-gate.mjs` 不存在；快照里有这个文件（`_audit/.../scripts/ops/gate/` 三道闸齐）。
- 机制：`.claude/hooks/d101-gate-hook.mjs` 找不到闸正身时 **fail-open，并在 stderr 显著留痕**——这是 hook 设计时定下的姿态（纪律闸不是权限闸，闸坏了不能让全席工具面停摆·D-102 挂载件头注）。
- **判**：放行留痕本身**符合设计，不是缺陷**；但它说明 **sg 全部席位的 D-101 纪律闸实际上处于停用态**——属于环境漂移。**风险 P2**。修法：恢复 sg TriCompany 检出，或给 sg 席位设 `TRI_COMPANY_ROOT` 指向一份只读且最新的检出。不改闸本身，fail-open 姿态维持（门不豁免哲学针对的是权限门；纪律闸 fail-open 并显著留痕是既定形态）。

---

## 二、分级汇总

| 级 | 条目 |
|---|---|
| **P0** | F1 TOS 写入面零鉴权（伪造关单 / 代理人混淆投递） |
| **P1** | F2 回执伪造；F3 board 三类无 CEO 闸且可单人自决；F6 监督器漏 r-local；F7 token 跨域回落；F8 seat-registry r-hy 观测键漂移；F9 sg 8710 internal 无门 |
| **P2** | F4 同 msg_id 异内容不报冲突；F5 mlc- 文档/代码不一致；F10 读面无鉴权；F11 admin 缺省开放；P-3 同步阻塞 600s；S-P3 token 双真源；d101 sg 闸停用 |
| **通过** | R-P1/R-P2/R-P3 路由前缀序与拒绝形；S-P1 board 成员鉴权；S-P2 本地域 daemon fail-closed；P-5 监督器防风暴 |
| **候件（转 BOD）** | TOS 8708 侧实测（sg 不可达）；TOS 侧 `TCOS_DAEMON_ROUTES`/`TCOS_ADMIN_TOKEN` 有无（布尔）；tcos.env/board-members.json 权限位；dev TriRLC 常驻子进程 RSS；四域时延 SLO 目标值 |

---

## 三、测试用例（每条发现至少一例，含负路径；判据可机器执行）

| 用例 | 对应 | 步骤 | 通过判据 |
|---|---|---|---|
| TC-F1a | F1 | 不带任何鉴权头 POST `/v1/tasks/{id}/close` `{verdict:accepted,verifier:bod,evidence_ref:[x]}` | HTTP 401/403，任务 lifecycle 仍是 `verifying` |
| TC-F1b | F1 | 用 member A（非 bod）的有效凭据关单，body 里写 `verifier:"bod"` | 落账的 verifier = 鉴权身份 A（或 403），**不得**等于 body 里的字符串 |
| TC-F1c | F1 | 不带鉴权头 POST `/v1/dispatch` 和 `/v1/executors/register` | 401/403，journal 不新增行 |
| TC-F2 | F2 | 执行器桩返回 `TCOS_RESULT {"msg_id":"OTHER","status":"delivered_native"}` | 状态 ≠ `delivered_native`（`accepted_by_cos` 或 `MARKER_MSGID_MISMATCH`） |
| TC-F3a | F3 | 同一 COS 成员 create→vote approve→resolve approved | 拒绝（`self_resolution_forbidden`，或须第二名 full 成员） |
| TC-F3b | F3 | 动议标 `category: ceo_reserved`，只有 COS 投 approve | `approval_requires_ceo`；补上 CEO approve 后通过（正路径） |
| TC-F5 | F5 | `routeDispatch({target_seat:'mlc-cos'})` | 要么按文档路由到 m-local/8713，要么文档删掉 mlc- 口径——二选一，路由表与 infer 断言一致 |
| TC-F6 | F6 | r-local 任务 accept 超时，跑一拍监督器 | 催办 employeeId=`r-cos`，URL 前缀=r- 路由（8711）；**不得**出现 `/agents/undefined/` |
| TC-F7a | F7 | 路由 `tokenEnv` 指向的 env 未设，向 r-cos 投递 | 抛 `TOKEN_ENV_MISSING`，fetch 零调用（不回落到 RMC token） |
| TC-F7b | F7 | 投递一个匹配不到任何路由的 handle | 抛 `NO_ROUTE`，fetch 零调用（不回落到 8710） |
| TC-F8 | F8 | `TCOS_DAEMON_ROUTES` 设 `r-duty-`/`r-` 两键，跑 collectSeatRegistry | r-hy 观测 URL 取自 `r-duty-` 键（8710），r-local 单独观测 |
| TC-F9 | F9 | sg 8710 设 token 后，无 token GET `/internal/v1/agents` | 401；带 token 时 200（正路径）；或者 BOD 定性退役后端口不再监听 |
| TC-F4 | F4 | 同 msg_id 第二发，message 不同 | HTTP 409 `MSG_ID_CONFLICT`；同内容重发仍返回 `duplicate:true`（正路径） |
| TC-F10/F11 | F10/F11 | 不带头 GET `/v1/dispatch/journal`；`TCOS_ADMIN_TOKEN` 未设时 POST `/v1/config/publish` | 读面按裁定的口径（鉴权或脱敏）；publish 在 admin token 未设时启动拒绝（fail-closed） |
| TC-P3 | P-3 | 执行器桩挂起 >300s | `/v1/dispatch` 在约定时限内返回 202+msg_id（转异步）；或者有并发上限，超出返回 429 |
| TC-d101 | d101 | sg 席位执行一次 Bash，看 hook stderr | 不出现「闸正身不可达」留痕（检出/`TRI_COMPANY_ROOT` 恢复后） |

---

## 四、简单验证读数（只读探针 + 快照静态复现）

**探针**（sg·2026-12-12 15:53 前后·GET only）：

```
18711 healthz ok service=trilc   5发 0.367/0.397/0.373/0.372/0.363s   agents 无token=403
18713 healthz ok service=trimlc  5发 0.374/0.379/0.368/0.391/0.366s   agents 无token=403
8710  healthz ok service=trirmc  5发 0.0009/0.0011/0.0008/0.0008/0.0010s agents 无token=200(count=1)
8712  healthz ok service=trimc   5发 0.0011/0.0010/0.0010/0.0009/0.0011s agents 无token=401  cron jobCount=16 ce=1
8708  连接失败（sg 不可达·候件）
sg 8710 进程 env TRIRMC_INTERNAL_TOKEN 计数=0（布尔读法·零值面）
```

**快照静态复现**（scratchpad 临时目录·tsx 直接跑快照 src/os·fetch 打桩·零现役触面）：

```
R1 infer: r-duty-cos→r-hy | r-cos→r-local | r-dutyx→r-local | rlc-cos→r-local | m-duty-cos→m-sg | m-cos→m-local
          m-dutycos→m-local | mlc-cos→THROW | R-cos→THROW | " r-cos"→THROW | bod→THROW
R2 exec : r-cos→h:8711 带 RMC token(sha8 cfe2ee5b·TK_RLC 未设回落) | mlc-cos→h:8710+RMC | undefined→h:8710+RMC
R3 close(verifier=bod 任意串) => closed / verifier=bod（零鉴权）
R4 TCOS_RESULT msg_id=OTHER => delivered_native
R5 同 msg_id 异内容 => duplicate=true, 回原任务, 无冲突
R6 单 COS 自提自投自决 => approved；R6b 错 token => board_member_unauthorized
R7 r-local accept 催办 => http://h:8710/internal/v1/agents/undefined/message
R8 seat-registry r-hy 观测 => http://RLC:8711/internal/v1/agents
```

---

## 五、实施归属（逐条标施工域·sg 不施工·由 COS 回执 BOD 统一派工）

| 条目 | 目标施工域 | 施工要点（建议形·非施工件） | 备注 |
|---|---|---|---|
| F1 | **TOS**（TriCompany src/os·BOD 派工到 TOS 宿主施工位） | 所有写入端点套统一鉴权中间件（成员 token 或调用方 daemon token，按端点分权）；closeTask 的 verifier 从鉴权身份取，body 字段作废；executors/register 走 admin 门 | P0 优先；与 COS G1 合并成一张施工单 |
| F2 | TOS | resultMarker 校验 `msg_id === task.msg_id`；只认 COS 自己的回执行（建议加信封 nonce），不认转述正文里的 marker | |
| F3 | **ESCALATE→BOD 转 CEO**（规则形态）；施工面落 TOS | 动议加 `category` 字段，`ceo_reserved` 类须 CEO approve；禁止同一成员提案+决议，或须两名 full 成员 | 涉及 D-39 机械执行形态=重大治理规则，按任务书 §〇.5 先呈 BOD 转 CEO；CAO 制度面会签 |
| F4 | TOS | journal 存 message 的 sha256，同 msg_id 不同哈希返回 409 | |
| F5 | TOS | infer 补 `mlc-`→m-local，或文档删掉 mlc- 口径（建议补，与 rlc- 别名对称） | |
| F6 | TOS | COS_HANDLE 合成单一源（router 导出，supervisor 引用），补 r-local | 和 F7 一起修；与 J2 同条合单 |
| F7 | TOS | 执行器：tokenEnv 已配但缺值→抛错；无路由匹配→抛错；删除缺省 8710+RMC 回落（或只对显式 r-duty- 生效） | |
| F8 | TOS | seat-registry 观测键改为 `r-duty-`；r-local 域单独接入观测（现在是 disabled 写死），与 M4.5 解禁对齐 | |
| F9 | **TriRMC**（daemon 门形）+ BOD 定性 sg 8710 现役/退役 | 门形改 fail-closed（未设 token 时 /internal 全拒，与 TriRLC 同形）；sg 8710 若是退役件则停止监听 | 门形改动波及河源 8710 现役实例→需 TriRMC 灰度窗 |
| F10/F11 | TOS | 读面脱敏或鉴权（按 BOD 定的口径）；admin token 未设时拒绝启动或 publish 全拒 | F11 与 COS G4 合并 |
| P-3 | TOS | `/v1/dispatch` 改异步（202+轮询/回调）或加并发上限 | 和 F1 中间件一起排期 |
| S-P3 | **TriRLC** | token 真源收成一处（HKCU 或 env 文件二选一，把另一处的死配置删掉） | |
| P-4/P-2 候件 | TriRLC（RSS 读数）/ TOS（8708 实测）/ CPO+COO（SLO 目标值） | 只取读数，不施工 | 经 BOD 转 |
| d101 | **候 BOD 派定**（sg 宿主配置面·不属于四域代码） | 恢复 sg TriCompany 只读检出，或设 `TRI_COMPANY_ROOT` | 闸本身不改 |

**施工门禁建议**：F1+F6+F7 一笔落（共用鉴权/路由层），回归=第三节 TC-F1a/b/c、TC-F6、TC-F7a/b 全部通过，加上快照现有 `test/os/*.test.mjs` 不退化；回滚锚=TOS 施工笔单独 revert。F3 规则形态未经 CEO 裁定前不施工。

---

## 六、发布姿态

TOS 调度链**按现状不宜扩大暴露面**（不宜对新调用方开放端口或隧道），直到 F1 修复验收通过；现有四域闭环可以照常运行（端口只绑 loopback，暴露范围是 TOS 本机及隧道端点）。本卷只做审核与建议，没有施工件。

——小狄（CTO·m-duty-cto·J1 审核席）·落卷 2026-12-12T15:59:05+0800
