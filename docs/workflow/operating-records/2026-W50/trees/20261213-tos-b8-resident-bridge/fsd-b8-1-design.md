# B8-1 claude 常驻改形设计卷（FSD 主刀·设计先行）

- **tree**: 20261213-tos-b8-resident-bridge（node B8-1·COS-AUTH-20261213-B801+COO 联署 2026-12-13T11:49:31+08）
- **date**: 2026-12-13（时点=date 现查：2026-12-13T11:56:54+0800 开工·卷面落卷现查 2026-12-13T12:16:12+0800）
- **operator**: FSD（小全·m-fsd）
- **性质**: 设计卷——常驻改形两案对比+三缺陷根治映射+灰度形+风险回滚（施工不预拆·候 B8-2 CTO 架构裁）

## §〇 · CEO 大原则约束面（治理级·载明）

- **M 面席位继续 claude code 官方版本内核·不自研替代**（§三五三·tree constraints 第一条）——本卷两案均以 **claude 官方 CLI 二进制为唯一内核**（`claude -p --input-format stream-json --output-format stream-json` 旗标组合·零内核改动零自研 headless）。
- **R 面自研形（trirlc chat --headless）不移植 M 面**（tree constraints 第二条）——R 面 `TriRLC/src/orchestration/seat-sessions.ts`（M4.5·2026-12-12 CEO 令）是**常驻管理器形的已验证参考**（懒拉起/崩溃 `--resume` 重连/waiter 绑定/stream-json 协议解析），本卷吸收其**管理器形**，但**芯=官方 claude CLI**（R 面芯=自研 trirlc chat·不搬）。形吸收芯不搬=CEO 大原则正形。
- headless 移植形已撤（3115）——本卷零 headless 移植面。

## §一 · 现役 fork 链全谱勘验（步①成果）

### 1.1 桥线现役形（TriMLC 8713·本机 M 面主链）

**真源**：`TriMLC/src/orchestration/session-bridge.ts`（105 行全文勘毕）+`TriMLC/src/server/app.ts` L2699-2762（调用链勘毕）。

- 枚举面：`listAgents()` = `claude agents --json`（活体册·agentId/sessionId/name/cwd 映射）。
- 派工面：`sendMessage(sessionId, message)` = **`claude -p --resume <sessionId> --fork-session -n <lookupKey>-fork-<taskId> <message>`**（execFile 同步一发一收·timeout 120s 缺省 600s 上限·SIGKILL·maxBuffer 8MB）。
- 调用链：TOS 8708 TCOS dispatch → TriMLC daemon `POST /internal/v1/agents/{id}/message`（app.ts L2712）→ `listClaudeAgents` 活体册查席（sessionId/agentId/name 三键匹配）→ `sendClaudeMessage` fork 派生 → 同步等 stdout 回 → 200 {reply} / 502 {bridge_failed}。
- 标题钉（家族谱正形三件套①·已落现役）：app.ts L2743 `sessionTitle: \`${lookupKey}-fork-${taskId}\``——fork 派生件标题钉死不再继承席位 customTitle。
- 同构面：`session-bridge.ts` L2-3 注释自锚「与 TriRMC/TriMMC 同形」——**TriMMC（sg 8712）=同构旧形**（fork-title-pollution 家族谱载「TriMMC 候 sg 窗同修」=标题钉未落）；本设计卷覆盖 **TriMLC+TriMMC 两桥**（M 面桥全谱·同构 adapter 一次定形两桥迁移）。

### 1.2 fork 形固有缺陷谱（勘验定谳·家族谱承）

| # | 缺陷 | 机理实锚 |
|---|---|---|
| F-1 | **title 污染** | `--fork-session` 每任务物化一个新盘档（`projects/<slug>/<newId>.jsonl`）——标题钉修了「继承同名」但**每任务仍在制造新档新候选**：T 个任务=T 个 `<seat>-fork-<taskId>` 候选累积（无归档纪律则同席候选单调增） |
| F-2 | **resume 歧义/两本册** | 活体册（`agents --json`）与盘档册（`projects/*.jsonl`）是两本——活体可见≠可 resume（家族谱判据原文）；resume-by-title 跨项目目录同名歧义（resume-title-cross-project-ambiguity 实锚） |
| F-3 | **-n 零档断链** | 派生件 `-p` 模式一回合即退——若派生未物化盘档（新会话零消息）→重启去歧义走 `-n` 纯名形→全新会话零盘档→桥 resume 全数 `No conversation found`（M4 窗实锚） |
| F-4 | **临时进程形**（硬门禁④） | execFile 一发一收=每任务起杀一进程——keeper 教训族：无常驻=无健康面无重驱面（B5 监督器五件对此面盲） |
| F-5 | **上下文撕裂** | fork 从源席会话分叉=派生件历史含源席全量快照（任务上下文≠席位档连续性）——席位记忆在 fork 链上不保真（每 fork 回写的是派生档非席位原档） |

### 1.3 可复用基件盘点（勘验面·两案共用）

- **TriRLC BN1 四件基**（`TriRLC/src/orchestration/seat-sessions.ts` 241 行全读·R 面现役）：sessionId 落盘（`proc.sessionId` ← `system/init` 行 L153）/懒拉起崩溃重连（`deliver` L202-204 exit 后 `--resume` 重拉）/waiter 绑定（`waiters[]`+result 行 resolve L163-172）/生命周期日志（`seat-<seat>.log` proto+lifecycle 双面）。→ **管理器形参考正身**（§〇 芯不搬约束下）。
- **TriRLC BN2 超时梯单源**（TC `src/os/trilc-executor.ts` TIMEOUT_LADDER cli240<daemon270<executor285<tos300）→ 常驻形 turn timeout 须重对梯（常驻无内层 cli 退出语义——梯语义改为 turn 级 waiter 超时+进程健康分离·§三）。
- **B5 监督器五件**（TC `src/os/task-supervisor.ts` 全量扫描/重驱/催办正文/有界并发/重启抖动）→ 常驻形健康面天然接入（进程级 state 巡检+崩溃重驱·比 fork 临时形可监督性强）。

## §二 · 常驻改形两案对比卷（步②）

### 2.1 案 A：进程池形（常驻交互进程×N）

每席一常驻 **交互模式**进程（`claude --resume <id>` TTY 交互态跑 pty/tmux 座），任务=向进程 stdin 写文本、stdout 抓回执。

- 生命周期：需 pty 座（Windows 本机=ConPTY node-pty·sg Linux=tmux/pty）+进程池管理器+座生命周期对表——基座重。
- 隔离面：进程级天然隔离 ✓。
- 资源面：N 进程+pty 层开销（每席 tmux server 或 ConPTY 会话）。
- title 根治度：常驻零 fork=零新增候选 ✓；但重启窗 resume 面=交互模式 `-n` 名依赖同 F-2 面存（resume-by-id 可绕）。
- **输出解析面（致命弱）**：交互模式 stdout=人读 TTY 格式（转义序列/进度条/对话框文本）——**回执提取=非结构化文本解析·脆**（无官方协议承诺·版本升级即碎）。

### 2.2 案 B：单常驻多路复用形（headless stream-json·本卷推荐）

每席一常驻 **headless 流式**进程：`claude -p --resume <sessionId> --input-format stream-json --output-format stream-json`——进程常驻，任务=stdin 写 user 信封 JSON 行，回执=stdout 协议行（`system/init` → `assistant` → `result`）。

- **官方内核合规**：全旗标=claude 2.1.346 官方面（本机 `--help` 实锚：`--input-format "stream-json" (realtime streaming input)`+`--output-format stream-json`+`--fork-session` 缺省不传=写回原档）——零自研零内核改。
- 生命周期：纯 stdio 管道（`node child_process spawn` 长持·windowsHide）——零 pty 零 tmux 依赖，Windows/sg 同构。
- 隔离面：进程级天然隔离 ✓（与 A 同）。
- 资源面：N 进程 headless（无 pty 层）——**容量账见 §2.3**。
- title 根治度：**根治彻底**——零 fork=零派生档=零新增候选；sessionId 全程不变（stream-json 多轮同 session）→盘档单调连续。
- 输出面：**官方 stream-json 协议**（结构化·`system/init`/`assistant`/`result` 三型——TriRLC L150-172 解析形即此协议的 R 面实战）——回执提取=协议解析非文本猜。
- 上下文连续：**非 fork 写回原盘档**——席位记忆保真（F-5 根治·M 面席位从 fork 撕裂档回归连续档）。

### 2.3 容量账（riskNotes 一·双必载之一）

| 维 | 估区 | 实锚面 |
|---|---|---|
| 进程数 | M 面 13 席桥驱动面=**13 常驻进程**（TriMLC 本机+TriMMC sg 分摊——按各桥现役席组） | roster 形（TriRLC L46-61 DEFAULT_SEATS 14 席形照） |
| 单进程内存 | headless node 进程估区 **150–300MB**（claude CLI=node 运行时+会话上下文在内存） | **估区标注·实测候 B8-3 灰度首席位后回填**（不编造精确值） |
| 增量合计 | 估区 **2–4GB**（13×150–300MB） | 候实测；现役 fork 形=瞬时进程无常驻基线对照 |
| fd/句柄 | 每进程 stdio 3+会话档 fd·13×低位无虞 |  |
| 上下文内存 | 长会话上下文膨胀=官方 auto-compact 承载（交互位现役同形） |  |

**容量结论**：sg/TOS 侧余量现势未现查——B8-3 灰度首席位后实测回填（设计卷如实载估区）。

### 2.4 claude 版本升级姿态（riskNotes 二·双必载之二）

- **运行中进程不随文件替换死**：升级=磁盘二进制替换，在役常驻进程继续跑旧版（内存映像）。
- **升级窗=滚动 drain-restart**：①停派（supervisor 暂停新投递·在途 turn 跑完）→②逐席 `stdin end` 优雅退（TriRLC L225-230 stop 形）→③版本替换→④新版本进程 `--resume <sessionId>` 重拉（sessionStore 保档·零 title 依赖）→⑤首 turn 冒烟断言→⑥下一席——**逐席粒度·13 席值班链不齐断**。
- **旗标兼容断言**：升级后 `--help` 三旗标存在性（`--input-format stream-json`/`--output-format stream-json`/`--resume`）+首 turn 协议三型（init/assistant/result）解析 PASS=兼容绿；任何一失=该席回滚 fork 形（§五 per-seat 回退）。
- sg/TOS/本机三端版本面差（现役本机 2.1.346·sg/TOS 面候 B8-3 勘）——升级窗须三端同窗滚动（跨机版本差=协议行为差风险）。

### 2.5 四维对比总表（B8-2 裁入口）

| 维 | 案 A 进程池 | 案 B 单常驻多路复用 |
|---|---|---|
| 生命周期 | pty/tmux 座+池管理器（基座重·跨平台两套） | 纯 stdio spawn（node 原生·Windows/Linux 同构） |
| 隔离面 | 进程级 ✓ | 进程级 ✓（同） |
| 资源面 | N 进程+pty 层 | N 进程 headless（估区略低） |
| title 三缺陷根治度 | 零 fork ✓·重启 resume 面须 by-id 纪律 | **零 fork+sessionId 全程不变+写回原档**（三缺陷全根治+F-5 上下文撕裂根治） |
| 输出回执 | TTY 文本猜解析（脆·升级即碎） | 官方 stream-json 协议（结构化·已验证解析形在 TriRLC 实战） |

**FSD 倾向=案 B**（四维全面≥A+F-5 独有根治+官方协议面）——候 CTO 裁。

## §三 · fork 家族三缺陷根治映射（步③·各设断言）

| 缺陷 | 案 B 根治机理 | **验收断言（B8-4 主测门用）** |
|---|---|---|
| F-1 title 污染 | 零 fork=零派生档；`-n` 只在席冷起时钉一次（`-n <seat>` 静态名） | 派发 T 个任务后：盘档册 `<slug>/` 内该席 `<sessionId>.jsonl` **档数恒 1**+`agents --json` 该席名候选数恒 1（对照现役 fork 形=T 任务=T 新档） |
| F-2 resume 歧义/两本册 | sessionId 显式持有+落盘 sessionStore（BN1 基件）；resume **全 by-id 零 by-title**（代码断言：桥线零 resume-by-title 路径） | 席位进程 kill→resident 重拉 `--resume <sessionId>`→首 turn 冒烟 PASS；resume-by-title 调用面计数=0 |
| F-3 -n 零档断链 | 非 fork 写回原档=盘档单调连续；崩溃重拉必带 `--resume <sessionId>`（sessionStore 缺失=拒拉 fail-closed·防纯 -n 新档） | kill 后 restart→该席盘档 jsonl **存在且行数递增**（非零档）；`No conversation found` 事件=0 |
| F-4 临时进程形（硬门禁④） | 进程常驻+supervisor 健康面接入（B5 五件：state 巡检+崩溃重驱+抖动退避） | 常驻进程 uptime 跨任务存活；kill 后 supervisor 重驱拉起≤重驱窗；`execFile` 面零残留（grep 桥线源码零 execFile 驱动路径） |
| F-5 上下文撕裂（增益项） | 非 fork 写回原档=席位档连续 | 同席两任务派发间：第二任务回执含第一任务上下文感知（语义冒烟·B8-3 灰度窗人工判读） |

## §四 · 灰度形设计（步④·13 席值班链零中断）

### 4.1 双模并存（bridge adapter mode 开关）

- `session-bridge.ts` 改造=**adapter 双模**：`TRIMLC_BRIDGE_MODE=resident|fork`（env·**per-seat 覆盖面**：seatMode map=env JSON 或 roster 字段——B8-2 裁细形）。
- fork 线原样保留=未切席全程现役链（**零中断硬门禁的正形**：灰度期任何时刻未切席仍走 fork 链·桥 API/出参不变——TCOS dispatch 面零感知）。
- resident 线=新 manager（§一.3 基件形移植·芯换官方 spawn）——`deliver()` 同签名（daemon API 不变·CTO §2.3「不改变 daemon API」正形承）。

### 4.2 切换窗（单席粒度·照升级滚动形）

1. 候席 drain：在途 fork 任务跑完（supervisor 在途链查）。
2. 该席 mode→resident：冷起 `claude -p -n <seat> --input-format stream-json --output-format stream-json`（新席零档→首 turn init 行 sessionId→sessionStore 落盘）——**存量席续档形**：从该席现役档 resume-by-id（`agents --json` live sessionId 或盘档册正身·B8-2 裁择一面）。
3. 冒烟：首 turn「报到回执」断言（协议三型+reply 非空+盘档递增）。
4. PASS→下席；FAIL→该席 mode 回 fork（一键）+留勘验。
5. 全 13 席毕→fork 线退役窗（候 B8-4 主测后裁·不本卷自裁）。

### 4.3 零中断断言（灰度窗全程）

- 未切席 fork 链可用性抽测（灰度期每席切换前后各一次桥冒烟）。
- TCOS 8708 dispatch 全程零失败率劣化（supervisor 日志面对照）。
- sg TriMMC 桥=**第二灰度波**（本机 TriMLC 验毕后同构迁移·sg 窗勘 TriMMC 现役态后排——本卷载序不裁期）。

## §五 · 风险清单+回滚姿态（步⑤）

| # | 风险 | 概率/伤面 | 缓解 | 回滚 |
|---|---|---|---|---|
| R-1 | stream-json 多轮持续输入语义与预期差（进程单 turn 后退出等） | 低/中 | **B8-3 首项冒烟实证点**（单进程三连 turn 断言·PASS 才铺开）；官方旗标语义=realtime streaming input（--help 实锚） | per-seat 回 fork |
| R-2 | 常驻进程内存膨胀（长会话） | 中/低 | auto-compact 官方面+state 巡检内存读数（supervisor 扩一项） | 席 restart（resume 保档） |
| R-3 | claude 升级破坏协议/旗标 | 低/中 | §2.4 旗标兼容断言+三端同窗滚动 | per-seat 回 fork+版本回退 |
| R-4 | resume sessionId 失效（档删/迁移） | 低/中 | sessionStore+盘档双对表；缺失=拒拉 fail-closed（防 F-3 形） | 冷起新档（-n 钉名·一次性建档后续） |
| R-5 | 灰度窗双线并发同席（mode 切换竞态） | 低/中 | 切换前 drain 断言+单席互斥（mode 翻转原子+busy 拒绝即回 error——TriRLC L9 busy 语义承） | mode 回翻 |
| R-6 | sg TriMMC 同构迁移撞 sg 窗 | 低/低 | 第二波独立排程·本机验毕才动 | 同本卷全形 |
| R-7 | turn 超时语义变化（fork=进程杀·resident=进程留） | 中/低 | waiter 超时梯重对（BN2 梯移植·语义=turn 级 resolve+进程续命；连续 N 次 timeout→进程 restart 健康面） | supervisor 重驱 |

**回滚姿态总形**：per-seat 一键回 fork（mode 翻转+该席 restart·resident 会话档保留不删）——**灰度任意时刻全席可 5 分钟级回现役 fork 链**；fork 线退役=最后一步且候 B8-4 主测后 BOD 裁。

## §六 · 请裁项清单（B8-2 CTO 架构裁入口）

1. **两案裁**：案 B（单常驻多路复用·官方 stream-json）vs 案 A（进程池）——FSD 倾向 B（§2.5 四维）。
2. 存量席续档源裁：resume-by-id 从 live 册（agents --json）vs 盘档册正身（projects/<slug> 现势）——双源一致性面（两本册教训）。
3. per-seat mode 配置载体裁：env JSON vs roster 字段 vs contract 面。
4. turn 超时梯数值裁（常驻形语义重对 BN2 梯：waiter 超时+restart 阈值 N）。
5. TriMMC（sg）第二波排程裁（本卷载序不裁期）。
6. fork 线退役时点裁（候 B8-4 主测后·BOD 面）。
7. 容量账实测回填窗（B8-3 灰度首席位后）。

## §七 · 实证注记（如实·零编造）

- 本卷旗标面=本机 claude 2.1.346 `--help` 现查实锚；sg/TOS 端版本面候 B8-3 勘。
- stream-json 多轮持续语义=官方旗标文档语义+TriRLC R 面同协议解析实战参照；**M 面 M-机多轮实证=B8-3 首项冒烟**（R-1·设计面不预断）。
- 容量估区=R 面常驻形参照+headless 形推定·实测候灰度（§2.3）。
- TriMMC 现役态=session-bridge.ts L2-3 同构注释+家族谱「候 sg 窗同修」卷面·sg 实勘候第二波。

—— 小全（FSD·m-fsd·B8-1 主刀）·卷面落卷时点=2026-12-13T12:16:12+0800（date 现查原值）
