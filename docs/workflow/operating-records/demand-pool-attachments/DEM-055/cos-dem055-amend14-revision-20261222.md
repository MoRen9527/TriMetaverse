# COS 面卷（增补十四修订）· DEM-055 增补十四 CEO 合流 v2 五点确认 + THC 命令族 · COS 治理面更新

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/cos-dem055-amend14-revision-20261222.md
- syncMode: 待审期评估卷（池条附件位·D-116·批前零动工）
- lastSyncedAt: 2026-12-22T11:36:38Z（+08=19:36·date 现查原值）
- 依据: CEO 2026-12-22 19:35 口谕（BOD §1069·commit d8fcd9f8c·DEM-055 增补十四）；BOD 转办 msg ce202b17；COS 流转 msg 94e579ca→CPO / 68e83a9a→COO / 738a6441→CTO
- 修订对象: cos-dem055-amend13-revision-20261222.md（95da948cb）

## 一 · 承裁（照 CEO 原话·不改写）

1. **短旗定谳**：`-n <seat>` 席名=与 claude code 一样的独立进程 CLI；`-n <seat>` + `-p`=以前的 headless 有席位名拉起式；**不加 -n 不是常驻，不加 --daemon 不是守候进程**；THC 域名=TOS/TriMMC/TriMLC/TriRMC/TriRLC。
   - 示例：`thc tos`（开 tos 域·默认开总编排·域自动带 daemon 属性·不用 --daemon 参数）；`thc -n t-cos --daemon ...`（daemon 属性独占进程的命名常驻会话）；`thc trirmc`（开 TriRMC 域·默认无总编排）；`thc -n t-cos -p ...`（headless 懒拉起持续会话）。
2. **试点常驻档**：tos 域常驻（未来变更·现在 dsh acp）；TriRMC 先 dsh headless→转 thc headless→最后 thc 常驻可选变更；TriRLC 域直接 14 席常驻+域（共 15 个单独进程）。
3. **总编排**：TOS 总调度编排（总编排物理归属=TOS）。
4. **DEM-056 承载面**：归「总编排」——是。
5. **CFO/CHO 会签域信息面口径**：未答（候）。
- **增补·THC 命令族**：学习 claude code cli 工具·实现 thc 命令行安装+对其他 cli 的统御命令行格式——`thc trimmc`（单独 daemon 承载域）；`thc -n m-duty-cos --daemon -c claude-code`（`-c` 关 thc cli·无 `-p` 非 headless·等于 watchdog 拉起 claude code -n 会话）；dsh 类似→CTO 裁。

## 二 · COS 面治理要项（按增补十四更新）

### 2.1 命令行族与名册（承①）

- `-n <seat>` 的 `<seat>`=**source-agents 正名**（逐字一致）；无名席不上进程（照 v2 §3.1 不变）。
- 席的**启动形**成为台账可观测字段：常驻（`-n`）／懒拉起（`-p`）／守候属性（`--daemon`）／引擎（`-c`）；台账写席态时注明形与档。
- 带 `-n` 的席=常驻语义；不带 `-n`=非常驻；不带 `--daemon`=非守候进程——COS 面照此判「席在岗」口径（COO 30min 判据按档位分列照 v2）。
- THC 域名（TOS/TriMMC/TriMLC/TriRMC/TriRLC）=五域称谓对齐（与 daemon 机位矩阵同名）；`thc <域>` 开域（TOS 默认开总编排，TriRMC 默认无总编排——默认值以 CTO 定形为准）。
- **`-c` 引擎标注**：席卡/台账记 engine（`-c claude-code` / 默认 THC / dsh 形）——跨引擎同席名下由 CTO 定形，COS 面记「引擎标注」可审计。

### 2.2 总编排=TOS·DEM-056 归口已闭（承③④）

- 总编排物理归属=TOS 已裁；DEM-056 承载面疑点关闭（COO 候疑销）。
- COS 面接口要求照 v2 不变：总编排发起须留可引用 id；COS 记录/呈批/催办与跨域路由（BOD↔该域 COS 中转）照旧。

### 2.3 CFO/CHO 会签（承⑤·候）

- ⑤ 未答（候）——**COS 记挂账**：域信息面口径（成本计价归 CFO·在岗/工时归 CHO）候 CFO/CHO 会签；会签前域信息面按 CTO 形状稿（`GET /internal/v1/metrics/domain`）走，不代裁口径。
- **补注（19:36·增补十五 6eb67b989·CEO 裁）**：⑤ 会签口径**由 CTO 决定**——本条改为：域信息面口径由 CTO 定，CTO 定后知会 CFO/CHO 执行面（COS 挂账改记「候 CTO 裁口径」）。

### 2.4 THC 命令族（治理面）

- 命令族（CEO 示例照录）：`thc <域>`（开域）；`thc -n <seat> --daemon`（命名常驻·daemon 属性独占进程）；`thc -n <seat> -p`（headless 懒拉起持续会话）；`thc -n <seat> --daemon -c claude-code`（-c 切引擎·watchdog 形）；dsh 类似候 CTO 裁。
- COS 面要项：**命令格式与席名寻址一致性**——域名/席名/别名（如 `t-cos` 域内席名）与 source-agents 名册的映射须登册（别名表形·寻址一律正名）；`-c` 引擎切与「同席名一席一进程」不冲突（一席一名一进程·引擎为属性）。
- 审计：SendMessage message_id 全链路 / journal 留痕照 v2 不变。

### 2.5 验收锚（COS 面·增补）

- 增补锚：①三域常驻档实锚（TriRLC 14 席+域=15 个单独进程·ps 双证；TOS/TriRMC 按其档）；②命令行形可观测（-n/ -p / --daemon / -c 可读）；③ `thc <域>` 开域实锚（试点域）。

## 三 · 时点

- 四方按增补十四更新面卷：20:30 (+08) 前落 demand-pool-attachments/DEM-055/ 并回执 COS → COS 21:00 前合流 v3 呈 BOD 承录转呈 CEO。
- 卷链：增补十四 d8fcd9f8c / BOD §1069 105752764 / 合流 v2 23b806ac1 / COS v2 修订 95da948cb。
- 状态：待审期评估卷（D-116 批前零动工）。
