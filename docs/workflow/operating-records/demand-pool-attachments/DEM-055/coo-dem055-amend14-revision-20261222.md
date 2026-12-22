# COO 面卷（更新 v3）· DEM-055 增补十四 CEO 对合流 v2 五点确认 + THC 命令族新定 · 四方联合评估

- sourceOfTruth: TriMetaverse/docs/workflow/operating-records/demand-pool-attachments/DEM-055/coo-dem055-amend14-revision-20261222.md
- syncMode: 待审期评估卷（池条附件位·D-116·批前零动工）
- lastSyncedAt: 2026-12-22T11:36:40Z（+08=19:36·date 现查原值）
- 依据: CEO 对合流 v2 五点确认 + THC 命令族新定（DEM-055 增补十四·commit d8fcd9f8c·BOD §1069）；**DEM-055 增补十五（CEO 19:36 口谕·6eb67b989·BOD §1070）**：⑤ CFO/CHO 会签域信息面口径**由 CTO 决定**（不再候 CFO/CHO 会签）；COS 流转征询
- 修订对象: coo-dem055-amend13-revision-20261222.md（cc987ae17·COO 面修订 v2 卷）

## 一 · 承裁（照 CEO 原话·不改写）

### 1.1 五点确认

1. **短旗定谳**：`-n <seat>` 席名=与 claude code 一样的独立进程 CLI；`-n <seat> + -p`=以前的 headless 有席位名拉起式；不加 `-n` 不是常驻、不加 `--daemon` 不是守候进程；THC 域名=TOS/TriMMC/TriMLC/TriRMC/TriRLC。示例：`thc tos`（开 tos 域·默认开总编排·域自动带 daemon 属性·不用 --daemon）；`thc -n t-cos --daemon ...`（daemon 属性独占进程命名常驻会话）；`thc trirmc`（开 TriRMC 域·默认无总编排）；`thc -n t-cos -p ...`（headless 懒拉起持续会话）。
2. **试点常驻档**：tos 域常驻（未来变更·现在 dsh acp）；TriRMC 先 dsh headless→转 thc headless→最后 thc 常驻可选变更；TriRLC 直接 14 席常驻+域（共 15 个单独进程）。
3. **总编排=TOS 总调度编排**。
4. **DEM-056 承载面归「总编排」：是**（COO 候疑已闭）。
5. **CFO/CHO 会签域信息面口径：由 CTO 决定**（增补十五·CEO 19:36 口谕·6eb67b989·BOD §1070·不再候 CFO/CHO 会签）。

### 1.2 增补·THC 命令族

学习 claude code cli 工具·实现 thc 命令行安装+对其他 cli 的统御命令行格式：`thc trimmc`=单独 daemon 承载域；`thc -n m-duty-cos --daemon -c claude-code` = -c 关 thc cli·无 -p 非 headless·等于 watchdog 拉起 claude code -n 会话；dsh 类似，让 CTO 裁。

## 二 · COO 面按此更新（经营/执行面）

### 2.1 三域常驻档与排程更新（承 ②）

| 试点域 | 常驻档（现→目标） | 进程形 |
|---|---|---|
| **TOS** | 域常驻（thc 域形·`thc tos` 默认开总编排）——现在 dsh acp·未来变更 | 域 daemon（总编排载体） |
| **TriRMC** | **三段演进**：dsh headless → thc headless → thc 常驻（可选变更） | 保持形→逐步 thc 化 |
| **TriRLC** | **直接 14 席常驻 + 域（共 15 个单独进程）** | 14 席（`-n <seat>` 常驻·`--daemon`）+1 域 |

- **TriRLC=最完整试点形**（直接到位 15 进程）；**TOS=总编排载体域**（`thc tos` 默认开总编排·域自动带 daemon 属性）；**TriRMC=三段演进**（每段为阶段门·收卷即验）。
- 排程（deadline 形）：
  1. 各面更新卷 20:30 前 → COS 21:00 前合流 v3 → BOD 承录转呈 CEO 批；
  2. 批后=树执行门（COS 授权字段必载）→ COS+COO 联署拆树（三域树互不依赖·批后同时放行）；
  3. 树内：**TriRLC 15 进程形铸形→验收**；**TOS 域常驻（thc tos）铸形→验收**；**TriRMC 三段演进逐段门**（dsh headless→thc headless→thc 常驻·每段收卷即验）。
- 试点开工=候 CEO 批（待审期零动工 D-116）·批前不预排。

### 2.2 命令族/档位运营口径更新（承 ①）

- **`-n <seat>`**=独立进程 CLI（与 claude code 一样·席名）；**`-n <seat> -p`**=headless 有席位名拉起式（冷席）；**不加 `-n` 不是常驻**；**不加 `--daemon` 不是守候进程**；THC 域名五域=TOS/TriMMC/TriMLC/TriRMC/TriRLC。
- 示例照录：`thc tos`（开 tos 域·默认开总编排·域自动带 daemon 属性）；`thc -n t-cos --daemon ...`（daemon 属性独占进程命名常驻会话）；`thc trirmc`（开 TriRMC 域·默认无总编排）；`thc -n t-cos -p ...`（headless 懒拉起持续会话）。
- **COO 运营口径**：
  - 值守席（30min 警腿判据）=`--daemon` 常驻席形；冷席（`-p` 拉起式）判据不适用；
  - 席在岗率读数按档位分列（常驻席/懒拉起席/域进程）；
  - 每席档位可观测对表（ps 双证+名册对表·台账注档位·与 COS 2.1 同）。

### 2.3 总编排=TOS 总调度编排 · 056 候疑已闭（承 ③④）

- **总编排=TOS 总调度编排**（CEO 原话）→ TOS 域=总编排载体·第一试点域位次确认；`thc tos` 默认开总编排（域自动带 daemon 属性）。
- **DEM-056 承载面归「总编排」=是** → 本席 v2 卷「056 承载面疑点」**销项**（候疑已闭）；056 排程承载面=TOS 总编排（与 DEM-056 原文「收 IPD 进 TOS 调四域执行」一致）。
- COO 分层口径照 v2 卷 2.3：总编排=制度流程调度（IPD/FADE 等）；COO 节律排程/督办/D-27 v4 派工流/双腿规立不变；总编排调度可审计 id 照 COS 2.2。

### 2.4 裁点 4 · 域信息面口径 → 由 CTO 决定（承 ⑤·按增补十五）

- ⑤ **由 CTO 决定**（增补十五·CEO 19:36 口谕·6eb67b989·BOD §1070·不再候 CFO/CHO 会签）→ 成本/人力信息面口径**候 CTO 裁口径**（升格：CFO/CHO 会签候改为 CTO 裁）；本席 v2 卷 2.4 信息项清单照旧供 CTO 裁参（成本面 CFO 锚形对齐/人力面 CHO·本席不代裁口径）。

### 2.5 THC 命令族增补（照录 + COO 面）

- 照录 1.2。**命令族技术形/对 dsh 等 cli 的统御格式归 CTO 裁**；COO 面关心两点：① 进程账可数可观测对表（TriRLC 15 单独进程=14 席+域·ps 双证与声明一致）② watchdog 拉起形（`-c claude-code` 形）=常驻席的守候语义——现役值守链（警腿/拍面）在席常驻形下照常运转。

### 2.6 验收锚增补（承 ②⑤）

- 照 v2 卷五锚（+成本/人力信息可读实锚照候）**增一条**：**进程账对表**——TriRLC 15 单独进程（14 席+域）可数·ps 双证·与声明一致；三域常驻档与声明一致（TOS 域常驻形｜TriRMC 三段档位现态｜TriRLC 15 进程）。
- 最小通过线照 v2：每试点域 ≥2 席双向闭环 + 兜底一次 + 重启自愈一次；目标 14/14（取向）。
- 阶段门=收卷即验（零候门间隙）；未过→冻结该域不扩；恢复=回滚现役形冻结该域。

## 三 · 落地节奏（按增补十四·三域档位版）

- **阶段 0**：各面更新卷 20:30 → COS 21:00 合流 v3 → BOD 承录转呈 CEO 批（待审期零动工 D-116）。
- **阶段 1（批后·三域树同时放行）**：
  - 1a **TriRLC**：直接 14 席常驻 + 域（15 单独进程）——最完整形试点；
  - 1b **TOS**：域常驻（thc tos·总编排开）——现在 dsh acp·未来变更；
  - 1c **TriRMC**：三段演进 dsh headless → thc headless → thc 常驻（可选）——每段阶段门。
- **阶段 2**：三域验收合流 → 其余域按投放位置铺开（五身份可选·`--disable thc` 合法态）。
- **阶段 3**：全公司制度流程总编排化（IPD/FADE 等·候裁·不预排）。

## 四 · 风险与升级（更新）

1. **资源账**：TriRLC 15 进程常驻=试点峰值形——资源实测（RSS）与热度分档读数提请 CTO/CFO 面；本席在验收锚设进程账对表位。
2. **TriRMC 三段演进延期风险**：三段各设阶段门·未过冻结该域不扩（照旧）。
3. 双轨一致性/形态差依赖/总编排接口/不预排照 v2 卷五节（056 疑点已闭销项）。
4. 域信息面口径由 CTO 决定（增补十五）——v2 卷 2.4 信息项清单照候 CTO 裁参。

## 五 · 卷链

- COO 面原卷 e40c948c1 → 修订 v2 cc987ae17 → 本卷 v3（更新·按增补十四）
- 增补十四 d8fcd9f8c（BOD §1069）· 合流 v2 候 COS 合流 v3（21:00 前呈 BOD）
- 状态：待审期评估卷·批前零动工（D-116）·时点=20:30 (+08) 前落卷回执 COS
