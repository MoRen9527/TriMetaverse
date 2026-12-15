# 两面四域域名代指缺陷上报 + 优化方案（RDT）

- author: RDT 小吴（m-rdt）
- 令源: CEO 2026-12-15 直令（RDT 会话面）：「给COS报产品技术缺陷，两面四域是指M面Tri-Meta（元虚拟）和R面Tri-Reality（元现实），四域是指TriMMC，TriMLC，TriRMC，TriRLC，不得用M-SG和R-HY这类机器名代替域名。如果用了r-local，m-local，更准确的应该是rlc和mlc，m-sg和r-hy这类是极其错误的，应该是mmc和rmc。这样才是标准的域和代指方式。不要用机器名去混淆域名。先计入技术债，出优化方案，同步bod知悉，待我审批裁定。」
- 落卷时刻: 2026-12-15 16:39:23 +0800（date 现查原值；UTC 08:39:23Z）
- 定性: 产品技术缺陷上报卷 + 优化方案（**候 CEO 审批裁定·裁定前零施工**）
- 状态: `wait-ruling`

---

## 一、标准命名口径（CEO 2026-12-15 令）

| 面 | 面标准名 | 成员域 | 域标准代指键 |
| --- | --- | --- | --- |
| M 面 | **Tri-Meta（元虚拟）** | TriMMC、TriMLC | `mmc`、`mlc` |
| R 面 | **Tri-Reality（元现实）** | TriRMC、TriRLC | `rmc`、`rlc` |

**禁用口径（同令引文）**：
- 不得用 `M-SG`、`R-HY` 这类机器名代替域名；
- `r-local` / `m-local` 非标准——应为 `rlc` / `mlc`；
- `m-sg` / `r-hy` 更错——应为 `mmc` / `rmc`；
- 机器名只准用在机位语境（如「M-SG 机」「R-HY 机」），**不得用机器名去混淆域名**。

## 二、缺陷描述

### D1（主缺陷·域名混入机器名/本地描述符）

TOS 派工与名册链路的 **domain 键** 仍用 `r-hy` / `r-local` / `m-sg` / `m-local`（机器名/位置描述符派生）当域名值——与同仓 cron 统一链已经落地的标准四域键（`mmc` / `rmc` / `rlc` / `mlc`，CU-02）两套并存；直接违反 CEO 2026-12-15 标准命名口径。

**代码证据（TriCompany dev HEAD 11434a8·2026-12-15 实勘）**：

| 文件 | 行 | 现值 | 标准应为 |
| --- | --- | --- | --- |
| `src/os/native-first-router.ts` | L30-33 | `inferTargetDomain` 返回 `r-hy` / `r-local` / `m-sg` / `m-local` | `rmc` / `rlc` / `mmc` / `mlc`（`r-duty-*`→rmc / `r-*`→rlc / `m-duty-*`→mmc / `m-*`→mlc） |
| `src/os/cos-handles.ts` | L5-10 | `COS_HANDLE` 键 `'r-hy'` `'m-sg'` `'m-local'` `'r-local'` | `rmc` / `mmc` / `mlc` / `rlc`（值=对应域 COS 席可不动） |
| `src/os/seat-registry.ts` | L12/L54/L125-128/L216/L303-305/L335 | `Domain` 类型含 `'r-hy' \| 'm-sg' \| 'm-local' \| 'r-local'`、`DOMAIN_ORDER`、desired 域表、`observeDomain` 入参、domains 汇总键 | 标准四域键 |

**标准先例（同仓已在位）**：`src/os/cron-adapter.ts` L8 `domain: 'mmc' | 'rmc' | 'rlc' | 'mlc'`（CU-02 归一表 domain 键）；L78-80 `CRON_DOMAIN_ROUTE_KEY` 做标准域键→路由前缀的映射（`rmc`→`r-duty-` / `rlc`→`r-` / `mmc`→`m-duty-` / `mlc`→`m-`）——前缀是**路由键**不是域名，保留前缀不算缺陷。

**波及面（grep 实勘读数）**：
- `src/os/` 3 个源文件（native-first-router.ts / cos-handles.ts / seat-registry.ts）；
- `test/os/` 11 个测试文件命中旧域键；
- `docs/` 21 个文档命中（其中作域名键用的：`docs/engineering/tcos-native-router-m2.md` L21/L39/L81、`tcos-seat-registry-m1.md` L40/L45-46、`tcos-chat-headless-m45.md` L26-27、`tcos-unified-bod-m4.md` L29-31/L40-43，`docs/registry/code-state.md`、`docs/training/tricompany-os/` 四卷等；纯机位叙述如〈四控制器统称术语〉机器名对表段**不属缺陷**）；
- `scripts/` 9 个脚本命中；TriMetaverse 侧 W51 卷面 `bod-tos-r-chain-survey-20261214.md` L19 亦用机器名写路由矩阵；
- **RDT 自报**：我 2026-12-15 在 `docs/training/tricompany-os/code-map.md` §一·c 照录了代码现值（r-hy 等）——裁定后随批改标准域名并注旧键兼容别名（本轮不抢跑）。

### D2（关联发现·待 CTO 核）

`src/os/contracts/cron-unified.contract.json` L53（CU-02）把面属写成「**M 面（mmc/rmc）**=直通形……**R 面（rlc/mlc）**=翻译形」，`src/os/cron-adapter.ts` L45-46 `isMDomain = domain==='mmc' || domain==='rmc'` 同分组。按标准面属：**M 面 = {mmc, mlc}，R 面 = {rmc, rlc}**——现分组实际按「MC 服务域 / LC 本地域」层级划分，却挂 M/R 面标签，`isMDomain` 对 `rmc`/`mlc` 各错一面。请 CTO 裁定：是文案错位还是语义错位（语义错位=行为缺陷，需并修）。

### D3（鉴权身份表语义缺陷·CEO 2026-12-15 21:12 直令增补）

**缺陷**：TOS 三族鉴权表的键语义混浊——三道门各自该按什么立身份没有清晰模型，键表里混入了非身份概念（git 仓名、主控名、借键形），与员工组织结构不对齐。原设计存在设计缺陷、理念不清（CEO 令语）。

| 门·表 | 现行键（12-14 梳理卷实勘） | 缺陷点 | 目标形（CEO 令） |
| --- | --- | --- | --- |
| caller 门·`TCOS_CALLER_TOKENS`（谁在派单） | bod/dev/trimmc/trirlc 四键（bod 借 dev 键形） | ①`dev`=git 仓名——「一个 git 仓不该进到产品或代码概念里，应当舍弃」；②bod 借 dev 键形=身份与凭证错位；③trimmc/trirlc=主控名冒充调用方身份，且缺 mlc 域 | 按派单权立 **5 席键**：`ceo`（来自 bod）、`m-duty-cos`（mmc 域）、`r-duty-cos`（rmc 域）、`r-cos`（rlc 域）、`m-cos`（mlc 域） |
| daemon 门·`TCOS_DAEMON_TOKENS`（哪台域机回话） | trirmc/trimmc/r-local/trirlc 四键 | 键名混形（tri- 前缀与 r-local 本地描述符并存）——域视角失准，与 D1 同族 | 按域立 **4 域键**：`mmc`/`mlc`/`rmc`/`rlc` |
| board 门·boardStore（谁参与收口） | board member 表（现成员构成候勘） | 未对齐决策结构 | `ceo`（bod）+四域 COS |

**组织语义注记（CEO 令义·身份随时点转形）**：
- 董事会现未成立——bod 是形式上的非人格 agent，其动作视为 CEO 作出；董事会成立后，其动作视为董事会决议。caller/board 表的身份语义须容纳此转形（bod→董事会）。
- 暂态注记：现在 TriMLC（本机）有一个 bod 是暂态，未来统一在 TOS 设 bod。

**码面佐证（目标方向已有先例·非从零起）**：`src/os/relay/relay-server.ts` L7 已有「CEO 键=TCOS_CALLER_TOKENS 表 ceo 条目（转形后·L0 判据=反查 seat==ceo·M-3 细则 3 管理面分列）」——`ceo` 身份键在中继门族已入形；L42 `RelayPriority = 'ceo' | 'human' | 'task' | 'remind'` 仲裁优先级同向（按身份分级）。

**与 D1 的关系**：D1=域**键名**失准（r-hy 等），D3=鉴权表的**身份语义**失准（键该按谁立）。daemon 表键名部分与 D1 同族（四域键标准），caller/board 表键位重构超出命名问题=设计缺陷本体。建议两债一并裁、同一施工窗修。

## 三、影响面与兼容考量

1. **API/数据结构面**：dispatch journal 的 `target_domain` 值、`GET /v1/dispatch/:msg_id` 与 `/v1/dispatch/journal` 读数、`GET /v1/seats` / `/v1/seats/summary` 的 `domains` 键、`SeatDirectory` 相关单测。
2. **历史数据**：journal append-only 旧行含旧键值——**历史不改写**；读面加旧→新别名归一（`r-hy`→`rmc`、`r-local`→`rlc`、`m-sg`→`mmc`、`m-local`→`mlc`），写面只写新键。
3. **env 面**：`TCOS_DAEMON_ROUTES` 的键是路由前缀（`r-duty-` / `r-` / `m-duty-` / `m-`），**不是域名**——保留不动，文档口径不把它们叫域名；token 键名（如 `TCOS_TOKEN_RLC`/`TCOS_TOKEN_MLC`）按令只改指涉不在本债。
4. **客户端**：内部 TOS 单消费者＋脚本/测试；旧键别名兼容至少覆盖 1 个 release 窗。

## 四、优化方案（候裁·四阶段）

| 阶段 | 谁 | 做什么 | 产出/验收 |
| --- | --- | --- | --- |
| P0 裁定门 | CEO | 批本方案（三裁见 §六） | 批令；未批=零施工 |
| P1 术语正身 | CAO | `docs/registry/company-governance-state.md`〈四控制器统称术语〉增补「两面」定义（M 面 Tri-Meta 元虚拟 / R 面 Tri-Reality 元现实）与「域标准代指键表」（mmc/mlc/rmc/rlc；机器名仅机位语境）；定义句改·指涉句兼容 | 术语节新版入册（CAO commit） |
| P2 技术面改造 | CTO 裁→FSD 施工→STE 验 | ①`inferTargetDomain` 四域返回改标准键；②`COS_HANDLE` 键换标准键；③`seat-registry` Domain 类型/desired/observe/summary 全套换标准键；④读入别名归一（旧键→新键）＋历史 journal 兼容案；⑤D2 CU-02 面属核定并修（如裁语义错位）；⑥11 个测试文件同批更新＋别名兼容白盒新案 | 断言：`src/os` 域键面 grep `r-hy\|r-local\|m-sg\|m-local` 归零（机位注释/URL 除外·清单逐条核）；`/v1/seats` domains 键=标准四键；全回归绿；TOS release 后活体验证 |
| P3 文档面归口 | CTO（engineering tcos-*.md）·CAO（registry）·BOD（W51 梳理卷）·SDE/CTO（scripts 9 件）·RDT（培训四卷） | 现行文档改标准域名；历史时点记录不改写（新卷用标准口径） | 各归口 commit；grep 复扫只余合法机位语境 |
| P4 培训同步 | RDT | 培训四卷 §一·c 等改标准域名＋旧键别名表（mmc↔m-sg↔m-local 等对照） | 培训 commit（裁定后即改） |

**优先级建议**：P2（术语/一致性缺陷·非安全急线；但污染全公司标准命名，建议先于周评审转身入 CTO 域施工窗）。
**估工**：低-中（3 源文件＋11 测试文件＋文档归口多席；≤1 施工窗）。
**风险**：API 读数键名变更（别名兼容＋release 窗兜底）；测试耦合面大（11 文件）。

**D3 增补（2026-12-15 21:12 令）**：修复并入本表阶段——P1 增「鉴权身份语义正身」（CAO：派单权 5 席键表/收口身份表入术语册）；P2 增「三表键重铸」（CTO/FSD：caller 5 席键+dev 键退役+daemon 四域键〔并 D1〕+board 成员形+token 迁移窗与别名兼容；中继 ceo 键先例 `relay-server.ts` L7）。仍候裁·裁定前零施工。

## 五、技术债台账入账建议（供 COS·单一账本 COS 维护）

- ID: 建议续号 `TD-024`（COS 定）
- 内容: 两面四域域名指代失准——TOS 派工/名册链路把机器名/本地描述符当域键（`r-hy`/`r-local`/`m-sg`/`m-local`），标准域名应为 `rmc`/`rlc`/`mmc`/`mlc`（M面=Tri-Meta 元虚拟〔TriMMC/TriMLC〕、R面=Tri-Reality 元现实〔TriRMC/TriRLC〕）；关联发现 CU-02 面属归组待 CTO 核
- 来源锚: 本卷 `docs/workflow/operating-records/2026-W51/rdt-two-plane-four-domain-naming-defect-plan-20261215.md`（CEO 2026-12-15 直令）
- 优先级: P2（候 CEO 裁）
- 修复归口: CTO 域（代码+工程文档）／CAO（术语正身）／RDT（培训）／BOD·SDE（文档脚本归口）
- 状态: `wait-ruling`（候 CEO 审批；裁定前零施工）
- 修点/备注: 方案 P1-P4 见本卷 §四；D2 并入本债候 CTO 核
- 增补（2026-12-15 21:12 令）: TD-024 行补 **D3 摘要**——鉴权三表（caller/daemon/board）键语义失准+目标形（caller 5 席键／daemon 4 域键／board=ceo+四域 COS；dev 键舍弃；bod 转形预留+TriMLC bod 暂态→TOS 统一）；内容以本卷 D3 段为准（禁扩写口径）

## 六、待 CEO 审批裁定（三裁）

1. **标准口径**：两面四域标准命名（M面=Tri-Meta 元虚拟 / R面=Tri-Reality 元现实；四域=TriMMC/TriMLC/TriRMC/TriRLC；域标准代指键 mmc/mlc/rmc/rlc；机器名只准机位语境）——准否。
2. **修复路径与归口**：P1 CAO 术语→P2 CTO/FSD 代码→P3 文档归口→P4 培训同步；优先级建议 P2；准否。
3. **D2 面属归组**（CU-02「M面（mmc/rmc）/R面（rlc/mlc）」与 `isMDomain`）：是否并入本债一并由 CTO 核；准否。
4. **D3 鉴权身份表目标形**（2026-12-15 21:12 令增）：caller 表=派单权 5 席键（ceo/m-duty-cos/r-duty-cos/r-cos/m-cos）·daemon 表=4 域键（mmc/mlc/rmc/rlc·与 D1 同窗）·board 表=ceo+四域 COS；dev 键舍弃；bod 身份转形预留（董事会成立前=bod 动作视为 CEO·成立后=董事会决议）+TriMLC 侧 bod 暂态→未来统一 TOS 设 bod——准否。

## 使用依据

- 令源：CEO 2026-12-15 直令（RDT 会话面原文·本卷头部引文）
- 码面实勘：TriCompany dev HEAD 11434a8（2026-12-15）`src/os/native-first-router.ts`、`cos-handles.ts`、`seat-registry.ts`、`cron-adapter.ts`、`contracts/cron-unified.contract.json`、`test/os/` 11 文件、`docs/engineering/tcos-*.md`、`docs/registry/`、`scripts/`（grep 计数=实勘读数）
- 卷面锚：`TriMetaverse/docs/workflow/operating-records/2026-W51/bod-tos-r-chain-survey-20261214.md` L13-14/L19
- 术语正身参照：`TriCompany/docs/registry/company-governance-state.md`〈四控制器统称术语〉节（2026-11-04 入册·本节为其上层面域的标准补正）
