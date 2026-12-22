# CPO 面卷（修订）· DEM-055 增补十四「CEO 对合流 v2 五点确认 + THC 命令族新定」产品面更新

> sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/cpo-dem055-amend14-revision-20261222.md
> syncMode: 待审期评估卷（池条附件位·D-116·批前零动工）
> lastSyncedAt: 2026-12-22T19:37:03+0800（date 现查原值）
> 依据: CEO 2026-12-22 19:35 口谕（BOD §1069·commit d8fcd9f8c·DEM-055 增补十四）；DEM-055 增补十五（CEO 2026-12-22 19:36 口谕·6eb67b989·BOD §1070·⑤ 口径由 CTO 决定）；COS 流转（四方更新卷征询）；上轮 CPO 修订卷 cpo-dem055-amend13-revision-20261222.md（3d5e1c5a6）
> 补记（2026-12-22T19:39:27+0800）: 按 DEM-055 增补十五 补改 ⑤ 口径行——CFO/CHO 会签 → 由 CTO 决定（其余照 v3 原文）
> 修订对象: cpo-dem055-amend13-revision-20261222.md（CPO 面 v2）→ 本卷=产品面 v3
> 域界: 本卷=产品定义 / 价值 / 边界 / 试点验收锚 / 产品度量 / 关系；技术可行性归 CTO 面 · 排程归 COO 面 · 治理机制归 COS 面

## 一 · 承裁（照 CEO 原话·不改写·增补十四）

1. **短旗定谳**：`-n <seat>` 席名=与 claude code 一样的独立进程 CLI；`-n <seat>` 席位 + `-p`=以前的 headless 有席位名的拉起式；**不加 -n 就不是常驻，不加 --daemon 就不是守候进程**；THC 域名=TOS / TriMMC / TriMLC / TriRMC / TriRLC。示例：`thc tos`（开启 tos 域·默认开总编排·域自动带 daemon 属性·不用 --daemon 参数）；`thc -n t-cos --daemon ...`（开 daemon 属性独占进程的命名常驻会话）；`thc trirmc`（开启 TriRMC 域·默认无总编排）；`thc -n t-cos -p ...`（开 headless 懒拉起持续会话）。
2. **试点常驻档**：tos 域常驻（未来变更·现在就用 dsh acp）；TriRMC 先 dsh headless → 转 thc headless → 最后 thc 常驻可选变更；TriRLC 域直接 14 席常驻+域（共 15 个单独进程）。
3. **总编排**＝TOS 总调度编排。
4. **DEM-056 承载面归「总编排」**：是。
5. **CFO/CHO 会签域信息面口径**：未答（候）——**增补十五补裁：由 CTO 决定（候 CTO 裁口径）**。
6. **增补·THC 命令族**：学习 claude code cli 工具，实现 thc 的命令行安装，以及对其他 cli 的统御命令行格式——如 TriMMC 的 cli 是 claude code：`thc trimmc`（启用一个单独 daemon 承载域）；`thc -n m-duty-cos --daemon -c claude-code`（`-c` 自动关闭使用 thc cli·没用 `-p` 说明不是 headless 方式·这条命令=用 watchdog 方式拉起 claude code -n 会话）；针对 dsh 类似——**让 CTO 裁**。

## 二 · 产品面按增补十四更新的要项

### 2.1 命令行 = 产品界面（短旗定谳·CLI 契约 v3）

| 写法 | 语义（CEO 定谳） | 产品读法 |
|---|---|---|
| `thc <域名>` | 开域（五域名：TOS/TriMMC/TriMLC/TriRMC/TriRLC）；`thc tos` 默认开总编排·域自动带 daemon 属性（不用 --daemon）；`thc trirmc` 默认无总编排 | **一命令开域**·默认语义按域区分 |
| `-n <seat>` | 席名=与 claude code 一样的独立进程 CLI | **命名席进程**（常驻的「名」） |
| `-n <seat> -p` | 以前的 headless 有席位名的拉起式 | 冷席按需·命名拉起（懒拉起持续会话） |
| `--daemon` | 守候属性（`thc -n t-cos --daemon ...`=daemon 属性独占进程的命名常驻会话） | 守候进程属性 |
| 不加 `-n` | 不是常驻 | 非常驻（判据可背） |
| 不加 `--daemon` | 不是守候进程 | 非守候（判据可背） |
| `-c <engine>` | 统御其他 CLI（`-c claude-code`=自动关闭使用 thc cli·无 `-p` 非 headless=watchdog 拉起 claude code -n 会话；dsh 类似·CTO 裁） | **统御命令行**（他 CLI 纳入 thc 旗位体系） |
| `thc trimmc` | 启用一个单独 daemon 承载域 | 域 daemon 单独承载 |

- **产品体验原则追加三条**：
  1. **命令行即产品面**：旗位语义学 claude code CLI（同一心理模型：`-n <seat>` 命名席）；「不加 -n 不是常驻·不加 --daemon 不是守候进程」两条判据用户可背。
  2. **一命令开域**：`thc <域名>`——五域名一律同一入口；总编排缺省按域定（tos 默认开·trirmc 默认无）。
  3. **统御他 CLI**：`-c` 把 claude-code/dsh 等外部 CLI 纳入 thc 命令行统御（学习 claude code cli 工具 + thc 命令行安装）——产品价值=司机端统一。

### 2.2 试点常驻档（三域分级·按增补十四 ②）

| 域 | 档位/路径 | 产品读法 |
|---|---|---|
| **TOS** | 域常驻·现在 dsh acp（未来变更） | 总编排宿主（③）·THC 关 |
| **TriRMC** | 保持 dsh headless → 转 thc headless → 最后 thc 常驻（可选变更） | 渐进三段——每档可停可回 |
| **TriRLC** | **直接 14 席常驻 + 域 = 共 15 个单独进程** | 形态全量样本·主验域 |

- TriRLC 验收直接对表「15 个单独进程」（14 席 + 1 域）与 source-agents 14 席名册。
- TriRMC 三段迁移=「可渐进升级」的产品样例（dsh headless → thc headless → thc 常驻可选）。
- TOS 保持 dsh acp + 启用总编排（域常驻）。

### 2.3 总编排 = TOS 总调度编排（③）· DEM-056 归口（④）

- ③ 确：**总编排物理归属=TOS**（TOS 总调度编排）——不是第六种 daemon，是 TOS 域内的总调度编排层。
- ④ 确：**DEM-056（收 IPD 进 TOS 调四域执行）承载面归「总编排」**——是。
- 产品面三层不越位照旧：总编排管流程调度 · 域 daemon 管本域管理 · 席管干活；COS 记录/呈批/催办与跨域路由（BOD↔该域 COS 中转）照旧。
- 产品口径统一：凡此前「TOS 调度」表述，承载面正名=「总编排」。

### 2.4 裁点 4 域信息面：口径由 CTO 决定（增补十五补裁）

- ⑤ **增补十五补裁：域信息面口径由 CTO 决定**（不再候 CFO/CHO 会签）→ 本卷照录：口径候 CTO 裁；域信息输出锚照列（可读实锚），项清单与口径归 CTO 定。

## 三 · 验收锚 v3（产品面·按增补十四更新）

1. **命令行契约锚（新）**：短旗定谳逐条实测——`thc tos` 开 TOS 域且默认开总编排（域自带 daemon 属性）；`thc trirmc` 开 TriRMC 域且默认无总编排；`-n <seat>` 独立进程 CLI；`-n <seat> -p` headless 拉起；不加 -n 非常驻·不加 --daemon 非守候；`-c claude-code` 统御实锚（dsh 同类候 CTO 裁）。
2. **名册对表锚（三域）**：在册席与 source-agents 逐字一致；一席一进程可数（ps/CIM 双证）；席档位可观测。
3. **主通道锚**：席间 SendMessage 双向 ≥1 次真投递实锚 + message_id 落卷可被台账引用。
4. **兜底锚**：对端席下线/不可达时 notify+seat-wake 域兜底实锚。
5. **启停·常驻锚（分档）**：TriRLC **14 席常驻 + 域 = 15 个单独进程**实锚（计数断言）；kill → 自动拉起/重启自愈一次；`-n <seat> -p` 冷席按需拉起实锚。
6. **零退化锚**：TOS 的 DEM-054 dsh acp 池现役不打断；TriRMC 保持（0 施工·对照臂）；M-001 / D-47 等机械合同照旧。
7. **总编排归口锚（TOS）**：总编排调度可审计 id 实锚；DEM-056 承载面=总编排。
8. **域信息输出锚**：域 daemon 成本/人力信息可读实锚（口径由 CTO 决定·增补十五）。

- **最小通过线**：每试点域 ≥2 席「发→收→回」双向闭环 + 兜底一次 + 重启自愈一次；TriRLC 取向 14 席（15 进程）全量对表；TriRMC 按阶段（保持→thc headless→thc 常驻可选）逐档验。

## 四 · 试点读数（产品度量 v3）

| 指标 | 口径 | 通过线 |
|---|---|---|
| 命令行契约合规 | 短旗定谳逐条实测通过数 / 条数 | 试点域全过 |
| 席位形态达标率 | 试点域「一席一进程且档位可观测」席数 / source-agents 在册席数 | 最小 ≥2/域；TriRLC 取向 14/14 |
| TriRLC 进程计数 | 14 席 + 1 域 = 15 个单独进程（ps/CIM 双证） | 15/15 |
| TriRMC 迁移档 | 阶段达档（dsh headless → thc headless → thc 常驻可选） | 按住裁逐档 |
| 席间投递成功率 | SendMessage 成功投递数 / 发起数（主通道+兜底合计） | 试点期 ≥1 次双向闭环 |
| 兜底接住率 | 对端不可达场景兜底成功数 / 该场景数 | ≥1 次实锚 |
| 单席重启恢复 | kill 后自动拉起并恢复会话 | ≥1 次实锚 |
| 总编排归口可审计率（TOS） | 总编排调度带可引用 id 的比例 | 100%（试点内抽样） |
| 域信息输出可达（裁点 4） | 域 daemon 可读成本/人力信息项数 | 试点域可读（口径由 CTO 定·增补十五） |
| 零退化 | 三域既有在役 healthz / 机械合同无新违例 | 无新增红 |

## 五 · 与 DEM-056 / DEM-058 / DEM-059 的关系（按增补十四补注）

- **DEM-056**：**承载面归「总编排」= 是**（CEO ④ 确认）——056「收 IPD 进 TOS 调四域执行」由总编排（TOS 总调度编排）承接。
- **DEM-058**：不变——每席模型配置（独立待审·不预裁·验收不互绑）。
- **DEM-059**：不变——对外产品面（独立 DEM·涉外部用户面/付费先走 BusinessStrategy/CEO 边界裁）；总调度归口在总编排（059=入口面·总编排/055=调度承载面）。
- **增补十**：归口总编排（须可审计 id + 席名对齐）；**增补十一**：同轴主通道；**增补二 方案 A**：退位（设计可取处归 CTO 提）。

## 六 · 依赖检查（按增补十四更新）

- **CTO 面**：短旗解析与命令行安装（thc 安装）/ `-c` 引擎统御（dsh 类似·CTO 裁）/ seat contract / 总编排 / 域 daemon / 资源实测。
- **COS 面**：名册 / 审计 / 档位可观测 / 总编排可审计接口。
- **COO 面**：三域试点排程（TriRMC 三段路径）/ 经营读数。
- **CTO（增补十五）**：域信息面口径**由 CTO 决定**（原「CFO／CHO 会签」线撤）。
- **前置已备**：DEM-054 TOS dsh acp 14 席；TOS 8708/8711；TriRMC dsh headless 保持；TriRLC 8711 现役。

## 七 · 风险与升级（按增补十四更新）

- **短旗歧义已定谳**（R11 关闭）：`-n <seat>` 为席名（同 claude code）；产品面按定谳口径重列 CLI 契约锚。
- `-c` 引擎统御（claude-code 已定·dsh 类似）→ **候 CTO 裁**；产品面只列验收锚不代裁。
- 三域三档（含 TriRMC 三段迁移）=试点矩阵复杂度 → 按域按档分别验收。
- 总编排 vs 域 daemon 边界 → 「三层不越位」+ 试点门审形。
- 裁点 4 口径按增补十五归 CTO 定 → 口径面候 CTO 裁（域信息输出锚可读不变）。
- 未批零动工（D-116）。

## 八 · 使用依据

- CEO 2026-12-22 19:35 口谕（BOD §1069·commit d8fcd9f8c·DEM-055 增补十四）
- 四方合流修订版 v2 `dem055-amend13-four-party-joint-proposal-v2-20261222.md`（23b806ac1）
- 上轮 CPO 修订卷 `cpo-dem055-amend13-revision-20261222.md`（3d5e1c5a6）；CPO 原卷 261cd244d
- CTO 技术面 v2（8f77a829f）；COS 修订卷；COO 修订卷；SDE TOS 实勘卷 e73b1ef86
- W52 池 DEM-055 详情节 + 增补十~十四；DEM-056/058/059 详情节；池条附件位规范 README

—— CPO 小乔（m-cpo）·写前现查 2026-12-22T19:37:03+0800（date 现查原值）
